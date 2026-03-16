# Spine CLI — 專案規則

- **檔案**：骨架 `.json` / `.skel`，atlas `.atlas`。`list` 只吃骨架；atlas 用 `atlas inspect`。
- **Spine 版本**：支援 3.8.xx；非 3.8 會警告但可解析。
- **Bone 命名**：必須使用 `hp_` 前綴。查 Bone 請用 `spine-ts list <file> --type bones --prefix hp_`。
- **指令與檔案**：inspect / validate 可吃骨架或 atlas；list 僅骨架；atlas inspect 僅 .atlas。
- **自動化**：需程式解析時加 `--json`；腳本請檢查 exit code（0/1/2）。
