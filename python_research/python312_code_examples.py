# Modern Python 3.12+ Code Examples
# Extracted from conventions research

# === Example 1 ===
# Python 3.12+
type Vector = list[float]
type Matrix = list[Vector]

def scale(scalar: float, vector: Vector) -> Vector:
    return [scalar * num for num in vector]

# Old style (still valid but less clear)
from typing import TypeAlias
Vector: TypeAlias = list[float]

# === Example 2 ===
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

# === Example 3 ===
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

# === Example 4 ===
from typing import TypeVarTuple, Generic

Ts = TypeVarTuple("Ts")

class Array(Generic[*Ts]):
    def __init__(self, shape: tuple[*Ts]) -> None:
        self.shape = shape

# Usage
arr: Array[int, int, int] = Array((3, 4, 5))

# === Example 5 ===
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

# === Example 6 ===
from typing import Protocol, runtime_checkable

@runtime_checkable
class Sized(Protocol):
    def __len__(self) -> int: ...

# Can check at runtime
if isinstance([], Sized):
    print("List has length")  # True

# === Example 7 ===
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

# === Example 8 ===
from dataclasses import dataclass

@dataclass(slots=True)
class EfficientPoint:
    x: float
    y: float
    z: float = 0.0

# Uses __slots__ internally, less memory per instance
points = [EfficientPoint(i, i*2) for i in range(10000)]

# === Example 9 ===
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

# === Example 10 ===
from dataclasses import dataclass, field

@dataclass
class Config:
    options: dict = field(default_factory=dict)
    items: list = field(default_factory=list)
    
    # Exclude from init and repr
    internal: int = field(init=False, repr=False, default=0)

# === Example 11 ===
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

# === Example 12 ===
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

# === Example 13 ===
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

# === Example 14 ===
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

# === Example 15 ===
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

# === Example 16 ===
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

# === Example 17 ===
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

# === Example 18 ===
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

# === Example 19 ===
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

# === Example 20 ===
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

# === Example 21 ===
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

# === Example 22 ===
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

# === Example 23 ===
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

# === Example 24 ===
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

# === Example 25 ===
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

# === Example 26 ===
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

# === Example 27 ===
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

# === Example 28 ===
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

# === Example 29 ===
import asyncio

async def main():
    # Your async code here
    await asyncio.sleep(1)
    print("Done")

if __name__ == "__main__":
    asyncio.run(main())

# === Example 30 ===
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

# === Example 31 ===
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

# === Example 32 ===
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

# === Example 33 ===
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

# === Example 34 ===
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

# === Example 35 ===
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

# === Example 36 ===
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

# === Example 37 ===
import asyncio

async def fetch_with_limit(urls: list[str], max_concurrent: int = 5):
    semaphore = asyncio.Semaphore(max_concurrent)
    
    async def fetch_one(url: str):
        async with semaphore:
            return await fetch(url)
    
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fetch_one(url)) for url in urls]
    return [task.result() for task in tasks]

# === Example 38 ===
import logging

logger = logging.getLogger(__name__)

user_id = 123
# BAD - always evaluates, security risk with user input
logger.info("User %s logged in" % user_id)
logger.info(f"User {user_id} logged in")

# GOOD - defers formatting, safer, and structured logging compatible
logger.info("User %s logged in", user_id)
logger.info("User logged in", extra={"user_id": user_id})

