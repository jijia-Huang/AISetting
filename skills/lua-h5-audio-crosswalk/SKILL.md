---
name: lua-h5-audio-crosswalk
description: 對照 Lua 音效規格書（AUDIO_PLAYBACK.md），盤點 H5 TypeScript 專案的 oaudio / ChangeBGMEvent 串接狀態，整理已串／未串清單，建立待辦計畫，並將 Lua 活躍音效實作到對應 H5 檔案。當使用者問「哪些音效有串沒串」、「對齊 Lua 音效規格」、「音效串接進度」，或提供 AUDIO_PLAYBACK.md 要求 H5 對齊時使用。
---

# lua-h5-audio-crosswalk

對照 Lua 規格書，在 H5 TypeScript 專案補齊缺漏的音效呼叫。

---

## 三種 H5「有串」判定模式

```
1. oaudio.play(AudioKeys.KEY)
2. ChangeBGMEvent.send(AudioKeys.KEY)  → MainUI.onChangeBGM → Background.changeBGM → oaudio.play
3. WinEffectAudio / WinEffectEndAudio 常數表 → WinEffectUI → oaudio.play(level.audio)
```

---

## 工作流程

### Phase 1 — 建立 H5 AudioKeys 清單

讀取 `audio_config.ts`，列出所有 `AudioKeys` enum 成員。

### Phase 2 — 掃描實際呼叫

```
rg "oaudio\.play\(|ChangeBGMEvent\.send\|WinEffectAudio|WinEffectEndAudio" **/*.ts
```

整理成 `{ 鍵: 呼叫位置[] }`；WinEffectAudio 表格間接鍵也一併追蹤。

### Phase 3 — 對照 Lua 規格

讀取 `AUDIO_PLAYBACK.md`，提取：

- **§一～§三**：有活躍播放的音效清單（含觸發時機）
- **§四**（定義但未使用）：標記為「刻意不接」，不列入待辦

**對照主鍵為「實際音檔名稱」，而非 Lua Key**。

`AUDIO_PLAYBACK.md`（由 `audio-spec` 產出）中每行均記錄實際音檔字串（粗體，如 `**Big_Win**`）以及 Lua Key（如 `BigWin`）；H5 `audioSettings` 的 `key` 欄位同樣對應實際音檔名稱。因此：

1. 從 AUDIO_PLAYBACK.md 取出實際音檔名（粗體部分）
2. 在 H5 `audioSettings` 中以 `key` 欄位比對（大小寫不敏感、底線對齊）
3. 若 `audio_config.ts` 找不到對應 `key`，再看 `AudioKeys` enum 字串值

**有疑義的情況**（如 Lua 的實際檔名是 `"FG_in"`，H5 有 `FG_IN` 和 `FG_GO` 兩個 key）→ 暫標 `?`，進入 Phase 4 確認。

### Phase 4 — 人工確認（每次至多 2 問）

對所有標 `?` 的鍵，**每批至多 2 個**用 AskQuestion 問使用者。典型問題：
- 「`FG_GO` 是否等同 Lua 的 `FG_in`？」
- 「H5 是否已有完整 SFG 宣告流程？」

根據答案更新分類後再繼續。

### Phase 5 — 建立計畫

用 CreatePlan 建立待辦，**只包含「Lua 有活躍播放 + H5 尚未串」**的鍵。

每條 todo 包含：
- H5 `AudioKeys` 鍵名
- Lua 觸發時機（一句話）
- 建議修改的 H5 檔案（從 Phase 2 推導）
- 播放模式（`oaudio.play` / `ChangeBGMEvent` / 表格間接）

**計畫確認後**才進入實作，不搶跑。

### Phase 6 — 實作

依 Lua 觸發時機找到 H5 等價位置（見下方對照表），補入正確呼叫。
若有模糊地帶，先問使用者再動手。

---

## Lua → H5 等價位置

以下是通用指引；找對應位置的方法：

1. 記下 Lua 函式名（如 `ShowScatterSymbol`）
2. 在 H5 `assets/` 下搜尋功能語意相近的 clip / UI 名稱（`rg "scatter" --glob "*.ts" -l`）
3. 讀取候選檔，確認流程順序是否吻合 Lua 呼叫時機

| 通用 Lua 事件類型 | H5 尋找方向 |
|-------------------|-------------|
| 遊戲進場 BGM | 進場 UI `onHide` 或 `onShow` |
| 回到主遊戲 BGM | 離開 FG 的 clip 收尾 `ChangeBGMEvent` |
| FG / SFG 宣告開場 | 對應宣告 UI `onShow` |
| FG / SFG 宣告收尾 | 宣告 UI Spine End callback → `ChangeBGMEvent` |
| 大獎音效 | `WinEffectUI` + 音效常數表（`WinEffectAudio`） |
| 符號連線贏分 | `clip-result-*-award` 類 clip |
| 角色宣告 | `CharacterDeclareUI.onShow` 依 `animName` 分流 |
| 停輪 | `spinnerProvider.dropAnimation` onComplete |
| Near Win 循環 | Near Win clip 開始／結束分支 |

**SOS2 專案的完整對照表**請見 [reference-sos2.md](reference-sos2.md)。

---

## 音檔名稱對照規則

**以 AUDIO_PLAYBACK.md 的實際音檔名稱（Define 的字串值）為主要比對依據，Lua Key 僅輔助說明。**

| 情況 | 處理方式 |
|------|----------|
| 名稱完全一致（含大小寫差異） | 直接對應；`"Big_Win"` → H5 `audioSettings["BIG_WIN"]` |
| H5 有多個相似 key（如 `SETH_EFFECT1` / `SETH_EFFECT3`） | 查 `audioSettings` 的 `key` 欄位，看哪個字串值與音檔名稱最接近；仍不確定則問使用者 |
| H5 的 key 與音檔語意相近但名稱不同（如 `"FG_in"` vs `FG_GO`） | 標 `?`，Phase 4 問使用者確認 |
| BGM 類（Lua `PlayMusic`） | H5 優先用 `ChangeBGMEvent.send()`，不直接 `oaudio.play` |
| 語音類（Lua `Voice_*`） | 有時走獨立管道（如 slot-toolkit `AudioManager`），與合併 mp3 路徑不同，需確認 |

---

## 循環音 H5 實作模式

Lua `PlaySound(key, true)` = 循環。H5 對應：

```typescript
// 開始（通常存在 static 或 class 成員）
private static _loopSfxHandler: IOAudioHandler | null = null;

const h = oaudio.play(AudioKeys.KEY);
h.setLoop(true);
MyClip._loopSfxHandler = h;

// 結束（離場 / 收尾觸發）
MyClip._loopSfxHandler?.stop();
MyClip._loopSfxHandler = null;
```

---

## 不接的判斷原則

| 情況 | 處理 |
|------|------|
| Lua §四明確標示「無活躍播放」 | 不列入待辦，不實作 |
| 使用者確認「已串」（即使 grep 未搜到） | 從待辦移除，計畫備注即可 |
| Lua 已有、H5 無對應鍵 | 問使用者是否要新增鍵或跳過 |
| 音效走不同框架路徑（如 `AudioManager`） | 備注說明雙軌，問是否統一 |

---

## 注意事項

- 不確定的對應**先問再實作**，不猜測
- BGM 切換走 `ChangeBGMEvent`，才能統一由 `Background.changeBGM` 管理靜音
- Lua「快停才播」（`timeScale <= FAST`）→ H5 條件由 `getAnimationSpeed()` 或 `PropertyKey.SpeedUp` 決定
- 同一局可能多次觸發的音效（如停輪、飛行），留意是否需要防疊（可與使用者討論，或查 Lua 是否有防疊機制）
