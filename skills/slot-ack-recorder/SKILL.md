---
name: slot-ack-recorder
description: Define and implement slot ack recording behavior in GameView/DebugModule. Use when user asks to add or adjust packet queue recording, GameInfoAck/SpinAck capture, round-end local save, or response text output format.
---

# Slot Ack Recorder

## Purpose

Standardize packet recording behavior for local debugging output.

This skill applies to:
- `ClientCocos/<game-lua-folder>/GameView.lua`
- `ClientCocos/<game-lua-folder>/Component/DebugModule.lua`

## Non-Guessing Rule

If any requirement is ambiguous, stop and ask the user before changing code.

Mandatory clarification examples:
- Round boundary is unclear (what counts as round end).
- Output file naming or extension is unclear.
- Whether additional packet types should be included.
- Whether schema keys must stay fixed (`GameInfoAck`, `SpinAck`).

Do not infer behavior from older implementations unless user confirms.

## Locked Spec (Current Baseline)

### Recorded packet types
- Include `GameInfoAck`.
- Include `SpinAck` from `SPIN_ACK` success path.
- Include `FREE_SPIN_ACK` as `SpinAck` (same key name).
- Exclude `JP_NOTIFY`.
- Exclude `PRIZE_WHEEL_REWARD_RESULT_NOTIFY`.

### Queue lifecycle
- Start queue on `SPIN_ACK` success only.
- Queue first entry is `{ "GameInfoAck": {...} }`.
- Queue second entry is `{ "SpinAck": {...} }` from `SPIN_ACK`.
- Each successful `FREE_SPIN_ACK` appends `{ "SpinAck": {...} }`.

### Record modes
- **Auto-reset mode (default):**
  - Save at `GAMEVIEW_STATE.END` entering.
  - Clear queue after save.
- **Non-auto-reset mode:**
  - Save at `GAMEVIEW_STATE.END` entering (same save timing as auto-reset).
  - Do not clear queue automatically after save.
  - Do not clear queue when next `SPIN_ACK` starts; append next round packets to existing queue.
  - Keep only the first `GameInfoAck`; subsequent rounds append `SpinAck` only.

### Local output format
- `GameInfoAck` standalone file: `GameInfoAck.json`.
- Round queue file: `PacketRoundLast.txt`.
- `PacketRoundLast.txt` format is NDJSON (one JSON object per line), not a JSON array.

Expected style:
```json
{"GameInfoAck":{...}}
{"SpinAck":{...}}
{"SpinAck":{...}}
```

### Bonus/side-module scope
- Do not modify unrelated bonus or side modules for this feature unless user explicitly asks.

## Implementation Checklist

1. Confirm spec with user if request conflicts with baseline.
2. Update `GameView.lua` hook points (start/append/flush) per locked spec.
3. Update `DebugModule.lua` queue and save behavior per locked spec.
4. Ensure queue save writes line-by-line JSON objects to `.txt`.
5. Expose a mode switch in DebugModule (`auto-reset` vs `non-auto-reset`).
6. Keep replay/debug override behaviors unchanged unless requested.
7. Run lint check on edited files and report only newly introduced issues.

## Verification Checklist

- `SPIN_ACK` success creates queue with `GameInfoAck` + `SpinAck`.
- `FREE_SPIN_ACK` appends `SpinAck` entry and does not restart queue.
- `JP_NOTIFY` and `PRIZE_WHEEL_REWARD_RESULT_NOTIFY` do not affect queue.
- Auto-reset mode: entering `END` writes and clears.
- Non-auto-reset mode: entering `END` writes and does not auto-clear.
- `PacketRoundLast.txt` has one JSON object per line.

