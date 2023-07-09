# Coding Guidelines

## Imports

Order imports by complexity and group them logically if possible

```python
# full module imports first
import datetime
# then partial module imports
from http import HTTPStatus
```

### importing protected members

* Do not import protected members from other modules (they are protected for a reason)
* Importing protected members is acceptable from within unit tests
    * Avoid it if possible and use sparingly

### Constants

See [pep-0008-constants]

1. Constants use `UPPER_CASE`
2. and `Final[T]` type hint

[pep-0008-constants]: https://peps.python.org/pep-0008/#constants

## Accessibility

Prefix `private` resources (members, functions, methods, ...)
with two underscores `__`:

* https://docs.python.org/3/tutorial/classes.html#private-variables

```python
class Fruit:
    __name: str

    def __set_name(self):
        pass
```

## Constructors

If passing resources via constructor, declare and
properly type class members and assign them in the
constructor.

### Do

```python
class Fruit:
    _color: Color

    def __init__(self, color: Color):
        self._color = color
```

### Don't

```python
class Fruit:
    def __init__(self, color: Color):
        self._color = color
```