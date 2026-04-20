# MASTER OOP DELUXE CODING CONVENTIONS
# Compiled from 3 deep research agents + 9 authoritative GitHub repositories
# Generated: 2026-04-19
# Total: 100+ conventions across 15 categories

================================================================================
RESEARCH STREAM 1: SOLID + Design Patterns + Core OOP (28 conventions)
Source: /home/alca/convention_research/CODING_CONVENTIONS_FINDINGS.md
================================================================================

SOLID PRINCIPLES:
1. SRP - One reason to change. If class has "and" in description, violates SRP.
2. OCP - Open for extension, closed for modification. Use Template Method pattern.
3. LSP - Subtypes preserve supertype method signatures. Use mypy to catch violations.
4. ISP - Small interfaces. Segregate: DataCarrier, Loadable, Saveable as separate ABCs.
5. DIP - Depend on abstractions. csv.writer needs .write() - pass Echo object.

DESIGN PATTERNS:
6. Creational: abstract_factory, builder, factory, lazy_evaluation, pool, prototype
7. Structural: adapter, bridge, composite, decorator, facade, flyweight, proxy, mvc
8. Behavioral: chain_of_responsibility, command, observer, publish_subscribe, state, strategy, template, visitor
9. Anti-patterns: Avoid Singleton (modules are singletons), God Object, inheritance overuse

ERROR HANDLING:
10. Distinguish operational (ValidationError) vs catastrophic (uncaughtException)
11. Centralize in ErrorHandler class with isCatastrophic flag
12. Extend built-in Error class, preserve stack traces

NAMING:
13. Python: lower_with_under for modules/functions, CapWords for classes, CAPS_WITH_UNDER for constants
14. Avoid: single-char names, dashes in modules, type in names (id_to_name_dict)
15. Imports: import absl.flags not import jodie

DEPENDENCY INJECTION:
16. Declarative container with Factory, Singleton, Configuration providers
17. Easy testing via container.override(mock)

DDD:
18. Structure: domain/entities, value_objects, aggregates, services, repositories, events, factories
19. Command Bus: command_bus.execute(AddItemCommand({}))
20. Aggregates = transaction boundary (one per transaction)

RUST API:
21. Eagerly implement Debug, Clone, Eq, PartialEq, Ord, Hash, Display, Default
22. Newtypes for static distinctions, bitflags for flag sets, sealed traits

JAVASCRIPT:
23. const for all refs, let if reassignment, never var
24. Object literal, method shorthand, computed properties, destructuring

PYTHON EXCEPTIONS:
25. Use built-in classes, names end in Error, never bare except:
26. No assert for conditionals, minimize try/except code

TESTING:
27. File=test_module.py, Method=test_method_state
28. Test positive AND error flows

================================================================================
RESEARCH STREAM 2: Modern Python 3.12+ (38 conventions)
Source: /home/alca/python_research/python312_conventions.md
================================================================================

TYPE HINTS:
29. PEP 695: type MyType = list[str] (not TypeAlias)
30. TypeGuard/TypeIs for type narrowing functions
31. ParamSpec + Concatenate for decorator typing
32. TypeVarTuple for variadic generics

PROTOCOLS:
33. Protocol classes for structural subtyping (duck typing with types)
34. @runtime_checkable when isinstance() needed

DATACLASSES:
35. frozen=True for immutable value objects
36. slots=True for memory efficiency
37. __post_init__ for validation and computed fields
38. field(default_factory=...) for mutable defaults

ASYNC:
39. asyncio.TaskGroup (3.11+) for structured concurrency
40. Async context managers for resource management
41. Async generators for streaming data
42. asyncio.run() as main entry point
43. asyncio.Semaphore for rate limiting

ERROR HANDLING:
44. Custom exception hierarchies with clear inheritance
45. Exception chaining with from to preserve context
46. ExceptionGroup (3.11+) for multiple concurrent errors

TESTING:
47. Pytest fixtures with scope for expensive resources
48. @pytest.mark.parametrize for data-driven tests
49. Hypothesis for property-based testing
50. skip/xfail for conditional skipping
51. AsyncMock for async function mocking

PACKAGING:
52. pyproject.toml as single source of project configuration
53. src layout to prevent import confusion

LOGGING:
54. Structlog for JSON structured logging
55. logging.config.dictConfig for flexible configuration
56. extra parameter for structured context

CONFIGURATION:
57. pydantic-settings for environment-based configuration
58. SettingsConfigDict with secrets directory
59. @field_validator for custom validation (Pydantic v2)

API DESIGN:
60. FastAPI dependency injection for shared logic
61. Pydantic response models for validation + docs
62. Cursor-based pagination for large datasets
63. APIRouter for modular endpoint organization
64. BackgroundTasks for post-response processing
65. StreamingResponse for large file downloads

================================================================================
RESEARCH STREAM 3: Architecture Patterns (25+ conventions)
Source: /home/alca/architecture_patterns_research.md
================================================================================

CLEAN ARCHITECTURE:
66. 4 layers: Entities, Use Cases, Adapters, Frameworks
67. Dependency Rule: outer depends on inner, never reverse
68. Use cases depend on repository interfaces, not implementations

HEXAGONAL ARCHITECTURE:
69. Ports (interfaces) define what domain needs
70. Adapters implement external systems (DB, API, UI)
71. Domain remains pure - no framework imports

CQRS:
72. Separate read/write models
73. Commands mutate state returning void
74. Queries return data without side effects

EVENT SOURCING:
75. Store immutable events, not state
76. Rebuild aggregate by replaying events
77. Use snapshots for performance optimization

MICROSERVICES:
78. API Gateway for routing and auth
79. Circuit Breaker for resilience (3 states: closed/open/half-open)
80. Service Mesh for infrastructure-level communication

REPOSITORY PATTERN:
81. Generic repository with specifications OR domain-specific with business queries
82. Unit of Work tracks new/dirty/removed objects, commits atomically

SPECIFICATION PATTERN:
83. Composable business rules: spec1.and(spec2).or(spec3.not())

CODE REVIEW:
84. Google: focus on improvement not gatekeeping
85. Microsoft: architecture + security + performance
86. Automation: linters catch style, humans catch design

STATIC ANALYSIS:
87. ESLint for JS/TS with security plugins
88. Ruff for Python (10-100x faster than flake8)
89. Clippy for Rust enforcing idioms

CI/CD:
90. Quality gates: coverage >80%, no critical vulnerabilities
91. Parallel lint/test/security jobs

GIT:
92. Trunk-based for continuous deployment (branches <2 days)
93. GitHub Flow as middle ground
94. GitFlow for scheduled releases only

================================================================================
CROSS-CUTTING PRINCIPLES
================================================================================

95. Composition over inheritance (universal across all languages)
96. Dependency Inversion everywhere (depend on abstractions)
97. Separation of Concerns (one reason to change)
98. Domain Isolation (business logic independent of framework)
99. Testability as design goal (DI enables mocking)
100. Evolvability (extend without modify)

================================================================================
STATISTICS
================================================================================

Total Conventions: 100+
Languages: Python, TypeScript, Rust, JavaScript, C++
Categories: 15 (SOLID, Patterns, Error Handling, Naming, DI, DDD, Type Hints,
            Protocols, Dataclasses, Async, Testing, Packaging, Logging,
            Configuration, Architecture)
Sources: 12+ authoritative repositories and documentation sites
Research Depth: 3 agents, 100+ iterations combined, 3 waves

Files:
- /home/alca/convention_research/CODING_CONVENTIONS_FINDINGS.md (662 lines)
- /home/alca/convention_research/neural_memory_batch.txt (28 conventions)
- /home/alca/python_research/python312_conventions.md (1141 lines, 38 conventions)
- /home/alca/python_research/python312_code_examples.py (code examples)
- /home/alca/architecture_patterns_research.md (1234 lines, 25+ conventions)
- /home/alca/OOP_DELUXE_MASTER.md (this file)
