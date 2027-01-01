# 13 站前端交互与设计规范 · 深度宝藏全景百科（实抓归档版）

> 归档日期：2026-12-26 · 共直抓验证 **600+ 个 HTTP 200 一手文档端点**（含 **Keyframery 209 注册表 + 156 篇全站 100%**、**Apple 官方 DocC JSON 142 页（含 iPhone Duo）**、**shadcn/ui 108 页存活页 100%**、**React Aria 59 篇**、**Ant Design 35 页**、**Radix Primitives 18 篇纯 Markdown**、**Fluent 2 15 页**、**Atlassian 14 页**、**Tailwind CSS v4.3 9 页**、**Mantine 8 页**、**MDN 现代 CSS 7 页**、Liquid Glass `llms-full.txt`、**Sandpack Layout/Hooks**）。
>
> **诚实边界**：以下端点在本次抓取环境受阻，已在对应条目显式标注：`raw.githubusercontent.com`（连接重置 `10054`）、`carbondesignsystem.com`（连接重置 `10054`）、`m3.material.io`（JS SPA 空壳无静态正文）、`ui.shadcn.com/docs/ai-elements/*`（7 个子路径 HTTP 404）。所有未直抓的数值均注明「检索摘要」。

---

## 目录

1. [AI Agent 直达入口速查（省 90% Token）](#一ai-agent-直达入口速查)
2. [实测横评与基准数据（最值钱的选型决策表）](#二实测横评与基准数据)
3. [Liquid Glass v4.3.2 全量 11 组件与双内核架构](#三liquid-glass-v432-全量手册)
4. [Keyframery 全景（209 注册表 / 156 篇全站 100% 收官 / WebMCP / Playwright 铁律）](#四keyframery-全景手册)
5. [shadcn/ui 生态（108 页全站存活页 100% 收官 · Base UI / Registry / Forms / RTL）与 22 种 Agent 模式](#五shadcnui-与-22-种-agent-模式)
6. [React Aria 完整拖放与无障碍体系（59 页文档 · 拖放/浮层/表单/日期/颜色/虚拟化）](#六react-aria-完整拖放体系)
7. [Paper Shaders · Vanilla Tilt · Sandpack 速查](#七paper-shaders--vanilla-tilt--sandpack)
8. [Apple HIG 官方 DocC 实抓（134 页全量合并 · 含 AI/Pay/Wallet/Games/6 平台）](#八apple-hig-官方-docc-实抓83-页全量合并)
9. [Microsoft Fluent 2 规范（15 页实抓 · 间距/断点/动效/色彩/写作/阴影公式/无障碍）](#九microsoft-fluent-2-规范13-页实抓)
10. [Atlassian Design 规范（14 页实抓 · 间距/网格/层级 Z-index/圆角聚焦环/图标/色彩）](#十atlassian-design-九大规范)
11. [Ant Design（35 页纯 Markdown） / IBM Carbon / Google M3](#十一ant-design34-页纯-markdown--ibm-carbon--google-m3)
12. [Radix Primitives（18 篇纯 MD） · Tailwind CSS v4.3 · Mantine · MDN 现代 CSS（Wave 9）](#十二radix-primitives--tailwind-css-v43--mantine--mdn-现代-csswave-9)

---

## 一、AI Agent 直达入口速查

| 站点 | 机器可读直达地址 | 抓取状态 |
|---|---|---|
| **Liquid Glass v4.3.2** | `https://liquidglass.theatom.lk/llms.txt` · `/llms-full.txt` · `/docs.md` | **200 直抓 (25.8 KB)** |
| **Keyframery** | `https://keyframery.com/llms.txt` · `/llms-full.txt` · `/.well-known/agent-skills/keyframery/SKILL.md` · `/r/registry.json`（任意文档 URL 加 `.mdx` 取纯 Markdown） | **200 直抓 (156 篇 · 100%)** |
| **shadcn/ui** | `https://ui.shadcn.com/llms.txt` · `/docs/typeset` · `/docs/theming` · `/docs/registry/*` · `/docs/forms/*` · `/docs/dark-mode/*` · `/docs/rtl/*` · `/docs/components/*` | **200 直抓 (108 页 · 100% 存活页)** |
| **React Aria** | `https://react-aria.adobe.com/<Component>`（已直抓 59 篇纯 Markdown：含拖放/虚拟化/Toast/样式插件/FocusScope） | **200 直抓 (59 页全过)** |
| **Apple HIG (DocC JSON)** | `https://developer.apple.com/tutorials/data/design/human-interface-guidelines/<slug>.json`（已全量实抓 **142 页**，含 2026 `iPhone Duo`） | **200 直抓 (142 页全过)** |
| **Radix Primitives** | `https://www.radix-ui.com/primitives/docs/components/<name>`（加 `Accept: text/markdown` 直出纯 MD） | **200 直抓 (18 篇纯 MD)** |
| **Tailwind CSS v4.3** | `https://tailwindcss.com/docs/*`（`@theme`/`colors`/`upgrade-guide`/`states` 等 9 页） | **200 直抓 (9 页全过)** |
| **Mantine** | `https://mantine.dev/{theming,styles}/*`（主题/色彩/CSS 变量/Styles API/PostCSS/明暗方案） | **200 直抓 (8 页全过)** |
| **MDN Modern CSS** | `https://developer.mozilla.org/en-US/docs/Web/CSS/*`（`color-mix`/`@starting-style`/`linear()`/`forced-colors` 等） | **200 直抓 (7 页全过)** |
| **Fluent 2** | `https://fluent2.microsoft.design/{layout,motion,elevation,design-tokens,color,typography,shapes,iconography,accessibility,content-design,get-started/design}` | **200 直抓 (15 页实抓)** |
| **Atlassian Design** | `https://atlassian.design/foundations/spacing/` · `/grid/` · `/elevation/` · `/radius/` · `/color/` · `/typography/` · `/border/` · `/motion/` · `/tokens/` | **200 直抓 (九页全齐)** |
| **Ant Design** | `https://ant.design/docs/spec/*.md`（已直抓 **34 页**纯 Markdown：基础/原则/页面模板全齐） | **200 直抓 (34 页全过)** |

---

## 二、实测横评与基准数据

### A. 6 大动画 shadcn 组件库实测（来自 `keyframery.com/blog/best-animated-shadcn-libraries.md`）

| 组件库 | 擅长领域 | 许可协议 | 动画引擎 | 无头可访问层 | 框架 | 体积实测（Tabs / Dialog / Tooltip / 三件套合并 gzip） |
|---|---|---|---|---|---|---|
| **Magic UI** | 落地页特效（79 组件） | MIT | Motion | 无 | React | `number-ticker`: **15.2 KB**（不测 reduced-motion） |
| **Aceternity UI** | 落地页大区块（114 组件 / 189 块） | 自定义（免费+付费） | Motion | 所测组件**无 ARIA/Esc/Focus Trap** | React | 64.2 / 67.7 / 59.3 / **69.7 KB** |
| **React Bits** | 文字/背景/光标特效（424 项） | MIT + Commons Clause | Motion / GSAP / WebGL | 无 | React | `CountUp`: **35.3 KB**（**支持** reduced-motion） |
| **Animate UI** | 动画版应用组件（789 索引，含 773 图标） | MIT + Commons Clause | Motion | Radix / Base UI / React Aria | React | 79.0 / 83.7 / 80.8 / **106.7 KB** |
| **Motion Primitives** | 少量精修微交互（33 组件） | MIT | Motion | Dialog 用原生 `<dialog>` | React | Dialog 69.9 KB / `sliding-number` 57.9 KB |
| **Keyframery** | 动画应用组件（99 组件） | **MIT** | **纯 CSS**（Motion 可选） | Vercel UI SDK | **React/Vue/Svelte/Solid** | **34.4** / **60.9** / **48.4** / 82.5 KB |

> **选型铁律**：做落地页炫技选 Magic UI / Aceternity / React Bits；做用户真要点击、输入、按键的**应用 UI**，必须选带无头层的 Animate UI 或 Keyframery（否则弹窗按 Esc 关不了、Tab 切不动、Tooltip 键盘摸不到）。另注意 **Commons Clause**：可免费商用做产品，但**不可转卖组件库本身**。

### B. 4 套动画 Skill · 15 轮受控实测（来自 `best-claude-code-skills-ui-animation.md`）

| 方案 | 3 轮总手写业务代码 | 错误动画行高（重排） | 手搓数字计数器 | 实际触发 Skill |
|---|---|---|---|---|
| 无 Skill（基线） | 373 行 | 2/3 次 | 2 次 | n/a |
| Anthropic `frontend-design` | 387 行 | 2/3 次 | 2 次 | **2/3（跳过 1 次）** |
| **Emil Kowalski's skills** | 259 行 | **0/3** | **0** | 3/3 |
| `impeccable` | 469 行（加戏最多） | 0/3 | 2 次 | 3/3 |
| **Keyframery** | **52 行**（外加安装 2,100–2,600 行组件源码） | **0/3** | **0** | 3/3 |

> **结论**：让 AI **手写**高质量动效时，Emil Kowalski 的 `animate` / `choreograph` 纪律最好（不动画行高、不乱手搓计数器）；在 shadcn/ui 项目想**零心智统一全站动效**时，Keyframery 业务代码最轻。`frontend-design` 偏视觉气质，几乎不帮动效。

### C. `shadcn skill` vs `shadcn MCP Server`（来自 `shadcn-skill-vs-mcp.md`）

| 维度 | `shadcn skill`（`npx skills add shadcn/ui`） | `shadcn MCP`（`npx shadcn@latest mcp init --client claude`） |
|---|---|---|
| 空闲会话开销 | **+166 tokens** | **+132 tokens** |
| 首次加载体量 | ~9,700 tokens（`SKILL.md` 8,277 + `shadcn info --json` 1,388） | 7 工具定义 1,508–1,869 tokens + 每次结果 |
| 读取项目配置（Base UI vs Radix） | **是**（运行 `shadcn info --json`） | **否** |
| Base UI 项目实测正确性 | **正确**返回 `@base-ui/react` 与 `render` | **翻车**：返回了 Radix `asChild` 示例与依赖！ |
| 适用场景 | **首选**（有 Shell、需识别 Base UI/Radix） | 无 Shell / 不支持 Skill 的纯对话客户端 |

- **7 个 MCP 工具**：`get_project_registries`、`list_items_in_registries`、`search_items_in_registries`、`view_items_in_registries`、`get_item_examples_from_registries`、`get_add_command_for_items`、`get_audit_checklist`（无一会直接写盘，均需人工或 Agent 再执行 `add`）。
- **Keyframery 的架构取舍**：他们在 2026-11-04 **主动下线了自己的 MCP Server**，只留 Skill + `/llms.txt` + `.mdx`——因为静态文档直接 fetch 比维护工具更省更稳。

---

## 三、Liquid Glass v4.3.2 全量手册

- **包与体积**：`@zakisheriff/liquid-glass`（MIT，`~31 KB JS + ~5.5 KB CSS gzipped`，**0 运行时依赖**，React ≥17）。
- **双内核渲染**：
  - **Chromium**：对实时背景应用 **SVG displacement** 位移折射；
  - **Safari / Firefox**：半透明材质 + 镜片内**实时放大拷贝**（演示站大折射镜片使用 WebGL）。
- **实测性能机制**：
  - 折射贴图按尺寸计算一次并缓存共享，滚动时不重算；
  - 所有弹簧共享单一 rAF 循环，落定即停；
  - 滚动期间及离屏玻璃自动暂停折射；99 个玻璃元素约 **11 MB JS 内存、60fps**；
  - 提供 `setGlassQuality('high' | 'low')` 强制锁定画质档位。
- **全量 11 个组件核心 Props**：
  - `GlassButton`：`variant: 'glass'|'clear'|'tinted'|'tinted-filled'|'filled'`、`tint`、`destructive`、`size: 'sm'(36)|'md'(44)|'lg'(52)`、`icon`、`shimmer`、`thickness(1–4)`、`intensity(1–10)`、`href`
  - `GlassSwitch`：`checked` / `defaultChecked` / `onChange` / `tint` / `disabled` / `intensity`（`role="switch"`，支持拖拽橡皮筋阻尼）
  - `GlassSlider`：`showThumb={false}` 变 Control Center 实体块、`min/max/step('any')`、`icon`、`label`、`tint`
  - `GlassSegmented`：`options: (string | {label, icon?})[]`、`value(index)`、`size: 'sm'(28)|'md'(36)`（按住可拖镜片切换）
  - `GlassNav`：`items: {label, icon, activeIcon?}[]`、`activeIndex`、`showLabels`（`activeIcon` 会被透镜扫过时填充！）
  - `GlassAgentTabBar`：AI 聊天底栏（输入框 + 可按 Tab 切换 `placeholder / leading / action` 按钮 + `onSubmit / onMicClick / fade`）
  - `GlassMenu`：`items: {label, icon?, checked?, destructive?, disabled?, onSelect?}[]`（带 `checked` 自动升级为 `menuitemradio`）
  - `GlassInput`：`type="search"`、`onClear`、`icon`、`trailing`、`label`、`tint`
  - `GlassCard`：`variant: 'regular'|'clear'`、`padding('24px')`、`radius('28px')`、`tint`、`thickness(1–4)`
  - `GlassSheet`：`detents: ['medium','large']`、`container`（可锁在手机原型框内不锁全页滚动）、下滑惯性关闭
  - `GlassAlert`：`title`、`message`、`actions: {label, role:'cancel'|'destructive', onSelect?}[]`（3+ 按钮自动竖排）
- **最关键踩坑禁区**：父级禁设 `overflow: hidden`、`opacity < 1`、`filter`（破坏透镜折射）；定制走 props 与 `--lg-*`。

---

## 四、Keyframery 全景手册

- **注册表规模**：`registry.json` 共 **209 项** = **99 CSS 组件 + 99 Motion 版 + 5 个核心 Item**（`motion`, `motion-engine`, `agent-content`, `all`, `all-motion`）+ **6 个整站 Block**（`round`, `backroom`, `frontdesk` 各含 CSS/Motion）。
- **5 档全局动效风格（`data-motion`）**：`Subtle`（0.7×, `--kf-flourish: 0`，默认）· `Calm`（1.35×, 无回弹）· `Springy`（1×, 5% 弹 / 16% pop）· `Snappy`（0.6×, 极轻过冲）· `Playful`（1.15×, 12% 弹 / 29% pop）。
- **9 大基础动作**：`Stretch` / `Glide` / `Unfold` / `Cascade` / `Roll` / `Draw` / `Press` / `Direction` / `Height`。
- **6 项现代原生 CSS 特性**：`linear()` 弹簧 · `@property` · `@starting-style` · **Anchor Positioning** · `sibling-index()` · 独立 `translate/scale/rotate`。
- **12 个免费手势交互全规格**（全部实抓 `.mdx`）：
  1. `Orbit Copy`：向不同方向拉动复制不同格式，轻点复制纯 URL
  2. `Ribbon Gallery`：横向胶片拖拽，下拉一张照片「钉住」对比第二张
  3. `Rewind Send`：发草稿后 **7 秒内可倒滑时间轴**把文字拽回编辑器
  4. `Daylight Dial`：搜两座城市滑动对齐会议时段并写入日历
  5. `Prism Picker`：拖两枚**玻璃镜片**在图片上选文字/背景色，实时算对比度并复制双 CSS 声明
  6. `Walk Filter`：设定步行时长沿街道筛可达咖啡馆，点图钉看还差几分钟
  7. `Gravity Bag`：弹罐入袋，拽边缘取出或倾倒袋子退回上一件
  8. `Sound Field`：拖玻璃珠在三角形区域内混合三路环境音
  9. `Elastic Feedback`：横拉评分、纵拉优先级，松手一次保存两维数据
  10. `Variable Wave`：编辑文字后像琴键横扫演奏可变字体波浪，可导出独立 HTML 动画
  11. `Shortcut Stage`：点键帽或 `Shift + /` 免脱手检索文档
  12. `Signal Square`：粘贴链接重排二维码点阵，点击复制图像或导出 PNG
- **WebMCP（2026-12 Chrome 实测）**：
  - 使用 **`document.modelContext.registerTool()`**（注意：`navigator.modelContext` 已在 Chrome 152 移除！）；
  - 配 `data-agent-confirm`、`createAgentPointer()`、`createApprovals()`（决策按钮位于 `data-agent-hidden`，**物理防自批！**）；
  - Chrome 调试开关：`chrome://flags/#enable-webmcp-testing`；Edge 150+：`about://flags/#enable-webmcp-testing`；无原生浏览器可装 `@w3c/webmcp-polyfill`。
- **Playwright 动效测试铁律**：
  - **绝对禁止写 `* { transition: none !important }`**！UI SDK 依赖退出过渡结束才卸载关闭后的弹窗/菜单，直接设 `none` 会导致透明遮罩留在 DOM 吞掉下次点击。
  - 正确做法：用 `reducedMotion: "reduce"`、近零时长 **`transition-duration: 0.01ms !important; animation-duration: 0.01ms !important;`** 或 `:root { --kf-speed: 0.01 }`。

### 4.1 8 大核心应用组件主题令牌与动作规格（实抓 `.mdx`）
- **通用**：全系支持 `speed="fast"`（`0.6×`）/ `"normal"`（`1×`）/ `"slow"`（`1.4×`）/ 任意数字乘数；Reduced Motion 下关闭滑动/拉伸/弹出/模糊，Shimmer 静止，读屏始终读取纯值（如 `"47.3 GB"` 而非滚动过程）。
- **`Tabs`**：动作 Stretch/Fade/Direction；变量 `--tabs-track(--muted)` / `--tabs-key(--background; dark --accent)` / `--tabs-ink` / `--tabs-selected-ink` / `--tabs-height(2rem)` / `--tabs-radius(12px)` / `--tabs-key-radius(9px)` / `--tabs-gap(0.125rem)`；关键 Props：`activation("manual"|"automatic")`、`loop`、**`hiddenUntilFound`**（页内查找命中隐藏面板）、`controller`。
- **`SegmentedControl`**：动作 Stretch/Fade/Press；变量 `--segmented-control-{track,key,ink,selected-ink,height(2rem),radius(12px),key-radius(9px),gap(0.125rem),item-padding(0.75rem)}`；`value=null` 全不选且支持表单 reset。
- **`Command`**：动作 Cascade/Glide/Direction；变量 `--command-{face(--popover),ink,accent,radius(14px),row-height(2.25rem),gap(0.625rem)}`；`pages: string[]` 嵌套栈；**`onAction` 返回 Promise 自动挂 `data-pending` + `aria-busy` + `aria-disabled`**；**`pendingAnnouncement`**（超 1 秒播报等待）。
- **`DataTable`**：7 动作 Cascade（搜索/过滤仅新行入场）/ Collapse / Rise（Bulk bar 底边弹簧升起）/ Roll / Slide（Reset）/ Draw / Glide；变量 `--data-table-{surface(--card),border(black 7%; dark white 8%),accent(--foreground),radius(14px),row-height(2.75rem),bar(--popover)}`；跨页保留 `selected: string[]`，`loading` 按当页几何画骨架。
- **`Sparkline`**：5 动作 Draw / Cascade（约 `0.5s`）/ Spring（**≤ 97 点任意长度数据补间**）/ Glide（擦洗贴边内折）/ Roll；变量 `--sparkline-{color(--chart-1),positive(oklch(0.62 0.16 150)),negative(--destructive),height(2.5rem),stroke(1.75px),dot(6px),surface,reference}`；`curve="smooth"` 永不过冲，`downIsGood` 翻转利好色。
- **`Stat`**：4 动作 Cascade / Roll（右低位提前半拍）/ Spring（箭头旋转但状态色瞬切）/ Draw；变量 `--stat-{surface,divider,label,positive(oklch(0.55 0.15 150); dark oklch(0.74 0.16 150)),negative,value-size(28px),radius(16px),padding(1.25rem),group-columns(4),chart-height(2.75rem)}`；`flatThreshold(0.0005)`、`loading` 传旧值保宽不抖。
- **`Dialog`**：3 动作 Unfold / Cascade / Press；变量 `--dialog-{face,ink,action,radius(18px),width(440px),padding(1.25rem),gap(0.5rem)}`；`container`（支持 Shadow Root/iframe）、`dismissible` + **`onDismissAttempt`**、**`persistentElements`**（inert 白名单）、`onOpenChangeComplete`。
- **`Toast`**：3 动作 Spring / Draw / Spring Stack（悬停展开）；变量 `--toast-{face,ink,accent,radius(14px),padding(0.75rem),gap(0.75rem),width(360px),action-height(1.75rem)}`；`maxVisible(3)`、`createToaster()` 多队列、`ToastAction`/`ToastClose` 返回 Promise 自动 pending。

### 4.2 UI SDK + shadcn 混用实测铁律（2026-12-12 更新）
- **`shadcn CLI 4.24.0`（2026-12-03）正式新增 `npx shadcn@4.24.0 init -b ui-sdk`**（默认 `ui-sdk-nova`，已内置 `@layer ui-sdk;` 与下列两处修复）。
- 混用必踩 **4 大坑**：
  1. `globals.css` 最顶部先声明 `@layer ui-sdk;`；beta 期用 `--save-exact` 锁 `@ui-sdk/react` 与 `@ui-sdk/core`。
  2. `shadcn/tailwind.css` 把 `data-selected:` 限为 `="true"`，而 UI SDK 输出空属性 `data-selected=""` → **必写 `data-[selected]:`**；菜单触发器 `data-popup-open:` → **`data-open:`**。
  3. `tw-animate-css` 弹窗退出**闪回 `opacity: 1`（9/9 & 3/3 必现）** → 在 `DialogContent` 与 `DialogBackdrop` 追加 **`data-closed:fill-mode-forwards`**（6/6 & 3/3 全修）。
  4. **慎引 `@ui-sdk/core/web.css`**：230 个 slot 与 shadcn 14 组件撞名 **31 个**（Dialog **右偏 `128px` / 下偏 `161px`**，Switch 滑块出轨）；且 `light-dark()` 跟随系统主题而非 `.dark`，须配 11 个 `--ui-*` 令牌桥（`background/foreground/muted/muted-foreground/border/input/primary/primary-foreground/destructive/ring/radius`），但桥无法消除撞名。
- **Bundle 实测（Next.js 16.4.6 / Chrome 158，gzipped）**：shadcn Dialog `+37.6 KB` · UI SDK Dialog `+49.2 KB` · **共存 `+86.8 KB`**（几乎不重叠；仅对 shadcn 缺席的 `Color Picker` / `Image Cropper` / `Tree` / `Token Input` / `Rating` / `Number Input` 按需引入）。

### 4.3 UI SDK 动画不生效 9 大真因与 Issue（`vercel-labs/ui`）
1. 退出写 `data-closed` 无动画 → 改写 **`data-ending-style`**。
2. Tabs 首击瞬跳（**#532**）→ **删除** `[data-activation-direction="none"] { transition: none }`。
3. 无动画 → 查系统 Reduced Motion 与是否缺 `transition`。
4. Reduced Motion 残留透明遮罩 → 用 **`0.01ms !important`** 取代 `transition: none`。
5. Framer Motion/Motion `keepMounted` 无法控退场（**#518**）→ 用纯 CSS + `data-ending-style`。
6. `FieldError` 立即卸载无退场（**#519**）→ 仅动画入场或常驻动画文本。
7. Checkbox 勾号倒播（**#511**）→ 改用原生 **`@starting-style`**。
8. **Safari < 17.2** `linear()` 抛错（**#485**）→ 检查兼容性或贝塞尔降级。
9. Keyframery 安装不动 → 检查全局 CSS 是否缺失 `--kf-speed` 与 `--ease-spring`。

### 4.4 Wave 2 新增组件令牌与 `--kf-flourish`（`motion-styles` / `accordion` / `drawer` / `chart` / `kanban`）
- **`--kf-flourish`**：`0`（Subtle 默认，2026-11-26 起取代 Springy，仅反馈不炫技）/ `0.5`（半幅）/ `1`（全幅）。
- **`Accordion`**：`--accordion-{border(--border),radius(8px),padding(0.875rem),ink(--foreground),muted(--muted-foreground)}`；真实高度弹簧开合 + chevron 旋转。
- **`Drawer`**：`--drawer-{face(--popover),ink,accent(--primary),width(480px top/bottom; 380px left/right),radius(18px),gap(0.5rem)}`；`DrawerGrip` 拖拽弹性拉伸。
- **`Chart`（零图表库 Bar/Line/Area/Donut）**：`--chart-1..5` · `--chart-height(16rem)` · `--chart-grid(--border 75%)` · `--chart-cursor(5% band / 22% hairline)` · `--chart-radius(--radius - 6px)` · `--chart-stroke(2px)` · `--chart-dot(8px)` · **`--chart-bar-gap(4px，绝不超过柱宽 1/3)`**；支持图例关系列压扁后其余自动加宽。
- **`Kanban`（50+ 令牌精要）**：`--kanban-column-width(18rem)` · **`--kanban-rail-width(2.75rem，折叠轨仍可接收拖入!)`** · `--kanban-gap(0.75rem)` · `--kanban-radius(0.875rem)` · `--kanban-card-radius(0.625rem)` · `--kanban-chrome-rest(0)` · `--kanban-limit-ink(--destructive)` · `--kanban-placeholder(4% ring)` · 标签 OKLCH **`L: 0.61/0.73, C: 0.13/0.11`**；`onValueChange` 支持 `details.cancel()`。

### 4.5 Wave 3 子 Agent 新增 8 篇核心令牌与坑点（`popover` / `menu` / `navigation-menu` / `tree` / `native-select` / `image-cropper` / `table` / `tw-animate-css`）
- **`Popover`**：Unfold/Cascade；`--popover-{surface,ink,muted,key,primary,width(18rem),radius(14px),padding(1rem)}`；`openOnHover` 不抢焦点，`inline={true}` 时定位失效；payload 接管仅触发 `onPayloadChange`。
- **`Menu`**：Unfold(右键从点击点展开)/Cascade/Glide/Draw；`--menu-{surface,ink,highlight,danger,trigger,radius(14px),item-radius(8px),row-height(2rem)}`；Promise `onAction`/`onSelect` 自动 `data-pending`/`aria-busy`；`MenuContextTrigger` 需 `tabIndex={0}` 支持 `Shift+F10`；条件 `MenuRadioGroup` 必传 `name`；`mirror` 勿用于时钟/对勾图标。
- **`Navigation Menu`**：Stretch/Spring/Direction（`@max-[36rem]` 降级 Accordion `180ms` 收 / `320ms` 开）；`--navigation-menu-{surface,ink,muted,highlight,radius(14px),item-radius(9px),height(2rem),gap(0.125rem)}`；`Content sideOffset=4` vs `Viewport=8`；打开态切 trigger 零延迟；`hiddenUntilFound` 隐含 `keepMounted`。
- **`Tree`**：Glide/Height/Cascade；`--tree-{ink,accent(hover 45%/40%),guide(--border),height(1.75rem),radius(8px),indent(22px)}`；懒加载空分支须设 `branch={true}`；`focusableWhenDisabled` 默认 `true`；外层定高防展开跳动，切 `mode` 加 `key={mode}`。
- **`Native Select`**：`definePrimitive`；Direction/Pop/Press/Spring；`--native-select-{face,ink,muted,radius(10px),font(13px),height(sm 32px/默认 36px),inset-start(ps-3)}`；撑满用 `wrapperClassName="w-full"`；受控 `value` 变更亦触发动画。
- **`Image Cropper`**：Spring/Pop/Fade；`--image-cropper-{canvas(oklch(0.24 0 0)),handle(white),grid(white/50%),key,radius(14px),padding(0.625rem),gap(0.75rem)}`；**`ImageCropperHandle` 必与 `Selection` 并列放 `Viewport` 下（禁放 `Selection` 内）**；保存用 `onCropCommit`；头像组合 `shape="circle" aspectRatio={1} mode="frame"`。
- **`Table`**：`definePrimitive`（需 `agent-content`）；Cascade/Spring/Fade/Direction（窄屏渐隐）；`--table-{ink,muted,border(rows 70%),accent(hover 3%/selected 6%),footer(40%),height(2.75rem),padding(0.75rem),radius(7px)}`；行必给稳定 `key` 防排序重播 cascade；右对齐排序补 `[&_button]:ml-auto`。
- **`tw-animate-css` vs `tailwindcss-animate`**：Tailwind v4 用 `@import "tw-animate-css";`（须置 `@import "tailwindcss";` 之后），v3 用插件；UI SDK 改用 `data-starting-style`/`data-ending-style`+`transform-origin: var(--transform-origin)`（沿用 tw-animate-css 时 Dialog 退场必加 `data-closed:fill-mode-forwards`）。

### 4.6 Wave 4 · Agent 10 补抓收官 10 篇（89 个 CSS 变量零缺失）
- **`Tooltip`**：`--tooltip-{face(--foreground),ink(--background),radius(8px),font(12px),width(16rem),gap(0.5rem)}`；`delay=600ms`；切邻钮瞬切；`shortcut` 仅作提示不绑键；换 payload 只触发 `onPayloadChange`。
- **`Select`**：`--select-{face,ink,accent,height(2.25rem),radius(10px)}`；Svelte 须预传 `items`；切 `multiple` 须重建 `key`；关弹层清空 `query`。
- **`Switch`**：`--switch-{off,on(--primary),width(38px),height(22px),thumb-size(18px),radius(9999px),pad(2px)}`；改尺寸须保 `height = thumb + 2*pad`。
- **`Menubar`**：`--menubar-{surface,highlight,danger,radius(14px),item-radius(8px),height(1.75rem),gap(0.125rem)}`；条件 `MenuRadioGroup` 必传 `name`；子菜单 `sideOffset=8px`；Promise reject 不关菜单。
- **`Context Menu`**：`--context-menu-{face,accent,danger,radius(14px),item-radius(8px),row-height(2rem)}`；按压点展开；主弹层 `sideOffset=2px`/子菜单 `4px`；禁用回退原生菜单。
- **`Date Picker`**：`--date-picker-{face,accent,radius(14px),height(2.25rem),day-size(2rem)}`；`collisionPadding=12px`；`fixedWeeks` 防跳高；Next.js `cacheComponents` 须包 `Suspense`+`await connection()`。
- **`Radio`**：`--radio-{surface,selected,dot,ring(混28%),size(18px),dot-size(7px),gap(0.625rem)}`；卡片滑翔环必设 `has-data-checked:[anchor-name:--kf-radio]` + `data-checked:[anchor-name:none]`。
- **`Rich Text Editor`**（34 项变量）：`--rte-{surface,radius(14px),measure(68ch),body-size(1rem),leading(1.7),inset(clamp(2.5rem,9cqi,4.5rem)),row-height(32px),menu-height(320px),code-size(13.5px)}`；17 个 `@tiptap/*@3.35.1`；`format` 不可变；Agent 默认脱敏。
- **`Questionnaire`**（7 项变量）：`--q-{face,accent,muted,radius(12px),font(13px),gap(gap-5),inset-x(px-3)}`；重置向导须换 `key`；外包 `<span>` 导航须用 `buttonProps`。
- **`WebMCP Guide`**：必用 **`document.modelContext.registerTool()`**（Chrome 152 已移 `navigator.modelContext`），限 `localhost/HTTPS`，`AbortSignal.any` 联动取消，WebKit 反对。

### 4.7 Wave 5 · 4 路子 Agent 新增 32 篇（Keyframery 累计 67 篇 `.mdx`/`.md`）
- **通用底座**：`@ui-sdk/core|react@0.1.0-beta.24`（可选 `*-motion`）；`speed`: `"fast" 0.6×` / `"normal" 1×` / `"slow" 1.4×` / 数字乘数；默认 `:root` `--kf-speed: 0.7`, `--kf-flourish: 0`, `--ease-house/--ease-spring/--ease-pop: cubic-bezier(0.22, 1, 0.36, 1)`（`springy` 覆写 `1`/`1`+`linear(...)`）。Demo 实证：`150ms*var(--kf-speed,1) ease-house`、`200ms*var(--kf-speed,1) ease-pop active:scale-[0.96]`、`500ms*var(--kf-speed,1) ease-spring`（`Roll` 列配 `tabular-nums`）。
- **表单与输入（Agent 01 · 9 篇）**：`Input`（`--input-{surface,ink,hint,focus,invalid,radius:10px,height:2.25rem}`，`Esc` 清空，只读用 `not-data-readonly:`）；`OTP Input`（`otp-input.mdx`，`maxLength=6`/`pattern="digits"`/`autoComplete="one-time-code"`，满格改写与 controller 均再触发 `onValueCommit`）；`Textarea`（`min-height:76px`/`max-height:220px`，`submitShortcut="enter"|"mod+enter"`，IME 保护）；`Checkbox`（渲染 `<button>` 非 `<input>`，SSR 父框必传 `allValues`，判断写 `checked === true`）；`Slider`（区间提交 `"start/end"`，`thumbAlignment="center"|"edge"`，`largeStep=10`）；`Number Input`（`smallStep=step/10`/`largeStep=10 steps`/`pixelsPerStep=2`，百分比存小数 `0.5`，表单提交裸数字）；`Color Picker`（`hsv/hsl/srgb/oklch`，`gamut="srgb"|"p3"|false`，`srgb` 默认通道 `blue` 禁传 `hue`，`required` 不阻塞提交）；`Token Input`（`token-input.mdx`，`codec="[@label](type:value)"`，Svelte `onValueChange` 必包 `queueMicrotask`，Token 渲染 `<span>`）；`Field`（`FieldError match` 无 shake；`FieldSet disabled` 不禁用 `<legend>` 内控件）。
- **反馈/状态/日期（Agent 02 · 9 篇）**：`Alert`（`--alert-radius:14px`，图标须直系子级）；`Alert Dialog`（`width:400px, radius:18px`，`AlertDialogClose.action` Promise 自动挂 `data-pending`/`aria-busy`；文档冲突：Escape 与 `dismissible` 默认 `true` 须显式传参）；`Badge`（依赖 `agent-content`，`height:1.25rem, font:11px`）；`Empty`（动态空态必开 `announce`）；`Progress`（`value={null}` indeterminate，完成色 `oklch(0.62 0.16 150)`）；`Skeleton`（`SkeletonSwap` 加载期隐藏且禁 Tab，勿多包 div）；`Spinner`（Demo 对勾 `kf-spinner-in 420ms ease-pop`，外层 `aria-busy`，`14/16/24px`）；`Hover Card`（`delay=600ms`/`closeDelay=300ms`，切 payload 仅触发 `onPayloadChange` 不触发 `onOpenChange`）；`Date Input`（`Glide`，Next.js `cacheComponents` 须 `await connection()`+`<Suspense>`）。
- **按钮/导航/布局（Agent 03 · 9 篇）**：`Button`（`96%` Press 回弹，Promise `onClick` 满 1s 报 `"Loading"`，脚本不触发 `:hover`）；`Button Group`（`Separator.decorative` 文档表/文字冲突需显式传参）；`Toggle`（`onPressedChange` 先于组 `onValueChange`，`cancel()` 连带取消）；`Segmented Control`（`Stretch`+`Fade`，`onValueChange` 可传 `null`）；`Breadcrumb`（依赖 `agent-content`，Tab 跳过当前页）；`Pagination`（**`disabled` 不拦截 `controller` 命令式翻页**）；`Carousel`（`interval=5000`，reduced motion 下 `defaultPlaying` 不自启，图片 `draggable={false}`）；`Resizable`（`data-stacked <420px`，`onLayoutCommit` 持久化，`collapsedSize=0` 移出焦点树，切轴挂 `key={axis}`）；`Trigger Menu`（`shortcut="ctrl+space"`，外部按钮用 `onMouseDown(preventDefault)` 保光标）。
- **排障/主题/安装/横评/UI SDK 深度（Agent 10 · 5 篇）**：
  - **排障铁律**：`Unknown registry`→引号包 `"@keyframery=https://keyframery.com/r/{name}.json"`；Times 衬线→`@theme inline { --font-sans: var(--font-geist-sans); }`；混用 `tw-animate-css` 弹窗关后闪 1 帧加 `data-closed:fill-mode-forwards`；双 spinner 传 `pendingIndicator={null}`；UI SDK `web.css` 暗色跟 OS 不跟开关须映射 `--ui-*`。
  - **6 库横评（2026-12-10/12 gzip JS）**：单装 Tabs/Dialog/Tooltip——**KF `34.4 / 60.9 / 48.4 KB`（最小）**，Aceternity `64.2 / 67.7 / 59.3 KB`（受测无 ARIA/焦点陷阱/Esc），Animate UI `79.0 / 83.7 / 80.8 KB`，MP Dialog `69.9 KB`；三合一：Aceternity `69.7 KB` < KF `82.5 KB` < Animate UI `106.7 KB`；计数器：Magic UI `15.2 KB`(无RM)、React Bits `CountUp` `35.3 KB`(**有RM**)、MP `57.9 KB`(无RM)、Animate UI `58.9 KB`(无RM)。`<MotionConfig reducedMotion="user">` 不关 opacity/color/自定义计数器。
  - **Vercel UI SDK 动效配方**：`@import "tailwindcss"` 前声明 `@layer ui-sdk;`；`beta.9` 增 `inline` 与 `highlight(value)`（生产须锁精确版本防滞后到 `beta.6`）；退场用 `data-ending-style` 禁 `data-closed`；Dialog 用 `transform: translateY(12px) scale(0.97)` 禁独立 `translate`；**Tab Indicator 必删官方 `data-activation-direction="none" { transition: none; }`**；**RM 须写 `0.01ms !important` 禁写 `transition: none`**（防 `transitionend` 丢失卡死卸载）。

### 4.8 Wave 6 · 6 路子 Agent 新增 54 篇（Keyframery 累计 121 篇 · 99 组件全盘映射完成）
- **AI 与 Agent 安全三件套（Agent 01 · 9 篇）**：`Agent Pointer`（`--agent-pointer-size:25px, ring:2px`，单 document 限一活跃 run，WebMCP beta.24 分离 caller policy）· `Approval`（`Approve`/`Deny` 必置 `data-agent-hidden` 防自我审批，等待期间挂起后续 `act`/`query`，Abort 即 Deny，`risk="high"` 焦点落 Deny）· `Tool Call`（6 态 `pending|running|approval|done|error|denied`，`openOnError` 默认 true，`code-height:220px`）；流式对话栈：`Markdown`（仅 9 种 `CodeBlockLanguage`，闭合围栏才出复制键，`components` 须稳定引用）· `Marker` · `Message Scroller`（重置滚底用 `rAF`）· `Message` · `Prompt Composer`（`radius:18px`，IME 保护，提交后自动清空）· `Reasoning`（`autoClose` 默认 true）；**安全红线**：人工控制加 `data-agent-hidden`、需审批加 `data-agent-confirm`、敏感输入加 `data-agent-secret`。
- **数据/开发/时间线（Agent 02 · 9 篇）**：`Code Block`（9 分词器，复制需 `pe-12` 避让）· `Description List`（`<28rem` 堆叠，复制绿勾 2s 复原）· `Diff Viewer`（Myers diff，`splitMinWidth=640px` 降级 unified；仅传 `patch` 折叠栏不可展开）· `Event Calendar`（**所有 `end` 排他**、`timeZone` 默认 `UTC`、SSR 传 `defaultDate`、`validate` 同步）· `Filter`（单选 `value` 仍恒为 `string[]`，`label` 非无障碍名）· `Timeline`（历史流勿传 `status`）· `Trace`（完成态省 `status`）· `Waterfall`（`visibleWaterfallRows` 保留折叠动画，`maxTicks=6`）· `Meter`（已知范围度量，禁用于进行中任务）。
- **核心容器与选择（Agent 03 · 9 篇）**：`Aspect Ratio`（非图子内容 `absolute inset-0`）· `Attachment`（纵向加 `--attachment-collapse-y:1`）· `Autocomplete`（portal 同步传 `style={theme}`）· `Avatar`（`24/32/40px`）· `Bubble`（7 变体，反应徽标预留 `mb-3`/`mt-3`）· `Calendar`（Next.js `cacheComponents` 包 `Suspense`+`await connection()`）· `Card`（抬升 `2px`，嵌套按钮 `stopPropagation()`）· `Collapsible`（垂直 padding 放内层防收起占位）· `Combobox`（`onQueryChange` 判 `details.composing === false`，`ComboboxCreate.onCreate` 不自动改值）。
- **表单与基础原语（Agent 04 · 9 篇）**：`Direction`（混排金额加 `dir="ltr"`，图标 `rtl:-scale-x-100`）· `File Input`（`onReject` 晚于 `onValueChange` 且 0 接受也触发）· `Form`（`{errors}` 配 `match="customError"`）· `Input Group`（`data-show="filled"`，`autoResize` 配 min/max-h）· `Item`（需 `render` 为 `<a>`/`<button>`）· `Kbd`（`KbdCombo` 支持 `mod`/`listen`）· `Label`（React `htmlFor`/他端 `for`）· `Listbox`（`item.label` 仅 typeahead，非无障碍名）· `Password Input`（注册设 `autoComplete="new-password"`）。
- **导航/评分/偏好（Agent 05 · 9 篇）**：`Rating`（英式拼写 `--rating-fill-colour`，展示用 `readOnly`）· `Scroll Area`（`scrollHideDelay=600`，视口补 `role="region"/"log"`）· `Separator` · `Sidebar`（`mobileBreakpoint=640` 指 Provider 容器宽）· `Stepper`（面板外包 `grid *:[grid-area:1/1]`）· `Time Input`（全填发 `"HH:mm"`）· `Toolbar`（组值恒 `T[]`）· `Motion Style`（局部隔离 `createMotionStyle({ global: false, storageKey: null })`）· `Preferences`（四框架解包差异）。
- **架构/Playwright 测试/两篇硬核实测（Agent 06 · 9 篇）**：**99 组件 = 57 原生 UI SDK + 42 `definePrimitive`**；Preset 短码 `k`+base-62 挂 `:root:not([data-motion])`；**Playwright 铁律**：截图传 `animations: "disabled"`，测退场用 `reducedMotion: "no-preference"` + `--kf-speed: 0.01`，**严禁 `* { transition: none !important }`**，必配 `toBeFocused()` 抓关弹窗丢焦点；**4 款动效 Skill 15 次实测**（Opus 5.5/CC 2.1.318）：KF `52行(+库)` / `0/3` 行高动画 / `0` 手写计数器 / `3/3` 加载态，Emil `259行 / 0/3 / 0 / 3/3`，No skill `373行 / 2/3 / 2 / n/a`；**shadcn Skill vs MCP**：基线 `17,969` token → Skill `+166` / MCP `+132`（按需 Skill `~9,700`）；**高危 bug：`base-nova` 下 MCP 仍返回 `radix-ui` 与 `asChild`**，首选 Skill。

### 4.9 Wave 7 · Keyframery 全站收官 35 篇（累计 156 篇 · `_kf-llms.txt` 100% 扫光）
- **12 大原创手势 + Blocks + 动效引擎（Agent 01 & 02 · 16 篇）**：`Daylight Dial`（170 地/129 时区，NOAA+`.ics`）· `Elastic Feedback`（2D 横 1–5/纵 1–3）· `Gravity Bag`（整数分定价、默认容量 3）· `Orbit Copy`（多格式弧轨复制，剪贴板降级）· `Prism Picker`（双棱镜 WCAG 2.2 AA `4.5:1`/AAA `7:1`）· `Rewind Send`（`7s` 默认 `3–30s`，完整恢复选区/emoji）· `Ribbon Gallery` · `Shortcut Stage`（`Shift+/`，SPA `preventDefault`）· `Signal Square`（纯前端 QR `≤271B`）· `Sound Field`（Web Audio 三层重心混音）· `Variable Wave`（≤12 字/≤6s 导出离线 HTML）· `Walk Filter`（等时步行圈）；`Waitlist` 撕票块（8 套 `data-kf-look`，导出 `1200×630` 图剔除邮箱）；**KF 4.0 双构建**：默认纯 CSS vs `-motion`（`motion` v14），props/`data-motion`/Preset/reduced-motion 完全一致。
- **10 框架安装 + 3 模板 + SKILL + Changelog（Agent 03/04/05 · 19 篇）**：Next `-t next` / Vite `-t vite`（三处配 `@/`）/ TanStack Start **`-t start`（非 `tanstack`）** / React Router `~/` / Astro（**单组件单岛屿禁跨 `.astro` 拆**）/ Laravel（先 `laravel new` 选 React）/ Manual（锁 `@ui-sdk/{core,react}@0.1.0-beta.24`）/ Vue 3 & Nuxt 4（忽略 `keyframery/**` 自动导入）/ Svelte 5（`#lib` 保留 `/index.js`）/ **Solid 2（仅兼容 `2.0.4`，Solid 1 不兼容，`exclude: ["@ui-sdk/core"]`）**；模板 `Backroom`（35 页门店+`Ask Backroom` `stepCap:10`）· `Frontdesk`（100+ 页 CRM 英/西/阿 RTL）· `Round`（React/Solid）；**官方 `SKILL.md` 版本漂移提示**：仍停留 2.x（63 组件/默认 `springy`），实际 4.0 为 **99 组件/默认 `Subtle`/双引擎**。

---

## 五、shadcn/ui 与 22 种 Agent 模式

- **AI Elements（无独立 npm 包，全为可拷贝源码组合）**：
  - 骨架：`Message Scroller`（流式自动贴底、上滚锁位置）+ `Message` + 统一 `Trace` 原语；
  - 全部 22 模式：`Chain of Thought` · `Chat` · `Checkpoint` · `Confirmation` · `Context` · `File Tree` · `Inline Citation` · `Message` · `Model Selector`（模型 + 思考强度双菜单）· `Plan` · `Prompt Input` · `Queue` · `Reasoning` · `Sources` · `Stack Trace` · `Subagent` · `Suggestion` · `Task` · `Terminal` · `Test Results` · `Tool`（+ `Message Scroller` / `Trace`）。
- **同站实用新模块（实抓 `llms.txt` + `ui.shadcn.com/docs/typeset` 全文）**：
  - **`Typeset`（单文件流式 Markdown/聊天排版 CSS）**：仅暴露 3 个节奏变量（`--typeset-size: 1em`、`--typeset-leading: 1.75`、`--typeset-flow: 1.25em`），预设示例 `.typeset-chat(flow 1em, leading 1.6)` / `.typeset-docs(15px, flow 1.5em)` / `.typeset-reading(18px, 1.9, 2em)` / `.dark .typeset(leading 1.9)`。
  - **流式追加稳定性契约（Streaming Append Stability）**：① **禁用 `:last-child` / `:has()` / `:empty`** 前瞻选择器；② **仅用单向 `margin-block-start`**；③ 表格分隔线挂在新增单元格上。位于 `@layer components` + `:where()`（普通工具类无需 `!important` 即可覆盖）；宽表包裹 `.typeset-scroll`；排除子树加 **`not-typeset` / `data-not-typeset`**。
  - **RTL 原生指南**（Next.js / Vite / TanStack Start）、**`registry.json` / `registry-item.json` Schema**、**`Open in v0`**。

### 5.1 Wave 4 · Agent 09 核心 8 组件与主题（2026-12 最新实抓）
- **原语切换**：默认展示 Base UI（触发器用 **`render`** 而非 `asChild`），均含 RTL 示例。
- **Drawer 重大迁移**：**已从 Vaul 迁至 `@base-ui/react`**！必配 `body { position: relative; }`；`direction`→`swipeDirection`（`down/up/left/right`）、`activeSnapPoint`→`snapPoint`、`dismissible={false}`→`disablePointerDismissal`、`data-vaul-drawer-direction`→`data-swipe-direction`；滚动区用 `flex-1 overflow-y-auto`（禁 `h-full`）。
- **Data Table（TanStack Table v9）**：改用 **`tableFeatures()` + `create*RowModel()`**（替代 v8 `get*RowModel`）+ `<table.FlexRender />`；默认每页 `10` 行。
- **Sidebar**：必包 `SidebarProvider`；快捷键 **`cmd/ctrl+b`**；默认宽 **`16rem`** / 移动 **`18rem`**；`variant="sidebar|floating|inset"`，`collapsible="offcanvas|icon|none"`；8 个 `--sidebar*` 变量。
- **Chart（Recharts v3）**：`ChartContainer` 必设 `h-*`/`min-h-*`/`aspect-*` 供首帧测量；色值直写 `var(--chart-1)`（禁 `hsl(var(--chart-1))`）；加 `accessibilityLayer`。
- **Dialog / Sheet / Command**：`showCloseButton={false}` 隐藏关闭钮；Sheet 支持 `side="top|right|bottom|left"`；Command 基于 `cmdk`。
- **Theming**：7 种 baseColor（Neutral/Stone/Zinc/Mauve/Olive/Mist/Taupe），OKLCH 成对语义；`--radius` 默认 **`0.625rem`**（派生 `sm ×0.6` ~ `4xl ×2.6`）；暗黑须配 `@custom-variant dark (&:is(.dark *));`。

### 5.2 Wave 5 · Agent 08 & 09 新增 18 篇（shadcn/ui 累计 28 页 · 默认 Base UI 分支）
- **Button**：`variant="default|outline|ghost|destructive|secondary|link"`，`size="default|xs|sm|lg|icon|icon-xs|icon-sm|icon-lg"`；**禁 `<Button render={<a />} nativeButton={false} />`**（Base UI 强加 `role="button"` 覆盖语义），改用 `buttonVariants`+`<a>`；图标/`<Spinner />` 必加 `data-icon="inline-start|inline-end"`；Tailwind v4 需 `@layer base` 恢复 pointer 或 `init --pointer`。
- **Input / OTP / Select / Combobox**：`Input` 错误/禁用须同步给外层 `Field` 加 `data-invalid`/`data-disabled`；`InputOTP`（`input-otp`）错误态 `aria-invalid` 必挂各 `<InputOTPSlot>`；`Select` 默认 **`alignItemWithTrigger={true}`**（选中项盖住触发器，边缘对齐传 `false`）；`Combobox` 对象数组必传 `itemToStringValue`，分组必包 `ComboboxCollection`。
- **Calendar / Date Picker**：`Calendar`（`react-day-picker`）单元格 `--cell-size` 可配 `2.75rem`/`3rem`；**防 SSR 水合偏移**：`timeZone` 须在 `useEffect` 内调 `Intl.DateTimeFormat().resolvedOptions().timeZone` 探测；`Date Picker` 无独立根组件（`Popover`+`Calendar`+`date-fns`/`chrono-node`）。
- **Popover / Tooltip / Accordion / Tabs / Alert Dialog / Dropdown Menu / Hover Card / Skeleton**：`Tooltip` 根部必包 `<TooltipProvider>`，disabled 按钮须外包 `<span>`；`Tabs` `variant="line"` 挂 `TabsList`；`AlertDialog`（`size="default|sm"`）与 `DropdownMenu`（`Shortcut` 仅提示不绑热键）用 `render` 非 `asChild`；`HoverCard` `delay={100}`/`closeDelay={200}` 挂 Trigger；`Skeleton` 无内置 ARIA/`aria-busy` 说明。
- **路由异动（`/docs/components/sonner`）**：实抓正文已切为 **`# Toast`（Base UI Toast）**！CLI `add toast`，`<Toaster />` 挂 `app/layout.tsx`，API `toast.add({title,description,type,actionProps})` / `toast.close(id)` / `toast.promise`。
- **Dark Mode & RTL**：`/docs/dark-mode` 仅 5 框架分发页（Next/Vite/Astro/Remix/TanStack Start）；**RTL** `migrate rtl` + `add direction` + `components.json` `rtl: true`（仅 `base-nova`/`radix-nova` 支持自动转）；**`Calendar`/`Pagination`/`Sidebar` 须手动迁移**；**`tw-animate-css` 逻辑滑动类有 bug，须向 `PopoverContent`/`TooltipContent` 等 Portal 显式传 `dir="rtl"`**。

### 5.3 Wave 6 · 4 路子 Agent 新增 36 篇（shadcn/ui 累计 64 页 · 全组件库收官）
- **核心展示（Agent 07 · 9 篇）**：`Alert`（仅 `default|destructive`）· `AspectRatio`（`ratio` 必填）· `Avatar`（`AvatarBadge`/`AvatarGroup`/`size="default|sm|lg"`）· `Badge`（API 6 变体，图标加 `data-icon="inline-start|end"`）· `Breadcrumb`（路由用 `render`）· `ButtonGroup`（`role="group"`，与 `ToggleGroup` 区分动作 vs 状态）· `Card`（`--card-spacing`，头图置 `CardHeader` 前）· `Carousel`（Embla，RTL 同步 `opts={{ direction: dir }}` + 箭头 `rtl:rotate-180`）· `Checkbox`（成对写 `aria-invalid`+`data-invalid`）。
- **折叠/菜单/表单底座（Agent 08 · 9 篇）**：`Collapsible` · `ContextMenu`（RTL 推荐 `side="inline-end"`）· `Direction`（同时写 `<html dir="rtl">` + `<DirectionProvider direction="rtl">`）· `Empty` · `Field`（10 件套，`orientation="responsive"` 依赖 `@container/field-group`，`FieldError` 兼容 RHF 与 Zod/Valibot/ArkType）· **`InputGroup` 高危铁律：DOM 中 `InputGroupAddon` 必须永远置于 `InputGroupInput`/`Textarea` 之后**（第三方输入须手动加 `data-slot="input-group-control"`）· `Item`（文档 `variant="avatar"` 与 API 表不一致待核）· `Kbd`（纯展示无按键监听）· `Label`。
- **菜单栏/导航/分栏（Agent 09 · 9 篇）**：`Menubar`（15 子组件）· `NativeSelect` · `NavigationMenu`（Base UI 用 `render={<Link />}` 非 `asChild`）· `Pagination`（RTL 须补 `text?: string` 并保 `aria-label`）· `Progress` · `RadioGroup` · **`Resizable` 升至 `react-resizable-panels` v4（8 处破坏性重命名：`PanelGroup→Group`、`PanelResizeHandle→Separator`、`direction→orientation`、`defaultSize={50}→"50%"`、`onLayout→onLayoutChange`、`ref→panelRef`、`ImperativePanelHandle→PanelImperativeHandle`、`data-panel-group-direction→aria-orientation`）** · `ScrollArea`（横向须显式 `<ScrollBar orientation="horizontal" />`）· `Separator`。
- **滑块/开关/排版/Next 暗色（Agent 10 · 9 篇）**：`Slider`（值恒为数组）· `Spinner`（`lucide-react LoaderIcon` + `role="status"` + `aria-label="Loading"` + `size-4 animate-spin`）· `Switch` / `Textarea`（同步 `Field[data-disabled|data-invalid]`）· `Table` · `Toggle` · **`ToggleGroup`（2026-05-17 变更：默认 `spacing` 由 `0` 改为 `2`，连体项必须显式 `spacing={0}`）** · **`/docs/components/typography` 正文实为 `shadcn/typeset`**（非旧版字阶表）· **`Dark Mode Next.js`**（`next-themes`，`<html>` 必加 `suppressHydrationWarning` + `disableTransitionOnChange`）。

### 5.4 Wave 7 · shadcn/ui 全站收官 44 页（累计 108 页 · 存活页 100%，仅 `/docs/v0` 404）
- **CLI / Config / Toast / Skills / Tailwind v4（Agent 05 · 5 篇）**：`init|create`（`-y` 默认 true，`--base base|radix|aria`/`--preset`/`--rtl`/`--pointer`/`--monorepo`）· `add`（`-y` 默认 false）· `eject`（**不可逆**）· 5 大迁移（`migrate cn` 唯一无需 `components.json` / `icons` / `base-color` / `rtl` / `radix`）；`components.json`（`style: "default"` 弃用，v4 `tailwind.config` 留空）；`tailwind-v4`（`tw-animate-css` 替代 `tailwindcss-animate`，HSL→OKLCH，去 `forwardRef` 加 `data-slot`）；`shadcn-skills`（`pnpm dlx skills add shadcn/ui`）；`Toast` 口径：Base UI `toast.add` 与 2025-03 弃用文档并存须按 base 确认。
- **4 大表单集成与工程化（Agent 06 · 8 篇）**：统一转向 `<Field />` + Standard Schema（Zod/Valibot）——`Next Server Actions`（失败回传 `values`）· `RHF`（`useFieldArray` 用 `key={field.id}`，`errors={[fieldState.error]}`）· `TanStack Form`（无 resolver，绑 `onBlur`，`mode="array"`）· `Formisch`（别名 `FormischField`，`field.errors.map(m=>({message:m}))`）；跨库铁律：`Select`/`RadioGroup` `aria-invalid` 分别挂 `Trigger`/`Item`，Checkbox 组加 `data-slot="checkbox-group"`；`monorepo` 必须在 `apps/web` 执行 `add`。
- **Dark/RTL/安装与 Changelog（Agent 07 & 08 · 16 篇）**：Dark Vite（无防闪脚本不兼容 SSR）/ Astro（`is:inline` + `MutationObserver` 退化 `system`）/ Remix（`remix-themes` Cookie）；RTL `create --template <next|vite|start> --rtl` 双写 `dir="rtl"` + `DirectionProvider`；Gatsby 仅 Tailwind v3 遗产路径；TanStack Start 用 **`-t start`** 且禁用官方 CLI 自带 shadcn add-on；Changelog（2026-10 新增 `Trace`/`Code Block`/21 个 `AI Elements`，2026-08~09 `migrate cn`/私有 GitHub Registry/`@shadcn/react`）。
- **Registry Schema / 鉴权 / MCP / Figma（Agent 09 & 10 · 15 篇）**：`registry.json`（`include` 显式路径、全局唯一 `name`）· `registry-item.json`（12 种 `type`、`target` 占位符仅 `@components/@ui/@lib/@hooks/`，`tailwind` 弃用改 `cssVars.theme`）· Namespace 正则与 `${VAR:-default}`（Bearer/API Key/Query 三鉴权，私有 GitHub 不支持 GHE）· `Open in v0`（**不支持 `cssVars`/`css`/`envVars`/Header 鉴权**）· MCP 配置（Claude/Cursor 用 `mcpServers`，**VS Code 顶层键必为 `servers`**，**Codex 须手改 `config.toml`**）· Figma 12 套均为社区维护（4 Free + 8 Paid）。

---

## 六、React Aria 完整拖放体系

- **`DropZone`**：`getDropOperation`、`onDropEnter`、`onDropMove`、`onDropActivate`、`onDropExit`、`onDrop`、`isDisabled`。
- **5 个原生 CSS 状态选择器**：`[data-hovered]`、`[data-focused]`、`[data-focus-visible]`、`[data-drop-target]`、`[data-disabled]`。
- **`FileTrigger`** + **`Text slot="label"`**：标准无拖拽设备与读屏兜底。
- **完整 DnD 指南（实抓 37 KB `ra_dnd.txt`）**：支持文本/文件/目录拖拽、**列表内重排（Reordering）**、跨列表移动、多位置放置（on collection / on items / between items）、自定义拖拽柄/预览、`useDragAndDrop` 与 `DropIndicator`。
- **`GridList`（实抓 105 KB `.md`）**：条目内含输入框等交互元素时必设 **`pointerDragSource: 'handle'`** + `<Button slot="drag" />`；`escapeKeyBehavior` 默认 `'clearSelection'`（别改）；11 个 CSS 状态选择器：`[data-disabled/dragging/drop-target/empty/focus-visible/href/layout/orientation/pressed/selected/size]`。
- **`Tabs`（实抓 60 KB `.md`）**：`keyboardActivation`: `"automatic"`（默认）| `"manual"`；支持 `SelectionIndicator` 与链接式 Tab；7 个状态选择器：`[data-disabled/entering/exiting/focus-visible/hovered/orientation/selected]`。
- **`Disclosure`（实抓 24 KB `.md`）**：**`<Heading>` 与 `<Button slot="trigger">` 内严禁嵌套其他可交互子元素**（并排按钮放外层 `<div>`）；5 个状态选择器：`[data-disabled/expanded/focus-visible/hovered/pressed]`。

### 6.1 Wave 4 · Agent 05 & 06 新增 16 个无障碍组件核心契约（React Aria 累计 23 页）
- **Menu / Popover / Tooltip / Modal**：`SubmenuTrigger` `delay=200`、6 列 CSS `subgrid`（禁 `MenuItem` 内嵌交互元素）；Popover 默认 `offset=8, containerPadding=12`、`filter: drop-shadow` + `paint-order: stroke` 无缝箭头；Tooltip `max-width: 150px`、`translate3d(0,0,0)` 修 FF 缝隙（触屏不显，禁载关键信息）；Modal 遮罩用 `--page-width`/`--page-height`、弹窗用 **`sticky` + `--visual-viewport-height`** 防移动端裁切。
- **ComboBox / ListBox / Button / ToggleButton**：ComboBox 双受控陷阱 + 锁定 `width: var(--trigger-width)`；ListBox `sticky` Header 配 `scroll-padding: 24px`（禁内嵌交互子元素）；**Pending `Button` 内 `ProgressBar` 必须用 `opacity: 0`（禁 `visibility: hidden` / `display: none`，防移出无障碍树！）**；ToggleButton 纯图标 `:has(> span > svg:only-child)` 自动成圆 + `forced-color-adjust: none`。
- **Table / Tree / DatePicker / Calendar**：Table `ResizableTableContainer`/`ColumnResizer`（`px/%/fr`，默认 `1fr`），客户端路由用 `onAction` 替代 `href`；Tree `onMove` 支持跨父级、`--tree-item-level` 对齐分隔线、含输入框用 **`keyboardNavigationBehavior="tab"`**；DatePicker 提交 ISO 8601；Calendar `@container` 等比 7 列 + 支持 4-5-4 历法。
- **Slider / Switch / ColorPicker / NumberField**：Slider `onChange` 实时 / `onChangeEnd` 松手；Switch `.handle` 按压 `scale: 1.2 1` 翻转 `transform-origin`；ColorPicker 无固定 DOM，`parseColor` → `Color` 实例；NumberField `Intl.NumberFormat` + `commitBehavior: 'snap'|'validate'` + `Group::after` 统一外环防双线冲突。

### 6.2 Wave 5 · Agent 06 & 07 新增 18 篇（React Aria 累计 41 页）
- **通用铁律**：`render` prop 须单根透传 `props` 与 `ref`；弃用 `onClick` 统一 `onPress`；`validate` 仅 `validationBehavior="native"` 提交时触发（实时用 `isInvalid`）；高对比度用 `forced-color-adjust: none` + `Highlight`/`HighlightText`/`Mark`/`GrayText`。
- **导航与表单（Agent 06 · 9 篇）**：`Breadcrumbs` 禁用写 `&:not([data-current])`、当前页省 `href`；`Checkbox` / `RadioGroup` 按钮必设 `position: relative` 定位 HiddenInput（`CheckboxGroup` 文档混入 Spectrum Props 勿盲用；`isIndeterminate` 仅表现层）；`ToggleButtonGroup` `-1px` 拼接边框必分 `z-index`（disabled `0`/默认 `1`/selected|focus-visible `2`），按压仅缩 `> span`；**`TagGroup` 因 `w3c/html-aria#473` 固定 `<div>` 禁渲染 `<a>`**（客户端路由改 `onAction`），`selectedKeys` 可能为 `'all'`；`SearchField` 必隐 `::-webkit-search-cancel-button`；`TextField` 多行换 `<TextArea />`、焦点环绑 `[data-focused]`；`Link` 无 `href` 渲染 `<span role="link">`。
- **日期/颜色/进度（Agent 07 · 9 篇）**：`@internationalized/date` `<I18nProvider>` 仅改显示历法，`onChange` 返回同历法对象；`DateRangePicker` 用 `startName`/`endName`（正文误写 `name`），内嵌 `DateInput` 去边框防双聚焦环；`RangeCalendar` 示例用 `visibleDuration` 而 API 表写 `visibleMonths`，聚焦环提 `z-index:2`；`DateField` / `TimeField` 必设 `tabular-nums`、`caret-color: transparent`、`white-space: nowrap`（`isDateUnavailable` 为单参！）；**颜色 4 篇文档末尾 `Color` 类型误碰撞为图标组件**——`ColorArea` 设 `flex-shrink:0` 并在禁用态覆写内联背景；`ColorSlider` 垫 `repeating-conic-gradient` 棋盘格；`ColorWheel` 仅支持 HSL/HSB（必填 `outerRadius`/`innerRadius`）；`ColorSwatchPicker` 跨空间等价色视为重复，禁用用 `opacity:0.2`；`ProgressBar` 不确定态靠 **`&:not([aria-valuenow])`** 区分，必配 `prefers-reduced-motion` 与 `forced-colors`。

### 6.3 Wave 8 · 3 路子 Agent 新增 18 篇（React Aria 累计 59 篇）
- **核心容器与工具栏（Agent 07 · 5 篇）**：`DisclosureGroup`（`allowsMultipleExpanded`/`expandedKeys`）· `Form`（默认 `validationBehavior='native'`，React 19 用 `action(FormData)`，`validationErrors` 按 `name` 映射，描述加 `contain: inline-size`）· `Separator`（方向用 **`[aria-orientation='vertical']`** 而非 `data-orientation`）· `Meter`（非进度，高阈值勿仅靠色）· `Toolbar`（方向用 **`[data-orientation]`**，子 `Group` 须 `display: contents`）。
- **进阶集合与拖放/虚拟化（Agent 08 · 8 篇）**：`Autocomplete`（默认 virtual focus，后端搜索禁传 `filter`，`@mention` 选中后须 `flushSync` 再 `setSelectionRange`）· `ColorField`（单传 `colorSpace` 无效须配 `channel`）· `ColorSwatch`（透明色叠棋盘格）· `Toast`（`UNSTABLE_*`、`F6`/`Shift+F6`、`timeout≥5000ms`、禁放关键信息自动关）· `DropZone`（拒收须返回 `'cancel'`）· `FileTrigger`（`FileList|null` 非数组）· `DnD`（`onDrop` 覆盖 `onInsert`/`onItemDrop`，树跨级用 `onMove`，输入框项设 `pointerDragSource: 'handle'`）· **`Virtualizer`**（绝对定位，**flex/grid 失效**，`ListLayout` 支持 `anchorTo:'end'` 贴底流式）。
- **基础设施与样式插件（Agent 09 · 5 篇）**：`Group` · `VisuallyHidden`（**必有 `position: relative|absolute` 祖先**防滚动条）· `I18nProvider` · `FocusScope`（`restoreFocus` 支持函数兜底 `defaultTarget ?? fallbackRef.current`）· **`Styling`**（52 项 `data-*`↔Tailwind 插件映射，`v4` 用 `2.x`+`@plugin`；`data-entering` 仅存一帧，`transition` 须放默认态）。

---

## 七、Paper Shaders · Vanilla Tilt · Sandpack

- **Paper Shaders (`@paper-design/shaders-react`)**：3 大类共 26+ 零依赖着色器：
  - Image Filters：`paper texture` / `fluted glass` / `water` / `image dithering` / `halftone dots` / `halftone cmyk` / `lens distortion`
  - Logo Animations：`heatmap` / `liquid metal` / `gem smoke`
  - Effects：`mesh gradient` / `static mesh gradient` / `static radial gradient` / `dithering` / `grain gradient` / `dot orbit` / `dot grid` / `warp` / `spiral` / `swirl` / `waves` / `neuro noise` / `perlin` / `simplex noise` / `voronoi` / `pulsing border` / `metaballs` / `color panels` / `smoke ring` / `god rays`
- **Vanilla Tilt (`~8.5 KB min`)**：默认 `max: 35`、`perspective: 1000`、`scale: 1`、`speed: 300`、`easing: "cubic-bezier(.03,.98,.52,.99)"`、`glare: false`、`max-glare: 1`、`reset: true`、`reset-to-start: true`、`gyroscope: true`；视差 `preserve-3d + translateZ(20px)`；事件 `tiltChange`；卸载调 `.destroy()`。
- **Sandpack (`@codesandbox/sandpack-react`)**：
  - **零运行时无样式导入**：`@codesandbox/sandpack-react/unstyled`（彻底去除 Stitches）。
  - **关键 `options`**：`layout: "preview"|"tests"|"console"` · `showNavigator` · `showTabs/closableTabs` · `editorHeight`（默认 `300px`，推荐固定防 CLS）· `editorWidthPercentage`（默认 `50`）· **`initMode`: `"immediate"|"lazy"(默认)|"user-visible"`**（离开视口销毁释内存，配 `initModeObserverOptions: { rootMargin: "1000px 0px" }`）· **`recompileMode`: `"delayed"`（默认 `500ms`）|`immediate`** · `resizablePanels(默认 true，仅预设自带)` · `rtl` · `options.classes`（映射 `sp-*` 类名）。
  - **6 大 Hooks（须在 `<SandpackProvider>` 内）**：`useSandpack()`（含 `dispatch/listen` 与 `closeFile/deleteFile/openFile/resetAllFiles/resetFile/setActiveFile/updateFile/updateCurrentFile`）· `useSandpackNavigation()` · `useActiveCode()` · `useSandpackConsole()` · `useSandpackClient()`（监听 `resize`）· `useSandpackTheme()` / `useTranspiledCode()`。

---

## 八、Apple HIG 官方 DocC 实抓（83 页全量合并）

> 已直抓并全量合并 12 份 Apple 官方 DocC JSON（均 HTTP 200）：`layout.json`、`materials.json`、`color.json`（182 KB，2025-12-16）、`typography.json`（281 KB，2025-12-16）、`motion.json`（31 KB，2025-09-09）、`tab-bars.json`（53 KB，2026-06-08）、`toolbars.json`（73 KB，2025-12-16）、`sidebars.json`（39 KB，2026-06-08）、`buttons.json`（70 KB，2025-12-16）、`sheets.json`（57 KB，2026-03-24）、`search-fields.json`（47 KB，2026-06-08）、`accessibility.json`（85 KB，2025-06-09）。完整逐页笔记见 `outputs/design-harvest/notes/apple-*.md`。

### 8.1 材质与布局基础（`materials.json` / `layout.json`）
- **Liquid Glass 双变体精确法则**：
  - **`regular`**：模糊并调节底色亮度，用于文字多或需保可读性的组件（Alert / Sidebar / Popover）；
  - **`clear`**：高度通透，仅用于压在摄影/视频媒体之上；**若底层媒体偏亮，必须叠加 `35%` 黑色暗化层（dimming layer）！**
  - **层级红线**：仅用于浮在内容层之上的功能控件层；内容层内改用 **4 档标准材质**（`ultra-thin` / `thin` / `regular` / `thick`）与 vibrant 色彩（**避免在 `ultra-thin`/`thin` 上用 `quaternary` 标签**）。
- **Background Extension Effect**：全屏背景图被侧栏/检查器遮挡关键主体时，把边缘镜像翻转并模糊延伸到侧栏下方（`backgroundExtensionEffect()`）。
- **各平台硬核布局数字**：
  - **tvOS**：主内容上下边距 **60pt**、左右边距 **80pt**（防过扫裁切）；
  - **visionOS**：按钮中心间距 **≥60pt**（防悬停放大互相遮挡）；
  - **watchOS**：同行最多 **3 个图标按钮**或 **2 个文字按钮**；
  - **Size Classes**：只看可用空间（`compact` / `regular`），**别用设备名或横竖屏判断布局**；
  - **Dynamic Type**：大字号下并排视图需改垂直堆叠，单行列表需自动增高防截断。

### 8.2 色彩规范与系统色精确 RGB（`color.json`）
- **四象限适配铁律**：自定义颜色必配 **Light / Dark + 各自 Increased Contrast**；**即使 App 锁定单外观模式，仍须供亮暗双色**以支持 Liquid Glass 自适应。
- **语义唯一 & 禁硬编码**：禁同一颜色表达不同含义；禁拿 `separator` 当文字色或 `secondaryLabel` 当背景色；禁仅靠颜色传递状态（须配标签/形状，兼顾文化差异如 Stocks 英文涨绿、中文涨红）；RGB 仅作设计参考，运行时须用语义 API。
- **Liquid Glass 色彩法则**：默认无固有色，吸收正下方内容层颜色；小控件（Toolbar/Tab bar）随底色自动亮暗切换且符号/文字默认**单色**；大控件（Sidebar）自动更不透明。**主动作强调色加在背景而非符号/文字上，严禁给多个控件背景同时上色**。列表顶部等**静息态**必保清晰可读。
- **色彩空间**：sRGB 默认；广色域用 **Display P3（每通道 16-bit PNG）**，按需在 Asset Catalog 备 sRGB 变体防渐变裁切；True Tone 可用 `UIWhitePointAdaptivityStyle` 调节。
- **平台动态色体系**：
  - iOS/iPadOS 两套三级背景：`systemBackground` / `secondarySystemBackground` / `tertiarySystemBackground` 与 `systemGroupedBackground` / `secondarySystemGroupedBackground` / `tertiarySystemGroupedBackground`；前景 8 色：`label` / `secondaryLabel` / `tertiaryLabel` / `quaternaryLabel` / `placeholderText` / `separator` / `opaqueSeparator` / `link`。
  - macOS：35 个动态语义色（`controlAccentColor`、`selectedContentBackgroundColor`、`unemphasizedSelectedContentBackgroundColor`、`alternatingContentBackgroundColors`、`keyboardFocusIndicatorColor`、`underPageBackgroundColor` 等）；用户将系统 Accent Color 改为单色后会覆盖 App 强调色（唯一例外是显式指定固定色的侧栏图标）。
  - tvOS：禁仅靠颜色示焦（须配缩放与动画）；visionOS：优先把彩色用在粗体字/大面积，暗处沉浸环境禁高亮度闪烁/移动物体；watchOS：长驻页禁铺满全屏背景色，复杂功能兼容 Tinted 单色模式。

| 系统色 | SwiftUI API | Light | Dark | IC Light | IC Dark |
|---|---|---|---|---|---|
| Red | `Color.red` | `255,56,60` | `255,66,69` | `233,21,45` | `255,97,101` |
| Orange | `Color.orange` | `255,141,40` | `255,146,48` | `197,83,0` | `255,160,86` |
| Yellow | `Color.yellow` | `255,204,0` | `255,214,0` | `161,106,0` | `254,223,67` |
| Green | `Color.green` | `52,199,89` | `48,209,88` | `0,137,50` | `74,217,104` |
| Mint | `Color.mint` | `0,200,179` | `0,218,195` | `0,133,117` | `84,223,203` |
| Teal | `Color.teal` | `0,195,208` | `0,210,224` | `0,129,152` | `59,221,236` |
| Cyan | `Color.cyan` | `0,192,232` | `60,211,254` | `0,126,174` | `109,217,255` |
| Blue | `Color.blue` | `0,136,255` | `0,145,255` | `30,110,244` | `92,184,255` |
| Indigo | `Color.indigo` | `97,85,245` | `109,124,255` | `86,74,222` | `167,170,255` |
| Purple | `Color.purple` | `203,48,224` | `219,52,242` | `176,47,194` | `234,141,255` |
| Pink | `Color.pink` | `255,45,85` | `255,55,95` | `231,18,77` | `255,138,196` |
| Brown | `Color.brown` | `172,127,94` | `183,138,102` | `149,109,81` | `219,166,121` |

> `visionOS` 系统色直接使用 Default (dark) 值。iOS/iPadOS 6 档灰阶（`systemGray`..`systemGray6`，SwiftUI `Color.gray` = `systemGray`）：
> - `systemGray`: Light `142,142,147` / Dark `142,142,147` / IC Light `108,108,112` / IC Dark `174,174,178`
> - `systemGray2`: Light `174,174,178` / Dark `99,99,102` / IC Light `142,142,147` / IC Dark `124,124,128`
> - `systemGray3`: Light `199,199,204` / Dark `72,72,74` / IC Light `174,174,178` / IC Dark `84,84,86`
> - `systemGray4`: Light `209,209,214` / Dark `58,58,60` / IC Light `188,188,192` / IC Dark `68,68,70`
> - `systemGray5`: Light `229,229,234` / Dark `44,44,46` / IC Light `216,216,220` / IC Dark `54,54,56`
> - `systemGray6`: Light `242,242,247` / Dark `28,28,30` / IC Light `235,235,240` / IC Dark `36,36,38`

### 8.3 排版、Dynamic Type 与 Tracking 曲线（`typography.json`）
- **跨平台默认 / 最小字号硬指标**：iOS/iPadOS **`17pt` / `11pt`**（SF Pro / NY，12 档 Dynamic Type）；macOS **`13pt` / `10pt`**（**不支持 Dynamic Type**，用 `NSFont` 控件动态变体）；tvOS **`29pt` / `23pt`**；visionOS **`17pt` / `12pt`**（新增 Extra Large Title 1/2，body/title 更粗）；watchOS **`16pt` / `12pt`**（SF Compact，复杂功能用 SF Compact Rounded，9 档）。
- **核心铁律**：优先 Regular/Medium/Semibold/Bold，**禁小字号用 Ultralight / Thin / Light**；**≥ 3 行文字严禁使用 `tight leading`**（`Font.leading(_:)`）；勿打包嵌入系统字体（用 `Font.Design.default` / `.serif`）；visionOS 优先 **2D 文字**、无背景字靠加粗而非投影、3D 锚点文字必开 **billboarding**（绕 Y 轴朝向用户）。
- **iOS/iPadOS Dynamic Type 核心档（`字号/行距 pt`，含 2025-12 新增 Emphasized weight）**：

| Style | 默认 Weight | xSmall | **Large（默认）** | xxxLarge | AX5（最大） | Emphasized |
|---|---|---|---|---|---|---|
| Large Title | Regular | 31/38 | **34/41** | 40/48 | 60/70 | Bold |
| Title 1 | Regular | 25/31 | **28/34** | 34/41 | 58/68 | Bold |
| Title 2 | Regular | 19/24 | **22/28** | 28/34 | 56/66 | Bold |
| Title 3 | Regular | 17/22 | **20/25** | 26/32 | 55/65 | Semibold |
| Headline | Semibold | 14/19 | **17/22** | 23/29 | 53/62 | Semibold |
| Body | Regular | 14/19 | **17/22** | 23/29 | 53/62 | Semibold |
| Callout | Regular | 13/18 | **16/21** | 22/28 | 51/60 | Semibold |
| Subhead | Regular | 12/16 | **15/20** | 21/28 | 49/58 | Semibold |
| Footnote | Regular | 12/16 | **13/18** | 19/24 | 44/52 | Semibold |
| Caption 1 | Regular | 11/13 | **12/16** | 18/23 | 43/51 | Semibold |
| Caption 2 | Regular | 11/13 | **11/13** | 17/22 | 40/48 | Semibold |

- **macOS / tvOS / watchOS 速查**：macOS Large Title `26/32` · Title 1 `22/26` · Title 2 `17/22` · Title 3 `15/20` · Headline `13/16` (Bold/Heavy) · Body `13/16` · Callout `12/15` · Subheadline `11/14` · Footnote/Caption1/Caption2 `10/13`；tvOS Title 1 `76/96` · Title 2 `57/66` · Title 3 `48/56` · Headline `38/46` (Medium) · Subtitle 1 `38/46` (Regular) · Callout `31/38` · Body `29/36` · Caption 1 `25/32` · Caption 2 `23/30`；watchOS Body `15/17.5`(38mm) / `16/18.5`(40–42mm) / `17/19.5`(44–49mm) / `23/25.5`(AX3)。
- **字距 Tracking 拐点（`1/1000 em` / `pt`）**：SF Pro 在 `6pt` `+41/+0.24` → `12pt` `0` → **`17pt` 达负峰 `-26/-0.43`** → `20pt` `-23/-0.45` → `24pt` 转正 `+3/+0.07` → `28–30pt` `+14/+0.38..0.40` → `34pt` `+12/+0.40` → `48pt` `+8/+0.35` → `72pt` `+2/+0.14` → **`80–96pt` 归零**；SF Pro Rounded `6pt` `+87/+0.51` → `17pt` `+22/+0.37` → `34pt` `+12/+0.38` → `80–96pt` `0`；New York `6pt` `+40/+0.23` → `15pt` `0` → `16pt` `-2/-0.03` → `34pt` `-14/-0.45` → `72pt` `-16/-1.09` → `260pt` **`-18/-4.57`**；SF Compact `6pt` `+50/+0.29` → `16pt` `0` → `20pt` `0` → `48pt` `-20/-0.96` → `96pt` `-28/-2.62`。

### 8.4 动效与防晕动铁律（`motion.json`）
- **Liquid Glass 按输入差异化**：直接触控反馈更显著，触控板等间接输入自动收敛更克制。
- **5 条反馈纪律**：符合手势物理方向（禁「顶部展开、侧滑关闭」）；简短精准；**高频交互禁堆自定义动画**；**必须可随时打断/取消**（禁锁 UI 等动画结束）；非唯一信息通道（必配 haptics / audio / 静态兜底）。游戏默认稳定 **30–60 fps**，可提供外接电源性能档。
- **watchOS**：WatchKit 动画自带内置起止 easing，无法关闭或改曲线。
- **visionOS 防晕动 6 铁律**：禁周边视野剧烈运动（必要时对齐环境亮度）；大物体移动须调高半透或降对比度；无关位移改用**淡出→移动→淡入**；**禁旋转整个虚拟世界**（改淡出后瞬时转向）；提供静止参照系；**严禁持续振荡，尤其避开 `0.2 Hz`（每 5 秒一周期）**！

### 8.5 导航三件套（`tab-bars.json` / `toolbars.json` / `sidebars.json`）
- **Tab bars**：
  - **仅作顶级导航，禁放动作命令**；仅 modal 覆盖时可隐藏；**禁禁用/隐藏空分区标签**（应在内容区说明为空原因）；标签尽量**单词**，图标优先 filled SF Symbols（compact 上下排 / regular 并排）；Badge（红椭圆白字数字或 `!`）克制使用；防 Overflow（More 标签降低触达）。
  - iOS：底部悬浮 Liquid Glass；滚动可**最小化到当前标签**并将 MiniPlayer 等附加条内联同行（`TabBarMinimizeBehavior` / `TabViewBottomAccessoryPlacement`）。
  - iPadOS：顶部显示；`sidebarAdaptable` 支持一键转侧栏，可自定义时**默认列表 ≤ 5 项**（`TabViewCustomization`）；纯侧栏用 `NavigationSplitView`。
  - **tvOS 硬锁定：高度 `68pt`、顶距 `46pt`（均不可改）**；分屏视图下固定顶部；Menu 键焦点必回标签栏；直播顺序固定 `Live → Cloud DVR/recorded → Other`。
  - visionOS：左侧垂直悬浮、注视展开；tab 内嵌侧栏时**严禁侧栏选中项切换外层 tab**。watchOS 不支持。
- **Toolbars**：
  - 窗口标题 **≤ 15 字符**且**禁填 App 名称**（单窗口语境自明时可留空）；Back/Close 必用标准图标而非文字；SF Symbols **禁加圆形描边边框**（分组已是容器）。
  - **唯一 `.prominent` 主动作**：每条工具栏最多 **1 个**（如 Done/Submit），且必置**尾侧（trailing）**。
  - **三区锚点**：Leading（返回/侧栏开关/标题/文档菜单，**不可自定义**）/ Center（常用控件，**允许自定义且窄屏先折叠溢出**）/ Trailing（常驻关键项/检视器/搜索/More/主动作，**全尺寸可见**）。分组上限 **≤ 3 组**。
  - **文字按钮与图标按钮严禁混进同一紧凑组**（防误读成图文单一按钮；用独立分组或 `fixedSpace` 隔离）。
  - 减少自定义背景/着色（区分滚动内容用 `ScrollEdgeEffectStyle`）；**自定义控件必与栏体同心圆角**。
  - macOS / iPadOS 自动溢出，**禁手动再加溢出菜单**；**macOS 每个工具栏动作必在顶部 Menu Bar 有对应命令**；iOS 支持 `prefersLargeTitles` 滚收回弹；visionOS 位于底边用 variable blur、**禁垂直工具栏**、**禁缩小窗口低于工具栏宽度**、**禁底栏 pull-down menu**；watchOS 可置四角或滚动视图顶部（`primaryAction` 默认隐藏上滑显现）。
- **Sidebars**：
  - 首侧 Liquid Glass 浮层，富视觉内容必延伸到侧栏下方（横向滚动或 `backgroundExtensionEffect()`）。
  - **层级上限 ≤ 2 层**（超 2 层升级为三栏 Split View）；允许用户自定义顺序与显隐，但**默认不隐藏**。
  - 图标尊重系统/App 强调色（固定色极度克制，如 Mail VIP 黄色）；macOS 行高/字号/图标随 `small / medium / large` 全局设置联动，可随窗缩放自动折叠，**严禁在侧栏底部放关键信息或操作**（易被窗口移出屏幕遮挡）。
  - iOS/iPadOS：`sidebarAdaptable`（可与 Tab bar 互转）vs `NavigationSplitView` / `UISplitViewController`（纯侧栏）；非 SwiftUI 用 `UICollectionLayoutListConfiguration.Appearance.sidebar`。

### 8.6 交互控件与弹层（`buttons.json` / `sheets.json` / `search-fields.json`）
- **Buttons**：
  - 热区底线：**通用 `≥ 44×44 pt`**，**visionOS `≥ 60×60 pt`**；自定义按钮必有 Press 态。
  - 每视图仅 **1–2 个** prominent 按钮；**用样式而非尺寸区分首选选项**（同组保持等大）；4 角色：`Normal` / `Primary`（响应 Return 并可关闭临时视图）/ `Cancel` / `Destructive`；**安全红线：绝不把 `Primary` 赋给破坏性操作**！
  - iOS/iPadOS 延迟操作在按钮内嵌 activity indicator 并可切文案（隐藏图标）。
  - macOS：`flexiblePush`（仅多行/高图标）、打开新视图的标题加尾省略号 `…`、支持触控板 spring loading；`smallSquare` 纯图标贴近所属视图且禁放工具栏；Help 按钮每窗 **≤ 1 个**、禁放工具栏、有 OK/Cancel 时放底角对侧且垂直对齐；Image button 图像距边缘留 **`~10 px` padding** 且禁默认边框 `isBordered`。
  - visionOS：3 形状（纯图标 `circle`、纯文字 `roundedRectangle`/`capsule`、图文 `capsule`）；**5 档尺寸**：Mini `28pt`(仅圆) / Small `32pt` / Regular `44pt` / Large `52pt` / Extra large `64pt`(仅圆)；**中心距 ≥ `60pt`**，尺寸 **≥ `60pt` 加 `4pt` padding**；**不支持自定义 hover**；玻璃上用 `.thin` 材质；**禁自定义白底黑字/黑图标**（系统保留给 toggled 态）；竖排 `roundedRectangle`、横排 `capsule`。watchOS 行内全 `capsule`，主操作优先全宽，同排/竖排等高。
- **Sheets**：
  - macOS/tvOS/visionOS/watchOS 恒模态；iOS/iPadOS 可模态或非模态（如 Notes 格式条）。复杂流程换 `fullScreen` / 新窗口 / Full Space。
  - **主界面同时只允许 1 个 Sheet（严禁 Sheet 套 Sheet）**；须先关旧开新。
  - **按钮配对铁律（2026-03-24）**：有 `Done` 必配 `Cancel` 或 `Back`（**禁孤立 Done**）；**严禁 `Cancel` + `Done` + `Back` 三键同屏**。多步流：首步 `Cancel + 未激活 Done` → 中间步 `Back + 未激活 Done` → 尾步 `Back + 激活 Done`。
  - iOS/iPadOS：`detents` 默认 `large`，加 `medium` 支持渐进披露（仅设 `medium` 禁全高）；可调高必带 **Grabber**（兼顾 VoiceOver）；支持下拉关闭（未保存更改须弹 Action Sheet 确认）；iPadOS 优先 `pageSheet` / `formSheet`。
  - macOS：允许不关 Sheet 切换同 App 其他窗口；反复输入看结果改用 Panel。visionOS：**禁从窗口底边滑出**（居中浮现）。watchOS：禁作层级导航，勿在左上放看似页面标题或 Back 的词。
- **Search fields**：
  - 即打即搜 + 历史/预测建议 + 相关性置顶分类；**Scope Bar 默认先给更宽范围（broader scope）**让用户收窄；**Tokens** 封装筛选条件并配建议提示可发现性。
  - iOS 三位置：① **Tab bar**（Standard tab 进探索落地页 vs Button appearance 点开立即聚焦弹键盘、退出直回原 tab）；② **Toolbar**（优先放底栏如 Settings/Mail/Notes；无底栏或底部有核心内容如 Wallet 才放顶栏）；③ **Inline**（明确仅过滤单一列表，吸顶可区分全局搜索）。
  - iPadOS / macOS：常用放工具栏尾侧；过滤侧栏放 Sidebar 顶部；独立探索搜索区进入可自动聚焦，但 **iPad 仅连接虚拟键盘时禁自动聚焦（防遮挡半屏）**；iPad 缩至 compact 时重排至内容列表正上方。tvOS 全屏键盘必给热门/历史建议；watchOS 点击全屏输入。

### 8.7 无障碍与 Reduce Motion 全量指标（`accessibility.json`）
- **三属性 & 审计**：Intuitive / Perceivable / Adaptable；工具 Accessibility Inspector；披露 Accessibility Nutrition Labels。
- **文字放大与对比度（WCAG AA / APCA）**：支持放大 **`≥ 200%`**（watchOS **`≥ 140%`**）；**`≤ 17pt` 最小对比度 `4.5:1`**、**`≥ 18pt`（`18 pts`）`3:1`**、**所有 Bold `3:1`**（默认达不到则 Increase Contrast 开启时必达，亮暗双模式均须验）。禁仅用红-绿 / 蓝-橙纯色区分状态。
- **听觉**：关键音频配 Captions / Subtitles / Audio descriptions / Transcripts + Haptics（iOS 支持 Music Haptics / Audio graphs）+ 屏外视觉方向提示。
- **跨平台控件默认 / 最小尺寸**：iOS/iPadOS **`44×44` / `28×28 pt`** · macOS **`28×28` / `20×20 pt`** · tvOS **`66×66` / `56×56 pt`** · visionOS **`60×60` / `28×28 pt`** · watchOS **`44×44` / `28×28 pt`**。
- **控件间距硬指标**：**有边框（bezel）留约 `12 pt`**；**无边框可见边缘留约 `24 pt`**。所有核心手势（如侧滑删除/关闭）必提供屏幕按钮替代入口。
- **言语与认知**：支持 Full Keyboard Access（禁覆盖系统快捷键）、Switch Control、Voice Control、Siri & Shortcuts；**最小化倒计时自动关闭元素**；禁无控制自动播放音视频（`isVideoAutoplayEnabled`）；响应 **Dim Flashing Lights**。
- **Reduce Motion 5 条精确替换法则**：① 收紧弹簧减少回弹；② 直接跟随手势；③ **禁 Z 轴深度动画**；④ **把 X/Y/Z 位移转场改为 Fade**；⑤ **禁 blur 进出场动画**。
- **Assistive Access**：精简非核心流程、拆成一屏一交互、**不可逆操作必须二次确认**。
- **visionOS 舒适度**：优先横向布局防伤颈椎、**严禁 head-anchored（锚定头部）**、降低边缘动画速度强度、减少大幅重复手势。

### 8.8 Dark Mode / Alerts / Menus / Popovers & tvOS 栅格全表（Wave 2）
- **tvOS 2–9 栏官方栅格（`layout.json`，横向 `40pt` / 最小纵向 `100pt`）**：2 栏 `860pt` · 3 栏 `560pt` · 4 栏 `410pt` · 5 栏 `320pt` · 6 栏 `260pt` · 7 栏 `217pt` · 8 栏 `184pt` · 9 栏 `160pt`。
- **Dark Mode（`dark-mode.json`）**：禁自建 App 内独立深浅开关（跟随系统含 Auto）；自定义色力争 **`7:1`** 对比度；白底内容图适度压暗；iOS **`base`（暗退）vs `elevated`（亮进）** 双层背景；macOS Desktop Tinting 仅在中性无色状态留微量透明；visionOS / watchOS 无独立 Dark Mode。
- **Alerts（`alerts.json`）**：禁纯通知型 / 启动即弹 / 常见可撤销操作弹确认；标题 ≤ 2 行说清原因（禁只写 Error）；**最多 3 按钮**，除非纯信息提示**严禁用 `OK` 当默认确认键**（避开 `Yes/No`）；默认放尾侧/顶部，`Cancel` 放首侧/底部；**禁把 `Cancel` 设为默认**；`Esc`/`Cmd+.` 取消；**visionOS Alert `accessoryView` 最大高 `154pt`、圆角 `16pt`**。
- **Menus（`menus.json`）**：**同组图标要么全有要么全无**；即使全子项禁用仍须保持菜单可打开；**子菜单深度 ≤ 1 层**、超 ~5 项拆菜单、禁缩进伪造层级；iOS/iPadOS 三档（`small` 顶 4 纯图标 / `medium` 顶 3 图文 / `large` 全列表）；visionOS 重叠 3D 用 `.subtle` breakthrough。
- **Popovers（`popovers.json`）**：**同时只允许 1 个（禁嵌套 Popover）**；其上禁盖除 Alert 外任何视图；**非模态自动关闭必默认保存**；**iOS/iPadOS Compact 视图禁显示 Popover（改 Sheet）**；macOS 可拖拽分离。

### 8.9 Wave 3 子 Agent 新增 16 篇组件与交互硬核规范（Apple HIG 累计 32 页）
- **Segmented controls**（禁 watchOS）：≥2 段等宽，宽界面 ≤5–7 段 / iPhone ≤5 段；禁混用文图或动作/选中态；tvOS 禁紧邻可聚焦元素（移焦即选中）。
- **Toggles**：iOS/iPadOS `switch` 仅限列表行内；macOS switch/checkbox/radio 禁放工具栏/状态栏；checkbox 支持 `allowsMixedState` 三态；radio 2–5 项（>5 改 pop-up）。
- **Lists & tables**：iOS/visionOS 禁混 info button 与 `disclosureIndicator`、禁 trailing 同时放字母索引与行尾控件；macOS 层级改 Outline view；tvOS 禁邻图自加圆角遮罩。
- **Context menus**（禁 watchOS）：所有命令必在主界面可达；子菜单 ≤1 层、分隔符约 ≤3 组；隐藏不可用项而非置灰（macOS Cut/Copy/Paste 例外）；禁显快捷键；破坏性放末尾。
- **Split views**：iOS 仅 regular 环境（禁 compact）；macOS 优先 `1 pt thin` 分隔线设 min/max；tvOS 1/3:2/3 或 1/2:1/2 单总标题。
- **Windows**（禁 iOS/tvOS/watchOS）：macOS Main(每应用 1)/Key(全屏 1)/Inactive(无材质)；**visionOS 默认窗口 `1280×720 pt`（距前约 `2 m` / 表观宽约 `3 m`）**，额外 ornament 最多 1 个且禁与工具栏同边。
- **SF Symbols 7/6**：4 渲染模式 + SF7 线性 Gradient；Variable color 仅按 `0%–100%` 表变化禁表景深；9 字重 × 3 缩放 = `27` 组合（默认 `medium`）；SF6 `Wiggle`/`Breathe`/`Rotate` + SF7 `Draw On/Off`；禁作 App Icon/Logo/商标。
- **Progress indicators**：节奏**禁前 `5 s` 到 `90%`、后 `5 min` 走 `10%`**；禁圆形 spinner 与进度条互切；macOS spinner 禁加标签；避 `loading`/`authenticating` 空洞文案。
- **Sliders / Steppers / Pickers**：Slider 水平 L→R / 垂直 B→T（macOS 圆形循环 `0°–360°`/4 圈=`1440°`）；Stepper 必紧邻显示字段（macOS `Shift` 10×）；DatePicker 分钟间隔整除 `60`，`Countdown timer` 上限 **`23:59`** 禁 Inline/Compact。
- **Text fields / views**：placeholder 非唯一标签；数值走 locale formatter；错误码/序列号/IP 必可选中复制；iOS trailing 配 Clear。
- **Scroll views（2026-06）**：禁同向嵌套；分页配 Page control 禁同轴滚动条；Liquid Glass 边缘效果优先 `.automatic`（每视图 1 个）；**Look to Scroll（2026-03）**默认关需显式 `ScrollInputKind.look`，禁用于密集控件列表且开启前去视差。
- **Pull-down / Pop-up buttons**（禁 tvOS/watchOS）：Pull-down 做动作（≥3 项，1–2 项改按钮/toggle）；Pop-up 做扁平互斥单选且必有默认选中项。

### 8.10 Wave 4 · 4 路子 Agent 新增 33 篇（Apple HIG 累计 65 页 · 含 2026-10-28 最新 Mac 触控）
- **导航与架构（Agent 01 · 9 篇）**：Tab views（macOS ≤6）；Page controls（≤~10 点、9 点溢出=中 5 原大 + 2/8 半大 + 1/9 四分之一）；Path controls（禁放工具栏）；**The menu bar 高 `24 pt`**（`App→File→Edit→Format→View→App-specific→Window→Help`，`About ≤16` 字符去版本号）；Dock menus 自定义项须在菜单栏重复；Ornaments（visionOS z 轴略前）；Action sheets（`watchOS ≤4` 钮、`iOS/iPadOS` 禁滚）；Panels（失活隐藏禁最小化）；Disclosure button 单视图 ≤1。
- **输入与反馈（Agent 02 · 8 篇）**：Feedback（仅非预期不可逆丢数据才弹警告，watchOS 禁不确定转圈）；Playing haptics（Core Haptics 2 构件×2 维度，watchOS S4+ **9 模式**，**Apple Pencil Pro 禁长时连续触觉**）；**macOS 独占**：Token fields（默认 `,` 转 token）/ Combo boxes（列表宽 ≤ 文本框）/ **Rating indicators（绝不显半星）**；Gauges（tvOS 禁）；Color wells（tvOS/watchOS 禁，复用跨 App 色板）。
- **交互模式（Agent 03 · 8 篇）**：Launch screen **严禁放文字**；Onboarding 在 Launching 后、**跳过永不重弹**；Modality **绝不同时弹 >1 个 Alert**；Undo 自动加 `"Undo "` 前缀（不支持 tvOS/watchOS）；Loading 大资源用 `Background Assets`；全屏游戏 iPadOS **2 次上滑**退出；**Drag 阈值约 `3 pt`**（同容器 move / 异容器 copy / 跨 App 恒 copy，`Option` 强 copy）；TipKit **`≤3` 动作 / 1–2 句 / 示例 `24h` 一次**；Tooltip **`60–75` 字符**动词开头。
- **空间与跨端（Agent 04 · 8 篇）**：Spatial layout（`point` 为角度，FOV 图示 `30°/60°/90°`，禁静态 head-anchored，按钮中心距 ≥`60pt` / 边距 ≥`16pt`）；Immersive（`progressive` `120°–360°`，**约 `1.5m` 安全边界**）；Eyes（tap 前禁暴露注视坐标，持续阅读 ≥**`1m`**）；**Gestures & Pointing（2026-10-28 新增 macOS 触控：仅放大 tap target 不改视觉尺寸；侧边栏首点仅显露不激活）**；Keyboards 修饰键顺序恒为 **`Control → Option → Shift → Command`**（禁写 `⌘⇧?` 应写 `⌘?`）；RTL（**≥3 行段落按自身语言对齐**，单数字绝不反转，阿/希伯来语邻大写拉丁 **`+2pt`**）；Inclusion（用 `you/your` 避 *the user*，需性别时供 nonbinary/decline）。

### 8.11 Wave 5 · Agent 04 & 05 新增 18 篇（Apple HIG 累计 83 页）
- **媒体/容器/图表/地图（Agent 04 · 9 篇）**：`Collections` 禁无操作动态改布局；`Image views` 默认非交互（可点击改 button）；`Web views` 前进/后退默认关，禁复刻 Safari；`Boxes` 禁过度嵌套，settings pane 标题加 `:`；`Charting data` 必配 accessibility elements；**`Maps`**：Logo/legal `<200×100 px` 隐藏，边距左右 **`7pt`/上下 `10pt`**（动态卡最低位上方 `10pt`），annotation `2–3` 字符，watchOS `≤5` 标注；**`Playing audio`**：`Solo ambient`/`Ambient` 响应静音禁后台，iPad Smart Folio 合盖 VoIP 必挂断，watchOS 推荐 `64 kbps HE-AAC`；**`Playing video`**：`2:1–2.40:1` 默认 `resizeAspectFill`、`4:3/16:9/≤2:1/>2.40:1` 默认 `resizeAspect`、禁内嵌黑边，TV app 加载 `>2s` 纯黑+居中 spinner，visionOS 缩略图宽 `160px`，watchOS `≤30s / H.264 / 160 kbps / ≤30 fps`（竖 `208×260` / 16:9 `320×180`）。
- **Live Activities 精确尺寸（pt）**：追踪 **`≤8h`**，锁屏边距 **`14pt`**，动效 **`≤2s`**（AOD 不播），结束即离岛/CarPlay、锁屏/Mac/Watch 最多滞留 **`4h`**（推荐 `15–30 min`）；iOS `430×932` → Compact `62.33×36.67` / Minimal `36.67–45×36.67` / Expanded & Lock `408×84–160`；`393×852` → Compact `52.33×36.67` / Expanded & Lock `371×84–160`（Limited width `28×28`）；iPadOS Lock `500×84–160`（`1366×1024`）/ `425×84–160`；Watch `40mm 152×69.5` ~ `49mm Ultra 3/4 198×81.5`；CarPlay `240×78` / `240×100` / `170×78`（禁交互）。
- **图标/品牌/小组件（Agent 05 · 9 篇）**：`App Icons` iOS/iPadOS/macOS/visionOS `1024×1024px`、tvOS `800×480px`（2–5 层）、watchOS `1088×1088px`（禁纯黑底），6 外观必用 **Icon Composer**（备选图标须自带 dark/clear/tinted，禁预遮罩与手绘高光）；`Icons` macOS 文档最小 `16×16px`、主体约 `80%`（边距 `10%`），禁右上放关键元素（折角盖住）；`Branding`（2026-09-09）强调色移入内容层由 Liquid Glass 控件动态吸取；**`Widgets`**：边距 **`16pt`**（紧密 `11pt`），最小字号 **`≥11pt`**，Dynamic Type `Large–AX5`，更新动画 `≤2s`，iOS `430×932` S `170×170`/M `364×170`/L `364×382`/C `76×76`/R `172×76`/In `257×26`；visionOS 支持 `75%–125%` 缩放与 `paper`/`glass` 材质。
- **通知/设置/隐私/旁白/多任务**：`Notifications` 最多 `4` 自定义操作按钮，**角标归零会清空通知中心对应通知**，watchOS double tap 默认首项非破坏性操作；`Settings` 快捷键 `Cmd+,`（游戏 `Esc`）；**`Privacy`**：普通预弹窗**仅 1 个按钮**（禁 Close/Cancel 及 “Allow”）；**ATT 4 大直接拒审反模式**（Incentive/Imitation/Alert image/Alert annotation）；`LocationButton` 持续低对比度/过透将导致系统拒绝授权；`VoiceOver` visionOS 开旁白默认屏蔽自定义手势；`Multitasking` iPadOS 禁探测多任务配置，visionOS **禁在视线移开时暂停视频**。

### 8.12 Wave 8 · 6 路子 Agent 新增 51 篇（Apple HIG 累计 134 页 · 含 Games 五端尺寸与 `iphone-duo` 新入口）
- **AI / Siri / App Clips / Controls / 表盘 / 圆环（Agent 01 · 9 篇）**：`ML UX` 禁甩裸百分比置信度；`Generative AI` 必披露 AI + 无实时核验禁生事实 + 禁空泛 `"Processing…"`；`Siri`（2026-06 修订）永不译名（`zh_CN`: `嘿Siri`无空格）；`App Shortcuts` 上限 **`10` 个**；`App Clips` 卡片 **`1800×1200px`**（标题 `≤30`/副标 `≤56`），码印刷 `≥1.9cm` / 数字 `≥256×256px` / `ΔE≤2.5`；`Controls` 锁屏遮蔽敏感态强制回 off；`Complications` 线宽 `≥2pt`；**`Activity rings` 官方 RGB：Move `(250,17,79)` / Exercise `(166,255,0)` / Stand `(0,255,246)`**。
- **输入/搜索/文件/打印/分享/状态栏（Agent 02 · 9 篇）**：`Apple Pencil` Pro Squeeze 仅亮屏未触屏可用，Scribble 书写中禁补全/位移；`Virtual Keyboards` 12 类，必用 `UIKeyboardLayoutGuide`；`Focus` 无操作不改焦点；`Entering Data` **严禁预填密码框**；`File Management` 开自动保存禁显关闭圆点；`Activity Views` 扩展图标约 `70×70px`；`Status Bars` **禁永久隐藏**（滚动边缘用 `ScrollEdgeEffectStyle`）。
- **Apple Pay / 登录 / 账户 / 通知 / 评分（Agent 03 · 8 篇）**：`Home Screen Quick Actions` 最多 `4` 项禁全彩 Emoji；`Managing Accounts` **建号必配删号**（非停用，须调 `revoke-tokens`）；`Notifications` 非通信 4 级（营销禁 `Time Sensitive`）；**`Sign in with Apple` 最小 `140×30pt`、margin=高 `1/10`、字号=高 `43%`（高=字号 `233%`）**；**`Apple Pay` 纯钮最小 `100×30pt`、带文案最小 `140×30pt`、校验错误名词短语无句号 `≤128` 字符**；**`Ratings & Reviews` 系统硬限 `365` 天最多 `3` 次**。
- **图像/写作/AR/SharePlay/NFC/Wallet/游戏与相机控制（Agent 04 · 9 篇）**：`Images` watchOS PDF 自动缩放（38→90% ~ 45/49→119%）；`AR` `60 fps`、参考图 `≤100`、人脸丢失 `>0.5s` 提示；`SharePlay` visionOS 最多 `5` 席、间距 `≥1m`；`NFC` 用 `scan`/`hold near` 禁 `tap`/`NFC`/`tag`；**`Wallet` Pass PNG：`logo` `50–160×50pt` / `icon` `38×38pt` / `strip` `375×144pt` / `thumbnail` `60–90×90pt` / `background` `343×503pt` / `artwork` `358×448pt` / `footer` `268×15pt`**；`Camera Control` 仅 SF Symbols + `localizedValueFormat`。
- **6 平台总纲 / Games 五端硬指标 / Always On（Agent 05 · 8 篇）**：**`Games` 字号/按钮（default / min）**：iOS·iPadOS **`17/11pt · 44/28pt`**｜macOS **`13/10pt · 28/20pt`**｜tvOS **`29/23pt · 66/56pt`**｜visionOS **`17/12pt · 60/28pt`**｜watchOS **`16/12pt · 44/28pt`**；visionOS 仅限 `≥13` 岁；`Always On` 遮蔽隐私且控件转不可用勿移除防跳变。
- **表冠/Health/Home/iCloud/Catalyst/UWB/总索引（Agent 06 · 8 篇）**：`Digital Crown` visionOS 应用无输入权限；`HealthKit` 面向用户严禁称 *HealthKit* 须称 *Apple Health*；`HomeKit` 禁显 service/characteristic，action set 必称 *scene*；`Mac Catalyst` 默认 iPad idiom 缩放 **`77%`（`17pt→13pt`）**；`HIG` 根索引现含 **`designing-for-iphone-duo`** 新入口。

### 8.13 Wave 9 · `designing-for-iphone-duo` & WWDC2026 设计原则（Apple HIG 累计 142 页）
- **`iPhone Duo`（2026-09-09 新增）**：6 姿态不硬编码尺寸（用 `Size classes`、`safeAreaInsets`、Xcode `Device Hub`）；半折 `folding region` 与屏下前摄激活避让用 **`ReservedRegion` / `UIView.ReservedRegion`**；动态容器 **`ArrangementView`**（`split`/`overlay`），**严禁内嵌导航容器**；纵轴侧边栏固定顺序 **`Dynamic Island → Status bar → Toolbar → Tab bar`**（**RTL 下与硬件对齐不镜像翻转**）；`ToolbarItemVisibilityPriority` 保高频项，`ToolbarVerticalCompressionBehavior` 管压缩优先级（仅内屏竖屏保水平栏）。
- **`Design principles`（2026-06-08 · WWDC2026/250）**：8 原则 `Purpose / Agency / Responsibility / Familiarity / Flexibility / Simplicity / Craft / Delight`；**`Simplicity ≠ Minimalism`**、**`Delight ≠ Decoration`**。

---

## 九、Microsoft Fluent 2 规范（13 页实抓）

- **17 个全局间距令牌（4px 基准）**：`sizeNone(0)`、`size20(2)`、`size40(4)`、`size60(6)`、`size80(8)`、`size100(10)`、`size120(12)`、`size160(16)`、`size200(20)`、`size240(24)`、`size280(28)`、`size320(32)`、`size360(36)`、`size400(40)`、`size480(48)`、`size520(52)`、`size560(56)`（`2/6/10px` 仅用于补偿图标内边距）。
- **6 档断点**：`small 320–479` · `medium 480–639` · `large 640–1023` · `x-large 1024–1365` · `xx-large 1366–1919` · `xxx-large 1920+`。
- **4 种网格**：`Baseline` / `Column (12 栏)` / `Manuscript (单栏阅读)` / `Modular (行列矩阵)`。
- **5 种响应式技法**：`Reposition` / `Resize` / `Reflow` / `Show/hide` / `Re-architect`。
- **4 大动效原则**：`Functional` / `Natural` / `Consistent` / `Appealing`。
- **4 类转场模式**：`Enter & Exit` · `Elevation` · **`Top level`（页面切换用快淡入淡出，禁左右滑来滑去！）** · `Container transform`。
- **编排技巧**：Staggering 可采用**前疏后密**的渐短间隔；大列表不宜全程错峰以免总时长失控。
- **触控底线**：iOS & Web **`44×44`**，Android **`48×48`**。

### 9.1 色彩体系与交互状态反转（`color`）
- **三调色板**：`Neutral`（表面/文字/布局；**更浅中性色突出主焦点**）· `Shared`（跨 M365 复用，暗黑模式调饱和度与亮度；内含 `Semantic` 语义色**仅传达危险/警示/正向，严禁作纯装饰**）· `Brand`（18 个 M365 产品专属色，仅用于按钮/CTA/选中态，**禁大面积铺设**）。
- **双层令牌**：`global token` → `alias token`（防业务里散落 Hex）。
- **交互状态平台反转陷阱**：**Web 等通用端越交互越暗**（rest 最浅 → hover 更暗 → selected 最暗）；**Windows 平台方向相反（越交互越亮）**！
- **Focus 聚焦态**：**不改变控件颜色**，仅**加粗容器描边（stroke）**以区分鼠标与键盘交互。
- **无障碍**：禁仅用颜色传递信息（须配文本/图标）。*（诚实边界：静态 HTML 正文未内联各产品色卡 Hex，不猜测色值。）*

### 9.2 全 5 平台 Type Ramp 与样式铁律（`typography`）
- **字体栈**：Web/Windows 用 **Segoe UI / Segoe UI Variable**，macOS/iOS 回退 **SF Pro**，Android 回退 **Roboto**。
- **Web（Segoe UI，px）**：Caption 2 `10/14`(Reg/Semi) · Caption 1 `12/16`(Reg/Semi/Bold) · Body 1 `14/20`(Reg/Semi/Bold) · Subtitle 2 `16/22`(Semi/Bold) · Subtitle 1 `20/26`(Semi) · Title 3 `24/32`(Semi) · Title 2 `28/36`(Semi) · Title 1 `32/40`(Semi) · Large Title `40/52`(Semi) · Display `68/92`(Semi)。
- **Windows（Segoe UI Variable，px）**：Caption `12/16`(Reg small) · Body `14/20`(Reg) · Body Strong `14/20`(Semi text) · Body large `18/24`(Reg) · Subtitle `20/28`(Semi display) · Title `28/36` · Large Title `40/52` · Display `68/92`。
- **macOS（SF Pro，pt）**：Caption 1 `10/13`(Reg/Semi) · Body 1 `13/16`(Reg/Semi) · Subtitle 2 `11/14`(Reg) · Subtitle 1 `13/16`(Bold) · Title 3 `15/20`(Reg/Semi) · Title 2 `17/22`(Reg/Bold) · Title 1 `22/26`(Reg/Bold) · Large Title `26/32`(Reg) · Display `30/40`(Bold)。
- **iOS（SF Pro，pt）**：Caption 2 `12/16`(Reg) · Caption 1 `13/18`(Reg/Semi) · Body 2 `15/20`(Reg/Semi) · Body 1 `17/22`(Reg/Semi) · Title 3 `20/25`(Semi) · Title 2 `22/28`(Semi) · Title 1 `28/34`(Bold) · Large Title `34/41`(Bold) · Display `60/70`(Bold)。
- **Android（Roboto，sp）**：Caption 2 `12/16`(Reg) · Caption 1 `13/18`(Reg/Med) · Body 2 `14/20`(Reg/Med) · Body 1 `16/24`(Reg/Semi) · Title 3 `18/24`(Med) · Title 2 `20/24`(Med) · Title 1 `24/32`(Bold) · Large Title `34/44`(Reg) · Display `60/72`(Reg)。
- **样式与对比度硬指标**：统一 **Sentence case，严禁用 ALL CAPS 吸引注意**；纵向 **baseline alignment**，LTR 禁对长文右对齐；常规文本对比度 **`≥ 4.5:1`**，大文本（**`> 18.5px` Bold 或 `> 24px` Regular**）**`≥ 3:1`**。

### 9.3 阴影公式与彩色表面亮度方程（`elevation`）
- **双层阴影与 Windows 差异**：由清晰定向 **Key shadow（Shadow 1）** + 柔和弥散 **Ambient shadow（Shadow 2）** 构成，Token 编号即模糊半径 `n`；**Windows 用描边（strokes）替代 Key shadow**。
- **Low Elevation Ramp（`$shadow2` / `$shadow4` / `$shadow8` / `$shadow16`）**：
  - Light：`Shadow 1` & `Shadow 2` 均为 `Blur = 1*n, X = 0, Y = 0.5*n, Opacity = 14%`
  - Dark：`Shadow 1 Opacity = 28%`，`Shadow 2 Opacity = 14%`（Blur/Offset 同上）
  - 场景映射：`$shadow2`（Light 无边卡/FAB 按下；Dark Ribbon/图标/Hero 按钮）· `$shadow4`（Light 无边卡；Dark 卡片/网格/列表）· `$shadow8`（Light FAB/浮起卡/应用栏；Dark 命令栏/下拉/Tooltip）· `$shadow16`（Light 无边卡/FAB 按下；Dark Callout/Hover card）。
- **High Elevation Ramp（`$shadow28` / `$shadow64`）**：
  - Light：`Shadow 1` `Blur = 1*n, X = 0, Y = 0.5*n, Opacity = 24%`；`Shadow 2` **`Blur = 8, X = 0, Y = 0, Opacity = 20%`**
  - Dark：`Shadow 1` `Blur = 1*n, X = 0, Y = 0.5*n, Opacity = 28%`；`Shadow 2` **`Blur = 2, X = 0, Y = 0, Opacity = 20%`**
  - 场景映射：`$shadow28`（Bottom sheet / 侧边导航 / 浮起标签栏）· `$shadow64`（Panels / 弹出对话框）。
- **彩色表面亮度方程（严禁在彩色底面直接用主阴影阶梯）**：
  - `Luminosity = 0.2126*R + 0.7152*G + 0.0722*B`
  - `Shadow 1 opacity = Round(42 - 0.116 * luminosity)`
  - `Shadow 2 opacity = Round(34 - 0.09 * luminosity)`

### 9.4 形状、圆角与描边体系（`shapes`）
- **4 种基础形态**：`Rectangle`（常规容器）/ `Circle`（头像/人物）/ `Pill`（滑块轨道/开关通道/Tag/列表选中态）/ `Beak`（Callout/Popover 指向尖角）。
- **圆角令牌（默认矩形 `4px`；`<32px` 小元素降 `2px`）**：`None 0px`（导航/标签栏）· `Small 2px`（小徽章）· `Medium 4px`（按钮/下拉）· `Large 8px`（大按钮）· `X-Large 12px`（Sheet/Popover）· `Circle 50%`（人物头像）。
- **禁圆角两场景**：① 同一容器紧邻多元素接缝处（如 Split button 两半间）；② 贴合屏幕边缘的组件。
- **描边粗细令牌（Web / Mobile）**：`Thin 1px/1px` · `Thick 2px/2px` · `Thicker 3px/4px` · `Thickest 4px/6px`（随控件缩放，如头像环从 `2px` 随尺寸升至 `4px`）；虚线阵按 `n` 等比缩放；**线帽必须圆角，严禁 square stroke caps**。

### 9.5 图标系统与缩放硬指标（`iconography`）
- **三集合**：`System Icons`（MIT 开源，Regular 导视 / Filled 高亮选中与小尺寸）· `Product Launch Icons`（不可替代 Microsoft Logo）· `File Type Icons`。
- **尺寸红线**：**`12px` 图标仅用于信息提示，严禁交互**；Product Launch `<48px` 用官方简化版，**`>48px` 按 4 的阶梯缩放（`48, 64, 96… 192px`）**保像素对齐；多色 File Type 图标最佳尺寸 **`16 / 48 / 96px`**（SVG + WebP）。
- **使用规范**：字面物象命名（`Shield`，非 `security`）；**Modifier 角标必用 Filled 主题且固定置右下角**；System Icons **仅用单色纯色**；**严禁改色 Product Launch Icons**；上线前核验文化本地化。

### 9.6 Wave 5 · Agent 10 补充 4 页直抓指南（Fluent 2 累计 13 页）
- **`accessibility`**：基准 **WCAG 2.1 AA**——普通文本 `≥4.5:1`、大文本（`>18.5px Bold` / `>24px Regular`）`≥3:1`、图标/交互控件 `≥3:1`；`400%` 缩放重排无横滚（低至 `320px`）、文本 `200%` 无裁切；焦点 Z 字型且弹窗关后禁丢焦点，禁跳级 heading。
- **`design-tokens`**：双层架构 Global（原始值）→ Alias（语义层聚合阴影/字型）；开箱支持 light/dark/high-contrast/branded；禁硬编码 px/hex 或直连无语义 Global token。
- **`layout`**：确认 17 阶 `sizeNone(0)`–`size560(56)`（无 `size440`），触控热区 iOS/Web `44×44`、Android `48×48`，5 技巧 Reposition/Resize/Reflow/Show-hide/Re-architect。
- **`motion`**：Functional/Natural/Consistent/Appealing；4 转场 Enter/Exit、Elevation、Top level（大面积切页用 quick fade 禁滑动）、Container transform；默认交错（超大列表除外），禁齐动歧义与闪烁。

### 9.7 Wave 8 · 写作与 Figma 套件补充（Fluent 2 累计 15 页 · `materials` 为内部登录墙）
- **`content-design`**：Win/Android/Web 用 Sentence-case，iOS/macOS 用 Title-case；**UI 元素（标题/按钮/标签/列表）禁用句号**，禁 `"Click here"` 与方位词。
- **`get-started/design`**：Figma 四层套件，跨平台共享 Iconography 与 Emoji，组件**嵌套 `≤2` 层**。
- **`materials`（诚实标注 `blocked`）**：HTTP 200 但仅 220 字符，实为微软内部员工登录拦截页，无 Mica/Acrylic 正文。

---

## 十、Atlassian Design 九大规范

- **14 个间距令牌（`space.100 = 8px`）**：`space.0(0)` · `.025(2)` · `.050(4)` · `.075(6)` · `.100(8)` · `.150(12)` · `.200(16)` · `.250(20)` · `.300(24)` · `.400(32)` · `.500(40)` · `.600(48)` · `.800(64)` · `.1000(80)`；负间距 `space.negative.025..400`（**-2px 到 -32px**，**优先用 `Bleed` 原语**）。
- **5 大布局法则**：相似性成组 / 接近性成组 / 秩序与层级 / 视觉节奏 / 光学微调。
- **12 栏网格**：居中内容推荐占 **8 / 10 / 12 栏**。
- **4+1 层级（Elevation）模型**：
  - `sunken`（**实色**，亮暗双主题都变暗，仅限放在 `default` 上，禁嵌套在 `raised`/`overlay` 上！）vs `color.background.neutral`（**半透明**，亮变暗、暗变亮，自适应任意层级）；
  - `default` · `raised`（配 `elevation.shadow.raised`）· `overlay`（配 `elevation.shadow.overlay`，**拖拽中元素临时升至 overlay**）· `overflow`（滚动裁切边缘阴影）。
- **9 档官方 Z-index 叠层表**：`100` None · `200` Navigation · `300` Inline Dialog · `400` Popup · `500` Blanket · `510` Modal · `600` Flag · `700` Spotlight · `800` Tooltip。
- **8 档圆角 + 精确聚焦环公式**：
  - `xsmall 2px` / `small 4px` / `medium 6px` / `large 8px` / `xlarge 12px` / `xxlarge 16px` / `full 999px` / `tile 25%`；
  - **聚焦环同心公式：`offset = 2px`，且 `focus radius = 组件圆角 + 2px`**（如 `radius.medium 6px` → `radius.focus.medium 8px`）。

### 10.1 色彩 / 字体 / 边框 / 动效 4 大新增规范（实抓）
- **Color（10 大 Roles + 状态隔离）**：`color.<property>.<role>.<emphasis>.<state>`；角色含 `neutral/brand/information/success/warning/danger/discovery/accent`（10 色无语义可互换）/`inverse`（**黄色 bold warning 底色专用 `warning.inverse`**）/`input`。**严禁用 `brand`/`link`/`focused` 令牌充当 `selected` 选中态**；Icons 无专属 hover/pressed 令牌（用柔和中性背景）；WCAG AA：`<24px` **`4.5:1`**，`≥24px` & 关键 UI **`3:1`**。
- **Typography（`rem` 体系，`1rem=16px`）**：品牌用 `Charlie Sans`，应用用 `Atlassian Sans` + `Atlassian Mono`。Heading 全 `Bold`（严禁跳级、每页仅 1 `h1`）：`xxlarge 32/36` · `xlarge 28/32` · `large 24/28` · `medium 20/24` · `small 16/20` · `xsmall 14/20` · `xxsmall 12/16`。Body：`large 16/24` · `default 14/20` · `small 12/16`（段间距仅 Figma，代码用 Stack）；Metric（Bold）：`large 28/32` · `medium 24/28` · `small 16/20`；Code 块 **`12/20px`**（内联 `14px` 容器下约 `12.25px`）。
- **Border（宽度令牌与三态验收）**：`border.width(1px)` · `border.width.selected(2px)`（必配 `color.border.selected`）· `border.width.focused(2px)`（必配 `color.border.focused`）。可选择控件必分别验：① 选中未聚焦 ② 聚焦未选中 ③ **选中+键盘聚焦共存**。
- **Motion（时长与 4 条精确曲线）**：微交互 **`50–150ms`**（例 hover `50ms`，高频必 `<150ms`），转场 **`150–400ms`**（Dropdown `150ms` / Modal `250ms`），退场快于入场；单焦点原则；Reduced Motion 全关瞬间切换。
  - `Ease-out bold`: **`cubic-bezier(0, 0.4, 0, 1)`**（Panel / Flag 入场）
  - `Ease-in-out bold`: **`cubic-bezier(0.4, 0, 0, 1)`**（Modal 缩放/重定位）
  - `Ease-in practical`: **`cubic-bezier(0.6, 0, 0.8, 0.6)`**（退场加速离开）
  - `Ease-out practical`: **`cubic-bezier(0.4, 1, 0.6, 1)`**（Popup / hover 淡入）

### 10.2 Wave 8 · Atlassian 网格与图标补齐（14 页实抓）
- **Grid（完整视口宽）**：`xxs` 320–479（2列/12/16）· `xs/s` 480–1023（6列/12/16）· `m/l/xl` 1024+（12列/16/32）；`Fixed-wide` 默认 max **`1296px`** · `Fixed-narrow` max **`864px`** · `Fluid` 无上限。
- **Iconography**：主力 **`16×16px`**，`12×12px` 仅限 6 类；**`1.5px` 描边**，外圆角内尖角，端点 `"none"`，严禁 3D 斜角。
- **Radius Focus（Figma 手动配）**：`xsmall~xxlarge` 对应 `4/6/8/10/14/18px`（代码自动 `+2px`）。

---

## 十一、Ant Design（34 页纯 Markdown） / IBM Carbon / Google M3

- **Ant Design（5 大规范纯 Markdown 全量实抓：`https://ant.design/docs/spec/{layout,colors,font,shadow,dark}.md`）**：
  - **Layout**：统一画板 **`1440`**（主流分辨率 `1920/1440/1366/1280`）；基准单位 **`8`**；**24 栅格**（`1440` 内容宽 `1168`，**栏宽伸缩、Gutter 恒定**）；交付 4 要素（动态区 / 尽量偶数 / Gutter & Column / 起止栏号）。
  - **Colors（HSB 模型）**：12×10 = **120 色**；品牌蓝第 6 阶 **`#1677FF`**；`@ant-design/colors` `blue` 10 阶 `['#E6F4FF','#BAE0FF','#91CAFF','#69B1FF','#4096FF','#1677FF','#0958D9','#003EB3','#002C8C','#001D66']`；中性色基于透明度定义。
  - **Font**：基于 **`50cm` 视距 / `0.3°` 视角**基准字号从 `12` 升为 **`14px / 22px`**；推荐 `tabular-nums`；单系统控制 **3–5 档字号**；主力字重 **`400 / 500`**（英文加粗 `600`）；对比度目标 **WCAG AAA `7:1`**。
  - **Shadow（三层复合精确令牌）**：`boxShadowTertiary`（无边卡片）= `0 1px 2px 0 rgba(0,0,0,0.05), 0 1px 6px -1px rgba(0,0,0,0.03), 0 2px 4px 0 rgba(0,0,0,0.03)`；`boxShadowSecondary` / `boxShadow`（Dropdown/Modal）= `0 6px 16px 0 rgba(0,0,0,0.08), 0 3px 6px -4px rgba(0,0,0,0.12), 0 9px 28px 8px rgba(0,0,0,0.05)`；4 方向规则（下/上/左/右）；4 层高度（0 贴地 / 1 hover / 2 跟随 / 3 独立）。
  - **Dark Mode**：禁极端高对比度以防眼疲劳；信息量与层级严格对齐亮色。
  - **Wave 3 子 Agent 新增 12 篇全量规则（AntD 累计 17 页纯 Markdown）**：
    - **Buttons**：每组 Primary ≤ `1` / 每屏 CTA ≤ `1`；纯图标必配 Tooltip；禁同组 ≥2 Primary / 单按钮 2 图标 / 按钮组无间距 / 组内加 divider。
    - **Navigation**：Top Nav 一级 `2~7` 项（`<15` 字符）；Breadcrumb 最好 `<3` 禁超 `5` 层；Tabs `<15` 字符；Horizontal Steps `3~4` 步（`<12` 字符）；Basic 分页 `>5` 页可快跳、Simple `≤10` 页。
    - **Feedback**：Loading 阈值 **`>2s`**（超长必给 Cancel）；Message 默认 **`3s`** 自动消失，**重要失败禁用 Message**（改强阻断 Dialog）；Alert/校验错误不自动消失；Tooltip 不载操作。
    - **Data Entry**：Label 默认居左；Radio `3~4` 项、Dropdown `>5` 项；**Switch 即时生效禁配提交按钮**；Slider 精确值配 NumberInput；上传必标格式/大小/进度。
    - **Data Display & List**：Table 时间/状态/操作禁折行；Card 建议 `≤4` 行；Carousel `3~5` 项；详情 `≤1 屏`同页展开、`>1 屏`用 Drawer、沉浸跳新页；不足 1 页藏分页器；直接删除必支持 Undo；空值 `-`/`--` 落地需统一。
    - **Motion**：Natural / Performant / Concise；**退场更快且列表无交错延迟（同时退场）**。
    - **Icons**：系统图标 **`1024×1024`**（`16×16×64`），统一描边/圆角 **`72px`**，行内 `12pt` 字配 `12px` 图标 + `8px` 间距；业务图标 `32/48/64px`，双色主色 `≤40%`。
    - **Copywriting & Data format**：句首大写禁整词全大写；禁 `I/you` 混用及 `can't`/`don't`/`Never`；报错用 `unable to complete`；千分位 `123,123,220`、日期 `YYYY-MM-DD`（区间 `~`/`-` 前后空格）、相对时间 `<1m just now / <1h / ≤24h / >24h MM-DD HH:MM / >1y`。
    - **Redaction（脱敏）**：全脱敏 `***`；手机 `186****1402`（前 3 后 4）；姓名 2 字 `L*`/≥3 字 `A*i`；身份证 高 1+1 / 中 3+3 / 低 6+4；邮箱前 3 + 主机；银行卡 高后 4 / 中 6+4 / 低 6+6。
    - **Alignment & Contrast**：数字统一小数位**右对齐**；表单冒号右对齐；审慎决策（Accept/Reject）均用 Default 保中立；强对比（"Don't be wimp"）。
  - **Wave 4 · Agent 07 & 08 新增 17 篇（AntD 累计 34 页纯 Markdown）**：
    - **价值观与原则（Agent 07 · 9 篇）**：Natural（**约 80%** 外部信息经视觉）；亲密性 **`y = 8 + 8 * n`（`8 / 16 / 24px`）**；直接操作（hover 黄背光，**拖拽限一维**）；留在当前页（**Undo 闲置 `1 min` 消失**，悬停详情延迟 **`0.5s`** 移出即关）；轻量交互（菲茨定律，可见区 ≠ 点击区）；提供邀请（Tour 简短易退出）；过渡动效（保存黄填充数秒渐隐）；即时反馈（4 级 Progress Indicator）。
    - **页面模板与研究（Agent 08 · 8 篇）**：Visualization / Workbench 模块数锁 **`5–9` 个**；Detail 4 级递进（非通栏→通栏→Cards→Tabs）；**Editable List 阈值 `≤3` 动态增减 / `2~5` 可编辑表 / `6~8` 折叠 / `>8` 抽屉**；**Settings 阈值 `<7` 不分组 / `7~15` 分组 / `>15` Tab**；List 顶筛 vs 侧筛；**Result 成功态 `3–5s` 自动跳转 / 引导操作 `≤2` 个**；Exception 必全 5 态（Ideal/Partial/Loading/Error/Empty）；Empty 禁裸空无提示。
- **IBM Carbon（`carbondesignsystem.com` 仍 `WinError 10054` · 前序检索摘要）**：`@carbon/layout` `$spacing-01(2px)` 至 `$spacing-10(64px)` 延展至 `$spacing-13(160px)` + `$fluid-spacing-01..04` + 2x Grid（`sm 320 / md 672 / lg 1056 / xlg 1312 / max 1584`）。
- **Google M3（`m3.material.io/foundations/layout` HTTP 200 但为 JS SPA 空壳 · 前序检索摘要）**：5 档断点（`<600 / 600–839 / 840–1199 / 1200–1599 / 1600+`）+ 3 类规范布局（`Feed` / `List-Detail` / `Supporting Pane`）。

---

## 十二、Radix Primitives · Tailwind CSS v4.3 · Mantine · MDN 现代 CSS（Wave 9）

- **Radix Primitives（18 篇纯 Markdown，直出 `Accept: text/markdown`）**：
  - **5 件套定位 CSS 变量**：`Popover` / `DropdownMenu` / `Select`（仅 `position="popper"`） / `Tooltip` / `ContextMenu` / `HoverCard` 均暴露 `--radix-<comp>-{content-transform-origin,content-available-width,content-available-height,trigger-width,trigger-height}`；动画必绑 `transform-origin` 防翻转错位。
  - **高频默认值差异坑**：`modal`（`Dialog`/`DropdownMenu`/`ContextMenu`=`true` vs `Popover`=`false`）；`side`（`Tooltip`=`"top"` vs `ContextMenu`=`"right"` vs 其余=`"bottom"`）；`align`（`Select`=`"start"` vs `Popover`/`DropdownMenu`=`"center"`）。
  - **组件级铁律**：`Slider` **`onMouseDown`/`onMouseUp` 不触发，必用 `onPointerDown`/`onPointerUp`**；`HoverCard` **被读屏忽略且键盘不可访问，禁载唯一关键信息**；`Select` 严禁给 `Value`/`ItemText` 加样式（默认 `item-aligned` 下无 `Arrow` 与 CSS 变量）；`NavigationMenu` 用 `navigation` role（非 `menubar`/`menu`）；`Tooltip` 独有三态 `[data-state="closed|delayed-open|instant-open"]`；`Accordion`/`Collapsible` 动画必配 `overflow: hidden`；`Dialog` 彻底移除 `Description` 须传 `aria-describedby={undefined}`；`Toast` `Action.altText*` 必填。
- **Tailwind CSS v4.3（9 页官方全文）**：
  - **色板与指令**：**26 色系 × 11 阶 + 黑白 = `288` 色 OKLCH**（含 `mauve`/`olive`/`mist`/`taupe`）；20 个 `@theme` 命名空间，默认 `--spacing: 0.25rem`；引用其他 `var()` 必用 **`@theme inline`**；手动暗色用 **`@custom-variant dark (&:where(.dark, .dark *))`**；Vue/Svelte `<style>` 用 `@apply` 必加 **`@reference`**。
  - **v3→v4.3 破坏性升级**：最低 **Safari `16.4+` / Chrome `111+` / Firefox `128+`**；`shadow`/`drop-shadow`/`blur`/`rounded` 左移一档（原 `-sm`→`-xs`）；`ring`→`ring-3`；**原 `outline-none` 改名 `outline-hidden`（保 forced-colors），新 `outline-none` 真置 `none`**；`!` 移至末尾（`bg-red-500!`）；`hover` 默认包在 `@media (hover: hover)`；堆叠变体改左到右；`@container` 共 13 档（`@3xs 256px` → `@7xl 1280px`）；`tw-theme` 官方示例 `h1` 误写 `var(--text-2xl--line-height)`。
- **Mantine（8 页官方全文）**：
  - **Theme & 字阶**：`fontSizes` `12/14/16/18/20px`、`lineHeights` `1.4/1.45/1.55/1.6/1.65`、`z-index` 写死 CSS（`app:100, modal:200, popover:300, overlay:400, max:9999`）；`autoContrast` 支持 `19` 项；14 默认色 shade 6（每自定义色必满 10 阶）。
  - **PostCSS & 暗色铁律**：**`light-dark()` 在 `:root`/`html` 失效，根变量必用 `@mixin light-root`/`dark-root`**；toggle 严禁判 `colorScheme === 'dark'`（误判 `auto`），必用 `useComputedColorScheme`；SSR 放 `<ColorSchemeScript>`（双端同步）；`styles` 内联不支持伪类/`@media`，优先用 `classNames`/`vars`。
- **MDN 现代 CSS（7 页官方全文）**：`prefers-reduced-motion`（Baseline 2020-01，应降级而非全删）· `forced-colors`（Baseline 2022-09，强覆 10 属性+5 特殊）· `@starting-style`（Baseline 2024-08，`::backdrop` 禁嵌套，退场必配 `allow-discrete`）· `color-mix()`（Baseline 2023-05，默认 `in oklab`）· `linear()`（Baseline 2023-12，≥2 点允许超 `[0,1]`）· `Container Queries`（6 单位 `cqw/cqh/cqi/cqb/cqmin/cqmax`）· `Anchor Positioning`（勿混同 scroll anchoring）。
