# 运行 Playwright 测试

运行 Playwright 测试用 `npx playwright test`，或包管理器脚本。不想打开交互式 HTML 报告时，设环境变量 `PLAYWRIGHT_HTML_OPEN=never`。

```bash
# 跑全部测试
PLAYWRIGHT_HTML_OPEN=never npx playwright test

# 用自定义 npm 脚本跑全部测试
PLAYWRIGHT_HTML_OPEN=never npm run special-test-command
```

# 调试 Playwright 测试

调试失败测试时，加 `--debug=cli`。命令会在测试开头暂停，并打印调试说明。

**重要**：把命令放到后台跑，一直看到输出里出现 "Debugging Instructions"。结束后务必停掉该命令。

说明里会给出会话名，再用 `playwright-cli` attach 该会话并探索页面。

```bash
# 跑测试
PLAYWRIGHT_HTML_OPEN=never npx playwright test --debug=cli
# ...
# ... "tw-abcdef" 会话的调试说明 ...
# ...

# Attach 到测试
playwright-cli attach tw-abcdef
```

探索和找修复时，让测试继续在后台跑着。
测试在开头就暂停，所以你应单步前进，或停在最可能出问题的位置。

用 `playwright-cli` 做的每个动作都会生成对应的 Playwright TypeScript 代码。
代码会出现在输出里，可直接拷进测试。多数时候要改的是某个 locator 或断言，也可能是应用本身的 bug。自行判断。

修好测试后，停掉后台测试运行。再跑一遍确认通过。

## 测试产物与隔离

- trace、截图、`test-results*` 是调试产物：只写到已 ignore 的输出目录；日常运行用默认输出，排障才开 trace；收尾清理临时 trace，再跑最终门禁。
- 先跑受影响 spec，再跑全量；全量至少连续两次通过再收尾。
- 声称走 mock 的用例核对真实网络：真实写请求（POST / PUT / PATCH / DELETE）应为 0；只读真实依赖记入测试缺口并补 mock，不用真实账号写业务数据。trace 会把 `route.fulfill` 的 mock 请求也记成网络事件，不能只看 trace 里有没有写请求；真实网络用服务端访问日志 / 代理日志按时间窗口统计（窗口内写请求 0，只读 GET 按接口归类）。全量可跑一遍 `--trace=on` 看 mock 覆盖，跑完清理 trace。
- 新页面挂载新读接口时，所有会进入该页面的 spec 都要补 mock，否则旧 spec 会漏到真实 API 或触发会话失效；同一数据同时出现在列表与摘要侧栏时，用 `tabpanel` / `region` 等容器限定 locator，避免同名文案 strict mode。
