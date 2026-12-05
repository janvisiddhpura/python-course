### *type hints / type annotations:* 
- it's an optional syntax used to specify the expected data types of variables, function parameters, and return values.

### *basic syntax for type annotations:*
```python
# variable annotations
user_id: int = 101
username: str = "alex"
is_active: bool = True

# function annotation
def format_greeting(name: str, age: int) -> str:
    return f"Hello {name}, you are {age} year old."

# functions that return nothing use None
def log_message(msg: str) -> None:
    print(msg)
```

### *collections and modern union syntax:*
```python
# lists and sets take a single type parameter
scores: list[int] = [95, 88, 72]
unique_tags: set[str] = {"python", "coding"}

# dictonaries take two parameters: [KeyType, ValueType]
user_ages: dict[str, int] = {"John": 29, "Peter": 27}

# tuples define types for each specific position
coordinates: tuple[float, float] = (22.3039, 70.8022)
# use ellipsis (...) for a variable-length tuple of the same type
many_numbers: tuple[int, ...] = (1, 2, 3, 4)

# union & optional type (Python 3.10+)
def find_user(user_id: int) -> str | None:
    return "John" is user_id == 1 else None
```

### *advanced tools in the **typing** module:*

- **Any:** disables type checking for a value when its type is truly unpredictable
- **e.g.:**
```python
data: Any = parse_raw_json()
```

- **Callable:** annotates functions passes as arguments
- **e.g.:**
```python
def fun(fn: Callable[[int, int], str]) -> None:
```

- **Literal:** restricts a value to specific exact constants.
- **e.g.:**
```python
mode: Literal["read", "write"] = "read"
```

- **TypeAlias / type:** creates redable shortcuts for complex nested types (Python 3.12+ uses the `type` keyword)
- **e.g.:**
```python
type UserMap = dict[str, list[int]]
```