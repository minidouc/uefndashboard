use crate::config::{load_circuit_breakers, load_mcp_config, now_utc, McpServerEntry, RootPaths};
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::collections::BTreeMap;
use std::fs::{self, OpenOptions};
use std::io::Write;
use std::sync::Arc;
use tokio::sync::Mutex;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct McpCallResult {
    pub rc: i32,
    pub server: String,
    pub tool: String,
    pub write: bool,
    pub mode: String,
    pub duration_ms: u128,
    pub payload: Value,
    pub error: Option<String>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct SimActor {
    pub name: String,
    pub label: String,
    pub actor_path: String,
    pub translation: [f64; 3],
    pub bounds: Value,
}

pub(crate) fn split_tool_name(tool: &str) -> (Option<&str>, &str) {
    match tool.rsplit_once('.') {
        Some((toolset, name)) if !toolset.is_empty() && !name.is_empty() => (Some(toolset), name),
        _ => (None, tool),
    }
}

pub(crate) fn unwrap_mcp_result(parsed: &Value) -> (Value, Option<String>) {
    if let Some(err) = parsed.get("error") {
        let msg = err
            .get("message")
            .and_then(Value::as_str)
            .map(String::from)
            .unwrap_or_else(|| err.to_string());
        return (parsed.clone(), Some(msg));
    }

    let result = parsed.get("result").unwrap_or(parsed);
    let is_error = result
        .get("isError")
        .and_then(Value::as_bool)
        .unwrap_or(false);

    let first_text = result
        .get("content")
        .and_then(Value::as_array)
        .and_then(|arr| {
            arr.iter()
                .find(|c| c.get("type").and_then(Value::as_str) == Some("text"))
                .and_then(|c| c.get("text").and_then(Value::as_str))
        });

    if is_error {
        let err_msg = first_text
            .map(String::from)
            .unwrap_or_else(|| "Erreur outil MCP (isError=true)".to_string());
        return (result.clone(), Some(err_msg));
    }

    if let Some(structured) = result.get("structuredContent") {
        if structured.is_object() {
            return (structured.clone(), None);
        }
    }

    if let Some(txt) = first_text {
        if let Ok(inner) = serde_json::from_str::<Value>(txt) {
            return (inner, None);
        }
    }

    (result.clone(), None)
}

pub struct McpHost {
    paths: RootPaths,
    http: reqwest::Client,
    sim_scenes: Arc<Mutex<BTreeMap<String, Vec<SimActor>>>>,
    sessions: Arc<Mutex<BTreeMap<String, String>>>,
}

impl McpHost {
    pub fn new(paths: RootPaths) -> Self {
        Self {
            paths,
            http: reqwest::Client::builder()
                .timeout(std::time::Duration::from_secs(120))
                .build()
                .unwrap_or_default(),
            sim_scenes: Arc::new(Mutex::new(BTreeMap::new())),
            sessions: Arc::new(Mutex::new(BTreeMap::new())),
        }
    }

    pub fn list_servers(&self) -> Result<BTreeMap<String, McpServerEntry>, String> {
        Ok(load_mcp_config(&self.paths)?.servers)
    }

    pub async fn ping(&self, server_name: &str) -> Result<Value, String> {
        let cfg = load_mcp_config(&self.paths)?;
        let srv = cfg
            .servers
            .get(server_name)
            .ok_or_else(|| format!("Serveur MCP inconnu : {server_name}"))?;
        if !srv.enabled {
            return Ok(json!({ "server": server_name, "online": false, "mode": srv.mode, "reason": "désactivé" }));
        }
        if srv.mode == "simulator" {
            return Ok(json!({
                "server": server_name,
                "online": true,
                "mode": "simulator",
                "endpoint": srv.endpoint,
                "note": "Simulateur hors ligne actif (fixtures compat/)"
            }));
        }
        let body = json!({
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": { "name": "map-creator-core", "version": "0.1.0" }
            }
        });
        match self
            .http
            .post(&srv.endpoint)
            .header("Accept", "application/json, text/event-stream")
            .json(&body)
            .send()
            .await
        {
            Ok(resp) => {
                let status = resp.status();
                let text = resp.text().await.unwrap_or_default();
                let parsed = parse_mcp_body(&text);
                let server_info = parsed.pointer("/result/serverInfo").cloned();
                Ok(json!({
                    "server": server_name,
                    "online": status.is_success(),
                    "http_status": status.as_u16(),
                    "mode": "live",
                    "endpoint": srv.endpoint,
                    "server_info": server_info
                }))
            }
            Err(e) => Ok(json!({
                "server": server_name,
                "online": false,
                "mode": "live",
                "endpoint": srv.endpoint,
                "error": e.to_string()
            })),
        }
    }

    pub async fn call(
        &self,
        project_slug: &str,
        server_name: &str,
        tool: &str,
        arguments: Value,
        write: bool,
        mode_override: Option<&str>,
    ) -> McpCallResult {
        let t0 = std::time::Instant::now();
        let policy_err = self.check_policy(server_name, tool, write);
        if let Err(err_msg) = policy_err {
            let res = McpCallResult {
                rc: 4,
                server: server_name.to_string(),
                tool: tool.to_string(),
                write,
                mode: "blocked".to_string(),
                duration_ms: t0.elapsed().as_millis(),
                payload: Value::Null,
                error: Some(err_msg),
            };
            self.write_trace(project_slug, &res, &arguments);
            return res;
        }

        let cfg = match load_mcp_config(&self.paths) {
            Ok(c) => c,
            Err(e) => {
                return McpCallResult {
                    rc: 4,
                    server: server_name.to_string(),
                    tool: tool.to_string(),
                    write,
                    mode: "error".into(),
                    duration_ms: t0.elapsed().as_millis(),
                    payload: Value::Null,
                    error: Some(e),
                };
            }
        };
        let srv = cfg.servers.get(server_name).unwrap().clone();
        let eff_mode = mode_override.unwrap_or(&srv.mode);

        let res = if eff_mode == "simulator" {
            self.call_simulator(project_slug, server_name, tool, &arguments, write, t0)
                .await
        } else {
            self.call_live_http(&srv, server_name, tool, &arguments, write, t0)
                .await
        };

        self.write_trace(project_slug, &res, &arguments);
        res
    }

    fn check_policy(&self, server_name: &str, tool: &str, write: bool) -> Result<(), String> {
        let cb = load_circuit_breakers(&self.paths)
            .map_err(|e| format!("CIRCUIT_BREAKER illisible (fail-closed): {e}"))?;
        if cb.writes_halted && write {
            return Err(format!(
                "CIRCUIT_BREAKER: toutes les écritures MCP sont coupées ({})",
                cb.reason.unwrap_or_else(|| "urgence".into())
            ));
        }
        if cb.blocked_tools.iter().any(|b| b == tool) {
            return Err(format!("CIRCUIT_BREAKER: outil '{tool}' coupé en urgence"));
        }

        let cfg = load_mcp_config(&self.paths)?;
        let srv = cfg
            .servers
            .get(server_name)
            .ok_or_else(|| format!("UNKNOWN_MCP_SERVER: '{server_name}'"))?;
        if !srv.enabled {
            return Err(format!("MCP_DISABLED: serveur '{server_name}' désactivé"));
        }
        let short_name = tool.split('.').next_back().unwrap_or(tool);
        if srv
            .forbidden_tools
            .iter()
            .any(|f| f == tool || f == short_name)
        {
            return Err(format!("FORBIDDEN_TOOL: '{tool}' interdit absolu"));
        }

        if write {
            if !srv.allowed_write_tools.iter().any(|a| a == tool) {
                return Err(format!(
                    "UNKNOWN_TOOL_BLOCKED: écriture '{tool}' non prouvée sur '{server_name}'"
                ));
            }
        } else if !srv.allowed_read_tools.iter().any(|a| a == tool)
            && !srv.allowed_write_tools.iter().any(|a| a == tool)
        {
            return Err(format!(
                "UNKNOWN_TOOL_BLOCKED: lecture '{tool}' hors allowlist sur '{server_name}'"
            ));
        }

        Ok(())
    }

    /// Updates simulated actor bounds without polluting live UEFN MCP arguments.
    pub async fn set_sim_actor_bounds(&self, project_slug: &str, actor_path: &str, bounds: Value) {
        let mut scenes = self.sim_scenes.lock().await;
        if let Some(scene) = scenes.get_mut(project_slug) {
            if let Some(actor) = scene.iter_mut().find(|a| a.actor_path == actor_path) {
                actor.bounds = bounds;
            }
        }
    }

    async fn call_simulator(
        &self,
        project_slug: &str,
        server_name: &str,
        tool: &str,
        args: &Value,
        write: bool,
        t0: std::time::Instant,
    ) -> McpCallResult {
        let mut scenes = self.sim_scenes.lock().await;
        let scene = scenes
            .entry(project_slug.to_string())
            .or_insert_with(|| {
                vec![
                    SimActor {
                        name: "WorldSettings".into(),
                        label: "WorldSettings".into(),
                        actor_path: format!("/Game/{project_slug}/Main.Main:PersistentLevel.WorldSettings"),
                        translation: [0.0, 0.0, 0.0],
                        bounds: json!({"min": {"x": -10000.0, "y": -10000.0, "z": -500.0}, "max": {"x": 10000.0, "y": 10000.0, "z": 5000.0}, "isValid": true}),
                    },
                    SimActor {
                        name: "LevelBounds_0".into(),
                        label: "LevelBounds_0".into(),
                        actor_path: format!("/Game/{project_slug}/Main.Main:PersistentLevel.LevelBounds_0"),
                        translation: [0.0, 0.0, 2816.0],
                        bounds: json!({"min": {"x": -12288.0, "y": -12288.0, "z": -512.0}, "max": {"x": 12288.0, "y": 12288.0, "z": 6144.0}, "isValid": true}),
                    },
                ]
            });

        let payload = match tool {
            "EditorToolset.LevelToolset.GetCurrentLevel" => {
                json!({ "returnValue": format!("/Game/{project_slug}/Main") })
            }
            "EditorToolset.LevelToolset.FindActors" => {
                let list: Vec<Value> = scene
                    .iter()
                    .map(|a| {
                        json!({
                            "name": a.name,
                            "label": a.label,
                            "actorPath": a.actor_path,
                            "bounds": a.bounds,
                            "folderPath": "None"
                        })
                    })
                    .collect();
                json!({ "returnValue": list })
            }
            "EditorToolset.LevelToolset.AddToSceneFromClass" => {
                let raw_name = args
                    .get("name")
                    .and_then(Value::as_str)
                    .unwrap_or("MC_Actor");
                let tx = args.pointer("/xform/translation/x").and_then(Value::as_f64).unwrap_or(0.0);
                let ty = args.pointer("/xform/translation/y").and_then(Value::as_f64).unwrap_or(0.0);
                let tz = args.pointer("/xform/translation/z").and_then(Value::as_f64).unwrap_or(0.0);
                let actor_path = format!("/Game/{project_slug}/Main.Main:PersistentLevel.{raw_name}");
                let bounds = json!({
                    "min": {"x": tx, "y": ty, "z": tz},
                    "max": {"x": tx, "y": ty, "z": tz},
                    "isValid": false
                });
                scene.retain(|a| a.actor_path != actor_path);
                scene.push(SimActor {
                    name: raw_name.to_string(),
                    label: raw_name.to_string(),
                    actor_path: actor_path.clone(),
                    translation: [tx, ty, tz],
                    bounds,
                });
                json!({ "returnValue": { "refPath": actor_path } })
            }
            "EditorToolset.PrimitiveToolset.AddCube" | "EditorToolset.PrimitiveToolset.AddCylinder" => {
                let comp_name = args.get("name").and_then(Value::as_str).unwrap_or("CubeMesh");
                let ref_path = args
                    .pointer("/actor/refPath")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .to_string();
                let (dx, dy, dz) = if tool.ends_with("AddCylinder") {
                    let r = args.get("radius").and_then(Value::as_f64).unwrap_or(50.0);
                    let h = args.get("height").and_then(Value::as_f64).unwrap_or(100.0);
                    (r * 2.0, r * 2.0, h)
                } else {
                    (
                        args.pointer("/dimensions/x").and_then(Value::as_f64).unwrap_or(100.0),
                        args.pointer("/dimensions/y").and_then(Value::as_f64).unwrap_or(100.0),
                        args.pointer("/dimensions/z").and_then(Value::as_f64).unwrap_or(100.0),
                    )
                };
                if let Some(actor) = scene.iter_mut().find(|a| a.actor_path == ref_path) {
                    let [tx, ty, tz] = actor.translation;
                    actor.bounds = json!({
                        "min": {"x": tx - dx / 2.0, "y": ty - dy / 2.0, "z": tz - dz / 2.0},
                        "max": {"x": tx + dx / 2.0, "y": ty + dy / 2.0, "z": tz + dz / 2.0},
                        "isValid": true
                    });
                }
                json!({ "returnValue": { "refPath": format!("{ref_path}.{comp_name}") } })
            }
            "EditorToolset.LevelToolset.AddToSceneFromAsset" => {
                let raw_name = args
                    .get("name")
                    .and_then(Value::as_str)
                    .unwrap_or("MC_Asset");
                let tx = args.pointer("/xform/translation/x").and_then(Value::as_f64).unwrap_or(0.0);
                let ty = args.pointer("/xform/translation/y").and_then(Value::as_f64).unwrap_or(0.0);
                let tz = args.pointer("/xform/translation/z").and_then(Value::as_f64).unwrap_or(0.0);
                let actor_path = format!("/Game/{project_slug}/Main.Main:PersistentLevel.{raw_name}");
                let bounds = json!({
                    "min": {"x": tx - 256.0, "y": ty - 256.0, "z": tz},
                    "max": {"x": tx + 256.0, "y": ty + 256.0, "z": tz + 192.0},
                    "isValid": true
                });
                scene.retain(|a| a.actor_path != actor_path);
                scene.push(SimActor {
                    name: raw_name.to_string(),
                    label: raw_name.to_string(),
                    actor_path: actor_path.clone(),
                    translation: [tx, ty, tz],
                    bounds,
                });
                json!({ "returnValue": { "refPath": actor_path } })
            }
            "EditorToolset.LevelToolset.RemoveFromScene" => {
                let ref_path = args.pointer("/actor/refPath").and_then(Value::as_str).unwrap_or("");
                scene.retain(|a| a.actor_path != ref_path);
                json!({ "returnValue": true })
            }
            "EditorToolset.ActorToolset.SetLabel" => {
                let ref_path = args.pointer("/actor/refPath").and_then(Value::as_str).unwrap_or("");
                let label = args.get("label").and_then(Value::as_str).unwrap_or("");
                if let Some(actor) = scene.iter_mut().find(|a| a.actor_path == ref_path) {
                    actor.label = label.to_string();
                }
                json!({ "returnValue": null })
            }
            "EditorToolset.ActorToolset.AddTag" | "EditorToolset.ActorToolset.SetActorTransform" => {
                json!({ "returnValue": null })
            }
            "EditorToolset.LevelToolset.SaveActor" => json!({ "returnValue": null }),
            "EditorToolset.AssetToolset.SaveAsset" => json!({ "returnValue": true }),
            "EditorToolset.AssetToolset.IsDirty" => json!({ "returnValue": false }),
            "EditorToolset.AssetToolset.FindAssets" => json!({ "returnValue": [] }),
            "EditorToolset.ObjectToolset.GetProperties" => json!({ "returnValue": {} }),
            "EditorToolset.ActorToolset.GetActorBounds" => {
                let ref_path = args
                    .pointer("/actor/refPath")
                    .and_then(Value::as_str)
                    .unwrap_or("");
                let found = scene
                    .iter()
                    .find(|a| a.actor_path == ref_path)
                    .map(|a| a.bounds.clone())
                    .unwrap_or_else(|| {
                        json!({"min": {"x": -12288.0, "y": -12288.0, "z": -512.0}, "max": {"x": 12288.0, "y": 12288.0, "z": 6144.0}, "isValid": true})
                    });
                json!({ "returnValue": found })
            }
            "CreativeDeviceTools.CreativeDeviceSubsystem.ListDeviceAssets" => {
                json!({
                    "returnValue": [
                        { "displayName": "PID_Device_PlayerSpawnPad", "assetPath": { "refPath": "/CRD_PlayerSpawn/ItemDefinitions/PID_Device_PlayerSpawnPad.PID_Device_PlayerSpawnPad" } },
                        { "displayName": "PID_CP_Devices_CaptureArea_V2", "assetPath": { "refPath": "/CreativeCoreDevices/SetupAssets/PID_CP_Devices_CaptureArea_V2.PID_CP_Devices_CaptureArea_V2" } },
                        { "displayName": "PID_Device_PointLight", "assetPath": { "refPath": "/CRD_PointLight/SetupAssets/PID_Device_PointLight.PID_Device_PointLight" } },
                        { "displayName": "PID_CP_Devices_CRD_AudioPlayer", "assetPath": { "refPath": "/CRD_AudioPlayer/SetupAssets/PID_CP_Devices_CRD_AudioPlayer.PID_CP_Devices_CRD_AudioPlayer" } }
                    ]
                })
            }
            "SolarisEditor.VerseSourceEditorSubsystem.BuildAll" => {
                json!({ "returnValue": { "compiled": true, "diagnostics": [] } })
            }
            "SolarisEditor.VerseSourceEditorSubsystem.GetLastBuildDiagnostics" => {
                json!({ "returnValue": [] })
            }
            "SolarisEditor.VerseSourceEditorSubsystem.GetProjectInfo" => {
                json!({
                    "returnValue": {
                        "name": project_slug,
                        "rootPath": format!("/Game/{project_slug}"),
                        "bIsActive": true
                    }
                })
            }
            "ValkyrieEditor.ValkyrieProjectSize.FetchProjectLimits" => {
                json!({
                    "returnValue": {
                        "publishingMemorySize": 314572800,
                        "publishingDownloadSize": 419430400,
                        "projectUploadSize": 4294967296_u64,
                        "fileCount": 20480
                    }
                })
            }
            "ValkyrieEditor.ValkyrieProjectSize.FetchProjectSizeStats"
            | "ValkyrieFortniteToolset.MemoryCalculationToolset.ListResults"
            | "ValkyrieFortniteToolset.MemoryCalculationToolset.GetSummary" => {
                json!({ "returnValue": { "simulated": true, "tool": tool } })
            }
            _ => json!({ "returnValue": { "simulated": true, "tool": tool } }),
        };

        McpCallResult {
            rc: 0,
            server: server_name.to_string(),
            tool: tool.to_string(),
            write,
            mode: "simulator".to_string(),
            duration_ms: t0.elapsed().as_millis(),
            payload,
            error: None,
        }
    }

    async fn call_live_http(
        &self,
        srv: &McpServerEntry,
        server_name: &str,
        tool: &str,
        args: &Value,
        write: bool,
        t0: std::time::Instant,
    ) -> McpCallResult {
        let (toolset_opt, tool_name) = split_tool_name(tool);
        let mut call_args = serde_json::Map::new();
        if let Some(ts) = toolset_opt {
            call_args.insert("toolset_name".into(), json!(ts));
        }
        call_args.insert("tool_name".into(), json!(tool_name));
        call_args.insert("arguments".into(), args.clone());

        for attempt in 0..2 {
            let sid = self.ensure_http_session(server_name, srv).await;
            let Some(session_id) = sid else {
                return McpCallResult {
                    rc: 2,
                    server: server_name.to_string(),
                    tool: tool.to_string(),
                    write,
                    mode: "live".to_string(),
                    duration_ms: t0.elapsed().as_millis(),
                    payload: Value::Null,
                    error: Some("OFFLINE: serveur MCP injoignable, rien exécuté".into()),
                };
            };

            let body = json!({
                "jsonrpc": "2.0",
                "id": uuid::Uuid::new_v4().to_string(),
                "method": "tools/call",
                "params": {
                    "name": "call_tool",
                    "arguments": Value::Object(call_args.clone())
                }
            });

            match self
                .http
                .post(&srv.endpoint)
                .header("Accept", "application/json, text/event-stream")
                .header("Mcp-Session-Id", session_id)
                .json(&body)
                .send()
                .await
            {
                Ok(resp) => {
                    let status = resp.status();
                    let text = resp.text().await.unwrap_or_default();
                    let parsed: Value = parse_mcp_body(&text);
                    let err_lower = parsed
                        .get("error")
                        .map(|e| e.to_string().to_lowercase())
                        .unwrap_or_default();
                    let session_stale = matches!(status.as_u16(), 400 | 401 | 403 | 404)
                        || err_lower.contains("session")
                        || err_lower.contains("not initialized");
                    if session_stale && attempt == 0 {
                        let mut map = self.sessions.lock().await;
                        map.remove(server_name);
                        continue;
                    }

                    let (unwrapped, inner_err) = unwrap_mcp_result(&parsed);
                    let is_err = !status.is_success() || inner_err.is_some();
                    let error = if let Some(msg) = inner_err {
                        Some(msg)
                    } else if !status.is_success() {
                        Some(format!("Erreur MCP HTTP {}", status.as_u16()))
                    } else {
                        None
                    };
                    return McpCallResult {
                        rc: if is_err { 1 } else { 0 },
                        server: server_name.to_string(),
                        tool: tool.to_string(),
                        write,
                        mode: "live".to_string(),
                        duration_ms: t0.elapsed().as_millis(),
                        payload: unwrapped,
                        error,
                    };
                }
                Err(e) => {
                    return McpCallResult {
                        rc: if e.is_timeout() { 3 } else { 2 },
                        server: server_name.to_string(),
                        tool: tool.to_string(),
                        write,
                        mode: "live".to_string(),
                        duration_ms: t0.elapsed().as_millis(),
                        payload: Value::Null,
                        error: Some(e.to_string()),
                    };
                }
            }
        }

        McpCallResult {
            rc: 2,
            server: server_name.to_string(),
            tool: tool.to_string(),
            write,
            mode: "live".to_string(),
            duration_ms: t0.elapsed().as_millis(),
            payload: Value::Null,
            error: Some("Échec de réinitialisation de session MCP".into()),
        }
    }

    async fn ensure_http_session(&self, name: &str, srv: &McpServerEntry) -> Option<String> {
        {
            let map = self.sessions.lock().await;
            if let Some(s) = map.get(name) {
                return Some(s.clone());
            }
        }
        let init = json!({
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": { "name": "map-creator-core", "version": "0.1.0" }
            }
        });
        let resp = self
            .http
            .post(&srv.endpoint)
            .header("Accept", "application/json, text/event-stream")
            .json(&init)
            .send()
            .await
            .ok()?;
        let sid = resp
            .headers()
            .get("mcp-session-id")
            .and_then(|v| v.to_str().ok())
            .map(String::from)?;
        let _ = self
            .http
            .post(&srv.endpoint)
            .header("Mcp-Session-Id", &sid)
            .json(&json!({"jsonrpc": "2.0", "method": "notifications/initialized"}))
            .send()
            .await;
        let mut map = self.sessions.lock().await;
        map.insert(name.to_string(), sid.clone());
        Some(sid)
    }

    fn write_trace(&self, project_slug: &str, res: &McpCallResult, args: &Value) {
        let trace_path = self.paths.project_dir(project_slug).join("trace.jsonl");
        if let Some(p) = trace_path.parent() {
            let _ = fs::create_dir_all(p);
        }
        let line = json!({
            "ts_utc": now_utc(),
            "server": res.server,
            "tool": res.tool,
            "write": res.write,
            "mode": res.mode,
            "rc": res.rc,
            "duration_ms": res.duration_ms,
            "error": res.error,
            "args_keys": args.as_object().map(|m| m.keys().cloned().collect::<Vec<_>>()).unwrap_or_default()
        });
        if let Ok(mut f) = OpenOptions::new().create(true).append(true).open(trace_path) {
            let _ = writeln!(f, "{}", line);
        }
    }
}

fn parse_mcp_body(raw: &str) -> Value {
    if let Ok(v) = serde_json::from_str::<Value>(raw) {
        return v;
    }
    for line in raw.lines().rev() {
        if let Some(rest) = line.strip_prefix("data:") {
            if let Ok(v) = serde_json::from_str::<Value>(rest.trim()) {
                return v;
            }
        }
    }
    json!({ "raw": raw })
}
