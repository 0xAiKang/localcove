//! Filesystem paths used by LocalCove.
//!
//! The state directory lives at `~/.localcove/` by default — matching the
//! convention used by tools like `.cargo`, `.docker`, `.npm`. It can be
//! overridden globally with the `LOCALCOVE_HOME` environment variable.

use std::path::PathBuf;

use anyhow::{Context, Result};

pub const CONFIG_FILE: &str = "config.json";

/// Resolve the LocalCove home directory.
///
/// Precedence:
/// 1. `LOCALCOVE_HOME` environment variable (when non-empty).
/// 2. `~/.localcove`.
///
/// LocalCove intentionally does not migrate or read RunHQ's data directory.
/// The two applications can therefore be installed and tested side by side.
pub fn runhq_home() -> Result<PathBuf> {
    if let Ok(custom) = std::env::var("LOCALCOVE_HOME") {
        if !custom.trim().is_empty() {
            return Ok(PathBuf::from(custom));
        }
    }
    let home = dirs::home_dir().context("could not determine user home directory")?;
    Ok(home.join(".localcove"))
}

pub fn config_path() -> Result<PathBuf> {
    Ok(runhq_home()?.join(CONFIG_FILE))
}
