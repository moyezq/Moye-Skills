# Python 测试日常写法

写 pytest 用例时的常用模式。异步与并发、monkeypatch、时间控制与重试、临时目录、数据库与共享夹具、覆盖率、CI 与 pytest 配置见 [pytest-advanced.md](./pytest-advanced.md)；什么时候该 mock 见 [mocking.md](./mocking.md)。

## 测试结构与命名

- 一条用例只验一个用户可见事实；按 Arrange（准备）→ Act（执行）→ Assert（断言）组织。
- 命名 `test_<unit>_<scenario>_<expected>`，把输入和预期写进名字。
- 不让测试之间共享状态；每个测试自己准备、自己清理。

```python
def test_add_two_numbers_returns_sum():
    result = add(2, 3)
    assert result == 5

def test_add_negative_numbers_returns_sum():
    assert add(-1, 1) == 0
```

## 测试组织

项目已有测试目录就跟它；没有时用 pytest 约定的 `tests/`。

```text
tests/
├── conftest.py           # 共享夹具
├── test_unit/
│   ├── test_models.py
│   └── test_utils.py
├── test_integration/
│   └── test_api.py
└── test_e2e/
    └── test_workflows.py
```

按测试类型分目录：单元测试放 `test_unit/`，组件交互放 `test_integration/`，端到端流程放 `test_e2e/`。

## 断言与异常

主断言写业务事实。状态码、`error is None`、`content` 非空这类只作附加断言。

```python
def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError, match="division by zero"):
        divide(10, 0)

def test_invalid_int_message():
    with pytest.raises(ValueError) as exc_info:
        int("not a number")
    assert "invalid literal" in str(exc_info.value)
```

断言异常类型时同时断言可观察的行为或消息；不要只断言「抛了异常」。

## 参数化

同一逻辑多组输入用参数化，必要时用 `pytest.param(..., id=...)` 给用例起名。

```python
@pytest.mark.parametrize("value,expected", [
    pytest.param(1, True, id="positive"),
    pytest.param(0, False, id="zero"),
    pytest.param(-1, False, id="negative"),
])
def test_is_positive(value, expected):
    assert (value > 0) == expected
```

清单驱动的参数化允许，但 docstring 要写明它覆盖的是「清单里的每一项」。

## fixture 与清理

用 `yield` 夹具提供资源并在测试后清理；scope 按资源成本选，默认函数级。

```python
@pytest.fixture
def db():
    database = Database("sqlite:///:memory:")
    database.connect()
    yield database
    database.disconnect()


@pytest.fixture(scope="session")
def app_config():
    return {
        "database_url": "postgresql://localhost/test",
        "api_key": "test-key",
        "debug": True,
    }


def test_database_query(db):
    results = db.query("SELECT * FROM users")
    assert len(results) == 1
```

共享夹具放到 `tests/conftest.py`，不要在每个测试文件里复制定义；`conftest` 与数据库夹具见 [pytest-advanced.md](./pytest-advanced.md)。

## 基础 mock

mock 外部依赖，不 mock 被测对象自己。具体该 mock 什么见 [mocking.md](./mocking.md)。

```python
from unittest.mock import Mock, patch

class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def get_user(self, user_id: int) -> dict:
        response = requests.get(f"{self.base_url}/users/{user_id}")
        response.raise_for_status()
        return response.json()


def test_get_user_success():
    client = APIClient("https://api.example.com")
    mock_response = Mock()
    mock_response.json.return_value = {"id": 1, "name": "John Doe"}
    mock_response.raise_for_status.return_value = None

    with patch("requests.get", return_value=mock_response) as mock_get:
        user = client.get_user(1)

    assert user["id"] == 1
    mock_get.assert_called_once_with("https://api.example.com/users/1")
```

## 测试标记

用标记区分慢测试、集成测试和预期失败；标记要登记进 `pytest.ini` 的 `markers` 并开 `--strict-markers`。

```python
@pytest.mark.slow
def test_slow_operation():
    ...

@pytest.mark.integration
def test_database_integration():
    ...

@pytest.mark.skipif(os.name == "nt", reason="Unix only test")
def test_unix_specific():
    ...

@pytest.mark.xfail(reason="Known bug #123")
def test_known_bug():
    ...
```

```bash
pytest -m slow          # 只跑慢测试
pytest -m integration   # 只跑集成测试
pytest -m "not slow"    # 跳过慢测试
```

## 测试设计原则

- 每个测试只验证一个行为；失败时能一眼定位是哪条行为坏了。
- 始终测试错误路径，不只测正常路径。
- 断言行为，不抄实现或文档的措辞；预期值要有独立基准。

```python
def test_get_user_raises_not_found():
    with pytest.raises(UserNotFoundError) as exc_info:
        service.get_user("nonexistent-id")
    assert "nonexistent-id" in str(exc_info.value)
```
