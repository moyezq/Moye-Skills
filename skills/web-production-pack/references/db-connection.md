# 连接池心跳

命中「本包已择入，且在取用 SQL 连接 / 配置连接池」时读。

完成标准：每次取用前能探测到连接活着；池子开 `pre_ping`；客户端心跳短于服务端 `wait_timeout`。

## 三防

1. 取用前 `ping()` / `SELECT 1`，不信本地 `open` / `connected` 标记。
2. 连接池：`pool_pre_ping=True`，`pool_recycle=3600`。
3. 客户端心跳间隔 < MySQL `wait_timeout`。

```python
# ✅
engine = create_engine(url, pool_pre_ping=True, pool_recycle=3600)

# ❌
if conn.open:
    return conn.execute(sql)   # 服务端早已断开，本地仍显示 open
```
