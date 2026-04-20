# COMPREHENSIVE CODING CONVENTIONS RESEARCH FINDINGS
## Generated: 2026-04-19
## Sources: GitHub's most-starred repositories and style guides

---

## TABLE OF CONTENTS
1. SOLID Principles (clean-code-python)
2. Design Patterns (python-patterns)
3. Error Handling Patterns (node-best-practices)
4. Naming Conventions (Google Python Style Guide)
5. Dependency Injection (python-dependency-injector)
6. Domain-Driven Design (python-ddd)
7. Rust API Guidelines
8. Airbnb JavaScript Conventions
9. System Design Principles

---

## CATEGORY 1: SOLID PRINCIPLES
Source: https://github.com/zedr/clean-code-python

### 1.1 Single Responsibility Principle (SRP)
**CONVENTION:** A class should have only one reason to change.
**CODE EXAMPLE:**
```python
# BAD: Class has two responsibilities (fetching version + rendering)
class VersionCommentElement:
    def get_version(self) -> str:
        return metadata.version("pip")
    def render(self) -> None:
        print(f'<!-- Version: {self.get_version()} -->')

# GOOD: Separate responsibilities
def get_version(pkg_name: str) -> str:
    return metadata.version(pkg_name)

class VersionCommentElement:
    def __init__(self, version: str):
        self.version = version
    def render(self) -> None:
        print(f'<!-- Version: {self.version} -->')
```
**WHY:** Decoupling responsibilities makes code more testable and reusable.

---

### 1.2 Open/Closed Principle (OCP)
**CONVENTION:** Objects should be open for extension, but closed to modification.
**CODE EXAMPLE:**
```python
# GOOD: Use Template Method pattern
class View:
    content_type = "text/plain"
    
    def render_body(self) -> str:
        return "Welcome to my web site"
    
    def get(self, request) -> Response:
        return Response(
            status=200,
            content_type=self.content_type,
            body=self.render_body()
        )

class TemplateView(View):
    content_type = "text/html"
    template_file = "index.html"
    
    def render_body(self) -> str:
        with open(self.template_file) as fd:
            return fd.read()
```
**WHY:** Extension without modification prevents breaking existing code.

---

### 1.3 Liskov Substitution Principle (LSP)
**CONVENTION:** Subtypes must preserve the behavior of supertype methods.
**CODE EXAMPLE:**
```python
# BAD: TemplateView breaks the contract by changing method signature
class TemplateView(View):
    def get(self, request, template_file: str) -> Response:  # BROKEN!
        ...

# GOOD: Preserve method signature
class TemplateView(View):
    template_file: str = "index.html"
    
    def render_body(self) -> str:  # Override extension point, not contract
        with open(self.template_file) as fd:
            return fd.read()
```
**WHY:** Code expecting base class must work with any subclass.

---

### 1.4 Interface Segregation Principle (ISP)
**CONVENTION:** Keep interfaces small; clients shouldn't depend on unused methods.
**CODE EXAMPLE:**
```python
# BAD: Monolithic interface forces unnecessary implementation
class Persistable(metaclass=abc.ABCMeta):
    @property
    @abc.abstractmethod
    def data(self) -> bytes: ...
    
    @classmethod
    @abc.abstractmethod
    def load(cls, name: str): ...
    
    @abc.abstractmethod
    def save(self) -> None: ...  # PDFDocument doesn't need this!

# GOOD: Segregated interfaces
class DataCarrier(metaclass=abc.ABCMeta):
    @property
    def data(self): ...

class Loadable(DataCarrier):
    @classmethod
    @abc.abstractmethod
    def load(cls, name: str): ...

class Saveable(DataCarrier):
    @abc.abstractmethod
    def save(self) -> None: ...

class PDFDocument(Loadable):  # Only implements what it needs
    @property
    def data(self) -> bytes: ...
    
    @classmethod
    def load(cls, name: str) -> None: ...
```
**WHY:** Small interfaces prevent forced implementations of unused methods.

---

### 1.5 Dependency Inversion Principle (DIP)
**CONVENTION:** Depend upon abstractions, not concrete details.
**CODE EXAMPLE:**
```python
# GOOD: Depend on .write() abstraction
class Echo:
    """Implements only the write method of file-like interface"""
    def write(self, value):
        return value

def some_streaming_csv_view(request):
    rows = (['First row', 'Foo', 'Bar'], ['Second row', 'A', 'B'])
    writer = csv.writer(Echo(), delimiter=';', quotechar='"')
    return StreamingHttpResponse(
        (writer.writerow(row) for row in rows),
        content_type="text/csv"
    )
```
**WHY:** Abstractions allow flexible implementations without changing dependent code.

---

## CATEGORY 2: DESIGN PATTERNS
Source: https://github.com/faif/python-patterns

### 2.1 Creational Patterns
| Pattern | Description |
|---------|-------------|
| abstract_factory | Use a generic function with specific factories |
| borg | Singleton with shared-state among instances |
| builder | Step-by-step object construction |
| factory | Delegate specialized function/method to create instances |
| lazy_evaluation | Lazily-evaluated property pattern |
| pool | Preinstantiate and maintain instance groups |
| prototype | Use factory and clones for new instances |

### 2.2 Structural Patterns
| Pattern | Description |
|---------|-------------|
| 3-tier | Data<->Business Logic<->Presentation separation |
| adapter | Adapt one interface to another |
| bridge | Client-provider middleman for interface changes |
| composite | Treat individual objects and compositions uniformly |
| decorator | Wrap functionality with other functionality |
| facade | Use one class as API to others |
| flyweight | Transparently reuse existing instances |
| front_controller | Single handler for incoming requests |
| mvc | Model<->View<->Controller |
| proxy | Object funnels operations to something else |

### 2.3 Behavioral Patterns
| Pattern | Description |
|---------|-------------|
| chain_of_responsibility | Apply successive handlers to process data |
| command | Bundle a command and arguments to call later |
| iterator | Traverse container and access elements |
| mediator | Object that connects other objects |
| memento | Generate opaque token for previous state |
| observer | Callback for notification of events/changes |
| publish_subscribe | Source syndicates events to registered listeners |
| state | Logic organized into discrete states |
| strategy | Selectable operations over same data |
| template | Object imposes structure with pluggable components |
| visitor | Invoke callback for all items in collection |

### 2.4 ANTI-PATTERNS TO AVOID
- **Singleton**: Python modules are already singletons
- **God Object**: Centralizes too much logic; harder to test
- **Inheritance Overuse**: Prefer composition and delegation

---

## CATEGORY 3: ERROR HANDLING PATTERNS
Source: https://github.com/goldbergyoni/nodebestpractices

### 3.1 Use Async-Await for Error Handling
**CONVENTION:** Use Promises with async-await instead of callbacks.
**CODE EXAMPLE:**
```javascript
// GOOD
async function getUser(id) {
  try {
    const user = await db.query('SELECT * FROM users WHERE id = ?', [id]);
    return user;
  } catch (error) {
    logger.error('Failed to fetch user', { id, error });
    throw new AppError('USER_FETCH_FAILED', error);
  }
}
```
**WHY:** Cleaner syntax, better error propagation, avoids callback hell.

---

### 3.2 Extend Built-in Error Object
**CONVENTION:** Create app error class extending built-in Error.
**CODE EXAMPLE:**
```javascript
class AppError extends Error {
  constructor(name, message, cause) {
    super(message);
    this.name = name;
    this.cause = cause;
    this.isCatastrophic = false;
  }
}

class ValidationError extends AppError {
  constructor(message) {
    super('VALIDATION_ERROR', message);
    this.isCatastrophic = false;
  }
}
```
**WHY:** Unified error structure, preserves stack traces, better interoperability.

---

### 3.3 Distinguish Operational vs Programmer Errors
**CONVENTION:** Separate known operational errors from catastrophic failures.
**CODE EXAMPLE:**
```javascript
// Operational: Known, can be handled thoughtfully
if (!isValidInput(input)) {
  throw new ValidationError('Invalid input format');
}

// Catastrophic: Unknown failure, requires restart
process.on('uncaughtException', (error) => {
  logger.error('Catastrophic error', error);
  gracefulShutdown(); // Restart the application
});
```
**WHY:** Operational errors shouldn't crash the app; catastrophic errors require restart.

---

### 3.4 Handle Errors Centrally
**CONVENTION:** Encapsulate error handling in dedicated object.
**CODE EXAMPLE:**
```javascript
class ErrorHandler {
  static handle(error, context = {}) {
    logger.error(error.message, { ...context, stack: error.stack });
    
    if (error.isCatastrophic) {
      this.gracefulShutdown();
    }
    
    Metrics.increment('errors', { type: error.name });
  }
}
```
**WHY:** Prevents code duplication, ensures consistent error handling.

---

### 3.5 Fail Fast, Validate Arguments
**CONVENTION:** Validate API input early using dedicated library.
**CODE EXAMPLE:**
```javascript
import { z } from 'zod';

const UserSchema = z.object({
  email: z.string().email(),
  age: z.number().min(0).max(150),
  discount: z.number().optional().default(0)
});

function createUser(input) {
  const validated = UserSchema.parse(input); // Throws on invalid
  return db.insert(validated);
}
```
**WHY:** Catches bugs early, provides clear error messages.

---

## CATEGORY 4: NAMING CONVENTIONS
Source: https://github.com/google/styleguide

### 4.1 Python Naming (Google Style)
| Type | Convention |
|------|------------|
| Packages | lower_with_under |
| Modules | lower_with_under |
| Classes | CapWords |
| Exceptions | CapWords (end with Error) |
| Functions | lower_with_under() |
| Constants | CAPS_WITH_UNDER |
| Variables | lower_with_under |

### 4.2 Avoid These Names
- Single character names (except counters/iterators)
- Dashes in package/module names
- __double_leading_and_trailing_underscore__
- Names including type (e.g., id_to_name_dict)

### 4.3 Import Conventions
**CODE EXAMPLE:**
```python
# GOOD
import absl.flags
from doctor.who import jodie

# BAD - Unclear what module
import jodie
```

---

## CATEGORY 5: DEPENDENCY INJECTION
Source: https://github.com/ets-labs/python-dependency-injector

### 5.1 DI Container Pattern
**CONVENTION:** Use declarative container to register and wire dependencies.
**CODE EXAMPLE:**
```python
from dependency_injector import containers, providers
from dependency_injector.wiring import Provide, inject

class Container(containers.DeclarativeContainer):
    config = providers.Configuration()
    
    api_client = providers.Singleton(
        ApiClient,
        api_key=config.api_key,
        timeout=config.timeout,
    )
    
    service = providers.Factory(
        Service,
        api_client=api_client,
    )

@inject
def main(service: Service = Provide[Container.service]) -> None:
    ...
```
**WHY:** Explicit dependency wiring, easy testing with mocks.

---

### 5.2 Provider Types
| Provider | Purpose |
|----------|---------|
| Factory | Creates new instance each call |
| Singleton | Returns same instance |
| Callable | Calls function with injected args |
| Object | Returns existing object |
| Configuration | Reads config from various sources |
| Resource | Manages lifecycle (logging, pools) |

### 5.3 Testing with Override
**CODE EXAMPLE:**
```python
# In tests
with container.api_client.override(mock.Mock()):
    main()  # Mock is injected automatically
```

---

## CATEGORY 6: DOMAIN-DRIVEN DESIGN
Source: https://github.com/pgorecki/python-ddd

### 6.1 DDD Project Structure
```
context-1/
  domain/
    entities/       # Mutable, identifiable
    value_objects/  # Immutable, self-contained
    aggregates/     # Transaction boundary
    services/       # Domain logic
    repositories/   # Persistence abstraction
    events/         # State transitions
    factories/      # Construction verbs
  application/
    services/       # Use cases
  infrastructure/
    ??              # External adapters
```

### 6.2 Key DDD Concepts
- **Entities**: Mutable, identifiable, unaware of persistence
- **Value Objects**: Immutable, self-contained
- **Aggregates**: Transaction boundary (one aggregate per transaction)
- **Events**: Significant state transitions domain experts care about
- **Repositories**: Abstraction over persistence mechanism
- **Factories**: Hides construction details

### 6.3 Command Pattern for DDD
**CODE EXAMPLE:**
```python
# Command Bus Pattern
c = AddItemCommand({'title': 'Fluffy bunny'})
command_bus.execute(c)
```

---

## CATEGORY 7: RUST API GUIDELINES
Source: https://github.com/rust-lang/api-guidelines

### 7.1 Naming Conventions
- Casing conforms to RFC 430
- Conversions follow as_, to_, into_ conventions
- Methods on collections producing iterators: iter, iter_mut, into_iter
- Consistent word order in names

### 7.2 Interoperability
- Types eagerly implement common traits: Copy, Clone, Eq, PartialEq, Ord, Hash, Debug, Display, Default
- Use standard traits From, AsRef, AsMut for conversions
- Collections implement FromIterator and Extend
- Types are Send and Sync where possible

### 7.3 Type Safety
- Newtypes provide static distinctions
- Arguments convey meaning through types, not bool or Option
- Use bitflags for flag sets
- Builders enable complex value construction

### 7.4 Predictability
- Smart pointers don't add inherent methods
- Conversions live on most specific type
- Functions with clear receiver are methods
- No out-parameters

### 7.5 Debuggability
- All public types implement Debug
- Debug representation is never empty

---

## CATEGORY 8: AIRBNB JAVASCRIPT CONVENTIONS
Source: https://github.com/airbnb/javascript

### 8.1 References
**CONVENTION:** Use const for all references; use let if reassignment needed.
```javascript
// GOOD
const a = 1;
let count = 1;
if (true) { count += 1; }

// BAD
var a = 1;
```
**WHY:** const prevents accidental reassignment; let is block-scoped.

### 8.2 Objects
**CONVENTION:** Use literal syntax, computed properties, method shorthand.
```javascript
// GOOD
const item = {};  // Not new Object()
const obj = {
  id: 5,
  name: 'SF',
  [getKey('enabled')]: true,  // Computed property
  addValue(value) {  // Method shorthand
    return this.value + value;
  }
};
```

### 8.3 Destructuring
**CONVENTION:** Use destructuring for arrays and objects.
```javascript
// GOOD
const { name, age } = user;
const [first, second] = array;
```

---

## CATEGORY 9: ERROR HANDLING IN PYTHON (Google Style)
Source: https://github.com/google/styleguide

### 9.1 Exception Rules
- Use built-in exception classes when appropriate
- Do NOT use assert for conditionals or preconditions
- Exception names should end in Error
- Never use catch-all except: statements
- Minimize code in try/except blocks

### 9.2 Exception Example
```python
def connect_to_next_port(self, minimum: int) -> int:
    if minimum < 1024:
        raise ValueError(f'Min. port must be at least 1024, not {minimum}.')
    port = self._find_next_open_port(minimum)
    if port is None:
        raise ConnectionError(
            f'Could not connect to service on port {minimum} or higher.')
    return port
```

---

## CATEGORY 10: TESTING CONVENTIONS

### 10.1 Test Naming (Google Python)
```python
# Test file: test_<module>.py
# Test method: test_<method_under_test>_<state>
def test_get_user_not_found():
    ...
```

### 10.2 Test Error Flows
**CONVENTION:** Test both positive scenarios and error handling.
**WHY:** Ensures code returns correct errors and handles edge cases.

---

## CATEGORY 11: SYSTEM DESIGN PRINCIPLES
Source: https://github.com/donnemartin/system-design-primer

### 11.1 Scalability Concepts
- **Performance vs Scalability**: Add resources vs handle growth
- **Latency vs Throughput**: Response time vs requests/second
- **Availability vs Consistency**: CAP theorem trade-offs

### 11.2 Availability Patterns
- Fail-over (active-passive, active-active)
- Replication (master-slave, master-master)
- Measured in 9s (99.9%, 99.99%, etc.)

### 11.3 Caching Patterns
- Cache-aside (lazy loading)
- Write-through (synchronous)
- Write-behind (asynchronous)
- Refresh-ahead (predictive)

---

## CATEGORY 12: CLEAN CODE PRINCIPLES

### 12.1 Functions Should Do One Thing
**CONVENTION:** Isolate functions to single actions.
**CODE EXAMPLE:**
```python
# GOOD: Separate concerns
def get_active_clients(clients: List[Client]) -> List[Client]:
    return [client for client in clients if client.active]

def email_clients(clients: List[Client]) -> None:
    for client in get_active_clients(clients):
        email(client)
```

### 12.2 Function Arguments (2 or fewer)
**CONVENTION:** Reduce parameters; bundle into objects if needed.
**CODE EXAMPLE:**
```python
@dataclass
class MenuConfig:
    title: str
    body: str
    button_text: str
    cancellable: bool = False

def create_menu(config: MenuConfig) -> None:
    ...
```

### 12.3 Use Meaningful Names
```python
# GOOD
current_date: str = datetime.date.today().strftime("%y-%m-%d")
SECONDS_IN_A_DAY = 60 * 60 * 24

# BAD
ymdstr = datetime.date.today().strftime("%y-%m-%d")
time.sleep(86400)
```

### 12.4 DRY Principle
**CONVENTION:** Avoid duplicate code through abstraction.
```python
# GOOD: Single Employee class instead of Developer + Manager
@dataclass
class Employee:
    experience: float
    github_link: str

def get_employee_list(employees: List[Employee]) -> List[Dict]:
    return [{'experience': e.experience, 'github_link': e.github_link} 
            for e in employees]
```

---

## SUMMARY STATISTICS

**Total Conventions Documented:** 50+
**Languages Covered:** Python, JavaScript, TypeScript, Rust
**Categories:** 12 major categories
**Sources:** 8+ authoritative repositories

### Key Takeaways:
1. **SOLID principles** are universal across OOP languages
2. **Error handling** should be centralized and distinguish operational vs catastrophic
3. **Naming conventions** vary by language but follow consistent patterns
4. **Dependency injection** enables testable, flexible code
5. **Design patterns** should be chosen based on problem, not forced
6. **Composition over inheritance** is a recurring theme
7. **Type safety** is increasingly important (Rust, TypeScript, Python type hints)
8. **Test-driven development** conventions ensure maintainability

---

## REFERENCES
1. https://github.com/zedr/clean-code-python
2. https://github.com/faif/python-patterns
3. https://github.com/donnemartin/system-design-primer
4. https://github.com/ets-labs/python-dependency-injector
5. https://github.com/pgorecki/python-ddd
6. https://github.com/google/styleguide
7. https://github.com/airbnb/javascript
8. https://github.com/rust-lang/api-guidelines
9. https://github.com/goldbergyoni/nodebestpractices
