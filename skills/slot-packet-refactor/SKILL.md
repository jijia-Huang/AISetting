---
name: slot-packet-refactor
description: Guides a full packet structure refactor for H5 slot games built on the so-big-framework. Applies when the user mentions changing packet structure, re-recording fake responses, updating Protocol.ts or SpinAckConverter.ts, or says things like "封包大改", "新封包結構", "重構 Protocol", or "更新 SpinAckConverter". Asks exhaustive specification questions, then outputs a focused implementation plan for the data layer (Protocol.ts enums/interfaces + SpinAckConverter conversion logic) and leaves UI/clip-action work for later phases.
---

# Slot Packet Structure Refactor

## When to Use

Trigger when the user wants to:
- Change the server response (SpinAck) structure
- Update Protocol.ts, SpinAckConverter.ts, or related const enums
- Migrate from one backend protocol to another
- Re-record fake response .txt files after a server-side redesign

## Workflow

```
Step 1: Dispatch explore subagent to read codebase context
Step 2: Ask exhaustive specification questions (see questions-checklist.md)
Step 3: Diff old vs new structure
Step 4: Output Plan (Phase 1 + Phase 2 only)
```

---

## Step 1 — Dispatch Explore Subagent

Launch a `explore` subagent (thoroughness: **medium**) to gather context before asking anything. Do NOT read files yourself.

Prompt the subagent to find and report:

1. **Current SpinAck structure** — contents of `Protocol.ts` (field names, types, interface hierarchy)
2. **Current GameSpinAck + converter functions** — `SpinAckConverter.ts` (all function signatures, what fields they read from SpinAck)
3. **Current enums** — `*-const.ts` (AwardType, SymbolId, FreeGameStates, BallType if exists)
4. **Fake response sample** — first line + one `spinAck` entry from any `.txt` in `bundle/response/`
5. **readSpinAck JSON key** — `slot-toolkit/scripts/events.ts` around line 40–45 (what key string is hardcoded)
6. **New packet definition files** — any `*.lua`, `DataStruct.*`, `NEWACK/` folder with new response samples
7. **All files that import from Protocol.ts** — needed to know full breaking-change blast radius

The subagent should return a structured summary of all the above. Use that summary as context for Steps 2–4.

---

## Step 2 — Ask Specification Questions

Follow the full checklist in [questions-checklist.md](questions-checklist.md).

**Key principle**: Never assume. Every field rename, removal, or structural change must be confirmed. Use `AskQuestion` tool for multi-choice questions; ask free-text questions in conversation for things like symbol tables or field definitions.

Group questions into 2–3 at a time so the user is not overwhelmed.

---

## Step 3 — Build the Diff Table

After gathering answers, produce a **Old → New mapping table** before writing the plan:

```
SpinAck top level:
  Old: ackType / r.singles / r.win / r.mgMul / r.fgMul / f / c / r.addFg
  New: at / pdv / tw / tm / atf / cb / ar / roundIndex

PlateDataVec (was SinglePlate):
  Old: plate / drop / aws / symMul / win / eli / ne
  New: cp   / fs   / adv / smi    / wm  / (removed) / (removed)

SymbolMulInfo (was SymbolMul):
  Old: c + r (col+row) / sym / d / u / us / bm / br
  New: p (flat index)  / s   / bt flags    / bm / bp
```

Present this table to the user for confirmation before writing the plan.

---

## Step 4 — Output the Plan

Scope the plan to **Phase 1** (const + Protocol.ts + parsing entry point) and **Phase 2** (SpinAckConverter.ts) only.

### Phase 1 Sections

1. **`SOS2-const.ts`** — enum changes:
   - `AwardType`: list each added/removed value with hex value
   - New enums (e.g. `BallType`)
   - `SymbolId`: full before/after table
   - `FreeGameStates`: note any deferred items explicitly

2. **`Protocol.ts`** — full rewrite:
   - `SpinAck` class (keep as class with constructor; list each field with type)
   - New interfaces with field types and `{}` vs `[]` type decisions
   - Explicitly list removed interfaces

3. **Parsing entry point** (`MainUI.ts` or equivalent):
   - If fake server key changed (e.g. `SpinAck` → `spinAck`), show the inline parse fix
   - If existence check changed (e.g. `spinAck.r` → `spinAck.pdv`), show the change

### Phase 2 Sections

For each conversion function in `SpinAckConverter.ts`, state:
- Old source field(s)
- New source field(s)
- Any normalization needed (e.g. `{}` → `[]`)
- New fields added to `GameSpinAck` or `SymbolMultiData`

### Out of Scope (explicitly note these)

- `SOS2-slot-impl.ts` (proto path) — defer until new proto.js is ready
- Clip actions, UI components, SymbolIcon/SymbolAction — Phase 3+
- `FreeGameStates` Super FG additions — if user defers, note it explicitly

---

## Output Format Rules

- Cite every file with a markdown link to the actual path
- Show code snippets for non-obvious changes (new interface shapes, inline parse logic)
- Flag any `⚠️ breaking change` where an existing field is removed that other files may reference
- End with a "Files touched in Phase 1/2" summary list
