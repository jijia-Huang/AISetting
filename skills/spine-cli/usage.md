# Spine CLI — 使用方式

若執行時出現「找不到 spine-ts」或命令不存在，**請先依 [install.md](install.md) 安裝**，再執行下列指令。

**指令**：`spine-ts <command> ...`。通用選項：`--json`（輸出 JSON）、`--atlas <路徑>`（指定 .atlas）。

| 指令 | 說明 |
|------|------|
| `inspect <檔案> [--atlas] [--json]` | 骨架/atlas 摘要（版本、bounds、數量） |
| `list <檔案> --type <animations\|skins\|bones\|slots\|events\|all> [--prefix <前綴>] [--json]` | 列名稱；`--prefix` 大小寫不敏感 |
| `validate <檔案> [--atlas] [--json]` | 解析並驗證 |
| `atlas inspect <檔案> [--json]` | 僅 .atlas（pages、regions） |

- `list` 僅接受骨架（.json/.skel）；atlas 用 `atlas inspect`。
- 結束碼：0 成功、1 解析錯誤、2 參數錯誤。

**範例**：

```bash
spine-ts inspect character.json
spine-ts list character.json --type bones --prefix hp_ --json
spine-ts validate character.json --atlas character.atlas
spine-ts atlas inspect character.atlas --json
```
