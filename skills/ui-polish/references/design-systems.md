# 主流设计系统与游戏 UI 框架速查手册

> 本手册浓缩自 12 套通用设计系统/无头原语与 6 项游戏 UI 方案的官方文档实抓结果（对应结构化检索库 `data/catalog/design-systems.csv` 共 18 套，精确间距/断点/栅格规范见 `data/catalog/spacing-systems.csv`，组件级交互与工程配方见 `data/catalog/interaction-recipes.csv`，细粒度组件规则见 `references/component-rules.md`）。**核心原则**：本技能不强行照搬某一家视觉皮囊，而是借用它们的**令牌分层、间距栅格、物理动效、无障碍与布局契约**来升级我们的 `DESIGN.md` 与工程实现。

## 一、通用设计系统（非游戏）

| 系统 | 令牌分层 / 配置 | 标志性布局与视觉规则 | 动效 / 无障碍亮点 | 何时优先借鉴 |
|---|---|---|---|---|
| **Material Design 3 (M3 Expressive)** `m3.material.io` | 三层：`ref`（原始值）→ `sys`（语义角色）→ `comp`（组件属性） | Dynamic Color + 35 种可形变 Shape；30 档字号（15 基础 + 15 强调），按语言文字高度自动调行高；46 项研究 / 1.8 万+ 受试者验证关键元素识别快至 4x | 弹簧物理（damping/stiffness）：`Expressive`（英雄态微过冲）vs `Standard`（工具态低回弹）；开箱 WCAG 2.2 | 消费级/移动端产品、希望在可用性与情绪个性之间拉满张力 |
| **Apple HIG (Liquid Glass & iPhone Duo)** `developer.apple.com/design` | 系统语义样式 + 随底色自适应材质 | **功能层专属原则**：Liquid Glass 仅用于浮于内容之上的导航/控件（Tab/侧栏/工具栏），**禁作内容区底色、禁玻璃叠玻璃**；内容通栏延伸；色彩默认克制中性，仅用染色表达状态；2026 新增 `iPhone Duo` 折叠双态尺寸类（Regular/Compact）与合盖/展屏连续状态 | 实时折射/高光与流体动效；强制响应 **Reduce Transparency**（回退实色）、**Reduce Motion**、高对比度；触控 ≥44×44pt | macOS / iOS / 折叠屏 / 桌面现代工具、需要通透层次但必须保可读性 |
| **Microsoft Fluent 2** `fluent2.microsoft.design` | 两层：`Global`（原始值）→ `Alias`（语义意图，统一亮/暗/高对比度/品牌） | 三色板（Neutral / Shared 跨套件识别 / Semantic 状态）；Elevation = 方向性 Key Shadow + 柔和 Ambient Shadow（Windows 倾向细描边替代重影，Shadow Ramp 1–64） | 四原则（Functional / Natural / Consistent / Appealing）；时长随元素尺寸与位移距离缩放；包容性高对比度开箱即用 | Windows / 企业办公套件、多主题高对比度要求严格的桌面应用 |
| **Ant Design (v5)** `ant.design` | 三层推导：`Seed`（意图源，如 `colorPrimary`）→ `Map`（算法衍生）→ `Alias`（批量快捷）+ 组件 Token（`ConfigProvider`） | 乘数间距（`paddingXXS`–`XXL`）、统一 `controlHeight` 与 `borderRadiusSM/LG`；重度表单/数据表/CRUD 节奏 | 弹窗/抽屉/下拉克制微过渡；严禁原封不动裸用默认蓝，至少重设 Seed Token | 中后台 SaaS、复杂业务表单、强数据密度 React 后台 |
| **IBM Carbon** `carbondesignsystem.com` | 语义层级 Token（`$background`, `$layer-01/02/03`, `$text-primary`, `$interactive`）+ **AI Tokens** | **2x Grid**（8px 迷你网格单元，2/4/8 倍数）；4 套内建主题（White / Gray 10 / Gray 90 / Gray 100）；AI Label 透明性规范 | 明确区分 **Productive**（高频高效短促）与 **Expressive**（关键节点表现力）两套缓动曲线 | 云控制台、DevOps/SRE 监控、暗色工业级仪表与 AI 工作台 |
| **Shopify Polaris** `polaris.shopify.com` | `@shopify/polaris-tokens`（输出 JS / JSON / SCSS / CSS 变量） | 不止给零件，强推 **UX Patterns**：长表单行内校验恢复、批量操作数据表、异步任务确认、空态/成功态引导 | 框架无关 **Web Components** 生态；严苛商户对比度与键盘流 | 电商后台、重工作流 B 端商户系统、跨框架组件复用 |
| **shadcn/ui (2026 Base UI / Radix)** `ui.shadcn.com` | 语义 CSS 变量成对定义（`:root` / `.dark`，如 `--primary` / `--primary-foreground`），映射 Tailwind v4 `@theme` | **Copy-First 注册表**（`components.json` 管配置，源码归项目所有）+ 可组合 **Blocks**；CLI `shadcn/create` 现已默认支持 **Base UI** 与 **Radix UI** 双原语切换及内置 **RTL** 逻辑属性镜像 | Base UI 用 `render={<a />}`（非 `<button>` 必加 `nativeButton={false}`）替代 `asChild`；RTL Portal 弹层须挂 `dir="rtl"` | 需要彻底掌控源码与定制品牌视觉的现代 React / Next.js 项目 |
| **Mantine (v8)** `mantine.dev` | `MantineProvider` + `createTheme`，原生 CSS 变量（`--mantine-*`）+ `light-dark()` + PostCSS 预设 | 10 阶色板（`0`–`9`）；**Styles API** 精准覆盖内部槽位；v8 拆分全局 CSS 导入、逻辑属性 RTL、无头 `Combobox` 构建自定义 Select/Autocomplete；**120+ 组件、50+ Hooks** | 内置 `useHotkeys` / `useDisclosure` / `useReducedMotion`；`light-dark()` 慎用于 `:root` 自定义变量继承 | 想开箱拥有完整组件 + 钩子全家桶的 React 内部工具与仪表盘 |
| **Tailwind CSS (v4.3)** `tailwindcss.com` | **CSS 优先 `@theme` 指令**取代 `tailwind.config.js`，同时生成工具类与原生 CSS 变量 | `--spacing-*` 统一驱动间距/宽高/间隙，`--breakpoint-*` 管响应式；原生 `oklch()` 广色域 + `@starting-style` 零 JS 入场过渡 + 容器查询 `@container` | 内置 `motion-reduce:`、`focus-visible:`、`sr-only`/`not-sr-only`、`aria-*`、`forced-colors:`；聚焦环改用 `outline-hidden` 避毁高对比 | 自定义设计系统与组件注册表的底层 Token 引擎（禁用 `p-[13px]` 任意值） |
| **Atlassian Design** `atlassian.design` | 语义令牌 `space.0`–`space.1000` + `space.negative.*`（基准 `space.100 = 8px`） | 三段式间距：`0–8px` 微距、`12–24px` 组件内部、`32–80px` 页面大模块；页面布局 `Fixed-wide 1296px / Fixed-narrow 864px`，**由父容器通过 Flex/Grid `gap` 统一管控间距** | 严苛协作工具对比度与键盘流，鼓励令牌替代一切硬编码 px/rem | 多人协作 SaaS、文档/项目看板、需要严格间距治理的大中型前端项目 |
| **Radix Primitives** `radix-ui.com/primitives` | 零样式纯行为原语，通过 `data-state` / `data-side` / `data-align` / `--radix-*` 暴露样式与尺寸锚点 | 完整无障碍复合组件（Dialog / Popover / DropdownMenu / Tabs / Accordion / Slider / Tooltip / Toast），支持 `asChild` Slot 合并与独立 Portal 容器 | 完整 WAI-ARIA 键盘模型、Roving Tabindex、Focus Scope 与 Inert 锁；Slider 慎在内部覆写 `onPointerDown` 截断拖拽 | 自研视觉皮肤但拒绝手写脆弱 A11y/键盘状态机的 React 团队 |
| **React Aria** `react-aria.adobe.com` | 无样式行为组件（`react-aria-components`）+ 底层 Hooks，通过 `data-[pressed]` / `data-[focus-visible]` / `data-[pending]` 驱动样式 | 跨端统一交互语义（Press / FocusRing / Overlay / Table / DatePicker / Virtualizer / DragAndDrop），内置 30+ 语言国际化日历与数字格式 | 区分鼠标/键盘/触控焦点（`focus-visible`）；`Button isPending` 保留屏幕阅读器可发现性并禁失焦；内建模态 `aria-hidden` 隔离 | 企业级强国际化、强无障碍合规、大表格/日期/拖拽重度交互应用 |

### 通用设计系统给 `ui-polish` 的 4 条跨系统铁律
1. **Token 必须分层（原始 → 语义 → 组件）**：禁止组件里直写 Hex 或魔法数字；改主题只动顶层 Seed/Global 或 `@theme`。
2. **双套动效分流**：高频操作（表格、筛选、开关）走 `Productive / Standard`（快、无过冲）；主视觉与关键反馈才允许 `Expressive`（弹性微过冲），并全员响应 `prefers-reduced-motion`。
3. **透明与玻璃严守层级**：学 Apple Liquid Glass——模糊玻璃只服务浮层 chrome，**禁止铺满内容背景或玻璃叠玻璃**，并保留实色高对比回退。
4. **先模式后零件**：学 Polaris——先补齐空状态、行内错误恢复、异步确认、批量操作和焦点陷阱，再雕琢圆角阴影。

---

## 二、游戏专用 UI（中间件与引擎体系）

> 游戏领域没有像 Material 那样统一的“全行业设计系统”，核心是**高帧率向量渲染、声明式数据绑定（告别 Per-Tick 轮询）、手柄/键盘焦点路由与材质特效**。

| 方案 | 类型 | 核心架构 / 数据绑定 | 布局与样式机制 | 关键工程避坑 |
|---|---|---|---|---|
| **NoesisGUI** `noesisengine.com` | 商业中间件（Unity/Unreal/C++/C#） | **XAML + 完整 MVVM**（`Binding` / `DependencyProperty` / `DataContext` / `ICommand` / `DataTrigger`）；GPU 矢量三角化（非 Chromium 方案） | `Grid` / `StackPanel` / `DockPanel` / `Canvas`；`Style` / `ControlTemplate` / `DataTemplate` 换肤；**Noesis Studio** 实时热重载 + `VisualStateManager` | 别在 code-behind 塞业务逻辑；用 MVVM 保持 UI 视图可独立换肤与热更（代表作如《博德之门 3》） |
| **Coherent Gameface** `coherent-labs.com` | 商业中间件（HTML/CSS/JS） | `data-bind-*` 声明式绑定 + `engine.createJSmodel`；支持 React / Preact / SolidJS / Vue / Anime.js；目标 `<1ms/帧` | 标准 Flexbox（含 `gap`）与固定宽高比缩放；**SVG 缓存复用**（`shape-rendering` 提示）；内置手柄空间导航与拖拽管理 | 警惕重度 DOM 抖动和满屏模糊层拖垮帧预算；高频矢量图标务必配好 SVG 缓存提示 |
| **Unity UI Toolkit** `docs.unity.com` | 引擎自带（Unity） | **UXML + USS + `[CreateProperty]` 运行时绑定**（`To Target` / `Two-Way`），统一 Editor 与 Runtime UI Document | `VisualElement` 视觉树 + **Flexbox** 引擎 + **UI Builder** 可视化编辑 | 别把 uGUI 手工像素锚点习惯搬进 Flex 容器；别用 `Update()` 每帧手刷 Label 文本 |
| **Unreal UMG + Common UI + MVVM** `dev.epicgames.com` | 引擎自带（Unreal） | **UMG MVVM 插件**（`MVVMViewModelBase` + `FieldNotify` 响应式通知）+ **Common UI** 数据驱动样式表 | 按 `1920×1080 (DPI 1.0)` 制作，用 **Anchors / Offsets** 伸缩；`CommonActivatableWidget` 栈管菜单层、返回键与手柄焦点；**User Interface 材质域 + DMI** 做动态特效 | 严禁菜单直接继承裸 `UserWidget` 手写手柄焦点，严禁蓝图 `Tick` 轮询绑血量/文本 |
| **Godot Control** `docs.godotengine.org` | 引擎自带（Godot） | **`Theme` 与 `Theme Variations`**（`StyleBox` 扁平/边框/贴图 + 字体 + 常量）全局或分支复用 | 独立元素用 **Anchors (0–1) + Offsets**；复杂布局交给 **`Container`**（`VBox`/`HBox`/`Grid`/`Margin`/`Panel` + Size Flags）；`Focus Mode` + `Focus Neighbors` + `ui_*` 输入动作 | **放入 Container 的子节点会被容器覆盖锚点**，勿再手动拖拽；别漏配手柄 `Focus Neighbors` |
| **PLAY-DEV（待核验）** `npmjs.com/package/play-dev` | React 游戏 UI 参考标注 | **核验提示**：截至本次检索，公开 npm 索引未确认包含 60+ 血条/背包组件的 `play-dev` 包，落地前请先核实包名与源码仓库 | 若做 Web/Electron 游戏 UI 叠层，推荐 **React Overlay + Tailwind CSS + Zustand/Jotai 原子状态**，按需参考 `21st.dev` 游戏 UI 片段、`@gamepark/react-game`、`@react-text-game/ui` | **严禁**把 60fps 主循环/弹幕碰撞塞进 React Virtual DOM；高频数值/血条用 ref 或轻量原子订阅，保持重开瞬态清零 |

### 游戏 UI 与 `ui-polish` 协同要点
- **不管用哪家引擎/中间件**，视觉层一律遵守 [game-ui.md](game-ui.md)：战斗可读性第一、四角固定锚位、半透明底板必须用 `contrast_check.py --under` 验最亮/最暗背景、双层残影血条、瞬态特效挂进 `reset`。
- **数据绑定优先于视觉轮询**：Noesis MVVM / Gameface `data-bind-*` / Unity `[CreateProperty]` / Unreal `FieldNotify` / Godot 信号 / React Zustand 原子订阅——只推送变化值，既稳帧又利于 UI 独立精修。
