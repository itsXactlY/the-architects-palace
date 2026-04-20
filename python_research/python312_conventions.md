# Modern Python 3.12+ Coding Conventions

Research compiled from official documentation and best practices.


## Table of Contents


### TYPE HINTS
1. Use `type` statement (PEP 695) for type aliases instead of `TypeAlias` annotation
2. Use `TypeGuard` or `TypeIs` for type narrowing functions
3. Use `ParamSpec` and `Concatenate` for decorator typing
4. Use `TypeVarTuple` for variadic generics (PEP 646)

### PROTOCOLS
5. Use Protocol classes for structural subtyping instead of ABC when interface matters more than inheritance
6. Use `@runtime_checkable` when you need `isinstance()` checks with protocols

### DATACLASSES
7. Use `frozen=True` for immutable value objects
8. Use `slots=True` for memory efficiency (Python 3.10+)
9. Use `__post_init__` for validation and computed fields
10. Use `field(default_factory=...)` for mutable defaults

### ASYNC
11. Use `asyncio.TaskGroup` (Python 3.11+) for structured concurrency
12. Use async context managers for resource management
13. Use async generators for streaming data

### ERROR HANDLING
14. Create custom exception hierarchies with clear inheritance
15. Use exception chaining with `from` to preserve context

### TESTING
16. Use pytest fixtures with `scope` for expensive resources
17. Use `@pytest.mark.parametrize` for data-driven tests
18. Use Hypothesis for property-based testing

### PACKAGING
19. Use `pyproject.toml` as single source of project configuration
20. Use `src` layout to prevent import confusion

### LOGGING
21. Use structured logging with structlog for JSON output
22. Use `logging.config.dictConfig` for flexible configuration

### CONFIGURATION
23. Use pydantic-settings for environment-based configuration
24. Use `SettingsConfigDict` with secrets directory for sensitive data

### API DESIGN
25. Use FastAPI dependency injection for shared logic
26. Use Pydantic response models for validation and documentation
27. Use cursor-based pagination for large datasets
28. Use `APIRouter` for modular endpoint organization

### ASYNC
29. Use `asyncio.run()` as the main entry point

### TESTING
30. Use `pytest.mark.skip` and `pytest.mark.xfail` for conditional skipping
31. Use `unittest.mock.AsyncMock` for async function mocking

### LOGGING
32. Use `extra` parameter for structured logging context

### ERROR HANDLING
33. Use `ExceptionGroup` (Python 3.11+) for multiple concurrent errors

### CONFIGURATION
34. Use `@field_validator` for custom validation in Pydantic v2

### API DESIGN
35. Use `BackgroundTasks` for post-response processing
36. Use `StreamingResponse` for large file downloads

### ASYNC
37. Use `asyncio.Semaphore` for rate limiting concurrent operations

### LOGGING
38. Avoid string formatting in log messages

---
---

## 1. [TYPE HINTS] Use `type` statement (PEP 695) for type aliases instead of `TypeAlias` annotation

**Code Example:**
```python
# Python 3.12+
type Vector = list[float]
type Matrix = list[Vector]

def scale(scalar: float, vector: Vector) -> Vector:
    return [scalar * num for num in vector]

# Old style (still valid but less clear)
from typing import TypeAlias
Vector: TypeAlias = list[float]
```

**Source:** https://docs.python.org/3/library/typing.html#type-aliases

**Why:** The `type` statement is more readable, creates a real type alias at runtime, and enables forward references without quotes.

---

## 2. [TYPE HINTS] Use `TypeGuard` or `TypeIs` for type narrowing functions

**Code Example:**
```python
from typing import TypeGuard, TypeIs

def is_str_list(val: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(x, str) for x in val)

def is_string(val: str | int) -> TypeIs[str]:
    return isinstance(val, str)

# Usage
items: list[object] = ["a", "b"]
if is_str_list(items):
    # items is narrowed to list[str]
    print(items[0].upper())
```

**Source:** https://docs.python.org/3/library/typing.html#typing.TypeGuard

**Why:** Enables static type checkers to understand runtime type checks and narrow union types safely.

---

## 3. [TYPE HINTS] Use `ParamSpec` and `Concatenate` for decorator typing

**Code Example:**
```python
from typing import Callable, ParamSpec, TypeVar, Concatenate

P = ParamSpec("P")
R = TypeVar("R")

def add_logging(func: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@add_logging
def greet(name: str, age: int) -> str:
    return f"Hello {name}, age {age}"
```

**Source:** https://docs.python.org/3/library/typing.html#typing.ParamSpec

**Why:** Preserves original function signature in decorators, enabling proper type checking of decorated functions.

---

## 4. [TYPE HINTS] Use `TypeVarTuple` for variadic generics (PEP 646)

**Code Example:**
```python
from typing import TypeVarTuple, Generic

Ts = TypeVarTuple("Ts")

class Array(Generic[*Ts]):
    def __init__(self, shape: tuple[*Ts]) -> None:
        self.shape = shape

# Usage
arr: Array[int, int, int] = Array((3, 4, 5))
```

**Source:** https://docs.python.org/3/library/typing.html#typing.TypeVarTuple

**Why:** Enables typing of functions/classes that operate on variable-length type sequences, essential for array/tensor libraries.

---

## 5. [PROTOCOLS] Use Protocol classes for structural subtyping instead of ABC when interface matters more than inheritance

**Code Example:**
```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> None: ...
    def resize(self, factor: float) -> None: ...

class Circle:
    def draw(self) -> None:
        print("Drawing circle")
    def resize(self, factor: float) -> None:
        print(f"Resizing by {factor}")

# Circle satisfies Drawable without inheritance
def render(item: Drawable) -> None:
    item.draw()

render(Circle())  # OK
```

**Source:** https://peps.python.org/pep-0544/

**Why:** Enables duck typing with static safety. Classes don't need to explicitly inherit from the protocol, just implement the required methods.

---

## 6. [PROTOCOLS] Use `@runtime_checkable` when you need `isinstance()` checks with protocols

**Code Example:**
```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Sized(Protocol):
    def __len__(self) -> int: ...

# Can check at runtime
if isinstance([], Sized):
    print("List has length")  # True
```

**Source:** https://docs.python.org/3/library/typing.html#typing.runtime_checkable

**Why:** Allows runtime isinstance checks against protocols, useful for validation and dynamic dispatch.

---

## 7. [DATACLASSES] Use `frozen=True` for immutable value objects

**Code Example:**
```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: float
    y: float
    
    def distance_to(self, other: "Point") -> float:
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

p1 = Point(1.0, 2.0)
p2 = Point(3.0, 4.0)
# p1.x = 5.0  # Raises FrozenInstanceError
print(p1.distance_to(p2))
```

**Source:** https://docs.python.org/3/library/dataclasses.html#frozen-instances

**Why:** Immutable objects are safer for concurrent code, hashable by default, and prevent accidental mutation of value objects.

---

## 8. [DATACLASSES] Use `slots=True` for memory efficiency (Python 3.10+)

**Code Example:**
```python
from dataclasses import dataclass

@dataclass(slots=True)
class EfficientPoint:
    x: float
    y: float
    z: float = 0.0

# Uses __slots__ internally, less memory per instance
points = [EfficientPoint(i, i*2) for i in range(10000)]
```

**Source:** https://docs.python.org/3/library/dataclasses.html#dataclasses.dataclass

**Why:** Reduces memory usage by ~40-50% per instance and slightly improves attribute access speed.

---

## 9. [DATACLASSES] Use `__post_init__` for validation and computed fields

**Code Example:**
```python
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class User:
    name: str
    email: str
    created_at: datetime = field(default_factory=datetime.now)
    _id: int = field(init=False, repr=False)
    
    def __post_init__(self):
        if "@" not in self.email:
            raise ValueError(f"Invalid email: {self.email}")
        self._id = hash(self.email)
```

**Source:** https://docs.python.org/3/library/dataclasses.html#post-init-processing

**Why:** Enables validation after all fields are set, computing derived fields, and maintaining invariants.

---

## 10. [DATACLASSES] Use `field(default_factory=...)` for mutable defaults

**Code Example:**
```python
from dataclasses import dataclass, field

@dataclass
class Config:
    options: dict = field(default_factory=dict)
    items: list = field(default_factory=list)
    
    # Exclude from init and repr
    internal: int = field(init=False, repr=False, default=0)
```

**Source:** https://docs.python.org/3/library/dataclasses.html#mutable-default-values

**Why:** Prevents the classic mutable default argument bug where all instances share the same list/dict.

---

## 11. [ASYNC] Use `asyncio.TaskGroup` (Python 3.11+) for structured concurrency

**Code Example:**
```python
import asyncio

async def fetch_data(url: str) -> str:
    await asyncio.sleep(0.1)  # simulate network
    return f"Data from {url}"

async def main():
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(fetch_data("url1"))
        task2 = tg.create_task(fetch_data("url2"))
        task3 = tg.create_task(fetch_data("url3"))
    
    # All tasks completed here
    print(task1.result(), task2.result(), task3.result())

asyncio.run(main())
```

**Source:** https://docs.python.org/3/library/asyncio-task.html#taskgroups

**Why:** TaskGroup ensures all tasks are awaited, handles cancellation properly, and raises exception groups on failure.

---

## 12. [ASYNC] Use async context managers for resource management

**Code Example:**
```python
import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def get_connection():
    conn = await create_connection()
    try:
        yield conn
    finally:
        await conn.close()

async def query_db():
    async with get_connection() as conn:
        result = await conn.execute("SELECT ...")
        return result
```

**Source:** https://docs.python.org/3/library/contextlib.html#contextlib.asynccontextmanager

**Why:** Ensures proper cleanup of async resources (connections, locks) even when exceptions occur.

---

## 13. [ASYNC] Use async generators for streaming data

**Code Example:**
```python
import asyncio

async def async_range(start: int, stop: int):
    for i in range(start, stop):
        await asyncio.sleep(0.01)  # simulate async work
        yield i

async def process_stream():
    async for number in async_range(0, 10):
        print(number)
    
    # Or collect with list comprehension
    results = [x async for x in async_range(0, 5)]
```

**Source:** https://peps.python.org/pep-0525/

**Why:** Enables efficient processing of async data streams without loading everything into memory.

---

## 14. [ERROR HANDLING] Create custom exception hierarchies with clear inheritance

**Code Example:**
```python
class AppError(Exception):
    """Base exception for application."""
    pass

class ValidationError(AppError):
    """Input validation failed."""
    pass

class DatabaseError(AppError):
    """Database operation failed."""
    pass

class NotFoundError(DatabaseError):
    """Entity not found."""
    pass

# Usage
try:
    raise NotFoundError("User not found")
except ValidationError:
    # Handle validation
    pass
except DatabaseError:
    # Handles NotFoundError too
    pass
```

**Source:** https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions

**Why:** Allows catching at appropriate granularity, enables adding context, and creates self-documenting error types.

---

## 15. [ERROR HANDLING] Use exception chaining with `from` to preserve context

**Code Example:**
```python
def load_config(path: str) -> dict:
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError as e:
        raise ConfigError(f"Config not found: {path}") from e
    except json.JSONDecodeError as e:
        raise ConfigError(f"Invalid JSON in {path}") from e

# Exception chain preserved:
# ConfigError -> FileNotFoundError
```

**Source:** https://docs.python.org/3/tutorial/errors.html#exception-chaining

**Why:** Preserves original exception context for debugging while raising domain-specific exceptions.

---

## 16. [TESTING] Use pytest fixtures with `scope` for expensive resources

**Code Example:**
```python
import pytest

@pytest.fixture(scope="session")
def database_connection():
    """Create DB connection once per test session."""
    conn = create_connection()
    yield conn
    conn.close()

@pytest.fixture(scope="module")
def test_data():
    """Load test data once per module."""
    return load_test_data()

@pytest.fixture
def user(database_connection, test_data):
    """Fresh user per test."""
    return create_user(database_connection, test_data)
```

**Source:** https://docs.pytest.org/en/stable/fixture.html

**Why:** Scoped fixtures reduce setup/teardown overhead for expensive resources while maintaining test isolation.

---

## 17. [TESTING] Use `@pytest.mark.parametrize` for data-driven tests

**Code Example:**
```python
import pytest

@pytest.mark.parametrize("input,expected", [
    ("hello", 5),
    ("world", 5),
    ("", 0),
    ("a" * 100, 100),
])
def test_string_length(input: str, expected: int):
    assert len(input) == expected

# Multiple parameters
@pytest.mark.parametrize("x", [1, 2])
@pytest.mark.parametrize("y", [10, 20])
def test_multiply(x, y):
    assert x * y > 0
```

**Source:** https://docs.pytest.org/en/stable/parametrize.html

**Why:** Reduces test duplication, makes edge cases visible, and generates separate test cases for each parameter set.

---

## 18. [TESTING] Use Hypothesis for property-based testing

**Code Example:**
```python
from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_sorted_preserves_length(xs):
    assert len(sorted(xs)) == len(xs)

@given(st.text(), st.text())
def test_string_concat_associative(a, b):
    assert (a + b) + a == a + (b + a)

@given(st.integers(min_value=0, max_value=100))
def test_double_then_halve(n):
    assert (n * 2) // 2 == n
```

**Source:** https://hypothesis.readthedocs.io/en/latest/

**Why:** Automatically generates edge cases (empty lists, negative numbers, unicode) that manual testing misses.

---

## 19. [PACKAGING] Use `pyproject.toml` as single source of project configuration

**Code Example:**
```python
# pyproject.toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "my-package"
version = "1.0.0"
description = "My awesome package"
readme = "README.md"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.28",
    "pydantic>=2.0",
]

[project.optional-dependencies]
dev = ["pytest>=7.0", "mypy>=1.0"]

[tool.mypy]
strict = true

[tool.pytest.ini_options]
testpaths = ["tests"]
```

**Source:** https://packaging.python.org/en/latest/guides/writing-pyproject-toml/

**Why:** Single configuration file replaces setup.py, setup.cfg, requirements.txt, and tool configs. Standard since PEP 621.

---

## 20. [PACKAGING] Use `src` layout to prevent import confusion

**Code Example:**
```python
# Directory structure:
# my_project/
# ├── pyproject.toml
# ├── README.md
# ├── src/
# │   └── my_package/
# │       ├── __init__.py
# │       └── module.py
# └── tests/
#     ├── __init__.py
#     └── test_module.py

# In pyproject.toml:
[tool.setuptools.packages.find]
where = ["src"]
```

**Source:** https://packaging.python.org/en/latest/tutorials/packaging-projects/

**Why:** Prevents accidentally importing local source instead of installed package, ensuring tests run against installed version.

---

## 21. [LOGGING] Use structured logging with structlog for JSON output

**Code Example:**
```python
import structlog

logger = structlog.get_logger()

# Configure structlog
structlog.configure(
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer(),
    ],
)

# Usage - key-value pairs become JSON fields
logger.info("user_login", user_id=123, ip="192.168.1.1", success=True)
# Output: {"event": "user_login", "user_id": 123, "ip": "192.168.1.1", "success": true, "timestamp": "..."}
```

**Source:** https://www.structlog.org/en/stable/

**Why:** JSON logs are machine-parseable, searchable in log aggregators (ELK, Datadog), and support structured queries.

---

## 22. [LOGGING] Use `logging.config.dictConfig` for flexible configuration

**Code Example:**
```python
import logging.config

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "json": {
            "format": "%(asctime)s %(levelname)s %(name)s %(message)s",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "json",
            "level": "INFO",
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": "app.log",
            "maxBytes": 10_000_000,
            "backupCount": 5,
        },
    },
    "root": {"handlers": ["console", "file"], "level": "INFO"},
}

logging.config.dictConfig(LOGGING)
```

**Source:** https://docs.python.org/3/library/logging.config.html#logging-config-dictschema

**Why:** Enables runtime reconfiguration, environment-specific configs (dev vs prod), and separation of logging setup from code.

---

## 23. [CONFIGURATION] Use pydantic-settings for environment-based configuration

**Code Example:**
```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )
    
    database_url: str
    api_key: str
    debug: bool = False
    max_connections: int = 10
    allowed_hosts: list[str] = ["localhost"]

# Usage
settings = Settings()  # Loads from environment/.env
print(settings.database_url)
```

**Source:** https://docs.pydantic.dev/latest/concepts/pydantic_settings/

**Why:** Type-safe configuration with validation, automatic env var parsing, support for .env files, and clear documentation of required settings.

---

## 24. [CONFIGURATION] Use `SettingsConfigDict` with secrets directory for sensitive data

**Code Example:**
```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        secrets_dir="/var/run/secrets",
        env_prefix="APP_",
    )
    
    db_password: str  # Reads from /var/run/secrets/db_password or APP_DB_PASSWORD
    api_token: str
    
    @property
    def db_url(self) -> str:
        return f"postgresql://user:{self.db_password}@localhost/db"
```

**Source:** https://docs.pydantic.dev/latest/concepts/pydantic_settings/#secret-support

**Why:** Supports Docker/Kubernetes secrets, avoids hardcoding credentials, and separates config from secrets.

---

## 25. [API DESIGN] Use FastAPI dependency injection for shared logic

**Code Example:**
```python
from fastapi import FastAPI, Depends, HTTPException
from typing import Annotated

app = FastAPI()

async def get_current_user(token: str = Depends(oauth2_scheme)):
    user = await decode_token(token)
    if not user:
        raise HTTPException(status_code=401)
    return user

async def get_db_session():
    async with SessionLocal() as session:
        yield session

@app.get("/items/")
async def list_items(
    user: Annotated[User, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db_session)],
):
    return await db.query(Item).filter(Item.owner == user.id).all()
```

**Source:** https://fastapi.tiangolo.com/tutorial/dependencies/

**Why:** Decouples authentication, database, permissions from endpoint logic. Enables testing with mocked dependencies.

---

## 26. [API DESIGN] Use Pydantic response models for validation and documentation

**Code Example:**
```python
from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    name: str
    created_at: datetime
    
    class Config:
        from_attributes = True  # For ORM models

@app.post("/users/", response_model=UserResponse)
async def create_user(user: UserCreate):
    db_user = await save_user(user)
    return db_user
```

**Source:** https://fastapi.tiangolo.com/tutorial/response-model/

**Why:** Separates input/output schemas, auto-generates OpenAPI docs, validates responses, and hides internal fields.

---

## 27. [API DESIGN] Use cursor-based pagination for large datasets

**Code Example:**
```python
from pydantic import BaseModel
from typing import Generic, TypeVar

T = TypeVar("T")

class PaginatedResponse(BaseModel, Generic[T]):
    items: list[T]
    next_cursor: str | None = None
    has_more: bool

@app.get("/items/", response_model=PaginatedResponse[ItemResponse])
async def list_items(
    cursor: str | None = None,
    limit: int = Query(default=20, le=100),
):
    items, next_cursor = await fetch_items(cursor=cursor, limit=limit)
    return PaginatedResponse(
        items=items,
        next_cursor=next_cursor,
        has_more=next_cursor is not None,
    )
```

**Source:** https://fastapi.tiangolo.com/tutorial/extra-models/

**Why:** More efficient than offset pagination for large datasets, consistent results during concurrent modifications, and works with sharded databases.

---

## 28. [API DESIGN] Use `APIRouter` for modular endpoint organization

**Code Example:**
```python
# users/router.py
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
async def list_users(): ...

@router.get("/{user_id}")
async def get_user(user_id: int): ...

# main.py
from fastapi import FastAPI
from users.router import router as users_router

app = FastAPI()
app.include_router(users_router)
# Now endpoints are at /users/ and /users/{user_id}
```

**Source:** https://fastapi.tiangolo.com/tutorial/bigger-applications/

**Why:** Enables modular code organization, separate router files per domain, and applying common prefix/tags to groups of endpoints.

---


**Total conventions documented: 38**

## 29. [ASYNC] Use `asyncio.run()` as the main entry point

**Code Example:**
```python
import asyncio

async def main():
    # Your async code here
    await asyncio.sleep(1)
    print("Done")

if __name__ == "__main__":
    asyncio.run(main())
```

**Source:** https://docs.python.org/3/library/asyncio-runner.html#asyncio.run

**Why:** `asyncio.run()` creates a new event loop, runs the coroutine, and cleans up properly. It's the recommended way to start async programs.

---

## 30. [TESTING] Use `pytest.mark.skip` and `pytest.mark.xfail` for conditional skipping

**Code Example:**
```python
import pytest
import sys

@pytest.mark.skip(reason="Feature not implemented")
def test_future_feature():
    pass

@pytest.mark.skipif(sys.platform == "win32", reason="Unix only")
def test_unix_feature():
    pass

@pytest.mark.xfail(reason="Known bug #123")
def test_known_bug():
    assert False  # Expected to fail
```

**Source:** https://docs.pytest.org/en/stable/skipping.html

**Why:** Clearly documents why tests are skipped or expected to fail, prevents false failures, and tracks when issues are fixed.

---

## 31. [TESTING] Use `unittest.mock.AsyncMock` for async function mocking

**Code Example:**
```python
from unittest.mock import AsyncMock, patch
import pytest

async def fetch_data(url: str) -> dict:
    # Real implementation
    pass

@pytest.mark.asyncio
async def test_fetch_data():
    with patch("__main__.fetch_data", new_callable=AsyncMock) as mock_fetch:
        mock_fetch.return_value = {"status": "ok"}
        result = await fetch_data("http://example.com")
        assert result == {"status": "ok"}
        mock_fetch.assert_called_once_with("http://example.com")
```

**Source:** https://docs.python.org/3/library/unittest.mock.html#async-mocks

**Why:** Enables testing async code without making real network/database calls, and allows verifying call arguments and return values.

---

## 32. [LOGGING] Use `extra` parameter for structured logging context

**Code Example:**
```python
import logging

logger = logging.getLogger(__name__)

def process_order(order_id: int, user_id: int):
    extra = {"order_id": order_id, "user_id": user_id}
    logger.info("Processing order", extra=extra)
    try:
        # Process...
        logger.info("Order processed", extra=extra)
    except Exception as e:
        logger.error("Order failed: %s", e, extra=extra, exc_info=True)
```

**Source:** https://docs.python.org/3/library/logging.html#logging.Logger.debug

**Why:** Attaches structured context to log records without polluting the message string, enabling better log filtering and aggregation.

---

## 33. [ERROR HANDLING] Use `ExceptionGroup` (Python 3.11+) for multiple concurrent errors

**Code Example:**
```python
import asyncio

async def risky_operation(i: int):
    if i % 2 == 0:
        raise ValueError(f"Even number: {i}")
    return i * 2

async def main():
    try:
        async with asyncio.TaskGroup() as tg:
            tasks = [tg.create_task(risky_operation(i)) for i in range(5)]
    except* ValueError as eg:
        print(f"Caught {len(eg.exceptions)} value errors")
        for exc in eg.exceptions:
            print(f"  - {exc}")

asyncio.run(main())
```

**Source:** https://docs.python.org/3/library/exceptions.html#ExceptionGroup

**Why:** Enables handling multiple exceptions from concurrent tasks, fan-out/fan-in patterns, and partial failure scenarios.

---

## 34. [CONFIGURATION] Use `@field_validator` for custom validation in Pydantic v2

**Code Example:**
```python
from pydantic import BaseModel, field_validator, model_validator

class User(BaseModel):
    name: str
    email: str
    password: str
    
    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        if len(v) < 2:
            raise ValueError("Name too short")
        return v.title()
    
    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        if "@" not in v:
            raise ValueError("Invalid email")
        return v.lower()
    
    @model_validator(mode="after")
    def validate_password_strength(self) -> "User":
        if len(self.password) < 8:
            raise ValueError("Password too short")
        return self
```

**Source:** https://docs.pydantic.dev/latest/concepts/validators/

**Why:** Field-level validation with clear error messages, automatic type coercion, and reusable validation logic.

---

## 35. [API DESIGN] Use `BackgroundTasks` for post-response processing

**Code Example:**
```python
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

def send_email_notification(email: str, message: str):
    # Send email in background
    pass

def log_event(event: str):
    # Log to analytics
    pass

@app.post("/orders/")
async def create_order(
    order: OrderCreate,
    background_tasks: BackgroundTasks,
):
    db_order = await save_order(order)
    background_tasks.add_task(send_email_notification, order.email, "Order created")
    background_tasks.add_task(log_event, f"order_created:{db_order.id}")
    return db_order
```

**Source:** https://fastapi.tiangolo.com/tutorial/background-tasks/

**Why:** Executes tasks after returning response, improving response time for non-critical operations like notifications and logging.

---

## 36. [API DESIGN] Use `StreamingResponse` for large file downloads

**Code Example:**
```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

async def generate_large_file():
    for i in range(1000):
        yield f"Line {i}\n".encode()
        await asyncio.sleep(0.01)  # Simulate slow generation

@app.get("/download/")
async def download():
    return StreamingResponse(
        generate_large_file(),
        media_type="text/plain",
        headers={"Content-Disposition": "attachment; filename=large.txt"},
    )
```

**Source:** https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse

**Why:** Avoids loading entire file into memory, enables streaming generation, and improves response time for large datasets.

---

## 37. [ASYNC] Use `asyncio.Semaphore` for rate limiting concurrent operations

**Code Example:**
```python
import asyncio

async def fetch_with_limit(urls: list[str], max_concurrent: int = 5):
    semaphore = asyncio.Semaphore(max_concurrent)
    
    async def fetch_one(url: str):
        async with semaphore:
            return await fetch(url)
    
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fetch_one(url)) for url in urls]
    return [task.result() for task in tasks]
```

**Source:** https://docs.python.org/3/library/asyncio-sync.html#asyncio.Semaphore

**Why:** Prevents overwhelming external services, controls resource usage, and implements backpressure in async pipelines.

---

## 38. [LOGGING] Avoid string formatting in log messages

**Code Example:**
```python
import logging

logger = logging.getLogger(__name__)

user_id = 123
# BAD - always evaluates, security risk with user input
logger.info("User %s logged in" % user_id)
logger.info(f"User {user_id} logged in")

# GOOD - defers formatting, safer, and structured logging compatible
logger.info("User %s logged in", user_id)
logger.info("User logged in", extra={"user_id": user_id})
```

**Source:** https://docs.python.org/3/howto/logging.html#optimization

**Why:** Deferred formatting improves performance when logging is disabled, avoids security issues with f-strings, and works better with structured logging.

---

