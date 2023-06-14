# Coding Guidelines

## Imports

Order imports by complexity and group them logically if possible

```python
# full module imports first
import datetime
# then partial module imports
from http import HTTPStatus
```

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