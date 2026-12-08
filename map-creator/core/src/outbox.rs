use crate::config::{now_utc, write_atomic, RootPaths};
use crate::mcp::McpHost;
use crate::pipeline::PipelineStore;
use crate::planner::{AabbCm, PlannerEngine};
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::fs;
use std::path::PathBuf;
use std::sync::Arc;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct OutboxOperation {
    pub op_id: String,
    pub plan_item_id: String,
    pub server: String,
    pub tool: String,
    pub write: bool,
    pub arguments: Value,
    pub expected_bounds_cm: AabbCm,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct OutboxJob {
    pub job_id: String,
    pub project_slug: String,
    pub phase: String,
    pub lot_id: String,
    pub district_id: String,
    pub layers_included: Vec<String>,
    pub status: String, // pending | sent | validated | failed
    pub attempts: u32,
    pub max_attempts: u32,
    pub created_at: String,
    pub updated_at: String,
    pub raw_response_path: Option<String>,
    pub readback_verified: bool,
    pub error_excerpt: Option<String>,
    pub operations: Vec<OutboxOperation>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct OutboxDispatchReport {
    pub job: OutboxJob,
    pub readback_actor_count: usize,
    pub save_verified: bool,
    pub is_dirty_false: bool,
}

pub struct OutboxEngine {
    paths: RootPaths,
    mcp: Arc<McpHost>,
}

fn resolve_uefn44_asset_path(asset_ref: &str, kind: &str) -> String {
    if let Some(p) = asset_ref.strip_prefix("ASSET:") {
        return p.to_string();
    }
    if let Some(dev) = asset_ref.strip_prefix("DEVICE:") {
        return match dev {
            "PlayerSpawner" | "PlayerSpawnPad" => {
                "/CRD_PlayerSpawn/ItemDefinitions/PID_Device_PlayerSpawnPad.PID_Device_PlayerSpawnPad".into()
            }
            "CaptureArea" => {
                "/CreativeCoreDevices/SetupAssets/PID_CP_Devices_CaptureArea_V2.PID_CP_Devices_CaptureArea_V2".into()
            }
            "CustomizableLight" | "PointLight" => {
                "/CRD_PointLight/SetupAssets/PID_Device_PointLight.PID_Device_PointLight".into()
            }
            "AudioPlayer" => {
                "/CRD_AudioPlayer/SetupAssets/PID_CP_Devices_CRD_AudioPlayer.PID_CP_Devices_CRD_AudioPlayer".into()
            }
            "Skydome" | "DaySequence" => {
                "/CRD_SkydomeDevice/SetupAssets/PID_DaySequence_Device.PID_DaySequence_Device".into()
            }
            other => other.to_string(),
        };
    }
    if asset_ref.starts_with('/') {
        return asset_ref.to_string();
    }
    match kind {
        "spawn" => "/CRD_PlayerSpawn/ItemDefinitions/PID_Device_PlayerSpawnPad.PID_Device_PlayerSpawnPad".into(),
        "light" => "/CRD_PointLight/SetupAssets/PID_Device_PointLight.PID_Device_PointLight".into(),
        "audio_zone" => "/CRD_AudioPlayer/SetupAssets/PID_CP_Devices_CRD_AudioPlayer.PID_CP_Devices_CRD_AudioPlayer".into(),
        _ => asset_ref.to_string(),
    }
}

fn bounds_to_json(b: &AabbCm) -> Value {
    json!({
        "min": {"x": b.min[0], "y": b.min[1], "z": b.min[2]},
        "max": {"x": b.max[0], "y": b.max[1], "z": b.max[2]},
        "isValid": true
    })
}

impl OutboxEngine {
    pub fn new(paths: RootPaths, mcp: Arc<McpHost>) -> Self {
        Self { paths, mcp }
    }

    fn status_dir(&self, slug: &str, status: &str) -> PathBuf {
        self.paths.project_dir(slug).join("outbox").join(status)
    }

    fn responses_dir(&self, slug: &str) -> PathBuf {
        self.paths.project_dir(slug).join("outbox/responses")
    }

    pub fn list_jobs(&self, slug: &str) -> Vec<OutboxJob> {
        let mut all = Vec::new();
        for status in ["pending", "sent", "validated", "failed"] {
            let dir = self.status_dir(slug, status);
            if let Ok(entries) = fs::read_dir(dir) {
                for e in entries.flatten() {
                    if e.path().extension().and_then(|s| s.to_str()) == Some("json") {
                        if let Ok(raw) = fs::read_to_string(e.path()) {
                            if let Ok(job) = serde_json::from_str::<OutboxJob>(&raw) {
                                all.push(job);
                            }
                        }
                    }
                }
            }
        }
        all.sort_by(|a, b| b.updated_at.cmp(&a.updated_at));
        all
    }

    pub fn find_job(&self, slug: &str, job_id: &str) -> Result<(OutboxJob, PathBuf), String> {
        for status in ["pending", "sent", "validated", "failed"] {
            let p = self.status_dir(slug, status).join(format!("{job_id}.json"));
            if p.exists() {
                let raw = fs::read_to_string(&p).map_err(|e| e.to_string())?;
                let job: OutboxJob = serde_json::from_str(&raw).map_err(|e| e.to_string())?;
                return Ok((job, p));
            }
        }
        Err(format!("Job outbox introuvable : {job_id}"))
    }

    /// Compiles a checked district plan into an idempotent outbox job under `outbox/pending/`.
    /// Pre-checks the plan FIRST so a broken plan costs 0 MCP calls.
    pub fn submit_from_plan(
        &self,
        slug: &str,
        district_id: &str,
        layers: &[String],
        lot_id: &str,
        phase: &str,
    ) -> Result<OutboxJob, String> {
        let planner = PlannerEngine::new(self.paths.clone());
        let plan = planner.load_plan(slug, district_id)?;
        let check = planner.check_plan(&plan);
        if check.verdict != "PASS" {
            let excerpt: Vec<String> = check
                .issues
                .iter()
                .filter(|i| i.severity == "error")
                .take(3)
                .map(|i| format!("[{}] {}", i.rule, i.detail))
                .collect();
            return Err(format!(
                "PRECHECK_PLAN_FAIL : un plan en échec n'entre jamais dans l'outbox ({})",
                excerpt.join(" ; ")
            ));
        }

        let mut ops = Vec::new();
        for (layer_name, item) in plan.all_items_with_layer() {
            if !layers.is_empty() && !layers.iter().any(|l| l == layer_name) {
                continue;
            }
            let b = item.bounds_cm(&plan.grid);
            let cx = (b.min[0] + b.max[0]) / 2.0;
            let cy = (b.min[1] + b.max[1]) / 2.0;
            let cz = (b.min[2] + b.max[2]) / 2.0;
            let dx = (b.max[0] - b.min[0]).max(1.0);
            let dy = (b.max[1] - b.min[1]).max(1.0);
            let dz = (b.max[2] - b.min[2]).max(1.0);
            let mc_name = format!("MC_{}", item.id);
            let is_asset_or_device =
                matches!(item.kind.as_str(), "spawn" | "device" | "light" | "audio_zone")
                    || item.asset_ref.starts_with("ASSET:")
                    || item.asset_ref.starts_with("DEVICE:");

            let (tool, arguments) = if is_asset_or_device {
                (
                    "EditorToolset.LevelToolset.AddToSceneFromAsset",
                    json!({
                        "assetPath": resolve_uefn44_asset_path(&item.asset_ref, &item.kind),
                        "name": mc_name,
                        "xform": {
                            "translation": { "x": cx, "y": cy, "z": b.min[2] },
                            "rotation": { "pitch": 0.0, "yaw": item.yaw_deg, "roll": 0.0 },
                            "scale3D": { "x": 1.0, "y": 1.0, "z": 1.0 }
                        }
                    }),
                )
            } else {
                (
                    "EditorToolset.PrimitiveToolset.AddCube",
                    json!({
                        "name": "CubeMesh",
                        "dimensions": { "x": dx, "y": dy, "z": dz },
                        "xform": {
                            "translation": { "x": cx, "y": cy, "z": cz },
                            "rotation": { "pitch": 0.0, "yaw": item.yaw_deg, "roll": 0.0 },
                            "scale3D": { "x": 1.0, "y": 1.0, "z": 1.0 }
                        }
                    }),
                )
            };

            ops.push(OutboxOperation {
                op_id: format!("op_{:03}", ops.len() + 1),
                plan_item_id: item.id.clone(),
                server: "uefn_editor".to_string(),
                tool: tool.to_string(),
                write: true,
                arguments,
                expected_bounds_cm: b,
            });
        }

        // Sort by z_min ascending (Lesson #32: supports placed before objects resting on them)
        ops.sort_by(|a, b| {
            a.expected_bounds_cm.min[2]
                .partial_cmp(&b.expected_bounds_cm.min[2])
                .unwrap_or(std::cmp::Ordering::Equal)
        });

        let ts = now_utc();
        let job_id = format!("{}_{}_{}", lot_id, district_id, &uuid::Uuid::new_v4().to_string()[..6]);
        let job = OutboxJob {
            job_id: job_id.clone(),
            project_slug: slug.to_string(),
            phase: phase.to_string(),
            lot_id: lot_id.to_string(),
            district_id: district_id.to_string(),
            layers_included: if layers.is_empty() {
                vec!["a_scene".into(), "b_fonds".into()]
            } else {
                layers.to_vec()
            },
            status: "pending".to_string(),
            attempts: 0,
            max_attempts: 3,
            created_at: ts.clone(),
            updated_at: ts,
            raw_response_path: None,
            readback_verified: false,
            error_excerpt: None,
            operations: ops,
        };

        let target = self.status_dir(slug, "pending").join(format!("{job_id}.json"));
        let raw = serde_json::to_string_pretty(&job).map_err(|e| e.to_string())?;
        write_atomic(&target, raw.as_bytes())?;

        let pipeline = PipelineStore::new(self.paths.clone());
        let _ = pipeline.append_event(
            slug,
            "script",
            &format!(
                "Outbox job '{}' créé en attente ({} opérations, plan vérifié PASS)",
                job_id,
                job.operations.len()
            ),
            Some(format!("outbox/pending/{job_id}.json")),
            json!({ "lot_id": lot_id, "district_id": district_id }),
        );

        Ok(job)
    }

    /// Dispatches a `pending` job through MCP, captures verbatim raw response,
    /// performs independent editor readback + save + is_dirty verification,
    /// and moves the job to `validated/` or `failed/`.
    pub async fn dispatch(
        &self,
        slug: &str,
        job_id: &str,
        mode_override: Option<&str>,
    ) -> Result<OutboxDispatchReport, String> {
        let (mut job, old_path) = self.find_job(slug, job_id)?;
        if job.status == "validated" {
            return Err(format!(
                "IDEMPOTENCE_GUARD : le job '{job_id}' est déjà validé, jamais renvoyé deux fois"
            ));
        }
        if job.attempts >= job.max_attempts {
            return Err(format!(
                "MAX_ATTEMPTS_REACHED : {job_id} a atteint {} essais — escalade auteur obligatoire",
                job.max_attempts
            ));
        }

        // 1. Move to `sent`
        job.attempts += 1;
        job.status = "sent".to_string();
        job.updated_at = now_utc();
        let sent_path = self.status_dir(slug, "sent").join(format!("{job_id}.json"));
        write_atomic(&sent_path, serde_json::to_string_pretty(&job).unwrap().as_bytes())?;
        if old_path != sent_path {
            let _ = fs::remove_file(&old_path);
        }

        // 2. Execute each operation via UEFN 44.00 MCP gateway
        let mut op_responses = Vec::new();
        let mut spawned_refs: Vec<(String, String)> = Vec::new();
        let mut first_error: Option<String> = None;

        for op in &job.operations {
            let expected_label = format!("MC_{}", op.plan_item_id);
            let b = &op.expected_bounds_cm;
            let cx = (b.min[0] + b.max[0]) / 2.0;
            let cy = (b.min[1] + b.max[1]) / 2.0;
            let cz = (b.min[2] + b.max[2]) / 2.0;
            let dx = (b.max[0] - b.min[0]).max(1.0);
            let dy = (b.max[1] - b.min[1]).max(1.0);
            let dz = (b.max[2] - b.min[2]).max(1.0);

            if matches!(
                op.tool.as_str(),
                "EditorToolset.PrimitiveToolset.AddCube" | "EditorToolset.PrimitiveToolset.AddCylinder"
            ) && op.arguments.get("actor").is_none()
            {
                // UEFN 44.00 sequence: AddToSceneFromClass -> AddCube/AddCylinder -> SetLabel
                let xform = op.arguments.get("xform").cloned().unwrap_or_else(|| {
                    json!({
                        "translation": { "x": cx, "y": cy, "z": cz },
                        "rotation": { "pitch": 0.0, "yaw": 0.0, "roll": 0.0 },
                        "scale3D": { "x": 1.0, "y": 1.0, "z": 1.0 }
                    })
                });
                let spawn_args = json!({
                    "actorType": { "refPath": "/Script/Engine.Actor" },
                    "name": expected_label,
                    "xform": xform
                });
                let spawn_res = self
                    .mcp
                    .call(
                        slug,
                        &op.server,
                        "EditorToolset.LevelToolset.AddToSceneFromClass",
                        spawn_args,
                        true,
                        mode_override,
                    )
                    .await;
                if spawn_res.rc != 0 {
                    op_responses.push(json!({
                        "op_id": op.op_id,
                        "plan_item_id": op.plan_item_id,
                        "tool": "EditorToolset.LevelToolset.AddToSceneFromClass",
                        "rc": spawn_res.rc,
                        "mode": spawn_res.mode,
                        "duration_ms": spawn_res.duration_ms,
                        "payload": spawn_res.payload,
                        "error": spawn_res.error
                    }));
                    first_error = Some(format!(
                        "Échec sur {} (AddToSceneFromClass): {}",
                        op.plan_item_id,
                        spawn_res.error.unwrap_or_else(|| format!("rc={}", spawn_res.rc))
                    ));
                    break;
                }
                let actor_ref = spawn_res
                    .payload
                    .pointer("/returnValue/refPath")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .to_string();
                if actor_ref.is_empty() {
                    op_responses.push(json!({
                        "op_id": op.op_id,
                        "plan_item_id": op.plan_item_id,
                        "tool": "EditorToolset.LevelToolset.AddToSceneFromClass",
                        "rc": 1,
                        "mode": spawn_res.mode,
                        "payload": spawn_res.payload,
                        "error": "refPath absent du retour AddToSceneFromClass"
                    }));
                    first_error = Some(format!(
                        "Échec sur {} : refPath absent du retour AddToSceneFromClass",
                        op.plan_item_id
                    ));
                    break;
                }

                let comp_name = op
                    .arguments
                    .get("name")
                    .and_then(Value::as_str)
                    .unwrap_or("CubeMesh");
                let prim_args = if op.tool.ends_with("AddCylinder") {
                    json!({
                        "actor": { "refPath": actor_ref },
                        "name": comp_name,
                        "radius": op.arguments.get("radius").and_then(Value::as_f64).unwrap_or(dx / 2.0),
                        "height": op.arguments.get("height").and_then(Value::as_f64).unwrap_or(dz)
                    })
                } else {
                    let dims = op.arguments.get("dimensions").cloned().unwrap_or_else(|| {
                        json!({ "x": dx, "y": dy, "z": dz })
                    });
                    json!({
                        "actor": { "refPath": actor_ref },
                        "name": comp_name,
                        "dimensions": dims
                    })
                };
                let prim_res = self
                    .mcp
                    .call(slug, &op.server, &op.tool, prim_args, true, mode_override)
                    .await;
                if prim_res.rc != 0 {
                    op_responses.push(json!({
                        "op_id": op.op_id,
                        "plan_item_id": op.plan_item_id,
                        "tool": op.tool,
                        "actor_ref": actor_ref,
                        "rc": prim_res.rc,
                        "mode": prim_res.mode,
                        "duration_ms": spawn_res.duration_ms + prim_res.duration_ms,
                        "payload": prim_res.payload,
                        "error": prim_res.error
                    }));
                    first_error = Some(format!(
                        "Échec sur {} ({}): {}",
                        op.plan_item_id,
                        op.tool,
                        prim_res.error.unwrap_or_else(|| format!("rc={}", prim_res.rc))
                    ));
                    break;
                }

                let label_res = self
                    .mcp
                    .call(
                        slug,
                        &op.server,
                        "EditorToolset.ActorToolset.SetLabel",
                        json!({ "actor": { "refPath": actor_ref }, "label": expected_label }),
                        true,
                        mode_override,
                    )
                    .await;
                spawned_refs.push((op.plan_item_id.clone(), actor_ref.clone()));
                op_responses.push(json!({
                    "op_id": op.op_id,
                    "plan_item_id": op.plan_item_id,
                    "tool": op.tool,
                    "actor_ref": actor_ref,
                    "rc": if label_res.rc == 0 { 0 } else { label_res.rc },
                    "mode": prim_res.mode,
                    "duration_ms": spawn_res.duration_ms + prim_res.duration_ms + label_res.duration_ms,
                    "payload": {
                        "spawn": spawn_res.payload,
                        "primitive": prim_res.payload,
                        "set_label": label_res.payload
                    },
                    "error": label_res.error
                }));
                if label_res.rc != 0 {
                    first_error = Some(format!(
                        "Échec sur {} (SetLabel): {}",
                        op.plan_item_id,
                        label_res.error.unwrap_or_else(|| format!("rc={}", label_res.rc))
                    ));
                    break;
                }
            } else if op.tool == "EditorToolset.LevelToolset.AddToSceneFromAsset" {
                let asset_path = op
                    .arguments
                    .get("assetPath")
                    .and_then(Value::as_str)
                    .map(String::from)
                    .unwrap_or_else(|| {
                        let raw_ref = op
                            .arguments
                            .get("asset_ref")
                            .and_then(Value::as_str)
                            .unwrap_or("");
                        let kind = op.arguments.get("kind").and_then(Value::as_str).unwrap_or("");
                        resolve_uefn44_asset_path(raw_ref, kind)
                    });
                let xform = op.arguments.get("xform").cloned().unwrap_or_else(|| {
                    json!({
                        "translation": { "x": cx, "y": cy, "z": b.min[2] },
                        "rotation": { "pitch": 0.0, "yaw": 0.0, "roll": 0.0 },
                        "scale3D": { "x": 1.0, "y": 1.0, "z": 1.0 }
                    })
                });
                let strict_args = json!({
                    "assetPath": asset_path,
                    "name": expected_label,
                    "xform": xform
                });
                let res = self
                    .mcp
                    .call(slug, &op.server, &op.tool, strict_args, true, mode_override)
                    .await;
                if res.rc != 0 {
                    op_responses.push(json!({
                        "op_id": op.op_id,
                        "plan_item_id": op.plan_item_id,
                        "tool": op.tool,
                        "rc": res.rc,
                        "mode": res.mode,
                        "duration_ms": res.duration_ms,
                        "payload": res.payload,
                        "error": res.error
                    }));
                    first_error = Some(format!(
                        "Échec sur {} ({}): {}",
                        op.plan_item_id,
                        op.tool,
                        res.error.unwrap_or_else(|| format!("rc={}", res.rc))
                    ));
                    break;
                }
                let actor_ref = res
                    .payload
                    .pointer("/returnValue/refPath")
                    .and_then(Value::as_str)
                    .unwrap_or("")
                    .to_string();
                if res.mode == "simulator" && !actor_ref.is_empty() {
                    self.mcp
                        .set_sim_actor_bounds(slug, &actor_ref, bounds_to_json(b))
                        .await;
                }
                let mut total_ms = res.duration_ms;
                let mut label_err = None;
                let mut final_rc = 0;
                if !actor_ref.is_empty() {
                    let label_res = self
                        .mcp
                        .call(
                            slug,
                            &op.server,
                            "EditorToolset.ActorToolset.SetLabel",
                            json!({ "actor": { "refPath": actor_ref }, "label": expected_label }),
                            true,
                            mode_override,
                        )
                        .await;
                    total_ms += label_res.duration_ms;
                    if label_res.rc != 0 {
                        final_rc = label_res.rc;
                        label_err = label_res.error.clone();
                    }
                    spawned_refs.push((op.plan_item_id.clone(), actor_ref.clone()));
                }
                op_responses.push(json!({
                    "op_id": op.op_id,
                    "plan_item_id": op.plan_item_id,
                    "tool": op.tool,
                    "actor_ref": actor_ref,
                    "rc": final_rc,
                    "mode": res.mode,
                    "duration_ms": total_ms,
                    "payload": res.payload,
                    "error": label_err
                }));
                if final_rc != 0 {
                    first_error = Some(format!(
                        "Échec sur {} (SetLabel): {}",
                        op.plan_item_id,
                        label_err.unwrap_or_else(|| format!("rc={final_rc}"))
                    ));
                    break;
                }
            } else {
                let res = self
                    .mcp
                    .call(
                        slug,
                        &op.server,
                        &op.tool,
                        op.arguments.clone(),
                        op.write,
                        mode_override,
                    )
                    .await;
                op_responses.push(json!({
                    "op_id": op.op_id,
                    "plan_item_id": op.plan_item_id,
                    "tool": op.tool,
                    "rc": res.rc,
                    "mode": res.mode,
                    "duration_ms": res.duration_ms,
                    "payload": res.payload,
                    "error": res.error
                }));
                if res.rc != 0 {
                    first_error = Some(format!(
                        "Échec sur {} ({}): {}",
                        op.plan_item_id,
                        op.tool,
                        res.error.unwrap_or_else(|| format!("rc={}", res.rc))
                    ));
                    break; // Error = STOP (no blind retries)
                }
            }
        }

        // 3. Independent grouped readback + UEFN 44.00 OFPA save + is_dirty (Never trust "no error" alone!)
        let level_res = self
            .mcp
            .call(
                slug,
                "uefn_editor",
                "EditorToolset.LevelToolset.GetCurrentLevel",
                json!({}),
                false,
                mode_override,
            )
            .await;
        let fallback_level = format!("/Game/{slug}/Main");
        let level_path = level_res
            .payload
            .get("returnValue")
            .and_then(Value::as_str)
            .unwrap_or(&fallback_level)
            .to_string();

        let readback = self
            .mcp
            .call(
                slug,
                "uefn_editor",
                "EditorToolset.LevelToolset.FindActors",
                json!({}),
                false,
                mode_override,
            )
            .await;

        // OFPA per-actor save (UEFN 44.00 convention)
        let mut save_actor_logs = Vec::new();
        let mut actors_saved_ok = true;
        for (item_id, actor_ref) in &spawned_refs {
            let sr = self
                .mcp
                .call(
                    slug,
                    "uefn_editor",
                    "EditorToolset.LevelToolset.SaveActor",
                    json!({ "actor": { "refPath": actor_ref } }),
                    true,
                    mode_override,
                )
                .await;
            if sr.rc != 0 {
                actors_saved_ok = false;
            }
            save_actor_logs.push(json!({
                "plan_item_id": item_id,
                "actor_ref": actor_ref,
                "rc": sr.rc,
                "error": sr.error
            }));
        }

        // Check level dirty flag before calling SaveAsset (in UEFN 44.00, SaveAsset errors if asset is already clean)
        let dirty_before = self
            .mcp
            .call(
                slug,
                "uefn_editor",
                "EditorToolset.AssetToolset.IsDirty",
                json!({ "assetPath": level_path }),
                false,
                mode_override,
            )
            .await;
        let level_clean_after_ofpa = dirty_before.rc == 0
            && dirty_before
                .payload
                .get("returnValue")
                .and_then(Value::as_bool)
                == Some(false);

        let (save_closure_json, save_ok, dirty_res) = if level_clean_after_ofpa {
            (
                json!({
                    "rc": if actors_saved_ok { 0 } else { 1 },
                    "tool": "EditorToolset.LevelToolset.SaveActor",
                    "payload": {
                        "returnValue": actors_saved_ok,
                        "ofpa_actors_saved": spawned_refs.len(),
                        "level_save_skipped_clean": true
                    }
                }),
                actors_saved_ok,
                dirty_before,
            )
        } else {
            let save_res = self
                .mcp
                .call(
                    slug,
                    "uefn_editor",
                    "EditorToolset.AssetToolset.SaveAsset",
                    json!({ "assetPath": level_path }),
                    true,
                    mode_override,
                )
                .await;
            let dirty_after = self
                .mcp
                .call(
                    slug,
                    "uefn_editor",
                    "EditorToolset.AssetToolset.IsDirty",
                    json!({ "assetPath": level_path }),
                    false,
                    mode_override,
                )
                .await;
            let ok = actors_saved_ok
                && save_res.rc == 0
                && save_res
                    .payload
                    .get("returnValue")
                    .and_then(Value::as_bool)
                    .unwrap_or(true);
            (
                json!({
                    "rc": if ok { 0 } else { save_res.rc.max(1) },
                    "tool": "EditorToolset.AssetToolset.SaveAsset",
                    "payload": {
                        "returnValue": ok,
                        "ofpa_actors_saved": spawned_refs.len(),
                        "raw": save_res.payload
                    }
                }),
                ok,
                dirty_after,
            )
        };

        let readback_actors = readback
            .payload
            .get("returnValue")
            .and_then(Value::as_array)
            .cloned()
            .unwrap_or_default();

        // Locate LevelBounds dynamically from FindActors (works for UEFN 44.00 GUID paths and simulator)
        let level_bounds_ref = readback_actors
            .iter()
            .find(|a| {
                let n = a.get("name").and_then(Value::as_str).unwrap_or("");
                let l = a.get("label").and_then(Value::as_str).unwrap_or("");
                n.contains("LevelBounds") || l.contains("LevelBounds")
            })
            .and_then(|a| a.get("actorPath").and_then(Value::as_str))
            .map(String::from)
            .unwrap_or_else(|| format!("/Game/{slug}/Main.Main:PersistentLevel.LevelBounds_0"));

        let bounds_res = self
            .mcp
            .call(
                slug,
                "uefn_editor",
                "EditorToolset.ActorToolset.GetActorBounds",
                json!({ "actor": { "refPath": level_bounds_ref } }),
                false,
                mode_override,
            )
            .await;

        let dirty_false = dirty_res.rc == 0
            && dirty_res
                .payload
                .get("returnValue")
                .and_then(Value::as_bool)
                == Some(false);

        // Verify every placed item actually appears in readback (UEFN 44.00: label or name or refPath)
        let mut missing_readback = Vec::new();
        if first_error.is_none() {
            for op in &job.operations {
                let expected_label = format!("MC_{}", op.plan_item_id);
                let spawned_ref = spawned_refs
                    .iter()
                    .find(|(id, _)| id == &op.plan_item_id)
                    .map(|(_, r)| r.as_str());
                let found = readback_actors.iter().any(|a| {
                    a.get("label").and_then(Value::as_str) == Some(expected_label.as_str())
                        || a.get("name").and_then(Value::as_str) == Some(expected_label.as_str())
                        || (spawned_ref.is_some()
                            && a.get("actorPath").and_then(Value::as_str) == spawned_ref)
                });
                if !found {
                    missing_readback.push(op.plan_item_id.clone());
                }
            }
        }

        // 4. Write immutable verbatim raw response evidence
        let raw_rel = format!("outbox/responses/{job_id}_attempt_{}.json", job.attempts);
        let raw_abs = self.responses_dir(slug).join(format!("{job_id}_attempt_{}.json", job.attempts));
        let raw_doc = json!({
            "job_id": job.job_id,
            "lot_id": job.lot_id,
            "district_id": job.district_id,
            "attempt": job.attempts,
            "ts_utc": now_utc(),
            "operations": op_responses,
            "closure": {
                "current_level": { "rc": level_res.rc, "tool": "EditorToolset.LevelToolset.GetCurrentLevel", "payload": level_res.payload },
                "find_actors": { "rc": readback.rc, "tool": "EditorToolset.LevelToolset.FindActors", "payload": readback.payload },
                "save_actors": save_actor_logs,
                "save_assets": save_closure_json,
                "is_dirty": { "rc": dirty_res.rc, "tool": "EditorToolset.AssetToolset.IsDirty", "payload": dirty_res.payload },
                "level_bounds": { "rc": bounds_res.rc, "tool": "EditorToolset.ActorToolset.GetActorBounds", "payload": bounds_res.payload }
            }
        });
        write_atomic(&raw_abs, serde_json::to_string_pretty(&raw_doc).unwrap().as_bytes())?;

        // 5. Classify outcome
        let all_ok = first_error.is_none()
            && missing_readback.is_empty()
            && readback.rc == 0
            && save_ok
            && dirty_false;

        job.raw_response_path = Some(raw_rel.clone());
        job.readback_verified = all_ok;
        job.updated_at = now_utc();

        if all_ok {
            job.status = "validated".to_string();
            job.error_excerpt = None;
        } else {
            job.status = "failed".to_string();
            job.error_excerpt = Some(if let Some(err) = first_error {
                err
            } else if !missing_readback.is_empty() {
                format!(
                    "Relecture éditeur incomplète : {} élément(s) absents ({:?})",
                    missing_readback.len(),
                    &missing_readback[..missing_readback.len().min(3)]
                )
            } else if !save_ok || !dirty_false {
                "Persistance non prouvée (save_assets ou is_dirty=false en échec)".to_string()
            } else {
                "Erreur relecture éditeur".to_string()
            });
        }

        let final_path = self.status_dir(slug, &job.status).join(format!("{job_id}.json"));
        write_atomic(&final_path, serde_json::to_string_pretty(&job).unwrap().as_bytes())?;
        let _ = fs::remove_file(&sent_path);

        let pipeline = PipelineStore::new(self.paths.clone());
        let _ = pipeline.append_event(
            slug,
            "editor_readback",
            &format!(
                "Outbox '{}' -> {} ({} acteurs relus, save={}, is_dirty=false:{})",
                job.job_id,
                job.status,
                readback_actors.len(),
                save_ok,
                dirty_false
            ),
            Some(raw_rel),
            json!({ "lot_id": job.lot_id, "status": job.status }),
        );

        Ok(OutboxDispatchReport {
            job,
            readback_actor_count: readback_actors.len(),
            save_verified: save_ok,
            is_dirty_false: dirty_false,
        })
    }

    pub fn read_raw_response(&self, slug: &str, rel_path: &str) -> Result<Value, String> {
        let abs = self.paths.project_dir(slug).join(rel_path);
        let raw = fs::read_to_string(&abs)
            .map_err(|e| format!("Réponse brute introuvable ({}): {e}", abs.display()))?;
        serde_json::from_str(&raw).map_err(|e| e.to_string())
    }
}
