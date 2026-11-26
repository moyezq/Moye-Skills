# 旁路缓存

命中「本包已择入，且在读写 Redis / 缓存」时读。

完成标准：读走 Cache Aside；写先更新库再删缓存；每条 Key 有 TTL；Redis 挂掉服务仍能读库。

## 读写

- 读：缓存 → 命中返回；未命中查库 → 写缓存（设 TTL）。
- 写：先更新库 → 再删除缓存。不先删缓存再更新库。

```python
# ✅
row = redis.get(key)
if row is None:
    row = db.fetch(id)
    redis.setex(key, ttl, row)
return row

db.update(id, payload)
redis.delete(key)

# ❌
redis.delete(key)
db.update(id, payload)   # 删完还没写上，并发读会把旧值打回缓存
```

## 强制

- 所有缓存设 TTL。
- Key 命名：`{业务模块}:{功能}:{唯一标识}`。
- 只存原始数据，不存渲染结果。
- 单个 Key < 1MB。
- 热点 Key 用互斥锁（SETNX）防击穿。
- Redis 不可用时回源数据库，不把整个服务拉倒。

```text
# ✅
order:detail:9527

# ❌
html:homepage
order_detail_9527_full_page
```

## 穿透

参数先校验；再布隆过滤器或空值短 TTL 缓存。不把任意用户输入直接当 Key 去打库。
