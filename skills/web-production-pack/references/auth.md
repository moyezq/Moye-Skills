# JWT 双 Token

命中「本包已择入，且在写登录 / 鉴权 / 刷新」时读。

完成标准：Access Token 只在前端内存；Refresh Token 只走 HttpOnly Cookie；公开接口不带 AT；401 先刷新再重试。

## 令牌

| 令牌 | 格式 | 放哪 | 有效期 | 用途 |
|------|------|------|--------|------|
| Access Token (AT) | JWT (HMAC-SHA256) | 前端内存变量 | 15 分钟 | `Authorization: Bearer` |
| Refresh Token (RT) | JWT 或随机字符串 | 后端 HttpOnly Cookie | 7–30 天 | 刷新 AT |

```ts
// ✅
let accessToken: string | null = null
headers.set('Authorization', `Bearer ${accessToken}`)

// ❌
localStorage.setItem('access_token', at)
sessionStorage.setItem('jwt', at)
```

## 前端

- AT 只放模块级内存变量，不写 localStorage / sessionStorage / IndexedDB。
- 每次请求从内存取 AT，放入 `Authorization: Bearer <AT>`。
- 接口 401 → 调 `/api/auth/refresh`（浏览器自动带 RT Cookie）→ 写入新 AT → 重试原请求。
- 刷新失败 → 清 AT → 跳登录页。
- 登录 / 注册 / 重置密码走 `/public/api/`，不带 JWT。

```ts
// ✅
if (res.status === 401) {
  const next = await refreshAccessToken()
  accessToken = next
  return retry(orig)
}

// ❌
if (res.status === 401) redirect('/login')  // 不刷新就踢出
```

## 后端

- AT 签发 HMAC-SHA256，声明含 `user_id`、`role`、`exp`、`iat`。
- RT 存 Redis `rt:{token}→{user_id, role}`，或数据库持久化。
- 鉴权中间件：解析 `Authorization: Bearer` → 验签 → 查用户状态 → 放行。
- `POST /api/auth/refresh` 不走 AT 中间件，只验 RT Cookie。
- 与用户绑定的接口全部纳入 JWT；公开接口只留在 `/public/api/`。

```python
# ✅
payload = jwt.decode(at, key, algorithms=["HS256"])
if payload["exp"] < now():
    raise Unauthorized()

# ❌
user_id = json.loads(base64.b64decode(at.split(".")[1]))["user_id"]  # 不验签
```
