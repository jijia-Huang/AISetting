---
name: bundle-rename
description: Rename a Cocos Creator H5 slot game bundle. Covers folder structure, .meta files, game-config.txt, TypeScript class names, and import paths. Use when the user asks to rename a game bundle, migrate bundle names, or says things like "把 SOS 改名成 SOS2" or "rename bundle".
---

# Bundle Rename Skill

Renames a Cocos Creator H5 slot game bundle in **two phases**:

1. **Script phase** — folder, .meta, filenames, game-config.txt (PowerShell, error-proof)
2. **AI phase** — TypeScript class names, import paths, string literals

---

## Phase 1 — Run the Script

Confirm with the user:
- `--old` — current bundle name (e.g. `SOS2`)
- `--new` — target bundle name (e.g. `SOS3`)
- `--root` — absolute project path (e.g. `D:\H5\H5_CLIENT_StormOfSeth`)

Then run:

```powershell
python "C:\Users\jijiahuang\.cursor\skills\bundle-rename\scripts\rename-bundle.py" `
    --old SOS2 --new SOS3 `
    --root "D:\H5\H5_CLIENT_StormOfSeth"
```

**What the script does:**
| Step | Action |
|------|--------|
| 1 | Renames `assets/{OldName}/` → `assets/{NewName}/` + its `.meta` |
| 2 | Renames all `{OldName}*.ts` / `{OldName}*.ts.meta` inside `scripts/` (recursively) |
| 3 | Updates `bundle.meta` → `bundleName` field |
| 4 | Updates `assets/game-config.txt` (`nextGameBundle`, `nextGameScene`) |
| 5 | Deletes `library/` so Cocos Creator regenerates the cache |

> **Prerequisite**: Close Cocos Creator before running the script.

---

## Phase 2 — AI Code Updates

After the script completes, update **TypeScript content** in:
- `assets/{NewName}/scripts/` (all `.ts` files)
- `assets/AAA.ts` (root entry file)

### 2.1 Class / Type / Variable Renames

Replace all identifiers starting with `{OldName}` → `{NewName}` prefix:

| Pattern | Example (SOS → SOS2) |
|---------|----------------------|
| `{OldName}Scene` | `SOSScene` → `SOS2Scene` |
| `{OldName}System` | `SOSSystem` → `SOS2System` |
| `{OldName}PropertyKey` | `SOSPropertyKey` → `SOS2PropertyKey` |
| `{OldName}AssetOperator` | `SOSAssetOperator` → `SOS2AssetOperator` |
| `{OldName}FlyEffectParam` | `SOSFlyEffectParam` → `SOS2FlyEffectParam` |
| `{OldName}Character` | `SOSCharacter` → `SOS2Character` |
| `{OldName}MaskFadeEvent` | `SOSMaskFadeEvent` → `SOS2MaskFadeEvent` |
| `{OldName}SpinnerProvider` | `SOSSpinnerProvider` → `SOS2SpinnerProvider` |
| `create{OldName}SlotImpl` | `createSOSSlotImpl` → `createSOS2SlotImpl` |

### 2.2 Import Path Renames

In all `.ts` files inside the bundle replace path strings:

```
"./{OldName}-const"        →  "./{NewName}-const"
"./{OldName}-scene"        →  "./{NewName}-scene"
"./{OldName}-func"         →  "./{NewName}-func"
"./{OldName}-model"        →  "./{NewName}-model"
"./{OldName}-events"       →  "./{NewName}-events"
"./{OldName}-slot-impl"    →  "./{NewName}-slot-impl"
"./{OldName}-spinnerProvider" → "./{NewName}-spinnerProvider"
"./{OldName}-debug"        →  "./{NewName}-debug"
"./systems/{OldName}-system" → "./systems/{NewName}-system"
"./{OldName}Character"     →  "./{NewName}Character"
```

Paths may use `'` or `"` quotes; replace both.

### 2.3 Root Entry File (`assets/AAA.ts`)

- Import paths: `'./{OldName}/scripts/...'` → `'./{NewName}/scripts/...'`
- Bundle name string literals: `'{OldName}'` → `'{NewName}'` (only where used as a bundle parameter)
- `PlaygroundNames.Main: '{OldName}'` → `PlaygroundNames.Main: '{NewName}'`

---

## Post-Rename Checklist

- [ ] Script ran without errors
- [ ] `assets/{NewName}/` exists; `assets/{OldName}/` is gone
- [ ] `game-config.txt` shows new `nextGameBundle` / `nextGameScene`
- [ ] TypeScript class names updated (Phase 2.1)
- [ ] Import paths updated (Phase 2.2)
- [ ] Root entry file updated (Phase 2.3)
- [ ] `library/` deleted (Cocos Creator will regenerate)
- [ ] Open Cocos Creator → no "missing asset" errors
- [ ] Re-preview or rebuild → no `config.json` / `index.js` 404 errors
