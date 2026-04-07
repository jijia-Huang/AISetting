# Animation Patterns

Pattern skeletons for each visual layer. Fill in actual names and fields based on specification answers — do NOT copy verbatim.

---

## UIView

Full-screen overlay managed by `UIManager`. Self-dismissing after animation.

**New files:** `XxxUIProperties.ts`, `XxxUI.ts`  
**Modify:** `UINames` in `*-const.ts`

```typescript
// XxxUIProperties.ts
@ccclass('XxxUIProperties')
export class XxxUIProperties extends Component {
    @property(sp.Skeleton) spine!: sp.Skeleton;
    // add bgSpine if needed
}

// XxxUI.ts
export class XxxUI extends SoBig.UI.UIView<XxxUIProperties> {
    get url() { return 'ui/XxxUI'; }
    get layer() { return UILayers.Window; }
    async onShow(onEnd: () => void): Promise<void> {
        // play spine → hideSelf() → onEnd()
    }
}

// UINames
XxxUI: 'XxxUI',

// call site
await new Promise<void>((resolve) => {
    SoBig.UI.UIManager.show(UINames.XxxUI, resolve);
});
```

---

## FixedLayer

Effect node parented to `vfxNode`, not to spinner cell. Survives flush. Requires a static Manager.

**New files:** `XxxEffect.ts` (Component on prefab), `XxxManager.ts` (static)  
**Modify:** `MainUI.onCreated` to set `layer` + `prefab`, `ClipResult1Flush` if SymbolIcon must be hidden

Core principles:
- Position effect using `cellNode.worldPosition` after `ClipResult2Enter`
- If the cell's `SymbolIcon` is hidden by the effect: call `Manager.preFlushHide()` before flush
- Release condition and clip structure depend on Q9 (timing) and Q12–Q14 (lifecycle) answers

```typescript
// XxxEffect.ts
public setup(...)   { /* init display */ }
public refresh(...) { /* update skin or value */ }
public async playRelease(): Promise<void> { /* End animation → resolve */ }

// XxxManager.ts
static layer: Node;
static prefab: Prefab;
static alloc(worldPos: Vec3): XxxEffect
static free(effect: XxxEffect): void
static isActive(col: number, row: number): boolean
static get(col: number, row: number): XxxEffect | undefined
static remove(col: number, row: number): void
// optional — only if SymbolIcon must be cleared before flush:
static preFlushHide(iconManager: SymbolIconManager<SymbolIcon>): void
```

> ⚠️ Clip structure varies. Determine number of clips and their responsibilities from Q9 and Q12–Q14. Do not assume a fixed phase list.

---

## SymbolAction

Temporary effect on a symbol cell. Uses existing `SymbolActionManager` pool. Add a method to `SymbolAction.ts`.

**Modify:** `SymbolAction.ts` (new method), clip that drives it

```typescript
// SymbolAction.ts — new method
public async playXxx(value: SymbolId, timeScale?: number): Promise<void> {
    this._value = value;
    return new Promise<void>((resolve) => {
        this.playAnime({
            target: this.symbol,
            animation: 'AnimationName',
            timeScale,
            onComplete: resolve,
        });
    });
}

// call site — mirrors ClipResult3Award pattern
const action = actionManager.alloc(vfxNode, node);
await action.playXxx(value, speed);
actionManager.free(action);
```

---

## Background

Add a method to `Background.ts`. Follow the style of existing methods (`playHitAnim`, `playCastAnim`).

**Modify:** `Background.ts` (new method), clip that drives it

```typescript
async playXxxAnim(speed: number = 1): Promise<void> {
    // call character_1 / character_2 / bgSpine as needed
}
```
