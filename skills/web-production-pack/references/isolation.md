# 功能数据隔离

命中「本包已择入，且在加业务功能、建表、加路由」时读。

完成标准：每个业务功能自己的表、自己的模型、自己的 `/api/<feature-name>/` 前缀，不和别的功能共用一张表或同一套路由前缀。

## 三层独立

- 数据表独立：一个功能一张表。
- API 独立：前缀 `/api/<feature-name>/`。
- 数据模型独立：一个功能一套模型。

| 概念 | 规范 | 示例 |
|------|------|------|
| 数据库表 | `<feature>_history` 或 `<feature>_records` | `remove_text_history` |
| API 前缀 | `/api/<feature-name>/` | `/api/remove-text/` |
| 数据模型 | `<Feature>Record` | `RemoveTextRecord` |
| 存储目录 | `storage/<feature-name>/` | `storage/remove-text/` |

```python
# ✅
app.include_router(remove_text.router, prefix="/api/remove-text")
# remove_text_history 只给去字功能用

# ❌
app.include_router(remove_text.router, prefix="/api")
# 去字记录和翻译记录塞进同一张 jobs 表
```

## 响应信封

面向用户的 JSON 接口用同一形状：

```ts
// ✅
interface ApiResponse<T> {
  success: boolean
  data?: T
  error?: string
  meta?: { total: number; page: number; limit: number }
}

return { success: true, data: record }

// ❌
return record                    # 有的接口裸对象
return { code: 0, result: record }  # 另一套字段
```
