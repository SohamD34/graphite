## Typed Annotations

### TypedDict
A dictionary with a specific structure.

```python
from typing import TypedDict

class MyClass(TypedDict):
    attribute1: int
    attribute2: str

instance = MyClass(attribute1=10, attribute2="example")
```

### Union
Can be one of the specified data types.

```python
from typing import Union

def function(x: Union([int, float])) -> float:
    return float(x)

x = function(10)  # Valid
y = function(10.5)  # Valid
z = function("string")  # Type checker will raise an error
```

### Optional
Can be specified data type or None - nothing else.

```python
from typing import Optional

def function(x: Optional[int] = None) -> int:
    if x is None:
        return 0
    return x
```

### Any
Can be any and every data type.

```python
from typing import Any

def function(x: Any) -> Any:
    return x

x = function(10)  # Valid
y = function("string")  # Valid
z = function([1, 2, 3])  # Valid
```

### Lambda Functions
Anonymous short functions defined with the `lambda` keyword.

```python
add = lambda x, y: x + y
result = add(2, 3)  # result is 5

squares = list(map(lambda x: x*x, [1, 2, 3, 4]))  # squares is [1, 4, 9, 16]
```