# Spine CLI — 安裝

- **環境**：Node.js 18+。從 Git 安裝時會自動執行 `prepare` 建置，無需手動建置。

---

## 當 spine-ts 找不到時（Agent 必做）

若執行 `spine-ts --help` 或任何 `spine-ts` 指令時出現「找不到命令」/ `CommandNotFoundException`：

1. **立即執行安裝**（PowerShell / CMD 皆可）：
   ```bash
   npm link git+https://github.com/jijia-Huang/SpineCLI.git
   ```
2. **確認安裝成功**：再執行 `spine-ts --help`，有輸出即成功。
3. **回到原任務**：接著執行使用者原本要的 spine 指令（如 `inspect`、`list` 等）。

勿僅回報未安裝就結束；必須先嘗試上述安裝步驟。

---

## 確認是否已安裝

執行 `spine-ts --help`。有顯示用法即已安裝；找不到命令則依上方「當 spine-ts 找不到時」流程安裝。

## 從 Git 安裝（全域）

```bash
npm link git+https://github.com/jijia-Huang/SpineCLI.git
# 指定分支：上述 URL 後加 #main
# 指定 tag：上述 URL 後加 #v0.1.0
```

安裝後再執行 `spine-ts --help` 確認。

## 快取（選用）

npm 會把 repo 下載到快取，不會自動刪除。**僅在需要釋放磁碟空間時**可執行 `npm cache clean --force`（不影響已安裝的 spine-ts）。安裝流程中不必刻意刪除快取。
