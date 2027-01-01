# 跨体系组件设计规则手册（实抓提炼版）

> 浓缩自 **561 篇一手中文笔记 / 600+ HTTP 200 官方端点**（Keyframery `156`、Apple HIG `142`、shadcn/ui `108`、React Aria `59`、Ant Design `35`、Radix UI `18`、Fluent 2 `15`、Atlassian `14`、Tailwind CSS v4.3 `9`、Mantine `8`、MDN CSS `7`、Sandpack `2`）。
> - **定位**：写组件前按组件名查规则；做评审时按红线逐项验收。全景原文细节回查 [treasure-atlas.md](treasure-atlas.md)。
> - **诚实原则**：每条数字、令牌、API 与禁区均直出实抓文档；未列出项不臆测。

---

## 全局前置铁律（所有组件共用）

- **触控热区**：iOS / Web **`≥44×44`** · Android **`≥48×48`** · visionOS 按钮中心距 **`≥60pt`** / 边距 **`≥16pt`**。
- **对比度与缩放**：普通文本 **`≥4.5:1`** · 大文本 / 图标 / 关键 UI **`≥3:1`**（AntD 目标 `7:1`）；**400% 缩放无横滚（低至 `320px`）** · 文本 **200%** 无裁切。
- **聚焦环与边框三态（Atlassian）**：`outline-offset: 2px`、`border-radius = 组件圆角 + 2px`；可选择控件必须分别验收 ① 选中未聚焦 ② 聚焦未选中 ③ **选中+键盘聚焦共存**。
- **Reduced Motion（UI SDK 防卡死）**：**严禁写 `transition: none`**（丢 `transitionend` 卡死卸载），改写 `transition-duration: 0.01ms !important; animation-duration: 0.01ms !important;`。
- **Forced Colors（React Aria）**：高对比度模式设 `forced-color-adjust: none` 并映射 `Highlight` / `HighlightText` / `Mark` / `GrayText`。
- **RTL**：逻辑属性 `start/end`、`dir="rtl"` 显式透传至 Portal（绕开 `tw-animate-css` 逻辑滑动 bug）、方向图标 `rtl:rotate-180`、单数字绝不反转、**≥3 行段落按自身语言对齐**。
- **Base UI 迁移基线（shadcn 2026-12）**：默认触发器用 **`render`** prop（非 `asChild`）；Tailwind v4 须在 `@layer base` 恢复 `button` pointer 或 `init --pointer`。

---

## 一、按钮与操作族

### 1. `Button`
- **数量与层级**：AntD **每组 Primary `≤1`、每屏 CTA `≤1`**；审慎决策（Accept/Reject）均用 Default 保中立。
- **尺寸与变体**：shadcn `variant="default|outline|ghost|destructive|secondary|link"`、`size="default|xs|sm|lg|icon|icon-xs|icon-sm|icon-lg"`；Keyframery `--button-{height: 1.75/2/2.25rem, radius: 8/9/10px, font: 12/13/14px}`。
- **异步与反馈**：Keyframery Promise `onClick` 自动挂 `data-pending` + `aria-busy` + `aria-disabled`（满 `1s` 报 `"Loading"`）；Press 回弹缩至 **`96%`**。
- **无障碍与红线**：
  - **禁 `<Button render={<a />} nativeButton={false} />`**（Base UI 强加 `role="button"` 覆盖链接语义），改用 `buttonVariants` + `<a>`。
  - **图标/`<Spinner />` 必加 `data-icon="inline-start|inline-end"`**；纯图标必配 `aria-label` + `Tooltip`。
  - **Pending `Button` 内 `ProgressBar` 必须用 `opacity: 0`**（禁 `visibility: hidden` / `display: none`，防移出无障碍树）。
  - AntD 禁单按钮塞 2 图标；禁用需解释原因时加 `focusableWhenDisabled`。

### 2. `ButtonGroup` / `Toggle` / `ToggleButtonGroup` / `SegmentedControl`
- **拼接与层级**：React Aria `ToggleButtonGroup` `-1px` 拼接边框必分 **`z-index`（disabled `0` / 默认 `1` / selected|focus-visible `2`）**；按压保持按钮 `scale: 1` 仅缩 `> span`。
- **令牌参考**：KF `--button-group-{radius:9px, font:13px, gap:0.5rem}`、`--toggle-{group-radius:12px, height:1.75/2rem}`、`--segmented-control-{height:2rem, radius:12px, key-radius:9px}`。
- **红线**：
  - AntD 禁按钮组无间距、禁组内强加 divider；KF `ButtonGroupSeparator.decorative` 文档冲突须显式传参。
  - `Toggle` 组内子 `onPressedChange` 先于组 `onValueChange` 且 `cancel()` 连带取消组变更；`SegmentedControl` `onValueChange` 可能传 `null` 须兜底。

---

## 二、输入与表单族

### 3. `Input` / `TextField` / `Textarea` / `SearchField`
- **结构与排版**：AntD **Label 默认居左**（软件常规在上方，禁 placeholder 当标签）；表单冒号右对齐；错误/禁用态须同步给外层 shadcn `Field` 加 `data-invalid` / `data-disabled`。
- **令牌参考**：KF `--input-{radius:10px, height:2.25rem}`、`--textarea-{radius:10px, min-height:76px, max-height:220px}`（`autoResize` 须限 `max-h`）。
- **交互与红线**：
  - `InputGroup` 用于内嵌图标/文字，`ButtonGroup` 用于外接按钮。
  - `SearchField` 必隐 `::-webkit-search-cancel-button` 与 `::-webkit-search-decoration` 防双叉号；空态用 `[data-empty]` 隐藏清除按钮。
  - `TextField` 多行必须换 `<TextArea />`；React Aria 焦点环绑 `[data-focused]`（非 `data-focus-visible`）。
  - `Textarea` 未传 `onSubmit` 但设 `submitShortcut` 会直接提交表单；必保 IME 组合态保护。
  - KF 只读态用 `not-data-readonly:` 防聚焦混色；`FieldSet disabled` **不禁用 `<legend>` 内控件**。

### 4. `InputOTP` / `NumberInput` / `TokenInput`
- **`InputOTP`**：KF `otp-input.mdx`（`--otp-input-{width:2.5rem, height:2.75rem, radius:10px}`），`maxLength=6`、`pattern="digits"`、`autoComplete="one-time-code"`；**shadcn 错误态 `aria-invalid` 必须挂在各 `<InputOTPSlot>` 上**，而非仅根容器。满格改写与 controller 均再触发 `onValueCommit`。
- **`NumberInput`**：KF `--number-input-{height:2.25rem, radius:10px, step-size:1.75rem}`，`smallStep=step/10`（Alt）、`largeStep=10 steps`（Shift）、`pixelsPerStep=2`；**百分比存小数（50%=0.5），表单恒提交裸数字不带格式**。React Aria `Group::after` 统一外环防双线冲突。
- **`TokenInput`**：KF `token-input.mdx`（`token-radius:7px`），`codec="[@label](type:value)"`；Apple macOS 默认 `,` 转 token；Svelte `onValueChange` 必包 `queueMicrotask`；Token/Remove 渲染 `<span>` 非 `<button>`。

---

## 三、选择与拾取族

### 5. `Checkbox` / `RadioGroup` / `Switch`
- **选型阈值（AntD）**：**Radio `3~4` 项，超过 `5` 项改 Dropdown/Select**；**Switch 即时生效，严禁配提交按钮**。
- **结构与无障碍**：React Aria `Checkbox` / `RadioButton` 必设 `position: relative` 定位 HiddenInput；`CheckboxGroup` 组级 `isRequired`=至少选一项；`isIndeterminate` 仅表现层。
- **红线**：KF `Checkbox` 渲染 `<button>` 非 `<input>`，SSR 父框必传 `allValues`，回调判断写 `checked === true`。`Switch` `.handle` 按压 `scale: 1.2 1` 翻转 `transform-origin`。

### 6. `Select` / `NativeSelect` / `Combobox` / `Slider`
- **`Select`**：shadcn Base UI 默认 **`alignItemWithTrigger={true}`**（选中项盖住触发器），需边缘对齐必显式传 `false`；错误态成对写 `<Field data-invalid>` + `<SelectTrigger aria-invalid>`；留意 Base UI `items` 数组 API。
- **`Combobox`**：shadcn 对象数组必传 `itemToStringValue`，分组必包 `ComboboxCollection`；React Aria 锁定 `width: var(--trigger-width)` 防宽度抖动；Apple macOS 下拉列表宽 `≤` 文本框。
- **`Slider`**：AntD 精确值必配 `NumberInput`；React Aria `onChange` 实时 / `onChangeEnd` 松手（持久化放后者）；KF 区间提交 `"start/end"`，`thumbAlignment="center"` 端点会半溢出轨道。

### 7. `Calendar` / `DatePicker` / `DateField` / `TimeField`
- **排版铁律**：`DateField` / `TimeField` 必设 **`tabular-nums`** 防抖、`caret-color: transparent`、`-webkit-tap-highlight-color: transparent`、`white-space: nowrap`；`isDateUnavailable` 在 DateField 为单参、RangeCalendar 为双参。
- **SSR 与水合红线**：
  - shadcn `Calendar`（`react-day-picker`）：**禁在 render 探测 `timeZone`**，须在 `useEffect` 内调 `Intl.DateTimeFormat().resolvedOptions().timeZone` 防 SSR 偏移与水合错误；RTL 同传 `locale` + `dir="rtl"` 并用逻辑类 `rounded-s/e`。
  - KF `DatePicker` / `DateInput` 在 Next.js `cacheComponents` 报 `Date.now()` 时，外包 `<Suspense>` + `await connection()`。
- **组合与防双环**：shadcn `Date Picker` 无独立根组件（`Popover` + `Calendar` + `date-fns`/`chrono-node`）；React Aria `DateRangePicker` 内嵌 `DateInput` 须清边框防双聚焦环，表单提交用 `startName`/`endName`（正文误写 `name`）。

### 8. `ColorPicker` / `ColorArea` / `ColorSlider` / `ColorWheel` / `ColorSwatchPicker`
- **通道与色彩空间**：KF `--color-picker-{width:16rem, radius:14px, area-height:9rem, thumb-size:18px}`；**`srgb` 默认通道 `blue` 禁传 `hue`**；React Aria `ColorWheel` 仅支持 HSL/HSB（必填 `outerRadius`/`innerRadius`）。
- **视觉与无障碍红线**：
  - `ColorSlider` / `ColorWheel` 轨道必垫 `repeating-conic-gradient` 棋盘格以显示透明通道。
  - `ColorArea` 设 `flex-shrink: 0` 防压扁，`isDisabled` 时须覆盖内联 `defaultStyle.background`。
  - `ColorSwatchPicker` **色块必须唯一**（跨色彩空间等价色 `#f00` = `hsl(0,100%,50%)` = `hsb(0,100%,100%)` 视为重复）；用 `onPress` 勿用 `onClick`。
  - React Aria 颜色 4 篇文档末尾 `Color` 类型误碰撞为图标组件，勿误用。

---

## 四、导航与架构族

### 9. `TabBar` / `Tabs` / `Toolbar` / `Sidebar` / `MenuBar`
- **数量与长度**：AntD Top Nav 一级 **`2~7` 项（`<15` 字符）**、Tabs `<15` 字符；Apple Tab views（macOS）`≤6`。
- **尺寸与快捷键**：Apple **The menu bar 高 `24pt`**（`App→File→Edit→Format→View→App-specific→Window→Help`）；shadcn `Sidebar` 默认宽 **`16rem`** / 移动 **`18rem`**，快捷键 **`cmd/ctrl+b`**。
- **动效与红线**：
  - **UI SDK Tab Indicator 必删官方 `data-activation-direction="none" { transition: none; }`**，否则首击跳变；Tab Panel 用 Grid 叠层 `±16px 0`。
  - shadcn `TabsList variant="line"` 必挂 `TabsList`；React Aria `keyboardActivation` 默认 `"automatic"`。
  - Apple Mac 触控（2026-10-28）：仅放大 tap target 不改视觉尺寸；**侧边栏首点仅显露不激活**。

### 10. `Breadcrumb` / `Pagination` / `Link`
- **`Breadcrumb`**：AntD 层级最好 **`<3`、禁超 `5` 层**；React Aria 主导航包 `<nav aria-label>`，禁用样式写 `&:not([data-current])`，当前页省 `href`；KF 依赖 `agent-content`，Tab 跳过当前页。
- **`Pagination`**：AntD Basic `>5` 页可快跳、Simple `≤10` 页、**不足 1 页隐藏分页器**；KF **`disabled` 不拦截 `controller` 命令式翻页**；shadcn RTL 须手动迁移。
- **`Link`**：React Aria 有 `href` 渲染 `<a>`，无 `href` 渲染 `<span role="link">`（配 `onPress`）。

---

## 五、浮层与弹窗族

### 11. `Dialog` / `AlertDialog` / `Sheet` / `Drawer`
- **结构与尺寸**：KF `AlertDialog` `--alert-dialog-{width:400px, radius:18px}`；shadcn `Dialog` 用 `showCloseButton={false}` 隐藏关闭钮、`Sheet` 支持 `side="top|right|bottom|left"`。
- **Drawer 重大迁移（shadcn → `@base-ui/react`）**：**已移除 Vaul**！`direction`→`swipeDirection`、`activeSnapPoint`→`snapPoint`、`dismissible={false}`→`disablePointerDismissal`、`data-vaul-drawer-direction`→`data-swipe-direction`；滚动区用 `flex-1 overflow-y-auto`（禁 `h-full`），必配 `body { position: relative; }`。
- **动效与视口红线**：
  - UI SDK **Dialog 动画禁写独立 `translate`**，改用 `transform: translateY(12px) scale(0.97)`（防撞 `-translate-x-1/2`）。
  - React Aria `Modal` 遮罩用 `--page-width`/`--page-height`，弹窗用 **`sticky` + `--visual-viewport-height`** 防移动端键盘裁切。
  - **退场用 `data-ending-style` 禁 `data-closed`**；混用 `tw-animate-css` 关后闪 1 帧加 `data-closed:fill-mode-forwards`。
  - Apple Modality：**绝不同时弹 `>1` 个 Alert**；iOS/iPadOS Action sheet 禁滚、`watchOS ≤4` 钮。

### 12. `Popover` / `Tooltip` / `HoverCard` / `Menu` / `DropdownMenu` / `Command` / `TriggerMenu`
- **`Popover`**：React Aria 默认 `offset=8, containerPadding=12`；shadcn RTL 须向 `PopoverContent` 显式传 `dir="rtl"`。
- **`Tooltip`**：shadcn 根部必包 `<TooltipProvider>`，**disabled 按钮须外包 `<span>`**；Apple 建议 **`60–75` 字符动词开头**；React Aria `max-width: 150px`（**触屏不显，禁载关键信息、禁载操作**）。
- **`HoverCard`**：KF `delay=600ms`/`closeDelay=300ms`（已打开切 payload 仅触发 `onPayloadChange`）；shadcn `delay={100}`/`closeDelay={200}` 挂 `HoverCardTrigger`；仅供悬停预览，禁载唯一关键信息。
- **`Menu` / `DropdownMenu`**：React Aria `SubmenuTrigger` `delay=200`（禁 `MenuItem` 内嵌交互元素）；shadcn `DropdownMenuShortcut` 仅作提示不绑热键。
- **`TriggerMenu`**：KF `shortcut="ctrl+space"`，外部按钮用 `onMouseDown(preventDefault)` 保光标；`disabled` 项依 listbox 模式仍可高亮。

---

## 六、反馈与状态族

### 13. `Alert` / `Toast (Sonner)` / `Badge` / `Empty` / `Result`
- **`Alert` / 校验错误**：AntD **不自动消失**；KF `--alert-radius:14px`，图标须直系子级。
- **`Toast`**：AntD `Message` 默认 **`3s`** 自动消失，**重要失败禁用 Message（改强阻断 Dialog）**；shadcn `/docs/components/sonner` 已切为 **Base UI `Toast`**（`add toast`，`toast.add(...)` + `<Toaster />` 挂 `app/layout.tsx`）。
- **`Badge`**：KF `height: 1.25rem, font: 11px`（依赖 `agent-content`）；**Apple 角标归零会清空通知中心对应通知**，禁用于非通知数值或自制假角标。
- **`Empty`**：三件套（图示 + 说明 + 引导动作），**禁裸空无提示**；KF 动态空态（如搜索无结果）必开 `announce`。
- **`Result`（AntD）**：成功态 **`3–5s`** 自动跳转，引导操作 **`≤2` 个**；异常页必全 **5 态**（Ideal / Partial / Loading / Error / Empty）。

### 14. `ProgressBar` / `Spinner` / `Skeleton` / `Loading`
- **触发阈值（AntD）**：Loading 阈值 **`>2s`**（超长必给 Cancel）。
- **`ProgressBar`**：React Aria **不确定态靠 `&:not([aria-valuenow])` 区分**，必配 `prefers-reduced-motion` + `forced-colors`；KF `value={null}` 为 indeterminate。
- **`Spinner`**：KF `14/16/24px`，外层 `aria-busy`；Demo 对勾 `kf-spinner-in 420ms ease-pop`；watchOS 禁不确定转圈；混用双 spinner 传 `pendingIndicator={null}`。
- **`Skeleton`**：KF `SkeletonSwap` 加载期对读屏隐藏且禁 Tab，勿多包 `div` 破坏级联；须匹配真实内容尺寸。

---

## 七、数据展示与容器族

### 15. `Table` / `DataTable` / `List` / `EditableList` / `Card`
- **`Table`**：数字右对齐 + **`tabular-nums`**；AntD 时间/状态/操作禁折行、空值统一 `-`/`--`、直接删除必支持 Undo（闲置 **`1 min`** 消失）；React Aria `ResizableTableContainer` 默认 `1fr`，客户端路由用 `onAction` 替代 `href`。
- **`DataTable`**：shadcn 已升至 **TanStack Table v9**（`tableFeatures()` + `create*RowModel()` + `<table.FlexRender />`），默认每页 `10` 行。
- **`EditableList`（AntD 阈值）**：**`≤3` 动态增减 / `2~5` 可编辑表 / `6~8` 折叠 / `>8` 抽屉**。
- **`Settings`（AntD 阈值）**：**`<7` 不分组 / `7~15` 分组 / `>15` Tab**；工作台/可视化模块数锁 **`5–9` 个**。
- **`Card`**：AntD 建议 `≤4` 行；详情 **`≤1 屏`同页展开 / `>1 屏`用 Drawer / 沉浸跳新页**。

### 16. `Chart` / `Accordion` / `Carousel` / `Resizable` / `Tree` / `Kanban`
- **`Chart`**：shadcn（Recharts v3）`ChartContainer` **必设 `h-*`/`min-h-*`/`aspect-*`** 供首帧测量，色值直写 `var(--chart-1)`（**禁套 `hsl()`**），加 `accessibilityLayer`；Apple `Charting data` 必配 accessibility elements（标题摘要文字不能替代）。
- **`Accordion` / `Disclosure`**：React Aria **`<Heading>` 与 `<Button slot="trigger">` 内严禁嵌套其他可交互子元素**；shadcn `border-b last:border-b-0` 防双底边；UI SDK 用 `--collapsible-panel-height`。
- **`Carousel`**：AntD `3~5` 项；KF `interval=5000`，reduced motion 下 `defaultPlaying` 不自启，图片设 `draggable={false}`。
- **`Resizable`**：KF `<420px` 触发 `data-stacked`，`onLayoutCommit` 持久化（勿用每帧 `onLayoutChange`），`collapsedSize=0` 移出焦点树，切轴挂 `key={axis}`。
- **`Tree`**：React Aria 含输入框用 `keyboardNavigationBehavior="tab"`，`--tree-item-level` 对齐分隔线。
- **`Boxes`（Apple）**：禁过度嵌套，settings pane 标题末尾加 `:`。

---

## 八、跨端与系统级组件族（Apple HIG 实抓）

| 组件 | 核心精确尺寸 / 数值 | 红线与直接拒审项 |
|---|---|---|
| **`Live Activities`** | 追踪 **`≤8h`** · 锁屏边距 **`14pt`** · 动效 **`≤2s`**（AOD 不播）· 结束滞留最多 **`4h`**（推荐 `15–30 min`）；iOS `430×932` Expanded `408×84–160` / Compact `62.33×36.67`；`393×852` `371×84–160`；Watch `40mm 152×69.5` ~ `49mm Ultra 3/4 198×81.5`；CarPlay `240×78/240×100/170×78` | 禁广告、隐私明文、硬编码圆角、CarPlay 禁用交互 |
| **`Widgets`** | 边距 **`16pt`**（紧密 `11pt`）· 字号 **`≥11pt`** · Dynamic Type `Large–AX5` · 更新动画 **`≤2s`**；iOS `430×932` S `170×170`/M `364×170`/L `364×382`；visionOS `75%–125%` 缩放 + `paper`/`glass` | 禁栅格化文字、仅靠色彩表意、App 内仿小组件 |
| **`App Icons` / `Icons`** | iOS/iPadOS/macOS/visionOS `1024×1024px` · tvOS `800×480px`（2–5 层）· watchOS `1088×1088px`（避纯黑底）；macOS 文档最小 `16×16px`、主体 `~80%` | 禁预遮罩图层、手绘静态高光/阴影、右上角放重要元素（折角遮挡）、备选图标缺 dark/clear/tinted |
| **`Privacy` & `ATT`** | 普通预弹窗**仅 1 个按钮**（如 Continue/Next）；`LocationButton` 仅 4 项自定义 | **ATT 4 大直接拒审**：Incentive（送券诱导）/ Imitation（仿冒）/ Alert image（截图圈 Allow）/ Alert annotation（箭头指 Allow）；预弹窗禁 Close/Cancel 及 “Allow” |
| **`Notifications`** | 最多 **`4` 个**自定义操作按钮；watchOS double tap 默认首项非破坏性操作 | 禁报错误（用 Alert）、同事件连发多条、加“仅打开 App”钮、角标清零清空通知 |
| **`Maps` / `Video` / `Audio`** | MapKit Logo/legal `<200×100px` 隐藏，边距左右 `7pt`/上下 `10pt`；视频 `2:1–2.40:1` 默认 `resizeAspectFill`、TV app 加载 `>2s` 纯黑+spinner；watchOS 视频 `≤30s / H.264 / 160kbps / ≤30fps`（音频 `64kbps HE-AAC`） | **视频严禁内嵌黑边**；visionOS **禁视线移开暂停视频**；iPad Smart Folio 合盖 VoIP 必挂断 |
| **`Settings` / `Multitasking`** | Settings 快捷键 `Cmd+,`（游戏 `Esc`）；iPadOS App 禁探测多任务配置 | 禁询问可自动检测项；禁占 macOS 主工具栏放设置钮 |

---

## 九、数据脱敏与格式速查（Ant Design）

- **千分位**：`123,123,220` · **日期**：`YYYY-MM-DD`（区间 `~`/`-` 前后空格）· **相对时间**：`<1m just now` / `<1h` / `≤24h` / `>24h MM-DD HH:MM` / `>1y`。
- **脱敏**：全脱敏 `***` · 手机 `186****1402`（前 3 后 4）· 姓名 2 字 `L*` / ≥3 字 `A*i` · 身份证 高 1+1 / 中 3+3 / 低 6+4 · 邮箱前 3 + 主机 · 银行卡 高后 4 / 中 6+4 / 低 6+6。

---

## 十、AI Agent 安全 · 流式对话与 Wave 6 破坏性变更补丁

- **Agent 安全三件套（Keyframery）**：人工控制/审批/触发按钮一律加 **`data-agent-hidden`**（防自我审批）；需审批操作加 **`data-agent-confirm`**；敏感输入加 **`data-agent-secret`**；`Approval` 等待期间挂起后续 `act`/`query`、Abort 即 Deny、`risk="high"` 焦点落 Deny；WebMCP 与 `createAgent` 分离 caller policy。
- **流式 AI 对话栈**：`Markdown`（仅 9 种 `CodeBlockLanguage`，闭合围栏才出复制键，`components` 须稳定引用）+ `MessageScroller`（重置滚底用 `rAF`）+ `Reasoning`（`autoClose` 默认 true）+ `PromptComposer`（IME 防误发、Promise 自动挂 `aria-busy`）+ `ToolCall`（6 态，`openOnError` 默认 true）。
- **shadcn/ui 新破坏性变更（2026 实抓）**：
  - **`Resizable` → `react-resizable-panels` v4**：`PanelGroup→Group`、`PanelResizeHandle→Separator`、`direction→orientation`、`defaultSize={50}→"50%"`、`onLayout→onLayoutChange`、`ref→panelRef`、`ImperativePanelHandle→PanelImperativeHandle`、`data-panel-group-direction→aria-orientation`。
  - **`InputGroup` DOM 顺序铁律**：`InputGroupAddon` **必须永远置于 `InputGroupInput`/`Textarea` 之后**（第三方输入手动加 `data-slot="input-group-control"`）。
  - **`ToggleGroup`（2026-05-17）**：默认 `spacing` 由 `0` 改为 `2`，连体项必须显式 `spacing={0}`。
  - **`/docs/components/typography`**：正文已切为 **`shadcn/typeset`**（非旧版字阶表）；`Dark Mode Next.js` 的 `<html>` 必加 `suppressHydrationWarning`。
- **Keyframery 关键坑补丁**：`EventCalendar` **所有 `end` 排他**、`timeZone` 默认 `UTC`、SSR 传 `defaultDate`；`DiffViewer` 仅传 `patch` 时折叠栏不可展开；`Combobox` `onQueryChange` 判 `details.composing === false`；`Rating` 令牌用英式拼写 `--rating-fill-colour`；`MotionStyle` 局部隔离传 `{ global: false, storageKey: null }`；`Listbox`/`Filter` 的 `label` 非无障碍名（须补 `aria-label`）。
- **Playwright 动效与焦点测试铁律**：截图传 `animations: "disabled"`；测退场用 `reducedMotion: "no-preference"` + `--kf-speed: 0.01`；**严禁 `* { transition: none !important }`**（会留闭环弹层截点击）；必配 `toBeFocused()` 抓关弹窗丢焦点。
- **shadcn Skill vs MCP（2026 实测）**：`base-nova` 项目下 MCP（4.23.0/4.21.3）仍返回 `radix-ui` 与 `asChild`，**首选 Skill，无 shell 再补 MCP**；VS Code `.vscode/mcp.json` 顶层键必为 **`servers`**，Codex 须手改 `config.toml`。
- **Wave 7 工程化收官铁律**：shadcn 4 大表单统一转向 `<Field />` + Standard Schema（RHF `errors={[fieldState.error]}`、TanStack 绑 `onBlur`、Formisch 别名 `FormischField`）；Checkbox 多选组 `<FieldGroup>` 加 `data-slot="checkbox-group"`；TanStack Start 模板代号 **`-t start`**；Keyframery **Solid 2 仅兼容 `2.0.4`**、Astro **单组件单岛屿禁跨 `.astro` 拆**、官方 `SKILL.md` 仍停 2.x（实际 4.0 为 99 组件 / 默认 `Subtle` / CSS|Motion 双引擎）；shadcn Registry `Open in v0` 不支持 `cssVars`/`css`/`envVars`/Header 鉴权。
- **Wave 8 跨端/商业/无障碍硬指标**：
  - **Apple Games 五端字号/按钮（default/min）**：iOS·iPadOS `17/11pt · 44/28pt`｜macOS `13/10pt · 28/20pt`｜tvOS `29/23pt · 66/56pt`｜visionOS `17/12pt · 60/28pt`｜watchOS `16/12pt · 44/28pt`。
  - **商业与隐私硬线**：**`Apple Pay`** 纯钮 `≥100×30pt`、带文案 `≥140×30pt`、margin=高 `1/10`、错误名词短语 `≤128` 字；**`Sign in with Apple`** `≥140×30pt`、字号=高 `43%`；**建号必配删号**（非停用，调 `revoke-tokens`）；**评分弹窗硬限 `365` 天 `≤3` 次**；**`Activity rings`** RGB `(250,17,79)` / `(166,255,0)` / `(0,255,246)`；**`Wallet` Pass** `logo 50–160×50pt` / `icon 38×38pt` / `strip 375×144pt` / `background 343×503pt`。
  - **React Aria 进阶坑**：`Separator` 方向用 `[aria-orientation='vertical']` 而 `Toolbar` 用 `[data-orientation]`；`Virtualizer` 下 flex/grid 失效（`anchorTo:'end'` 支持流式贴底）；`VisuallyHidden` 必有 `position: relative|absolute` 祖先；`Toast` `timeout≥5000ms` 且禁放关键信息自动关；`data-entering` 仅存一帧，`transition` 须放默认态；`FocusScope` `restoreFocus` 用函数兜底被删触发源。
  - **Atlassian / Fluent 2**：Atlassian Grid `Fixed-wide 1296px` / `Fixed-narrow 864px`，图标 `16px` 主力 / `1.5px` 描边；Fluent 2 UI 元素禁用句号，Figma 组件嵌套 `≤2` 层。
- **Wave 9 底层引擎与折叠屏硬规则**：
  - **Apple `iPhone Duo`（2026-09-09）**：半折/屏下前摄用 `ReservedRegion`；动态双视图 `ArrangementView` 禁内嵌导航容器；侧边栏固定 `Dynamic Island→Status bar→Toolbar→Tab bar`（**RTL 不镜像翻转**）。
  - **Radix Primitives**：定位浮层必绑 `--radix-*-content-transform-origin`；`Slider` 必用 `onPointerDown/Up`（`onMouse*` 不触发）；`HoverCard` 被读屏忽略禁载关键信息；`Select` 禁给 `Value`/`ItemText` 加样式。
  - **Tailwind v4.3**：最低 **Safari 16.4+/Chrome 111+/Firefox 128+**；`outline-none` 改名 `outline-hidden`（保 forced-colors）；`@theme inline` 引用 `var()`；暗色用 `@custom-variant dark (&:where(.dark, .dark *))`；`@media (hover: hover)` 默认包裹 `hover:`。
  - **Mantine & MDN**：Mantine **`light-dark()` 在 `:root`/`html` 失效**（用 `@mixin light-root`/`dark-root`），暗色切换用 `useComputedColorScheme`；MDN `@starting-style` 退场必加 `allow-discrete`（`::backdrop` 禁嵌套），`color-mix()` 默认 `in oklab`。
