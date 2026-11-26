# 容器与上云

命中「本包已择入，且在写 compose / Dockerfile / 生产部署 / 删容器」时读。

完成标准：公网只开 80/443；密钥走 Secret / `--env-file`；容器命令写全参数；不把 `latest` 用于生产。

## 上云清单

- 网络：公网只开 80/443；数据库与 Redis 端口不暴露公网；SSH IP 白名单；安全组默认 Deny All。
- 数据：业务账号不做 DROP / ALTER / TRUNCATE；root 仅限 localhost；密码 ≥ 16 位。
- Redis：`requirepass` + ACL + 禁用高危命令 + `protected-mode yes`。
- 应用：生产关闭 DEBUG；错误栈不回前端；统一限流；审计日志。
- 容器：非 root；最小基础镜像；`readOnlyRootFilesystem`。
- CI/CD：路径感知触发；双标签；构建前 lint + test。
- 日志：轮转 10m / 3 份；磁盘 ≥ 80% 告警。
- 每日备份，并验证能恢复。

```yaml
# ✅
ports:
  - "80:80"
  - "443:443"

# ❌
ports:
  - "3306:3306"
  - "6379:6379"
```

## 容器操作

- 删除 / 停止写明容器名或 ID，不通配符批量来。
- 不强制删除运行中的生产容器。
- 镜像带版本标签，生产不用 `latest`。
- 环境变量走 `--env-file` 或 Secret，命令行不跟明文密钥。
- 删除前先记下容器名、镜像、挂载。

```text
# ✅
docker stop api-1
docker rm api-1

# ❌
docker rm -f $(docker ps -aq)
docker run -e MYSQL_PASSWORD=secret123 ...
```

## 黑名单

- 批量强制删除全部容器 / 镜像。
- 生产环境 `docker rm -f`。
- 容器挂载 `/`、`/etc`、`/root`。
- 运行来源不明的镜像。
- 未确认就改生产容器的重启策略或配额。
- 生产容器内 `rm -rf`。
- 跨环境无确认批量操作。
