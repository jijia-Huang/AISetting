# Exhaustive Specification Questions

Ask these in groups of 2–3. Use `AskQuestion` tool for multi-choice; ask free-text for open-ended.

---

## Group A — New Packet Definition

Ask first, before anything else.

1. **Has the user provided a new packet definition file?**
   - If yes: read it (Lua DataStruct, JSON schema, proto, etc.)
   - If no: ask them to paste the new SpinAck structure

2. **Are there new fake response samples?** (recorded .txt or JSON files)
   - If yes: read 1–2 lines to confirm the actual JSON shape

3. **Is the new proto.js (protobuf) already available**, or are we working fake-server-only for now?
   - Determines whether `SOS2-slot-impl.ts` is in scope

---

## Group B — Top-Level SpinAck Changes

4. **Which top-level fields have been renamed?**
   - e.g. `ackType` → `at`, `c` → `cb`
   - List old name → new name for each

5. **Which top-level fields have been removed?**
   - e.g. `f` (isFree boolean), `r` (RoundInfo wrapper)
   - How is the intent now communicated? (bitmask? nested field?)

6. **Which top-level fields are new?**
   - e.g. `roundIndex`, `tm` (merged multiplier)
   - What does each represent?

7. **Is the `RoundInfo` wrapper removed?** (fields moved to top level)
   - Confirm: are `fgRemain` / `fgTotal` still sent by server, or must client track locally?

---

## Group C — PlateDataVec (was SinglePlate) Changes

8. **What is the new name for `singles[]`?** (e.g. `pdv[]`)

9. **`plate` (board grid) — renamed to?** Confirm format is still `number[][]` (col × row).

10. **`drop` (fill symbols) — renamed to?** (e.g. `fs`)
    - Confirm: empty columns — are they now `{}` instead of `[]`?
    - Is the order still top-down symbols per column?

11. **`eli` (eliminated positions) — removed or renamed?**
    - If removed: how do we derive elimination positions? (e.g. from award `ap` union?)

12. **`ne` (needEliminate flag) — removed?**
    - How do we know if a combo has eliminations? (check `adv` non-empty?)

13. **`win` (combo win) — renamed to?** (e.g. `wm`)

---

## Group D — Award Data Changes (was `aws[]`)

14. **Renamed to?** (e.g. `adv[]`)
    - When empty: is it `{}` or `[]`?

15. **Field renames within each award entry:**
    - `symbol` → ?
    - `win` → ?
    - `cnt` → same?
    - Any new fields? (e.g. `ap[]` for award positions)

---

## Group E — SymbolMul Changes (was `symMul[]`)

16. **Renamed to?** (e.g. `smi[]`)
    - When empty: is it `{}` or `[]`?

17. **Position fields:**
    - Old: `c` (column) + `r` (row) as separate fields
    - New: flat index `p`? Or still separate?
    - `br` (beginRow) → renamed to `bp` (flat beginPos)?

18. **Field renames:**
    - `sym` → ?
    - `m` → same?
    - `bm` → same?

19. **Boolean flags → bitmask?**
    - Old: `d` (isDrop), `u` (isUpgrade), `us` (isStormUpgrade)
    - New: single `bt` (BallType) integer with bit flags?
    - What are the new BallType values and their bit positions?

20. **New fields?**
    - e.g. `lr` (lockRemainRound) — what does -1 mean vs ≥ 0?

---

## Group F — New Sub-Structures

21. **Any entirely new sub-objects in PlateDataVec?**
    - e.g. `si` (SplitInfo) — what fields, what does empty look like?

22. **Any new top-level structures beyond SpinAck?**
    - e.g. new event types, wheel rewards, etc.

---

## Group G — Enum Changes

23. **`AwardType` — new flags?**
    - List each new flag name and its hex value
    - Any old flags removed or reused with different meaning? (⚠️ value collision risk)

24. **`SymbolId` — new symbols?**
    - Ask user to paste the full new symbol table
    - Have any existing symbol IDs changed value? (e.g. MUL moved from 10 → 13)
    - Any symbols removed? (e.g. STORM removed?)
    - Any new virtual/client-side symbol IDs? (e.g. VFX_01 = 102)

25. **New enums?**
    - e.g. `BallType` — list each value and its meaning

---

## Group H — Free Game State Logic

26. **Old: `f: boolean` for entering FG + `fgRemain`/`fgTotal` in RoundInfo**
    - New: how does the client determine FG state? (`atf` bitmask flags?)
    - Which flag = entering FG? Which = in FG? Which = ending FG?

27. **Are `fgRemain` and `fgTotal` still sent?**
    - If not: client tracks locally — confirm initial value source (`ar` field?)

28. **New FG states?** (e.g. Super FG)
    - Does the user want new `FreeGameStates` enum values now, or defer?

---

## Group I — Fake Server / Parsing

29. **Fake response key changed?**
    - Old key in JSON: `"SpinAck"` (capital S)
    - New key: `"spinAck"` (lowercase) or something else?

30. **`readSpinAck` in `slot-toolkit/scripts/events.ts` hardcodes the key.**
    - Is slot-toolkit submodule allowed to be modified?
    - If no: we fix the parsing in `MainUI.ts` inline (recommended approach)

31. **Fake response file format — any structural changes besides content?**
    - Still newline-delimited JSON (one object per line)?
    - First line still `GameInfoAck`?

---

## Group J — Scope Boundaries

32. **`SOS2-slot-impl.ts` (protobuf path):** defer or update now?

33. **`FreeGameStates` Super FG additions:** include in this refactor or later?

34. **Symbol visual changes (`SymbolIcon.ts`, `SymbolAction.ts`):** Phase 1/2 or separate?

35. **Are there other files that import from `Protocol.ts` besides `SpinAckConverter.ts` and `MainUI.ts`?**
    - Run a quick search before finalizing — any import will need updating

---

## Summary: Minimum Required Before Writing Plan

Before writing the plan, you must have confirmed:

- [ ] Full new SpinAck top-level field list (names + types)
- [ ] PlateDataVec field list (renames, removals, new)
- [ ] SymbolMulInfo field list (especially position and flag changes)
- [ ] Full new SymbolId table
- [ ] AwardType new flags + collision check
- [ ] BallType enum (if new)
- [ ] FG state detection method
- [ ] fgRemain/fgTotal: server-sent or client-tracked?
- [ ] Fake server key + submodule policy
- [ ] Scope of Phase 1/2 (what's deferred)
