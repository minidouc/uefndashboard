#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use std::net::TcpStream;
use std::path::PathBuf;
use std::process::{Child, Command};
use std::sync::Mutex;
use std::thread;
use std::time::Duration;
use tauri::{Manager, RunEvent, WebviewUrl};

#[cfg(target_os = "windows")]
use std::os::windows::process::CommandExt;

#[cfg(target_os = "windows")]
const CREATE_NO_WINDOW: u32 = 0x0800_0000;

struct CoreProcess(Mutex<Option<Child>>);

fn is_server_ready() -> bool {
    TcpStream::connect("127.0.0.1:4310").is_ok()
}

fn find_core_exe() -> Option<(PathBuf, PathBuf)> {
    let candidates = [
        PathBuf::from(r"c:\Users\douco\Downloads\uefn-dashboard\map-creator\core\target\release\map-creator-core.exe"),
        PathBuf::from(r"..\..\core\target\release\map-creator-core.exe"),
        PathBuf::from(r"..\..\..\core\target\release\map-creator-core.exe"),
        PathBuf::from(r"..\..\..\..\core\target\release\map-creator-core.exe"),
    ];

    if let Ok(exe_path) = std::env::current_exe() {
        if let Some(dir) = exe_path.parent() {
            for rel in [
                "map-creator-core.exe",
                r"..\..\..\core\target\release\map-creator-core.exe",
                r"..\..\..\..\core\target\release\map-creator-core.exe",
                r"..\..\..\..\..\core\target\release\map-creator-core.exe",
            ] {
                let p = dir.join(rel);
                if p.exists() {
                    let core_dir = p
                        .parent()
                        .and_then(|d| d.parent())
                        .and_then(|d| d.parent())
                        .map(|d| d.to_path_buf())
                        .unwrap_or_else(|| dir.to_path_buf());
                    return Some((p, core_dir));
                }
            }
        }
    }

    for cand in candidates {
        if cand.exists() {
            let core_dir = cand
                .parent()
                .and_then(|d| d.parent())
                .and_then(|d| d.parent())
                .map(|d| d.to_path_buf())
                .unwrap_or_else(|| PathBuf::from(r"c:\Users\douco\Downloads\uefn-dashboard\map-creator\core"));
            return Some((cand, core_dir));
        }
    }
    None
}

fn spawn_core_if_needed() -> Option<Child> {
    if is_server_ready() {
        return None;
    }
    let (exe, core_dir) = find_core_exe()?;
    let mut cmd = Command::new(exe);
    cmd.arg("serve").current_dir(core_dir);
    #[cfg(target_os = "windows")]
    cmd.creation_flags(CREATE_NO_WINDOW);

    let child = cmd.spawn().ok()?;
    for _ in 0..40 {
        if is_server_ready() {
            break;
        }
        thread::sleep(Duration::from_millis(125));
    }
    Some(child)
}

fn main() {
    let spawned = spawn_core_if_needed();

    let app = tauri::Builder::default()
        .manage(CoreProcess(Mutex::new(spawned)))
        .setup(|app| {
            if let Some(win) = app.get_webview_window("main") {
                if let Ok(url) = "http://127.0.0.1:4310".parse() {
                    let _ = win.navigate(url);
                }
                let _ = win.show();
            } else {
                let _ = tauri::WebviewWindowBuilder::new(
                    app,
                    "main",
                    WebviewUrl::External("http://127.0.0.1:4310".parse().unwrap()),
                )
                .title("Map Creator v3 — Studio UEFN")
                .inner_size(1440.0, 900.0)
                .center()
                .build();
            }
            Ok(())
        })
        .build(tauri::generate_context!())
        .expect("Erreur lors du demarrage de Map Creator Studio UEFN");

    app.run(|app_handle, event| {
        if let RunEvent::Exit = event {
            if let Some(state) = app_handle.try_state::<CoreProcess>() {
                if let Ok(mut guard) = state.0.lock() {
                    if let Some(mut child) = guard.take() {
                        let _ = child.kill();
                    }
                }
            }
        }
    });
}
