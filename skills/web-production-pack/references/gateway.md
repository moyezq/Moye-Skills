# Nginx 统一入口

命中「本包已择入，且在写反代、路径分流、本地多容器入口」时读。

完成标准：对外只暴露 80/443；`/`、`/api/`、`/public/api/` 三类前缀分清；前端 SPA 回退 `index.html`。

## 路径

| 类别 | 路径前缀 | 说明 |
|------|---------|------|
| 前端 SPA | `/` | 用户端单页 |
| 认证后 API | `/api/` | 需 JWT |
| 公开 API | `/public/api/` | 登录 / 注册 / 刷新以外的公开接口 |

```nginx
# ✅
location /api/ {
    proxy_pass http://backend:8000;
    proxy_set_header Accept-Encoding "";
}
location / {
    try_files $uri $uri/ /index.html;
}

# ❌
location / {
    proxy_pass http://backend:8000;   # 前端与 API 混在一个前缀
}
```

## 反代

- 多服务容器化项目：统一入口 80/443，按路径分发到不同容器。
- Docker 里 `sendfile off`。
- 每个 `proxy` location 加 `proxy_set_header Accept-Encoding ""`。
- 静态文件加 `add_header` 强制 buffered I/O。

## 本地模拟

Nginx 听 `localhost:80` + 多容器 compose + 源码 Volume 热挂载。业务容器不直接对公网暴露数据库或 Redis 端口。

```yaml
# ✅
services:
  nginx:
    ports: ["80:80"]
  db:
    expose: ["5432"]

# ❌
services:
  db:
    ports: ["5432:5432"]   # 数据库端口对宿主机公开
```
