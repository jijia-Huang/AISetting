---
name: slot-animation-connect
description: Guides integration of new animations into so-big-framework H5 slot games. Covers all visual layer patterns: full-screen UIView overlays, persistent fixed-layer effects, per-cell SymbolAction, and character/background animations. Asks exhaustive specification questions, then outputs a focused implementation plan. Use when the user says "加新動畫", "串接 Spine 特效", "新增表演", "加一個像 FGDeclare 的東西", or describes a new visual effect triggered by game events.
---

# Slot Animation Connect

## Workflow

```
Step 1: Explore codebase context (subagent)
Step 2: Ask specification questions (questions-checklist.md)
Step 3: Classify visual layer → select pattern
Step 4: Output plan (user confirms before execution)
```

---

## Step 1 — Explore Subagent

Launch `explore` subagent (thoroughness: **medium**). Find and report:

1. `MainPlate.ts` + `FreePlate.ts` — full `showResult()` body
2. `MainUIProperties.ts` — all `@property` fields
3. `SymbolActionManager` in `SymbolManager.ts` — `alloc/free/store/fetch` signatures
4. Any `*UI.ts` extending `SoBig.UI.UIView` — one file as UIView pattern reference
5. `UINames` in `*-const.ts` — existing registered names
6. `clip-actions/` folder listing — existing clip names
7. `vfxNode` usage — where declared, how effects parent to it

Do NOT assume specific file names. Search and discover.

---

## Step 2 — Specification Questions

Follow [questions-checklist.md](questions-checklist.md). Ask in groups of 2–3.

---

## Step 3 — Classify Visual Layer

| Answer to Q1 | Pattern | Reference |
|---|---|---|
| 全螢幕蓋板、播完自動關 | **UIView** | [patterns.md#uiview](patterns.md#uiview) |
| 固定位置、跨 spin 存在 | **FixedLayer** | [patterns.md#fixedlayer](patterns.md#fixedlayer) |
| 跟著 symbol cell、一次性 | **SymbolAction** | [patterns.md#symbolaction](patterns.md#symbolaction) |
| 角色或背景 Spine | **Background** | [patterns.md#background](patterns.md#background) |

Read the relevant section of `patterns.md` when writing the plan.

---

## Step 4 — Output Plan

Use `CreatePlan`. Do NOT execute until user confirms. Plan must include:

- 觸發條件：packet 欄位 + 判斷邏輯（code snippet）
- 時間點：哪個 clip 之後、MainPlate / FreePlate / 兩者
- 新增/修改檔案清單（每個檔案一行說明）
- Pattern skeleton（從 patterns.md 對應段落取用，依答案填入細節）
- Out of scope（音效、proto、未涉及的 plate 等）
- Editor-only tasks（prefab、property 綁定）

Mark `⚠️ breaking change` where existing clips, enums, or interfaces are modified.  
Group "Files touched" as: **New** / **Modified** / **Editor-only**.
