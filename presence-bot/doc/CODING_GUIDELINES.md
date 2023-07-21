# Coding Guidelines

## Python

### Imports

Order imports by complexity and group them logically if possible

```python
# full module imports first
import datetime
# then partial module imports
from http import HTTPStatus
```

#### importing protected members

* Do not import protected members from other modules (they are protected for a reason)
* Importing protected members is acceptable from within unit tests
    * Avoid it if possible and use sparingly

#### Constants

See [pep-0008-constants]

1. Constants use `UPPER_CASE`
2. and `Final[T]` type hint

[pep-0008-constants]: https://peps.python.org/pep-0008/#constants

### Dependency Injection

We use the [dependency_injector] library for constructor or parameter injection.
When injecting dependencies using the `Provide[T]` pattern, always:

1. decorate the providing function with the _[@inject]_ attribute
   - Sometimes it seems to work without, yet since `@inject` is a [documented 
     hard requirement][@inject], we shouldn't provoke ugly-ugly bugs on container level
   - Every python module injecting a service using `Provide[T]` needs to be
     registered in the container. Essentialy `@inject` is a marker that a 
     new registration in the containers _[WiringConfiguration]_ is required.
1. always place [@inject] before any other attribute / closest to the function header
   - This is a requirement of the library itself 
1. Do not use Container references as type `T` but use type name references instead
   - This hard-wires the function directly to a concrete implementation of the
     container

#### Don't

```python
def __make_shake(shaker = Provide[Container.BananaShaker3000Service]) -> Shake:
    return shaker.shake(Banana(), Champignon())
```

#### Do

```python
@inject
def __make_shake(shaker = Provide[BananaShaker3000Service.__name__]) -> Shake:
    return shaker.shake(Banana(), Tomato())
```

> Don't forget to container register your modules   

[dependency_injector]: https://pypi.org/project/dependency-injector/
[@inject]: https://python-dependency-injector.ets-labs.org/wiring.html#decorator-inject
[WiringConfiguration]: https://python-dependency-injector.ets-labs.org/wiring.html#wiring-configuration

### Accessibility

Prefix `private` resources (members, functions, methods, ...)
with two underscores `__`:

* https://docs.python.org/3/tutorial/classes.html#private-variables

```python
class Fruit:
    __name: str

    def __set_name(self):
        pass
```

### Constructors

If passing resources via constructor, declare and
properly type class members and assign them in the
constructor.

#### Do

```python
class Fruit:
    _color: Color

    def __init__(self, color: Color):
        self._color = color
```

#### Don't

```python
class Fruit:
    def __init__(self, color: Color):
        self._color = color
```


## Powershell

### Code Doc

1. Every public / user facing powershell function must have `Get-Help` code documentation
2. For private functions it is _recommended_ to include _at least_ a `SYNOPSIS`/`DESCRIPTION`