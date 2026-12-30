# Python 测试特殊场景与测试基础设施

日常写法（测试结构与命名、断言与异常、参数化、fixture 与清理、基础 mock、测试标记）见 [pytest-patterns.md](./pytest-patterns.md)。

## 异步与并发

```python
import asyncio
import pytest

async def fetch_data(url: str) -> dict:
    await asyncio.sleep(0.1)
    return {"url": url, "data": "result"}


@pytest.mark.asyncio
async def test_fetch_data():
    result = await fetch_data("https://api.example.com")
    assert result["url"] == "https://api.example.com"
    assert "data" in result


@pytest.mark.asyncio
async def test_concurrent_fetches():
    urls = ["url1", "url2", "url3"]
    results = await asyncio.gather(*(fetch_data(url) for url in urls))
    assert len(results) == 3
    assert all("data" in result for result in results)
```

## monkeypatch

用 `monkeypatch` 改环境变量、对象属性或函数；它会在测试结束后自动还原。

```python
def test_database_url_custom(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://localhost/test")
    assert get_database_url() == "postgresql://localhost/test"


def test_database_url_not_set(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    assert get_database_url() == "sqlite:///:memory:"


def test_monkeypatch_attribute(monkeypatch):
    config = Config()
    monkeypatch.setattr(config, "api_key", "test-key")
    assert config.get_api_key() == "test-key"
```

## 时间控制与重试

测试重试逻辑时用 mock 的 `side_effect` 控制前几次失败、最后一次成功。

```python
from unittest.mock import Mock

def test_retries_on_transient_error():
    client = Mock()
    client.request.side_effect = [
        ConnectionError("Failed"),
        ConnectionError("Failed"),
        {"status": "ok"},
    ]

    service = ServiceWithRetry(client, max_retries=3)
    result = service.fetch()

    assert result == {"status": "ok"}
    assert client.request.call_count == 3


def test_gives_up_after_max_retries():
    client = Mock()
    client.request.side_effect = ConnectionError("Failed")

    service = ServiceWithRetry(client, max_retries=3)

    with pytest.raises(ConnectionError):
        service.fetch()

    assert client.request.call_count == 3
```

时间相关逻辑用 freezegun 冻结时钟。

```python
from datetime import datetime
from freezegun import freeze_time

@freeze_time("2026-01-15 10:00:00")
def test_token_expiry():
    token = create_token(expires_in_seconds=3600)
    assert token.expires_at == datetime(2026, 1, 15, 11, 0, 0)


def test_with_time_travel():
    with freeze_time("2026-01-01") as frozen_time:
        item = create_item()
        assert item.created_at == datetime(2026, 1, 1)

        frozen_time.move_to("2026-01-15")
        assert item.age_days == 14
```

## 临时文件与目录

落盘测试优先用项目已有的目录夹具；没有时自己补一个不带 `mode` 的建法。不要用 `tmp_path`、`tempfile.mkdtemp()` 或 `TemporaryDirectory()`：它们建的目录带 `0o700`，受限权限下会 `PermissionError`。

```python
import tempfile
from pathlib import Path
import pytest

@pytest.fixture
def work_dir(request):
    root = Path(tempfile.gettempdir()) / "myproject-tests" / request.node.name
    root.mkdir(parents=True, exist_ok=True)
    yield root
    for path in root.iterdir():
        path.unlink()
    root.rmdir()


def test_file_operations(work_dir):
    test_file = work_dir / "test_data.txt"
    save_data(test_file, "Hello, World!")

    assert test_file.exists()
    assert load_data(test_file) == "Hello, World!"
```

## 数据库与共享夹具

多个测试文件共用的夹具放到 `conftest.py`；数据库用内存引擎，测试结束关闭 session。

```python
# tests/conftest.py
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

@pytest.fixture(scope="function")
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


def test_create_user(db_session):
    user = User(name="Test User", email="test@example.com")
    db_session.add(user)
    db_session.commit()

    assert user.id is not None
    assert user.name == "Test User"


def test_unique_email_constraint(db_session):
    from sqlalchemy.exc import IntegrityError

    db_session.add(User(name="User 1", email="same@example.com"))
    db_session.commit()
    db_session.add(User(name="User 2", email="same@example.com"))

    with pytest.raises(IntegrityError):
        db_session.commit()
```

按目录拆分自动夹具：根 `conftest.py` 只放显式夹具，`tests/api`、`tests/integration` 在自己的 `conftest.py` 里用 autouse 包装，`tests/unit` 不引用 DB 夹具；只依赖 Redis 的用例自带 flush。

```python
# tests/conftest.py —— 显式夹具，不加 autouse
@pytest.fixture
def db_session():
    ...  # 连测试库；yield 后回滚或关会话

# tests/integration/conftest.py（tests/api/conftest.py 同理）—— 只有这些目录自动清库
@pytest.fixture(autouse=True)
def _clean_db(db_session):
    ...  # 每个测试开始前清一次；结束后不再重复清
    yield

# tests/unit/ 不加载 db_session：不连库、不迁移、不清理

# tests/integration/test_cache.py —— Redis-only 用例自带的 flush
@pytest.fixture(autouse=True)
def _flush_redis(redis_client):
    redis_client.flushdb()
    yield
```

不要用 session 级 autouse 去迁就整个 `tests/`：它在会话开始就迁移或清库，纯单测也跟着付启动成本。

参数化夹具让同一个测试跑多套后端：

```python
@pytest.fixture(params=["sqlite", "postgresql", "mysql"])
def db_backend(request):
    return request.param

def test_with_db_backend(db_backend):
    assert db_backend in ["sqlite", "postgresql", "mysql"]
```

## 基于性质的测试

用 hypothesis 生成输入，验证对任意输入都成立的性质。

```python
from hypothesis import given, strategies as st

def reverse_string(s: str) -> str:
    return s[::-1]

@given(st.text())
def test_reverse_twice_is_original(s):
    assert reverse_string(reverse_string(s)) == s

@given(st.lists(st.integers()))
def test_sorted_list_properties(items):
    sorted_items = sorted(items)
    assert len(sorted_items) == len(items)
    assert set(sorted_items) == set(items)
    assert all(sorted_items[i] <= sorted_items[i + 1] for i in range(len(sorted_items) - 1))
```

## 覆盖率、CI 与 pytest 配置

```bash
pytest --cov=myapp tests/
pytest --cov=myapp --cov-report=html tests/
pytest --cov=myapp --cov-fail-under=80 tests/
pytest --cov=myapp --cov-report=term-missing tests/
```

```yaml
# .github/workflows/test.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install dependencies
        run: |
          pip install -e ".[dev]"
          pip install pytest pytest-cov
      - name: Run tests
        run: pytest --cov=myapp --cov-report=xml
```

```ini
# pytest.ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
faulthandler_timeout = 300
faulthandler_exit_on_timeout = true
addopts =
    -v
    --strict-markers
    --tb=short
    --cov=myapp
    --cov-report=term-missing
markers =
    slow: marks tests as slow
    integration: marks integration tests
    unit: marks unit tests
    e2e: marks end-to-end tests
```

使用 `pyproject.toml` 时放在 `[tool.pytest.ini_options]`，标记与配置项保持同一份：

```toml
# pyproject.toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
addopts = ["-v", "--strict-markers", "--tb=short"]

[tool.coverage.run]
source = ["myapp"]
omit = ["*/tests/*", "*/migrations/*"]
```
