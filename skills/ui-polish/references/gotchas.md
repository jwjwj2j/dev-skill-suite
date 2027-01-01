# 已捕获的坑

只收真实失败：可重复、代价高、代码里看不见，三条过两条才进。每条含触发、后果、修法、最小检验。新行只能从真实失败里抄，禁止凭空推演。

样本来自 Canvas 弹幕游戏 A/B 实测（2026-12）；模式可迁移到任何渐变背景与高分屏渲染，不硬套无关技术栈。

## 1 · 硬边径向渐变一眼廉价

- **触发**：`createRadialGradient` 的末端 color stop 仍是半透明实色（如 `rgba(120,60,200,.5)`），画出来是一圈生硬圆形边界。
- **后果**：星云/光晕背景像贴了一块圆形色纸，整个画面质感掉档；用户第一眼就说「廉价」。
- **修法**：末端 stop 到 `rgba(...,0)`；叠 2–3 层不同半径、不同色相的软边渐变，边界消失在噪声里。
- **最小检验**：截图放大看渐变边缘，不应存在可辨认的圆形轮廓线。

## 2 · 降 DPR 不是美化，是变糊

- **触发**：4K 下帧率数字偏低，第一反应是加「像素预算」/降 `devicePixelRatio` 渲染。
- **后果**：画面变糊，用户以为美化失败；而真实根因是窗口遮挡导致 rAF 被节流到 1–15 fps，渲染本身根本没瓶颈（前置后同环境实测 240 fps）。
- **修法**：性能问题交给 `perf-doctor` 先排除测量环境（窗口前置、`document.visibilityState`）再复测；画质与帧率的账分开算，不许用画质抵性能的债。
- **最小检验**：同一页面窗口前置前后各测一次帧率；前置后恢复，说明先前是节流。没有复现失败，不许动 DPR。

## 3 · 静态采集缺少 `/favicon.ico` 兜底与 Node/Python 运行时错配

- **触发**：本机只装了 Python Playwright + 系统 Chrome/Edge 而未装 Node `playwright`；且临时静态 HTTP 服务未拦截 `/favicon.ico`，导致每次首屏截图必报 `consoleErr=1 (404)`。
- **后果**：误判无浏览器环境而跳过实机截图验收，或在有截图时被无害的 favicon 404 污染运行时门禁。
- **修法**：优先使用 `scripts/visual_capture.py`（自动探测 Python Playwright + 本机 Chrome/Edge `executable_path`），并在临时静态服务中对 `/favicon.ico` 返回 `204 No Content`。
- **最小检验**：对无 favicon 文件的纯单文件 HTML 跑 `visual_capture.py`，确认 `consoleErr=0` 且成功产出 3 视口截图。

## 4 · 响应式 Grid 单项 `grid-column: 1 / -1` 导致兄弟元素掉行孤立

- **触发**：在 `768px` 媒体查询中将多列行（如 `[badge] [service] [reason] [time]`）收缩列数并给中间长文本设 `grid-column: 1 / -1`，却未显式固定同排兄弟项（`time`）的 `grid-row: 1`。
- **后果**：肉眼看 CSS 逻辑似乎合理，但实机渲染时 `time` 被挤落到第 3 行左下角孤立显示，严重破坏信息密度与对齐秩序（2026-12 A/B 控制台 `768px` 实拍捕获）。
- **修法**：响应式重排 Grid 子项跨列时，必须显式声明同排兄弟项的 `grid-column` 与 `grid-row`（或改用 `grid-template-areas`）。
- **最小检验**：跑 `visual_capture.py` 拍 `tablet-768x1024.png` 目检列表行，确认时间戳与标题严格处于同一行两端对齐。

## 5 · `prefers-reduced-motion` 中写 `transition: none` 卡死弹层卸载

- **触发**：在 `@media (prefers-reduced-motion: reduce)` 或 Playwright 全局样式中写 `* { transition: none !important; }`（UI SDK / 依赖 `transitionend` 完成退场卸载的浮层与弹窗）。
- **后果**：退场动画永远不触发 `transitionend`，导致关闭后的透明遮罩/弹窗滞留 DOM 拦截全部后续点击，且视觉截图不易察觉（源自 Vercel UI SDK / Keyframery Playwright 测试实证）。
- **修法**：改为 `transition-duration: 0.01ms !important; animation-duration: 0.01ms !important;`；Playwright 截图传 `animations: "disabled"`，测退场保持 `reducedMotion: "no-preference"` 并设 `--kf-speed: 0.01`。
- **最小检验**：跑 `scripts/ui_lint.py` 确认无 `rm-transition-none` 报错，并在开启 `prefers-reduced-motion: reduce` 下实测弹窗开关后底层按钮仍可点击。

## 6 · Tailwind v4 / shadcn 暗色与 RTL 隐形退化

- **触发**：升级 Tailwind v4 后沿用旧 `outline-none`（现真置 `outline: none` 而非旧版 `outline-hidden`）；或在 shadcn RTL 中未给 `PopoverContent`/`TooltipContent` 等 Portal 显式传 `dir="rtl"`；或在 Mantine `:root`/`html` 里直接写 `light-dark()`。
- **后果**：Windows 高对比度模式（`forced-colors`）下焦点环完全消失；RTL 弹层滑动方向错乱；根级暗色变量不随主题切换。
- **修法**：Tailwind v4 隐藏聚焦轮廓改用 `outline-hidden`；shadcn Portal 显式传 `dir="rtl"`；根变量按 `:root` / `.dark`（或 Mantine `@mixin light-root`/`dark-root`）双块定义。
- **最小检验**：`ui_lint.py` 无 `outline-none-focus` 警告；在 `forced-colors: active` 与 `dir="rtl"` 下逐项检查弹窗与焦点环。

## 7 · 无头原语事件、语义与无障碍树暗坑

- **触发**：Radix `Slider` 绑 `onMouseDown/Up`（实际不触发）；shadcn Base UI 写 `<Button render={<a />} nativeButton={false} />`；React Aria Pending `Button` 内 `ProgressBar` 用 `display: none` / `visibility: hidden` 隐藏。
- **后果**：滑块拖拽回调静默失效；`<a>` 被强加 `role="button"` 破坏链接语义；加载状态被移出无障碍树导致读屏无播报。
- **修法**：Radix `Slider` 改绑 `onPointerDown/Up`；链接按钮改用 `buttonVariants` + `<a>`；Pending `ProgressBar` 改用 `opacity: 0` 保留无障碍树节点。
- **最小检验**：核查 `references/component-rules.md` 对应组件族红线，并验证键盘与读屏状态。
