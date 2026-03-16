---
name: spine-cli
description: 當需要存取或理解 .skel、.json、.atlas 等 Spine 骨架與 atlas 資訊時使用；含安裝、指令用法與專案規則。
---

# Spine CLI (spine-ts)

使用 `spine-ts` 檢視、列出與驗證 Spine 骨架與 atlas。支援 `.json`、`.skel`、`.atlas`。

## 何時使用

使用者要檢視/驗證 Spine 檔案、列出動畫/骨骼/slot/skin/事件、或撰寫/執行 spine-ts 指令時，讀取本 skill 對應章節。

## Agent 執行流程（必遵）

1. **先檢查是否已安裝**：執行 `spine-ts --help`。有輸出即已安裝，跳到步驟 3。
2. **若命令找不到（CommandNotFoundException / 找不到 spine-ts）**：**必須先嘗試安裝**，依 [install.md](install.md) 執行 `npm link git+https://github.com/jijia-Huang/SpineCLI.git`，安裝完成後再執行 `spine-ts --help` 確認。
3. **再執行使用者要的 spine 操作**：依 [usage.md](usage.md) 執行對應的 `inspect` / `list` / `validate` 等指令。

**禁止**：發現 spine-ts 未安裝時，僅回報「未安裝」或「請使用者自行安裝」就結束。必須先依上述流程嘗試安裝，失敗時才說明錯誤並建議使用者手動安裝。

## 本 skill 目錄

| 檔案 | 說明 |
|------|------|
| [install.md](install.md) | 安裝：確認是否已安裝、從 Git 全域安裝、快取說明 |
| [usage.md](usage.md) | 指令用法：inspect / list / validate / atlas inspect、選項、結束碼、範例 |
| [project-rules.md](project-rules.md) | 專案規則：檔案格式、Spine 版本、Bone 命名規格（hp_ 前綴）、指令與檔案對應 |

細節請直接查閱上述檔案，勿在 SKILL.md 重複貼上。
