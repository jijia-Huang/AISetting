---
name: audio-spec
description: 掃描 Lua 遊戲 bundle 內所有實際呼叫 inn.Common_SoundManager:PlayMusic、PlaySound 及 PlayEffect 的程式，產出一份音樂音效播放時機規格書（Markdown）。當使用者要求「產音樂音效規格書」、「音效播放清單」或詢問任何 Lua 音效／音樂播放時機時使用。
---

# audio-spec — 音樂音效規格書產生

掃描 Lua bundle、整理所有**實際有效呼叫**（非註解），輸出標準格式的 `{遊戲名}_AUDIO_PLAYBACK.md`。

---

## 執行流程（Main Agent 主控）

### Phase 1：Main Agent 建立音效鍵清單

Main Agent 負責：

1. 定位 Define 檔（如 `SOS2_Define.lua`）並讀取 `AUDIO_FILE_PATH` 表。
2. 將每個鍵展開成結構化清單，格式：

   ```
   Key: BigWin | File: "Big_Win"
   Key: MegaWin | File: "Mega_win"
   ...
   ```

3. 另外記錄區域表（`EFFECT_MUSIC`、`VOICE_MUSIC`、`EFFECT_MUSIC_CUT` 等），這些表以 effectType 為索引，間接對應 `PlayMusic`/`PlaySound`，Phase 2 需展開。

### Phase 2：派發 explore 子代理搜尋具體呼叫

若 `explore` 子代理可用，派發方式：

```
subagent_type: explore
thoroughness: very thorough
prompt: 請在 {Lua 目錄絕對路徑} 內搜尋所有 inn.Common_SoundManager 的實際呼叫（PlayMusic / PlaySound / StopMusic / StopAllLoopSound）。

以下是本遊戲的音效鍵清單：
{Phase 1 產出的清單}

請依下列格式回傳每一筆有效呼叫（跳過 -- 開頭的註解行，跳過 DebugModule 的測試呼叫）：

來源檔: PlateManager.lua
函式: PlateManager:LockEffect
呼叫: PlaySound
鍵/值: "Lock" (Lock)
條件: 無
---
```

**若 explore 子代理不可用**，Main Agent 直接執行等效的 `Grep` + `Read` 搜尋（見「備用掃描步驟」）。

### Phase 3：Main Agent 組裝規格書

Main Agent 接收子代理回傳結果，合併 Phase 1 的鍵清單，執行：

1. 對照音效鍵清單，標出「定義但未出現在任何呼叫」的鍵 → Section 五。
2. 識別 `PlayEffect` 呼叫（`inn.Music.FILE_NAME.*`） → Section 三。
3. 識別 `StopMusic` / `StopAllLoopSound` → Section 四。
4. 將 `settings.BGM = ...` 類傳入設定歸入 Section 六（共用模組備註）。
5. 依照文件結構寫出 Markdown，儲存輸出檔案。

---

## 備用掃描步驟（無子代理時）

1. `Grep` 搜尋 `Common_SoundManager:(PlayMusic|PlaySound|StopMusic|StopAllLoopSound)` 覆蓋整個 Lua 目錄。
2. 每個匹配行讀取 ±5 行上下文，確認函式名稱與觸發條件。
3. 對照 Phase 1 鍵清單解析實際音檔字串。

---

## 掃描規則

- **跳過**所有以 `--` 開頭的註解行。
- **跳過** `DebugModule` 內音效測試用呼叫。
- Inanna 框架層（`inn.*Base`、`inn.PartyViewBase` 等）本 bundle 無原始碼者，列入 Section 六，不混入主清單。
- 區域表（`EFFECT_MUSIC`、`VOICE_MUSIC` 等）需展開成各 effectType 逐行列出。

---

## 音效標示規則

| 標示方式 | 說明 |
|----------|------|
| **主要名稱** | 實際音檔字串值，例如 `"Big_Win"` |
| **鍵別名** | Lua Key 以括號附記，例如 `"Big_Win" (BigWin)` |
| **循環音** | `PlaySound(key, true)` → 加 `[LOOP]` 標記 |
| **節慶變體** | 括號標示 `(Christmas)` |

---

## 輸出檔案

- **命名**：`{遊戲縮寫}_AUDIO_PLAYBACK.md`，例如 `SOS2_AUDIO_PLAYBACK.md`
- **位置**：與 Lua 入口檔同層目錄
- 縮寫不明確時，先詢問使用者

---

## 文件結構（固定順序）

```
# {遊戲名} — 音樂／音效播放時機

## 一、PlayMusic（背景／轉場樂曲）
## 二、PlaySound（音效）
### 來源：{Lua 檔名}
## 三、PlayEffect（共用框架音效）
## 四、停止時機（StopMusic / StopAllLoopSound）
## 五、定義但未使用的音效鍵
## 六、共用模組備註（Inanna 層）
```

每個 Section 使用表格：

```
| 音檔名稱 (Lua Key) | 播放時機 |
|--------------------|----------|
| "Big_Win" (BigWin) | WinEffectManager：大獎滾分表演開始時。 |
```

- PlaySound Section 依來源 Lua 檔分小節。
- 播放時機：**一句話，說清楚函式或遊戲事件**。
- `PlayEffect` 音檔名寫 `inn.Music.FILE_NAME.xxx`，不必反查 mp3 路徑。
- 同一音檔在多個函式播放，**每個時機各列一行**。
