# 游戏 UI 打磨手册

适用：游戏 HUD、主菜单、暂停/结算页、反馈特效（伤害数字、震屏、闪光）。先读 `references/design-core.md` 与 `references/art-direction.md`；**铁律：战斗可读性 > 装饰**——玩家在躲弹幕，没空欣赏你的渐变。

## 目录

1. HUD
2. 菜单与页面
3. 反馈特效
4. 字体与数字
5. 分辨率与安全区
6. 反例集

## 一、HUD

- HUD 是仪表盘不是画展：血量、弹药、分数、波次各占固定锚位（四角/边缘），永不遮挡战场中心。
- 常驻信息低对比融入画面，**变化时**才提亮/放大/闪一下（受伤血条闪红、连击数跳大）；常驻高亮 = 没有高亮。
- 血条双层：前景实色 + 背景残影条（延迟 0.3–0.5s 收缩），玩家能读出「刚掉了多少」。
- 关键读数（血量低于 25%、Boss 出现）允许打破克制：脉冲、变色、音效联动，但同屏最多一个警报源。
- 半透明底板给读数兜底（黑 30–65%），并用 `contrast_check.py --under` 按最亮/最暗战场背景分别验对比度。

## 二、菜单与页面

- 主菜单 = 游戏的第一印象：风格锚点在这里定调（配方 4 影院暖金 / 配方 5 暗夜霓虹 / 配方 6 硬核工业），HUD 与结算页延续同一套色板字体。
- 标题字可以夸张（展示字体、发光、笔触），正文和按钮必须回到可读；标题特效不蔓延到功能文字。
- 按钮大且少：主菜单 ≤5 项；当前选中项有明确指示（放大/描边/音效），键盘/手柄导航路径完整。
- 暂停页半透明遮罩压暗战场（黑 50–70%），让玩家知道「世界停了」；结算页数据分级：结果最大（2.5x–4x 比例反差）、统计次之、按钮最后且唯一实心。
- 背景动效（星云、粒子、视差）强度以不干扰读字为上限；文字区域背后加暗化软渐变兜底。

## 三、反馈特效

- 每个特效绑定一个事件：命中→微顿帧+火花；受伤→红闪+震屏；击杀→分数飘字；大招→全屏闪光。**没有事件的常驻特效是噪音。**
- 强度分级：小命中 2–4px 震屏 80ms，大爆炸 8–12px 200ms；震屏用衰减随机偏移，不用正弦摇摆。
- 顿帧（hitstop）30–80ms 只冻逻辑不冻渲染；超过 100ms 玩家会以为卡了。
- 伤害数字：上浮+淡出 400–600ms，暴击放大换色；同屏数字过多时合并或限流，不许糊住战场。
- 闪光用低透明度主题色，不用纯白满屏；连续受伤的红闪限频，防光敏不适。
- **瞬态特效（震屏/闪光/顿帧/飘字）必须挂进重开/重置流程**，改动后交 `jiu-jiu-wei-gong` 核验。

## 四、字体与数字

- 展示字体（标题/波次 banner）+ 等宽数字字体（分数/伤害 `tabular-nums`）+ 正文字体，最多 3 族。
- 战斗内文字比软件大一档：1080p 下 HUD 读数 ≥20px，飘字 ≥24px；4K 按 DPR 缩放而不是换小字号。
- 描边/投影给文字兜底：亮背景深描边，暗背景微发光；描边粗细统一。
- 中文游戏字体注意授权；像素风游戏中文用点阵字体时正文仍需可读性验证。

## 五、分辨率与安全区

- 画布逻辑分辨率固定（如 1280×720），按 DPR 放大物理像素；**禁止用降 DPR/降分辨率换帧率**——性能问题交 `perf-doctor`（见 `references/gotchas.md#2`）。
- HUD 距屏幕边缘 ≥24px 安全区；电视/主机加 5% 过扫描余量；移动端避开刘海与手势条。
- 竖屏/超宽屏：HUD 锚位按比例重排，战场中心永远留给 gameplay。

## 五之二、引擎与中间件架构落地（速查）

完整对比见 [design-systems.md](design-systems.md)（或 `python scripts/design_search.py "<引擎名>" --domain systems`）。跨引擎铁律是 **数据绑定/事件驱动替代每帧轮询**：

- **NoesisGUI（XAML）**：走完整 MVVM（`Binding` / `DependencyProperty` / `ICommand` / `VisualStateManager`），用 `ControlTemplate` 换肤、Noesis Studio 热重载，别把业务塞进 code-behind。
- **Coherent Gameface（HTML/CSS/JS）**：用 `data-bind-*` + `engine.createJSmodel` 同步状态，开启 SVG 缓存提示（`shape-rendering`），控住 DOM 抖动与模糊层数以守 `<1ms/帧`。
- **Unity UI Toolkit**：UXML/USS + Flexbox 视觉树 + `[CreateProperty]` 运行时绑定（`To Target` / `Two-Way`）；勿在 Flex 容器内套用 uGUI 手工像素锚点，勿在 `Update()` 手刷文本。
- **Unreal UMG + Common UI + MVVM**：菜单继承 `CommonActivatableWidget` 接管手柄焦点/返回栈；用 `MVVMViewModelBase` + `FieldNotify` 替代 `Tick` 绑定；动态冷却/模糊走 `User Interface` 材质域 + DMI。
- **Godot Control**：独立 HUD 用 `Anchors (0–1) + Offsets`，复杂界面用 `Container`（会覆盖子节点锚点）配 `Theme Variations`；必须显式配置 `Focus Neighbors` 与 `ui_*` 动作。
- **Web/React 游戏叠层**：若看到 `play-dev` 等未公开索引包名，落地前必须核实仓库与包名；自建优先 **React Overlay + Tailwind + Zustand/Jotai 原子订阅**，禁把 60fps 主循环塞进 Virtual DOM。

## 六、反例集

### ❌ 反例 1：HUD 抢戏

```js
ctx.shadowBlur = 20; ctx.shadowColor = "#0ff";
drawHealthBar(pulse(t)); // 常驻发光+呼吸，比敌人还显眼
```

✅ 常驻低饱和实色；受击瞬间闪红 + 残影条收缩，0.3s 后回落。发光只留给事件。

### ❌ 反例 2：星云硬边

```js
const g = ctx.createRadialGradient(x,y,0,x,y,r);
g.addColorStop(0,"rgba(120,60,200,.5)");
g.addColorStop(1,"rgba(120,60,200,.5)"); // 末端非 0，生硬圆边
```

✅ 末端 stop 到 `rgba(...,0)`，叠 2–3 层不同半径/色相的软边渐变；边界消失在噪声里。

### ❌ 反例 3：预警与本体分家

```js
spawnBoss(randomEdge()); // 预警在 A 点，下一帧巡逻公式覆盖到 B 点
```

✅ 出生点与巡逻起点一个真相源，预警画在同一点。

### ❌ 反例 4：结算页数据平铺

```html
<div>SCORE 12400</div><div>KILLS 38</div><div>TIME 3:21</div>
<button>RETRY</button>
```

✅ 结果（SCORE）最大号展示字体，统计三项小一档成组，RETRY 唯一实心主按钮。

### ❌ 反例 5：飘字糊屏

```js
bullets.forEach(b => spawnDamageText(b.dmg)); // 一秒 40 个数字糊住战场
```

✅ 同目标 100ms 内合并累加；同屏上限（如 12 个）超出丢弃最旧；暴击才放大。

### ❌ 反例 6：重开继承震屏

```js
function resetGame(){ entities=[]; score=0; } // shake/flash/hitstop 没清
```

✅ 瞬态状态与实体状态同一个 reset；死亡→重开路径必测。
