# SOS2 — Lua → H5 等價位置對照

適用於 `H5_CLIENT_StormOfSeth2`（SOS2）。其他遊戲請另行整理。

| Lua 函式／事件 | H5 等價位置 |
|----------------|-------------|
| `GameView:OnShow`（首次進場） | `IntroUI.onShow` |
| `PlayMGMusic()` / 回到 MG | `clip-leave-free-game` 收尾 `ChangeBGMEvent` |
| `PlayFGMusic()` | `FGDeclareUI` Spine bgSpine End → `ChangeBGMEvent` |
| `ShowFgDeclare`（開場） | `FGDeclareUI.onShow`，`FG_GO` |
| `ShowFgDeclare`（收尾轉場） | `FGDeclareUI` spine Loop End → `FG_IN_TRANSITIONS` |
| `ShowSFGDeclare` | `SFGDeclareUI.onShow`，Spine Start → `SFG_IN` |
| `ShowSFGDeclareEnd` | `SFGDeclareUI` Spine Loop End → `SFG_TRANSITIONS`；End → `ChangeBGMEvent(SFG_BGM)` |
| `WinEffectManager:ShowWinEffect` | `WinEffectUI` + `SOS2-const` `WinEffectAudio`/`WinEffectEndAudio` 表 |
| `ShowScatterSymbol` 開頭 | `clip-scatter-win` 開頭（`SCATTER_WIN` 接 `SCATTERRING`） |
| `OnReelStop`（各欄落地） | `SOS2SpinnerProvider.dropAnimation` onComplete |
| `ShowNearWinEffect`（首次，循環） | `clip-near-win` 開始段，`setLoop(true)` |
| `HideNearWinEffect` / `StopAllLoopSound` | `clip-near-win` 結束段（`column < 0`），`stop()` |
| `LockEffect` 結尾（一次） | `clip-lock-ball-sync.onCreateNew` 末段 |
| `flyFunc`（分裂飛行迴圈） | `split-multiplier-vfx.playSplitFlyTrailUntilHit1` 起點 |
| `ShowSymbolRemoveEffect`（連線） | `clip-result-3-award` 連線前（依符種選 `SETH_SYMBOL_WIN`／`NEITH_SYMBOL_WIN`／`SYMBOL_WIN_SMALL`） |
| `ShowCharacterDeclare(Split)` | `CharacterDeclareUI.onShow`，`animName = CharacterDeclareAniNames.Split` → `SETH_EFFECT1` |
| `ShowCharacterDeclare(Lock)` | `CharacterDeclareUI.onShow`，`animName` 預設（LockBall）→ `NEITH_EFFECT3` |
| `ShowFgMoreSpins`（FG 加局飛行） | `clip-collect-plate-multi` 或 `FgCountBoard` |
| `ScoreBoard End/EndCoin` Hit1 事件 | `ScoreBoard` Spine 事件 `Hit1` callback → `MULTIPLY_END` |
| `ShowFgCompliment`（FG 結算） | `ComplimentUI.onShow` → `FG_COMPLIMENT` |
