# mathFunction.py

A production-grade Python mathematics utility library — zero dependencies, fully typed, battle-tested.

- Python 3.8+
- Version 2.0.0
- License: MIT
- stdlib only (math, statistics, functools)

---

## Installation

No external packages required. Requires Python 3.8+.

**Option 1 — Copy the file (simplest):**
```bash
# Just place mathFunction.py in your project folder
python --version   # make sure it's 3.8+
```

**Option 2 — Clone the repo:**
```bash
git clone https://github.com/bhartariasbs-arch/Math-Function-Library-ALL-FOR-ONE-USE.git
cd Math-Function-Library-ALL-FOR-ONE-USE
```

---

## Quick Start

```python
import mathFunction as mf

mf.add(3, 5)                        # 8
mf.divide(10, 4)                    # 2.5
mf.circle_area(7)                   # 153.938...
mf.hypotenuse_length(3, 4)          # 5.0
mf.mean([1, 2, 3, 4, 5])           # 3.0
mf.is_prime(17)                     # True
mf.fibonacci(10)                    # 55
mf.celsius_to_fahrenheit(100)       # 212.0
```

---

## Module Overview

| Category | Functions |
|---|---|
| Arithmetic | `add`, `subtract`, `multiply`, `divide`, `modulus`, `absolute` |
| Powers & Roots | `square`, `cube`, `power`, `square_root`, `nth_root` |
| Logarithms | `log`, `log10`, `log2` |
| Trigonometry | `sine`, `cosine`, `tangent`, `inverse_sine`, `inverse_cosine`, `inverse_tangent`, `hypotenuse_length` |
| 2D Geometry | Circle, Square, Rectangle, Triangle, Parallelogram |
| 3D Geometry | Sphere, Cylinder, Cone, Cuboid |
| Number Theory | `factorial`, `gcd`, `lcm`, `is_prime`, `fibonacci`, `is_perfect` |
| Statistics | `mean`, `median`, `mode`, `variance`, `standard_deviation` |
| Unit Conversions | Temperature, Distance, Angles |

---

## Features

### Custom Exception Hierarchy

```python
from mathFunction import DivisionByZeroError, InvalidInputError

try:
    result = mf.divide(10, 0)
except DivisionByZeroError as e:
    print(f"Caught: {e}")
```

| Exception | When raised |
|---|---|
| `MathFunctionError` | Base class for all library errors |
| `DivisionByZeroError` | `divide()` or `modulus()` with zero divisor |
| `NegativeRootError` | Even root of a negative number |
| `DomainError` | Input outside mathematical domain |
| `InvalidInputError` | Wrong type passed |
| `EmptyDataError` | Statistics function gets empty list |

### Full Type Hints (mypy-compatible)

```python
def divide(num1: Number, num2: Number) -> float: ...
def mean(data: Sequence[Number]) -> float: ...
def is_prime(n: int) -> bool: ...
```

### Input Validation

```python
mf.add("hello", 5)               # raises InvalidInputError
mf.circle_area(-3)                # raises DomainError
mf.perimeter_triangle(1, 2, 100) # raises DomainError (triangle inequality)
```

### Population vs Sample Statistics

```python
mf.variance(data)                   # population variance (default)
mf.variance(data, population=False) # sample variance (Bessel's correction)
```

### Backward-Compatible Aliases

```python
mf.circleArea(7)    # alias for circle_area
mf.isPrime(17)      # alias for is_prime
mf.underRoot(25)    # alias for square_root
```

---

## Full API Reference

### Arithmetic
```python
mf.add(num1, num2)
mf.subtract(num1, num2)
mf.multiply(num1, num2)
mf.divide(num1, num2)
mf.modulus(num1, num2)
mf.absolute(num)
```

### Powers & Roots
```python
mf.square(num)
mf.cube(num)
mf.power(base, exp)
mf.square_root(num)
mf.nth_root(num, n)
```

### Logarithms
```python
mf.log(num)           # natural log
mf.log(num, base)     # custom base
mf.log10(num)
mf.log2(num)
```

### Trigonometry (angles in degrees)
```python
mf.sine(angle)
mf.cosine(angle)
mf.tangent(angle)
mf.inverse_sine(x)
mf.inverse_cosine(x)
mf.inverse_tangent(x)
mf.hypotenuse_length(a, b)
```

### 2D Geometry
```python
mf.circle_area(radius)
mf.circle_circumference(radius)
mf.diameter(radius)
mf.area_square(side)
mf.perimeter_square(side)
mf.area_rectangle(length, width)
mf.perimeter_rectangle(length, width)
mf.area_triangle(base, height)
mf.perimeter_triangle(s1, s2, s3)
mf.area_parallelogram(base, height)
mf.perimeter_parallelogram(base, side)
```

### 3D Geometry
```python
mf.volume_sphere(radius)
mf.surface_area_sphere(radius)
mf.volume_cylinder(radius, height)
mf.surface_area_cylinder(radius, height)
mf.volume_cone(radius, height)
mf.volume_cuboid(l, w, h)
mf.surface_area_cuboid(l, w, h)
```

### Number Theory
```python
mf.factorial(n)
mf.gcd(a, b)
mf.lcm(a, b)
mf.is_prime(n)
mf.fibonacci(n)
mf.is_perfect(n)
```

### Statistics
```python
mf.mean(data)
mf.median(data)
mf.mode(data)
mf.variance(data)
mf.variance(data, population=False)
mf.standard_deviation(data)
mf.standard_deviation(data, population=False)
```

### Unit Conversions
```python
mf.celsius_to_fahrenheit(c)
mf.fahrenheit_to_celsius(f)
mf.km_to_miles(km)
mf.miles_to_km(miles)
mf.degrees_to_radians(deg)
mf.radians_to_degrees(rad)
```

---

## Error Handling

```python
from mathFunction import (
    MathFunctionError,
    DivisionByZeroError,
    NegativeRootError,
    DomainError,
    InvalidInputError,
    EmptyDataError,
)

try:
    result = mf.divide(a, b)
except DivisionByZeroError:
    print("Cannot divide by zero.")
except InvalidInputError as e:
    print(f"Bad input: {e}")
except MathFunctionError as e:
    print(f"Math error: {e}")
```

---

## Project Structure

```
Math-Function-Library-ALL-FOR-ONE-USE/
├── src/
│   └── mathfunction/
│       ├── __init__.py
│       └── mathFunction.py
├── pyproject.toml
├── LICENCE.md
└── README.md
```

---

## Contributing

Contributions are welcome. Feel free to open an issue for bugs or feature requests, or submit a pull request with improvements.

---

## License

MIT License — see [LICENCE.md](LICENCE.md) for details.

---

## Author

Abhinav Bhartari — Version 2.0.0