"""
rename-bundle.py  —  Rename a Cocos Creator H5 slot game bundle.

Handles:
  1. assets/{OldName}/ folder  +  its .meta
  2. {OldName}*.ts / *.ts.meta script files inside scripts/ (recursive)
  3. assets/SOS3/bundle.meta  →  bundleName field
  4. assets/game-config.txt   →  nextGameBundle / nextGameScene
  5. Deletes library/ cache

Usage:
  python rename-bundle.py --old SOS2 --new SOS3 --root "D:/H5/H5_CLIENT_StormOfSeth"
"""

import argparse
import shutil
import sys
from pathlib import Path


def log(tag: str, msg: str, color: str = ""):
    COLORS = {"green": "\033[92m", "yellow": "\033[93m", "red": "\033[91m", "cyan": "\033[96m", "": ""}
    RESET = "\033[0m"
    prefix = COLORS.get(color, "") + f"  [{tag}]" + RESET
    print(f"{prefix}  {msg}")


def step(title: str):
    print(f"\n\033[96m{'='*50}\033[0m")
    print(f"\033[96m  {title}\033[0m")
    print(f"\033[96m{'='*50}\033[0m")


# ── helpers ────────────────────────────────────────────

def rename_file(src: Path, dst: Path):
    if not src.exists():
        log("SKIP", f"{src.name} not found", "yellow")
        return
    if dst.exists():
        log("SKIP", f"{dst.name} already exists — skipped", "yellow")
        return
    src.rename(dst)
    log("OK", f"{src.name}  →  {dst.name}", "green")


def replace_in_file(path: Path, old: str, new: str) -> bool:
    """Returns True if any replacement was made."""
    text = path.read_text(encoding="utf-8")
    if old not in text:
        return False
    path.write_text(text.replace(old, new), encoding="utf-8")
    return True


# ── main steps ─────────────────────────────────────────

def step1_rename_bundle_folder(assets_dir: Path, old: str, new: str):
    step(f"[1/4] Rename bundle folder  {old} → {new}")
    old_dir  = assets_dir / old
    new_dir  = assets_dir / new
    old_meta = assets_dir / f"{old}.meta"
    new_meta = assets_dir / f"{new}.meta"

    if not old_dir.exists():
        log("ERROR", f"Source bundle not found: {old_dir}", "red")
        sys.exit(1)
    if new_dir.exists():
        log("ERROR", f"Target already exists: {new_dir} — aborting", "red")
        sys.exit(1)

    old_dir.rename(new_dir)
    log("OK", f"assets/{old}/  →  assets/{new}/", "green")
    rename_file(old_meta, new_meta)


def step2_rename_script_files(bundle_dir: Path, old: str, new: str):
    step(f"[2/4] Rename script files with prefix '{old}'")
    scripts_dir = bundle_dir / "scripts"
    if not scripts_dir.exists():
        log("SKIP", "scripts/ directory not found", "yellow")
        return

    targets = [f for f in scripts_dir.rglob("*") if f.is_file() and f.name.startswith(old)]
    if not targets:
        log("SKIP", f"No files starting with '{old}' found in scripts/", "yellow")
        return

    for src in targets:
        dst = src.with_name(src.name.replace(old, new, 1))
        rename_file(src, dst)


def step3_update_bundle_meta(bundle_dir: Path, old: str, new: str):
    step(f"[3/4] Update bundle.meta  bundleName: '{old}' → '{new}'")
    meta_path = bundle_dir / "bundle.meta"
    if not meta_path.exists():
        log("SKIP", "bundle.meta not found", "yellow")
        return
    if replace_in_file(meta_path, f'"bundleName": "{old}"', f'"bundleName": "{new}"'):
        log("OK", "bundle.meta updated", "green")
    else:
        log("WARN", f"bundleName '{old}' not found in bundle.meta — check manually", "yellow")


def step4_update_game_config(assets_dir: Path, old: str, new: str):
    step(f"[4/4] Update game-config.txt")
    config = assets_dir / "game-config.txt"
    if not config.exists():
        log("SKIP", "game-config.txt not found", "yellow")
        return

    text = config.read_text(encoding="utf-8")
    updated = text
    changed = []

    bundle_old = f'"nextGameBundle": "{old}"'
    bundle_new = f'"nextGameBundle": "{new}"'
    if bundle_old in updated:
        updated = updated.replace(bundle_old, bundle_new)
        changed.append("nextGameBundle")

    scene_old = f'"nextGameScene": "{old}Scene"'
    scene_new = f'"nextGameScene": "{new}Scene"'
    if scene_old in updated:
        updated = updated.replace(scene_old, scene_new)
        changed.append("nextGameScene")

    if changed:
        config.write_text(updated, encoding="utf-8")
        log("OK", f"Updated: {', '.join(changed)}", "green")
    else:
        log("WARN", f"nextGameBundle/nextGameScene '{old}' not found — check manually", "yellow")


def step5_delete_library(project_root: Path):
    step("[5/5] Delete Cocos Creator library/ cache")
    lib = project_root / "library"
    if lib.exists():
        shutil.rmtree(lib)
        log("OK", "library/ deleted (Cocos Creator will regenerate)", "green")
    else:
        log("SKIP", "library/ not found", "yellow")


# ── entry ──────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Rename a Cocos Creator game bundle.")
    parser.add_argument("--old",  required=True, help="Current bundle name, e.g. SOS2")
    parser.add_argument("--new",  required=True, help="Target  bundle name, e.g. SOS3")
    parser.add_argument("--root", required=True, help="Absolute project root path")
    args = parser.parse_args()

    old  = args.old
    new  = args.new
    root = Path(args.root)

    print(f"\n\033[96m{'='*50}\033[0m")
    print(f"\033[96m  Bundle Rename:  {old}  →  {new}\033[0m")
    print(f"\033[96m  ProjectRoot  :  {root}\033[0m")
    print(f"\033[96m{'='*50}\033[0m")

    assets_dir  = root / "assets"
    bundle_dir  = assets_dir / new   # after step 1 the folder is already renamed

    step1_rename_bundle_folder(assets_dir, old, new)
    step2_rename_script_files(bundle_dir, old, new)
    step3_update_bundle_meta(bundle_dir, old, new)
    step4_update_game_config(assets_dir, old, new)
    step5_delete_library(root)

    print(f"\n\033[92m{'='*50}\033[0m")
    print(f"\033[92m  Script phase complete!\033[0m")
    print(f"\033[92m{'='*50}\033[0m")
    print(f"""
  Remaining AI steps:
    1. TypeScript class names    ({old}* → {new}*)
    2. Import paths in .ts       (./{old}-xxx → ./{new}-xxx)
    3. Root entry file (AAA.ts)  bundle path strings
    4. Open Cocos Creator → verify no missing-asset errors
""")


if __name__ == "__main__":
    main()
