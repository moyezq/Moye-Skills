# 异步任务状态

命中「本包已择入，且业务是提交→等待→完成」时读。

完成标准：状态只以数据库为准；更新带前置状态条件；前端启动时从后端恢复，不用本地默认值盖掉中间态。

## 真相源

状态写入数据库。禁止只靠前端 state / ref / 内存变量维护任务状态。

状态机：`pending → processing → completed / failed / timeout`。

```sql
-- ✅
UPDATE tasks SET status='completed' WHERE id=? AND status='processing'

-- ❌
UPDATE tasks SET status='completed' WHERE id=?
```

## 前端

初始化从后端拉当前状态。本地默认值只在后端确认「没有这条任务」时使用。

```ts
// ✅
const { data: task } = useTask(id)  // 进页就问后端

// ❌
const [status, setStatus] = useState('pending')  // 刷新页面把 processing 盖成 pending
```

## 超时

后端定时扫描逾期仍为 `processing` 的任务，标为 `timeout`。前端不自己把超时写进库。
