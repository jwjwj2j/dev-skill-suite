# 已捕获的坑

只收真实失败：可重复、代价高、代码里看不见，三条过两条才进。每条一句摘要 + 触发 + 后果 + 修法 + 最小检验。新行只能从真实失败里抄，禁止凭空推演。

样本来自 Web 游戏 A/B 实测；模式可迁移（暂停/重开/初始化/测量环境），不要硬套到无关技术栈。

## 1 · 失焦/暂停不清输入状态

- **触发**：`blur` / `visibilitychange` 只调 `togglePause()`，没有清 `keys`、`mouse.down`、触屏摇杆状态。
- **后果**：切后台再回来，角色自走自射；用户以为键盘卡了。正常桌面输入不会暴露，只有失焦路径会。
- **修法**：抽一个 `clearInput()`，暂停、重开、失焦都调；摇杆滑块视觉一并复位。
- **最小检验**：按住 W + 开火 → 派发 `blur` → `resume` → 等 0.5 秒。角色不应位移，`keys` 应为空。

## 2 · 重开不清瞬态特效

- **触发**：`resetGame()` 清了实体数组和进度，但没清 `shake`、`flash`、`hitstop`、残留 banner。
- **后果**：新一局开场继承上一局的震屏/闪白，玩家以为画面坏了。死亡→重开是最短触发路径。
- **修法**：把瞬态状态和实体状态放在同一个 reset 里；`shake/flash/hitstop` 归零，banner 撤掉。
- **最小检验**：`damage(3)` → 失败页 `shake=30` → `start()` → 新局 `shake=0 flash=0`。

## 3 · 出生点被下一帧 AI 坐标覆盖

- **触发**：Boss 在边缘随机点出生，`spawnEnemy` 给 `t = rand(0,2)`；下一帧 `updateEnemies` 直接按巡逻公式重写 `x/y`。
- **后果**：预警圈在一个位置，Boss 出现在另一个位置，最远横跳几百像素；玩家读不到进场，躲不开。
- **修法**：出生点与巡逻起点只留一个真相源。Boss 固定出生在 `(W/2, 205)`，`t=0`，预警也画在同一点。
- **最小检验**：走真实第 5 波路径，Boss 出生后 2 秒仍应在预警点附近，不得跳到边缘随机点。

## 4 · 性能数字被 harness 节流污染

- **触发**：浏览器窗口被遮挡、标签转后台、页面失焦时，rAF 会被压到 1–15 fps；游戏内 `fps` 计数也跟着掉。
- **后果**：把节流当渲染能力，误加像素预算/降 DPR，4K 画面变糊，问题却没解决。A/B 实测里这条差一点被写进「已修」。
- **修法**：性能排查走 `perf-doctor`：先 `bringToFront` / 确认 `document.visibilityState` 与窗口可见性，再复测；同一环境对比 A/B，不跨环境比绝对值。
- **最小检验**：同一页面在窗口前置前后各测一次；前置后帧率恢复，说明先前是节流，不是渲染瓶颈。没有复现失败，不许写「已修」。

## 5 · 跨 Isolate / Worker 闭包捕获不可发送对象且缺退出通道

- **触发**：`Isolate.spawn`（或 Worker）直接传入匿名闭包，隐式捕获了外层 `Completer` / `State` / `BuildContext`，且未注册 `onError` 与 `onExit` 端口。
- **后果**：运行时直接抛 `Illegal argument in isolate message: object is unsendable`；若异常发生在入口包装外或进度回调抛错，`completer.future` 永不完成，模态进度窗与业务锁永久卡死、`ReceivePort` 泄漏。
- **修法**：使用顶层入口函数 + 纯数据 record 参数传 `SendPort`；同时挂载 `onError` 与 `onExit` 端口在 `finally` 中统一 cancel/close；UI 进度回调外包 `try/catch`。
- **最小检验**：真实触发一次带进度回调的 `Isolate.spawn` 完成路径 + 一次回调抛错/异常退出路径，验证 Future 必能结束且端口已释放。

## 6 · 异步弹窗在 `finally` 中同步 `dispose` 监听源

- **触发**：`showDialog` / `showAppDialog` 启动异步退场动画后，`finally` 里先 `navigator.pop()` 紧接着同步调 `progress.dispose()`，且 `closed` 标志只在 `whenComplete` 里置位。
- **后果**：弹窗退场动画帧或迟到的异步进度回调访问已销毁的 `ValueNotifier`，抛出 `used after being disposed` 异常；若任务同步/快速失败，弹窗首帧未建完就崩。
- **修法**：新增 `active` 门禁在 `finally` 立即置 `false` 拦住迟到回调；`progress.dispose()` 仅在弹窗路由的 `whenComplete`（确认退场完毕）或 `dialogShown == false` 分支执行。
- **最小检验**：模拟同步立刻抛错的 task 与退场前迟到 10ms 的进度回调，验证 0 个 `FlutterError`。
