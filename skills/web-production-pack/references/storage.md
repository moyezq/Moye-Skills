# 对象存储

命中「本包已择入，且在读写 OSS / 对象存储 / 签名 URL」时读。

完成标准：Bucket 私有；AK/SK 只在服务端；签名 URL 有效期 ≤ 5 分钟；签名接口要鉴权。

## 方案

私有 Bucket + 后端签发临时 URL。前端只拿 URL 去拉对象，不拿密钥。

```python
# ✅
url = bucket.sign(key, expires=300)
return {"url": url}

# ❌
return {"ak": AK, "sk": SK, "bucket": "public-read"}
```

## 红线

- Bucket 不公开读。
- AK/SK 不写进前端代码，不打进 Docker 镜像，不放进 `VITE_` / 前端环境变量。
- 签名有效期不超过 5 分钟。
- 签发接口走鉴权，不放在 `/public/api/`。

```ts
// ✅
const { url } = await http<{ url: string }>('/api/files/sign', { key })

// ❌
const url = `https://oss.example.com/${key}?expires=86400`
const ak = import.meta.env.VITE_OSS_AK
```
