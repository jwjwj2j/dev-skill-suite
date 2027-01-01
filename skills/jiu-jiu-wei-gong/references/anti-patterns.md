# 十问反例库

用途：判「这一问算不算命中」拿不准时，按编号查。每例都是**看起来合理、时机错了**的改动——先认出「看起来对在哪」，才认得出错在哪。

---

## 1 · 契约悬空：注释承诺验签，实现只解码

```python
# ❌
def verify_token(token: str) -> User | None:
    """校验签名与过期时间；通过返回 User，否则 None。"""
    payload = jwt.decode(token, options={"verify_signature": False})
    return User(**payload)

# ✅
def verify_token(token: str) -> User | None:
    """校验签名与过期时间；通过返回 User，否则 None。"""
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
    except jwt.PyJWTError:
        return None
    return User(**payload)
```

**错在哪**：注释和类型承诺「验签 + 过期」，实现一行都没做。伪造 token 也能过。

---

## 2 · 未接线：抛出了新错误码，对外那张表没加

```ts
// ❌ 服务层抛出了 ORDER_EXPIRED，但 codes.ts / error-mapper.ts / locales 都没加
throw new AppError('ORDER_EXPIRED', '订单已超时，请重新下单');
// ✅ 三处同改；集成测试断言客户端拿到的是 ORDER_EXPIRED 而非 UNKNOWN
```

**错在哪**：契约是「对外公布的那张清单」，少半张表消费方永远只看到未知错误。

---

## 3 · 状态只写一半：缓存只写不失效

```ts
// ❌ updateProfile 落库成功却没删 cache.del(`profile:${id}`)
async function updateProfile(id: string, data: ProfileInput) {
  return db.user.update({ where: { id }, data });
}
```

**错在哪**：读路径命中、写路径成功，各测各绿，唯独改完后一小时内全是旧值。

---

## 4 · 错误吞掉：断网被伪装成「没有订单」

```ts
// ❌
async function listOrders(userId: string) {
  try { return await api.get(`/orders?user=${userId}`); }
  catch { return []; }
}
// ✅ 让失败就是失败，由调用方区分「加载失败可重试」与「暂无订单」
```

---

## 5 · 分支缺臂：`default` 把新状态吞成「未知」

```ts
// ❌ 新增 'refunding' 状态落入 default: <Unknown />
// ✅ 显式补 case 'refunding'，并在联合类型 default 中用 const _never: never = status 保证编译期红
```

---

## 6 · 边界平移：3 月 31 日被排除在「3 月统计」外

```ts
// ❌ where: { createdAt: { gte: '2026-03-01', lt: '2026-03-31' } }
// ✅ where: { createdAt: { gte: '2026-03-01', lt: '2026-04-01' } }
```

---

## 7 · 并发与顺序：双击提交生成两单

```ts
// ❌ 只加前端防抖，网络重试/双标签页照样绕过生成两单
// ✅ 服务端幂等：唯一约束 (userId, cartId, status<>'cancelled')，重复提交返回同一单
```

---

## 8 · 无上限：测试库 200 行，生产 80 万行

```ts
// ❌ SELECT * FROM users 全量返回
// ✅ 分页/流式 + 条数上限 + 查询超时，超上限走异步导出任务
```

---

## 9 · 近似冒充精确：子串匹配冒充角色判断

```ts
// ❌ const canDelete = user.roles.some(r => r.includes('admin')); // 误放 not_admin
// ✅ const canDelete = user.roles.some(r => r === 'admin' || r === 'owner');
```

---

## 10 · 验收空转：把被测逻辑 mock 掉，再断言 mock

```ts
// ❌ mock getPrice 返回 100 后断言 calculateTotal 为 100（实测只验证了 mock 配置）
// ✅ 用真实价目 fixture 输入多商品组合，改动实现任意一行测试必红
```

---

## 11 · 生命周期漏清（第 3 / 7 问）：旧异步请求晚返回覆盖新状态，且监听未解绑

```ts
// ❌ 快速输入 "a" → "ab"，慢响应 "a" 覆盖 "ab"；且每次重渲染叠加 keydown 监听
useEffect(() => {
  fetch(`/api/search?q=${query}`).then(r => r.json()).then(setResults);
  window.addEventListener('keydown', onEsc);
}, [query]);

// ✅ AbortController 取消旧请求 + cleanup 成对解绑监听
useEffect(() => {
  const ctrl = new AbortController();
  fetch(`/api/search?q=${encodeURIComponent(query)}`, { signal: ctrl.signal })
    .then(r => r.json()).then(setResults)
    .catch(err => { if (err.name !== 'AbortError') setError(err); });
  window.addEventListener('keydown', onEsc);
  return () => { ctrl.abort(); window.removeEventListener('keydown', onEsc); };
}, [query, onEsc]);
```

---

## 12 · 权限边界缺臂（第 5 问）：查到了数据却没验归属（IDOR）

```ts
// ❌ 仅验 requireAuth，直接按 URL 参数 id 取消他人订单
app.delete('/api/orders/:id', requireAuth, async (req, res) => {
  await db.order.update({ where: { id: req.params.id }, data: { status: 'cancelled' } });
});

// ✅ 条件强制绑定归属用户与合法前置状态，未命中返回 404
const updated = await db.order.updateMany({
  where: { id: req.params.id, userId: req.user.id, status: 'pending' },
  data: { status: 'cancelled' },
});
if (updated.count === 0) return res.status(404).json({ error: 'ORDER_NOT_FOUND' });
```

---

## 共性

这些例子没有一个是「明显错误」。它们都穿对了衣服：类型正确、命名合理、happy path 通过。判断方法只有一条：把最小实例代进去，问「承诺的那句话，代码做到了吗」。
