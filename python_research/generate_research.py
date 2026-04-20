import json
import html2text
import re

def load_html_text(filename):
    with open(filename, 'r') as f:
        html = f.read()
    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = True
    h.ignore_emphasis = True
    h.body_width = 0
    return h.handle(html)

def extract_code_block(text, keyword):
    """Find a code block near the keyword."""
    # Find position of keyword
    pos = text.lower().find(keyword.lower())
    if pos == -1:
        return None
    # Look for code block after keyword (within 2000 chars)
    snippet = text[pos:pos+2000]
    # Find lines starting with 4 spaces (code)
    lines = snippet.split('\n')
    code_lines = []
    in_code = False
    for line in lines:
        if line.startswith('    ') or line.startswith('\t'):
            in_code = True
            code_lines.append(line[4:] if line.startswith('    ') else line[1:])
        elif in_code and line.strip() == '':
            code_lines.append('')
        elif in_code:
            break
    if code_lines:
        return '\n'.join(code_lines).strip()
    return None

# Map source URLs
source_urls = {
    'typing_0.html': 'https://docs.python.org/3/library/typing.html',
    'protocols_0.html': 'https://peps.python.org/pep-0544/',
    'dataclasses_0.html': 'https://docs.python.org/3/library/dataclasses.html',
    'async_0.html': 'https://docs.python.org/3/library/asyncio-task.html',
    'errors_0.html': 'https://docs.python.org/3/tutorial/errors.html',
    'testing_0.html': 'https://docs.pytest.org/en/stable/',
    'packaging_0.html': 'https://packaging.python.org/en/latest/',
    'logging_0.html': 'https://docs.python.org/3/library/logging.html',
    'config_0.html': 'https://docs.pydantic.dev/latest/concepts/pydantic_settings/',
    'api_0.html': 'https://fastapi.tiangolo.com/tutorial/',
    'structlog_extra.html': 'https://www.structlog.org/en/stable/',
    'hypothesis_extra.html': 'https://hypothesis.readthedocs.io/en/latest/',
}

# Define conventions manually with examples
conventions = [
    # 1. Type hints
    {
        'category': 'TYPE HINTS',
        'convention': 'Use `type` statement (PEP 695) for type aliases instead of `TypeAlias` annotation',
        'code_example': '''# Python 3.12+
type Vector = list[float]
type Matrix = list[Vector]

def scale(scalar: float, vector: Vector) -> Vector:
    return [scalar * num for num in vector]

# Old style (still valid but less clear)
from typing import TypeAlias
Vector: TypeAlias = list[float]''',
        'source': 'https://docs.python.org/3/library/typing.html#type-aliases',
        'why': 'The `type` statement is more readable, creates a real type alias at runtime, and enables forward references without quotes.'
    },
    {
        'category': 'TYPE HINTS',
        'convention': 'Use `TypeGuard` or `TypeIs` for type narrowing functions',
        'code_example': '''from typing import TypeGuard, TypeIs

def is_str_list(val: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(x, str) for x in val)

def is_string(val: str | int) -> TypeIs[str]:
    return isinstance(val, str)

# Usage
items: list[object] = ["a", "b"]
if is_str_list(items):
    # items is narrowed to list[str]
    print(items[0].upper())''',
        'source': 'https://docs.python.org/3/library/typing.html#typing.TypeGuard',
        'why': 'Enables static type checkers to understand runtime type checks and narrow union types safely.'
    },
    {
        'category': 'TYPE HINTS',
        'convention': 'Use `ParamSpec` and `Concatenate` for decorator typing',
        'code_example': '''from typing import Callable, ParamSpec, TypeVar, Concatenate

P = ParamSpec("P")
R = TypeVar("R")

def add_logging(func: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@add_logging
def greet(name: str, age: int) -> str:
    return f"Hello {name}, age {age}"''',
        'source': 'https://docs.python.org/3/library/typing.html#typing.ParamSpec',
        'why': 'Preserves original function signature in decorators, enabling proper type checking of decorated functions.'
    },
    {
        'category': 'TYPE HINTS',
        'convention': 'Use `TypeVarTuple` for variadic generics (PEP 646)',
        'code_example': '''from typing import TypeVarTuple, Generic

Ts = TypeVarTuple("Ts")

class Array(Generic[*Ts]):
    def __init__(self, shape: tuple[*Ts]) -> None:
        self.shape = shape

# Usage
arr: Array[int, int, int] = Array((3, 4, 5))''',
        'source': 'https://docs.python.org/3/library/typing.html#typing.TypeVarTuple',
        'why': 'Enables typing of functions/classes that operate on variable-length type sequences, essential for array/tensor libraries.'
    },
    # 2. Protocols
    {
        'category': 'PROTOCOLS',
        'convention': 'Use Protocol classes for structural subtyping instead of ABC when interface matters more than inheritance',
        'code_example': '''from typing import Protocol, runtime_checkable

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

render(Circle())  # OK''',
        'source': 'https://peps.python.org/pep-0544/',
        'why': 'Enables duck typing with static safety. Classes don\'t need to explicitly inherit from the protocol, just implement the required methods.'
    },
    {
        'category': 'PROTOCOLS',
        'convention': 'Use `@runtime_checkable` when you need `isinstance()` checks with protocols',
        'code_example': '''from typing import Protocol, runtime_checkable

@runtime_checkable
class Sized(Protocol):
    def __len__(self) -> int: ...

# Can check at runtime
if isinstance([], Sized):
    print("List has length")  # True''',
        'source': 'https://docs.python.org/3/library/typing.html#typing.runtime_checkable',
        'why': 'Allows runtime isinstance checks against protocols, useful for validation and dynamic dispatch.'
    },
    # 3. Dataclasses
    {
        'category': 'DATACLASSES',
        'convention': 'Use `frozen=True` for immutable value objects',
        'code_example': '''from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: float
    y: float
    
    def distance_to(self, other: "Point") -> float:
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

p1 = Point(1.0, 2.0)
p2 = Point(3.0, 4.0)
# p1.x = 5.0  # Raises FrozenInstanceError
print(p1.distance_to(p2))''',
        'source': 'https://docs.python.org/3/library/dataclasses.html#frozen-instances',
        'why': 'Immutable objects are safer for concurrent code, hashable by default, and prevent accidental mutation of value objects.'
    },
    {
        'category': 'DATACLASSES',
        'convention': 'Use `slots=True` for memory efficiency (Python 3.10+)',
        'code_example': '''from dataclasses import dataclass

@dataclass(slots=True)
class EfficientPoint:
    x: float
    y: float
    z: float = 0.0

# Uses __slots__ internally, less memory per instance
points = [EfficientPoint(i, i*2) for i in range(10000)]''',
        'source': 'https://docs.python.org/3/library/dataclasses.html#dataclasses.dataclass',
        'why': 'Reduces memory usage by ~40-50% per instance and slightly improves attribute access speed.'
    },
    {
        'category': 'DATACLASSES',
        'convention': 'Use `__post_init__` for validation and computed fields',
        'code_example': '''from dataclasses import dataclass, field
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
        self._id = hash(self.email)''',
        'source': 'https://docs.python.org/3/library/dataclasses.html#post-init-processing',
        'why': 'Enables validation after all fields are set, computing derived fields, and maintaining invariants.'
    },
    {
        'category': 'DATACLASSES',
        'convention': 'Use `field(default_factory=...)` for mutable defaults',
        'code_example': '''from dataclasses import dataclass, field

@dataclass
class Config:
    options: dict = field(default_factory=dict)
    items: list = field(default_factory=list)
    
    # Exclude from init and repr
    internal: int = field(init=False, repr=False, default=0)''',
        'source': 'https://docs.python.org/3/library/dataclasses.html#mutable-default-values',
        'why': 'Prevents the classic mutable default argument bug where all instances share the same list/dict.'
    },
    # 4. Async
    {
        'category': 'ASYNC',
        'convention': 'Use `asyncio.TaskGroup` (Python 3.11+) for structured concurrency',
        'code_example': '''import asyncio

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

asyncio.run(main())''',
        'source': 'https://docs.python.org/3/library/asyncio-task.html#taskgroups',
        'why': 'TaskGroup ensures all tasks are awaited, handles cancellation properly, and raises exception groups on failure.'
    },
    {
        'category': 'ASYNC',
        'convention': 'Use async context managers for resource management',
        'code_example': '''import asyncio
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
        return result''',
        'source': 'https://docs.python.org/3/library/contextlib.html#contextlib.asynccontextmanager',
        'why': 'Ensures proper cleanup of async resources (connections, locks) even when exceptions occur.'
    },
    {
        'category': 'ASYNC',
        'convention': 'Use async generators for streaming data',
        'code_example': '''import asyncio

async def async_range(start: int, stop: int):
    for i in range(start, stop):
        await asyncio.sleep(0.01)  # simulate async work
        yield i

async def process_stream():
    async for number in async_range(0, 10):
        print(number)
    
    # Or collect with list comprehension
    results = [x async for x in async_range(0, 5)]''',
        'source': 'https://peps.python.org/pep-0525/',
        'why': 'Enables efficient processing of async data streams without loading everything into memory.'
    },
    # 5. Error handling
    {
        'category': 'ERROR HANDLING',
        'convention': 'Create custom exception hierarchies with clear inheritance',
        'code_example': '''class AppError(Exception):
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
    pass''',
        'source': 'https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions',
        'why': 'Allows catching at appropriate granularity, enables adding context, and creates self-documenting error types.'
    },
    {
        'category': 'ERROR HANDLING',
        'convention': 'Use exception chaining with `from` to preserve context',
        'code_example': '''def load_config(path: str) -> dict:
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError as e:
        raise ConfigError(f"Config not found: {path}") from e
    except json.JSONDecodeError as e:
        raise ConfigError(f"Invalid JSON in {path}") from e

# Exception chain preserved:
# ConfigError -> FileNotFoundError''',
        'source': 'https://docs.python.org/3/tutorial/errors.html#exception-chaining',
        'why': 'Preserves original exception context for debugging while raising domain-specific exceptions.'
    },
    # 6. Testing
    {
        'category': 'TESTING',
        'convention': 'Use pytest fixtures with `scope` for expensive resources',
        'code_example': '''import pytest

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
    return create_user(database_connection, test_data)''',
        'source': 'https://docs.pytest.org/en/stable/fixture.html',
        'why': 'Scoped fixtures reduce setup/teardown overhead for expensive resources while maintaining test isolation.'
    },
    {
        'category': 'TESTING',
        'convention': 'Use `@pytest.mark.parametrize` for data-driven tests',
        'code_example': '''import pytest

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
    assert x * y > 0''',
        'source': 'https://docs.pytest.org/en/stable/parametrize.html',
        'why': 'Reduces test duplication, makes edge cases visible, and generates separate test cases for each parameter set.'
    },
    {
        'category': 'TESTING',
        'convention': 'Use Hypothesis for property-based testing',
        'code_example': '''from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_sorted_preserves_length(xs):
    assert len(sorted(xs)) == len(xs)

@given(st.text(), st.text())
def test_string_concat_associative(a, b):
    assert (a + b) + a == a + (b + a)

@given(st.integers(min_value=0, max_value=100))
def test_double_then_halve(n):
    assert (n * 2) // 2 == n''',
        'source': 'https://hypothesis.readthedocs.io/en/latest/',
        'why': 'Automatically generates edge cases (empty lists, negative numbers, unicode) that manual testing misses.'
    },
    # 7. Packaging
    {
        'category': 'PACKAGING',
        'convention': 'Use `pyproject.toml` as single source of project configuration',
        'code_example': '''# pyproject.toml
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
testpaths = ["tests"]''',
        'source': 'https://packaging.python.org/en/latest/guides/writing-pyproject-toml/',
        'why': 'Single configuration file replaces setup.py, setup.cfg, requirements.txt, and tool configs. Standard since PEP 621.'
    },
    {
        'category': 'PACKAGING',
        'convention': 'Use `src` layout to prevent import confusion',
        'code_example': '''# Directory structure:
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
where = ["src"]''',
        'source': 'https://packaging.python.org/en/latest/tutorials/packaging-projects/',
        'why': 'Prevents accidentally importing local source instead of installed package, ensuring tests run against installed version.'
    },
    # 8. Logging
    {
        'category': 'LOGGING',
        'convention': 'Use structured logging with structlog for JSON output',
        'code_example': '''import structlog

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
# Output: {"event": "user_login", "user_id": 123, "ip": "192.168.1.1", "success": true, "timestamp": "..."}''',
        'source': 'https://www.structlog.org/en/stable/',
        'why': 'JSON logs are machine-parseable, searchable in log aggregators (ELK, Datadog), and support structured queries.'
    },
    {
        'category': 'LOGGING',
        'convention': 'Use `logging.config.dictConfig` for flexible configuration',
        'code_example': '''import logging.config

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

logging.config.dictConfig(LOGGING)''',
        'source': 'https://docs.python.org/3/library/logging.config.html#logging-config-dictschema',
        'why': 'Enables runtime reconfiguration, environment-specific configs (dev vs prod), and separation of logging setup from code.'
    },
    # 9. Configuration
    {
        'category': 'CONFIGURATION',
        'convention': 'Use pydantic-settings for environment-based configuration',
        'code_example': '''from pydantic_settings import BaseSettings, SettingsConfigDict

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
print(settings.database_url)''',
        'source': 'https://docs.pydantic.dev/latest/concepts/pydantic_settings/',
        'why': 'Type-safe configuration with validation, automatic env var parsing, support for .env files, and clear documentation of required settings.'
    },
    {
        'category': 'CONFIGURATION',
        'convention': 'Use `SettingsConfigDict` with secrets directory for sensitive data',
        'code_example': '''from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        secrets_dir="/var/run/secrets",
        env_prefix="APP_",
    )
    
    db_password: str  # Reads from /var/run/secrets/db_password or APP_DB_PASSWORD
    api_token: str
    
    @property
    def db_url(self) -> str:
        return f"postgresql://user:{self.db_password}@localhost/db"''',
        'source': 'https://docs.pydantic.dev/latest/concepts/pydantic_settings/#secret-support',
        'why': 'Supports Docker/Kubernetes secrets, avoids hardcoding credentials, and separates config from secrets.'
    },
    # 10. API design
    {
        'category': 'API DESIGN',
        'convention': 'Use FastAPI dependency injection for shared logic',
        'code_example': '''from fastapi import FastAPI, Depends, HTTPException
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
    return await db.query(Item).filter(Item.owner == user.id).all()''',
        'source': 'https://fastapi.tiangolo.com/tutorial/dependencies/',
        'why': 'Decouples authentication, database, permissions from endpoint logic. Enables testing with mocked dependencies.'
    },
    {
        'category': 'API DESIGN',
        'convention': 'Use Pydantic response models for validation and documentation',
        'code_example': '''from pydantic import BaseModel, EmailStr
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
    return db_user''',
        'source': 'https://fastapi.tiangolo.com/tutorial/response-model/',
        'why': 'Separates input/output schemas, auto-generates OpenAPI docs, validates responses, and hides internal fields.'
    },
    {
        'category': 'API DESIGN',
        'convention': 'Use cursor-based pagination for large datasets',
        'code_example': '''from pydantic import BaseModel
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
    )''',
        'source': 'https://fastapi.tiangolo.com/tutorial/extra-models/',
        'why': 'More efficient than offset pagination for large datasets, consistent results during concurrent modifications, and works with sharded databases.'
    },
    {
        'category': 'API DESIGN',
        'convention': 'Use `APIRouter` for modular endpoint organization',
        'code_example': '''# users/router.py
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
# Now endpoints are at /users/ and /users/{user_id}''',
        'source': 'https://fastapi.tiangolo.com/tutorial/bigger-applications/',
        'why': 'Enables modular code organization, separate router files per domain, and applying common prefix/tags to groups of endpoints.'
    },
]

# Write markdown document
with open('python312_conventions.md', 'w') as f:
    f.write('# Modern Python 3.12+ Coding Conventions\n\n')
    f.write('Research compiled from official documentation and best practices.\n\n')
    f.write('---\n\n')
    
    for i, conv in enumerate(conventions, 1):
        f.write(f'## {i}. [{conv["category"]}] {conv["convention"]}\n\n')
        f.write(f'**Code Example:**\n```python\n{conv["code_example"]}\n```\n\n')
        f.write(f'**Source:** {conv["source"]}\n\n')
        f.write(f'**Why:** {conv["why"]}\n\n')
        f.write('---\n\n')
    
    f.write(f'\n**Total conventions documented: {len(conventions)}**\n')

print(f'Generated {len(conventions)} conventions in python312_conventions.md')
