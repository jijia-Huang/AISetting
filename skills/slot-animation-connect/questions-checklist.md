# Animation Connect — Specification Questions

Ask in groups of 2–3. Use `AskQuestion` for multi-choice; free-text for names, field paths, conditions.

---

## Group A — 視覺層

1. **動畫住在哪裡？**（決定整個架構）
   - 全螢幕蓋板，播完自動關（像 FGDeclare / CharacterDeclare）
   - 固定在畫面上不隨 spinner 移動，跨 spin 持續存在（像 LockEffect）
   - 掛在 symbol cell 上，跟著 spinner 走（像 SymbolAction awardWin）
   - 角色或背景 Spine（像 Background.playHitAnim）

2. **如果是固定層 or cell 上：是否有對應的 SymbolIcon 需要隱藏？**
   - 是（LockEffect 模式：cell 保持空白，由固定層顯示）
   - 否（疊加在 cell 上，不影響 SymbolIcon）

---

## Group B — Spine 資源規格

3. **有哪些 Spine 動畫名稱？**
   - 播放流程是什麼？（e.g. Start → Loop → End，或只有一個 Character_win2）
   - 播完後：消失 / 繼續 loop / 等待下一個事件

4. **有沒有 skin 切換？**
   - 如果有：skin 名稱清單是什麼？根據哪個資料欄位切換？

5. **是單一 Spine，還是雙 Spine（bgSpine + spine）？**

---

## Group C — 觸發條件

6. **觸發的 packet 欄位是哪個？**
   - 例如：`SymbolMultiData.ballType & BallType.LOCK`
   - 例如：`GameSpinAck.freeGameState === FreeGameStates.ENTER`
   - 例如：`combolPlate` 某格有特定 SymbolId

7. **觸發頻率：**
   - 每轉都觸發（只要條件成立）
   - 首次出現才觸發（之後只做更新）
   - 有複合條件？（e.g. 首次出現 AND 當輪有消除特殊符號）

8. **觸發單位：per-cell（每個符號各自判斷）還是 per-round（整轉只觸發一次）？**

---

## Group D — 時間點

9. **在 showResult() 的哪個位置觸發？**
   - Flush 之前（離場前）
   - Enter 之後（進場後，combo loop 之前）
   - 某一輪 Eliminate 之後
   - Eliminate + Drop 之後，進行 Upgrade 之前
   - 所有 combo 結束後

10. **是否阻塞後續流程（await）？**
    - 是（播完才繼續）
    - 否（fire-and-forget，繼續執行後面的 clip）

11. **套用在 MainPlate、FreePlate，還是兩個都要？**

---

## Group E — 生命週期

12. **動畫是一次性還是跨 spin 持續？**
    - 一次性：播完就結束，不需要管理
    - 跨 spin：需要 Manager 記住每個 cell 的狀態，下一轉 flush 前要先隱藏

13. **如果跨 spin 持續：有沒有「釋放動畫」？**
    - 有（例如 LockEffect.playRelease，lr=0 時播 End 動畫）
    - 沒有（直接靜默移除）

14. **如果跨 spin 持續：釋放條件是什麼？**
    - 某個欄位值到達特定值（e.g. `lr === 0`）
    - 下一轉該 cell 不再出現對應符號

---

## Summary: Minimum Required Before Writing Plan

- [ ] 視覺層類型確認
- [ ] Spine 動畫名稱清單（Start/Loop/End 或自訂）
- [ ] 有無 skin 切換及對應欄位
- [ ] 觸發的 packet 欄位名稱（精確路徑）
- [ ] 觸發頻率（首次 vs 每轉）及複合條件
- [ ] 插入位置（哪個 clip 之後）及 await/fire-and-forget
- [ ] 一次性 vs 跨 spin，及釋放條件
- [ ] 套用 MainPlate / FreePlate / 兩個
