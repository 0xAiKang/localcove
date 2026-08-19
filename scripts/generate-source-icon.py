#!/usr/bin/env python3
"""Regenerate LocalCove platform icons from the canonical SVG.

The SVG stays at ``apps/desktop/public/runhq.svg`` for upstream compatibility;
its contents and accessible label carry the LocalCove identity. Tauri produces
the complete desktop/mobile icon matrix from that single source.

Run from anywhere inside the checkout:

    python3 scripts/generate-source-icon.py
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "apps" / "desktop" / "public" / "runhq.svg"
OUTPUT = ROOT / "apps" / "desktop" / "src-tauri" / "icons"
DOC_ICON = ROOT / "docs" / "icon.png"


def main() -> None:
    subprocess.run(
        [
            "pnpm",
            "--filter",
            "@runhq/desktop",
            "exec",
            "tauri",
            "icon",
            "public/runhq.svg",
            "--output",
            "src-tauri/icons",
        ],
        cwd=ROOT,
        check=True,
    )
    shutil.copyfile(OUTPUT / "icon.png", DOC_ICON)
    print(f"generated LocalCove icons from {SOURCE}")


if __name__ == "__main__":
    main()
