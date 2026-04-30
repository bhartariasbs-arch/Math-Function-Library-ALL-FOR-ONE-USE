"""
mathFunction.py
===============
A production-grade Python mathematics utility library.

Covers:
    - Basic Arithmetic
    - Powers & Roots
    - Logarithms
    - Trigonometry
    - 2D Geometry
    - 3D Geometry
    - Number Theory
    - Statistics
    - Unit Conversions

Design principles:
    - Proper type hints on every function (PEP 484)
    - Google-style docstrings with Args / Returns / Raises
    - Custom exception hierarchy instead of returning error strings
    - Input validation with clear, specific messages
    - No mutable default arguments
    - Uses stdlib only (math, statistics, functools)

Author : Your Name
Version: 2.0.0
License: MIT
"""

from __future__ import annotations

import math
import statistics
import functools
from typing import Union, Sequence

# ── type alias ────────────────────────────────────────────────────────────────
Number = Union[int, float]


# ══════════════════════════════════════════════════════════════════════════════
#  CUSTOM EXCEPTION HIERARCHY
# ══════════════════════════════════════════════════════════════════════════════

class MathFunctionError(Exception):
    """Base exception for all mathFunction errors."""


class DivisionByZeroError(MathFunctionError):
    """Raised when a division or modulus operation is attempted with zero divisor."""


class NegativeRootError(MathFunctionError):
    """Raised when an even root of a negative number is requested."""


class DomainError(MathFunctionError):
    """Raised when an input falls outside the mathematical domain of a function."""


class InvalidInputError(MathFunctionError):
    """Raised when an argument is of the wrong type or value."""


class EmptyDataError(MathFunctionError):
    """Raised when a statistics function receives an empty sequence."""


# ══════════════════════════════════════════════════════════════════════════════
#  INTERNAL VALIDATORS
# ══════════════════════════════════════════════════════════════════════════════

def _require_number(value: object, name: str = "value") -> None:
    """Assert that *value* is an int or float."""
    if not isinstance(value, (int, float)):
        raise InvalidInputError(
            f"'{name}' must be a numeric type (int or float), "
            f"got {type(value).__name__!r}."
        )


def _require_positive(value: Number, name: str = "value") -> None:
    """Assert that *value* is strictly greater than zero."""
    _require_number(value, name)
    if value <= 0:
        raise DomainError(f"'{name}' must be positive (> 0), got {value}.")


def _require_non_negative(value: Number, name: str = "value") -> None:
    """Assert that *value* is zero or greater."""
    _require_number(value, name)
    if value < 0:
        raise DomainError(f"'{name}' must be non-negative (>= 0), got {value}.")


def _require_non_negative_int(value: object, name: str = "value") -> None:
    """Assert that *value* is a non-negative integer."""
    if not isinstance(value, int) or isinstance(value, bool):
        raise InvalidInputError(
            f"'{name}' must be a non-negative integer, "
            f"got {type(value).__name__!r}."
        )
    if value < 0:
        raise DomainError(f"'{name}' must be >= 0, got {value}.")


def _require_non_empty(data: Sequence, name: str = "data") -> None:
    """Assert that a sequence is not empty."""
    if len(data) == 0:
        raise EmptyDataError(f"'{name}' must not be empty.")


def _require_in_range(
    value: Number, lo: Number, hi: Number, name: str = "value"
) -> None:
    """Assert that *lo* <= *value* <= *hi*."""
    _require_number(value, name)
    if not (lo <= value <= hi):
        raise DomainError(
            f"'{name}' must be in [{lo}, {hi}], got {value}."
        )


# ══════════════════════════════════════════════════════════════════════════════
#  1. BASIC ARITHMETIC
# ══════════════════════════════════════════════════════════════════════════════

def add(num1: Number, num2: Number) -> Number:
    """Return the sum of two numbers.

    Args:
        num1: The first operand.
        num2: The second operand.

    Returns:
        num1 + num2

    Raises:
        InvalidInputError: If either argument is not numeric.

    Examples:
        >>> add(3, 5)
        8
        >>> add(-1.5, 2.5)
        1.0
    """
    _require_number(num1, "num1")
    _require_number(num2, "num2")
    return num1 + num2


def subtract(num1: Number, num2: Number) -> Number:
    """Return the difference of two numbers.

    Args:
        num1: The minuend.
        num2: The subtrahend.

    Returns:
        num1 - num2

    Raises:
        InvalidInputError: If either argument is not numeric.

    Examples:
        >>> subtract(10, 4)
        6
        >>> subtract(3, 7)
        -4
    """
    _require_number(num1, "num1")
    _require_number(num2, "num2")
    return num1 - num2


def multiply(num1: Number, num2: Number) -> Number:
    """Return the product of two numbers.

    Args:
        num1: The first factor.
        num2: The second factor.

    Returns:
        num1 * num2

    Raises:
        InvalidInputError: If either argument is not numeric.

    Examples:
        >>> multiply(6, 7)
        42
    """
    _require_number(num1, "num1")
    _require_number(num2, "num2")
    return num1 * num2


def divide(num1: Number, num2: Number) -> float:
    """Return the true quotient of two numbers.

    Args:
        num1: The dividend.
        num2: The divisor (must not be zero).

    Returns:
        num1 / num2 as a float.

    Raises:
        InvalidInputError: If either argument is not numeric.
        DivisionByZeroError: If num2 is zero.

    Examples:
        >>> divide(10, 4)
        2.5
        >>> divide(10, 0)
        Traceback (most recent call last):
            ...
        DivisionByZeroError: Divisor 'num2' must not be zero.
    """
    _require_number(num1, "num1")
    _require_number(num2, "num2")
    if num2 == 0:
        raise DivisionByZeroError("Divisor 'num2' must not be zero.")
    return num1 / num2


def modulus(num1: Number, num2: Number) -> Number:
    """Return the remainder of num1 divided by num2.

    Args:
        num1: The dividend.
        num2: The divisor (must not be zero).

    Returns:
        num1 % num2

    Raises:
        InvalidInputError: If either argument is not numeric.
        DivisionByZeroError: If num2 is zero.

    Examples:
        >>> modulus(10, 3)
        1
        >>> modulus(15, 5)
        0
    """
    _require_number(num1, "num1")
    _require_number(num2, "num2")
    if num2 == 0:
        raise DivisionByZeroError("Divisor 'num2' must not be zero.")
    return num1 % num2


def absolute(num: Number) -> Number:
    """Return the absolute value of a number.

    Args:
        num: Any real number.

    Returns:
        |num|

    Raises:
        InvalidInputError: If the argument is not numeric.

    Examples:
        >>> absolute(-42)
        42
        >>> absolute(7)
        7
    """
    _require_number(num, "num")
    return abs(num)


# ══════════════════════════════════════════════════════════════════════════════
#  2. POWERS & ROOTS
# ══════════════════════════════════════════════════════════════════════════════

def square(num: Number) -> Number:
    """Return the square of a number (num²).

    Args:
        num: Any real number.

    Returns:
        num ** 2

    Raises:
        InvalidInputError: If the argument is not numeric.

    Examples:
        >>> square(5)
        25
        >>> square(-3)
        9
    """
    _require_number(num, "num")
    return num ** 2


def cube(num: Number) -> Number:
    """Return the cube of a number (num³).

    Args:
        num: Any real number.

    Returns:
        num ** 3

    Raises:
        InvalidInputError: If the argument is not numeric.

    Examples:
        >>> cube(3)
        27
        >>> cube(-2)
        -8
    """
    _require_number(num, "num")
    return num ** 3


def power(base: Number, exp: Number) -> Number:
    """Return base raised to the power of exp.

    Args:
        base: The base value.
        exp:  The exponent.

    Returns:
        base ** exp

    Raises:
        InvalidInputError: If either argument is not numeric.

    Examples:
        >>> power(2, 10)
        1024
        >>> power(9, 0.5)
        3.0
    """
    _require_number(base, "base")
    _require_number(exp, "exp")
    return base ** exp


def square_root(num: Number) -> float:
    """Return the principal (non-negative) square root of num.

    Args:
        num: A non-negative real number.

    Returns:
        √num

    Raises:
        InvalidInputError: If the argument is not numeric.
        NegativeRootError: If num is negative.

    Examples:
        >>> square_root(25)
        5.0
        >>> square_root(2)
        1.4142135623730951
    """
    _require_number(num, "num")
    if num < 0:
        raise NegativeRootError(
            f"Cannot compute the square root of a negative number ({num})."
        )
    return math.sqrt(num)


# Backward-compatible alias
underRoot = square_root


def nth_root(num: Number, n: Number) -> float:
    """Return the nth root of num.

    For negative *num* with an even *n*, the result is mathematically
    undefined in the reals and a NegativeRootError is raised.

    Args:
        num: The radicand.
        n:   The degree of the root (must not be zero).

    Returns:
        num ** (1 / n)

    Raises:
        InvalidInputError: If either argument is not numeric.
        DivisionByZeroError: If n is zero.
        NegativeRootError: If num < 0 and n is even.

    Examples:
        >>> nth_root(27, 3)
        3.0
        >>> nth_root(16, 4)
        2.0
    """
    _require_number(num, "num")
    _require_number(n, "n")
    if n == 0:
        raise DivisionByZeroError("Root degree 'n' must not be zero.")
    if num < 0 and n % 2 == 0:
        raise NegativeRootError(
            f"Cannot compute an even-degree ({n}) root of a negative number ({num})."
        )
    return num ** (1.0 / n)


# Backward-compatible alias
nthRoot = nth_root


# ══════════════════════════════════════════════════════════════════════════════
#  3. LOGARITHMS
# ══════════════════════════════════════════════════════════════════════════════

def log(num: Number, base: Number = math.e) -> float:
    """Return the logarithm of num to the given base (default: natural log).

    Args:
        num:  A strictly positive real number.
        base: The logarithmic base. Defaults to Euler's number *e*.

    Returns:
        log_base(num)

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If num <= 0 or base <= 0 or base == 1.

    Examples:
        >>> import math
        >>> log(math.e)
        1.0
        >>> log(100, 10)
        2.0
        >>> log(8, 2)
        3.0
    """
    _require_positive(num, "num")
    _require_positive(base, "base")
    if base == 1:
        raise DomainError("Logarithm base must not be 1.")
    return math.log(num, base)


def log10(num: Number) -> float:
    """Return the base-10 logarithm of num.

    Args:
        num: A strictly positive real number.

    Returns:
        log₁₀(num)

    Raises:
        InvalidInputError: If the argument is not numeric.
        DomainError: If num <= 0.

    Examples:
        >>> log10(1000)
        3.0
        >>> log10(1)
        0.0
    """
    _require_positive(num, "num")
    return math.log10(num)


def log2(num: Number) -> float:
    """Return the base-2 logarithm of num.

    Args:
        num: A strictly positive real number.

    Returns:
        log₂(num)

    Raises:
        InvalidInputError: If the argument is not numeric.
        DomainError: If num <= 0.

    Examples:
        >>> log2(8)
        3.0
        >>> log2(1024)
        10.0
    """
    _require_positive(num, "num")
    return math.log2(num)


# ══════════════════════════════════════════════════════════════════════════════
#  4. TRIGONOMETRY  (degree-based public API; radians used internally)
# ══════════════════════════════════════════════════════════════════════════════

def sine(angle: Number) -> float:
    """Return the sine of an angle given in degrees.

    Args:
        angle: Angle in degrees.

    Returns:
        sin(angle)

    Raises:
        InvalidInputError: If angle is not numeric.

    Examples:
        >>> sine(90)
        1.0
        >>> sine(30)
        0.5
    """
    _require_number(angle, "angle")
    return math.sin(math.radians(angle))


def cosine(angle: Number) -> float:
    """Return the cosine of an angle given in degrees.

    Args:
        angle: Angle in degrees.

    Returns:
        cos(angle)

    Raises:
        InvalidInputError: If angle is not numeric.

    Examples:
        >>> cosine(0)
        1.0
        >>> cosine(60)
        0.5
    """
    _require_number(angle, "angle")
    return math.cos(math.radians(angle))


def tangent(angle: Number) -> float:
    """Return the tangent of an angle given in degrees.

    Note:
        tan(90°) and tan(270°) are mathematically undefined. This function
        returns a very large float (floating-point infinity approximation)
        for those inputs, consistent with math.tan behaviour.

    Args:
        angle: Angle in degrees.

    Returns:
        tan(angle)

    Raises:
        InvalidInputError: If angle is not numeric.

    Examples:
        >>> tangent(45)
        1.0
        >>> tangent(0)
        0.0
    """
    _require_number(angle, "angle")
    return math.tan(math.radians(angle))


def inverse_sine(x: Number) -> float:
    """Return the arcsine of x in degrees.

    Args:
        x: A value in the closed interval [-1, 1].

    Returns:
        arcsin(x) in degrees.

    Raises:
        InvalidInputError: If x is not numeric.
        DomainError: If x is outside [-1, 1].

    Examples:
        >>> inverse_sine(1)
        90.0
        >>> inverse_sine(0.5)
        30.000000000000004
    """
    _require_in_range(x, -1, 1, "x")
    return math.degrees(math.asin(x))


# Backward-compatible alias
inverseSine = inverse_sine


def inverse_cosine(x: Number) -> float:
    """Return the arccosine of x in degrees.

    Args:
        x: A value in the closed interval [-1, 1].

    Returns:
        arccos(x) in degrees.

    Raises:
        InvalidInputError: If x is not numeric.
        DomainError: If x is outside [-1, 1].

    Examples:
        >>> inverse_cosine(0.5)
        60.00000000000001
        >>> inverse_cosine(1)
        0.0
    """
    _require_in_range(x, -1, 1, "x")
    return math.degrees(math.acos(x))


# Backward-compatible alias
inverseCosine = inverse_cosine


def inverse_tangent(x: Number) -> float:
    """Return the arctangent of x in degrees.

    Args:
        x: Any real number.

    Returns:
        arctan(x) in degrees, in the range (-90, 90).

    Raises:
        InvalidInputError: If x is not numeric.

    Examples:
        >>> inverse_tangent(1)
        45.0
    """
    _require_number(x, "x")
    return math.degrees(math.atan(x))


# Backward-compatible alias
inverseTangent = inverse_tangent


def hypotenuse_length(a: Number, b: Number) -> float:
    """Return the length of the hypotenuse of a right triangle.

    Uses the Pythagorean theorem: c = √(a² + b²).

    Args:
        a: Length of the first leg (must be non-negative).
        b: Length of the second leg (must be non-negative).

    Returns:
        √(a² + b²)

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either side is negative.

    Examples:
        >>> hypotenuse_length(3, 4)
        5.0
        >>> hypotenuse_length(5, 12)
        13.0
    """
    _require_non_negative(a, "a")
    _require_non_negative(b, "b")
    return math.hypot(a, b)


# Backward-compatible alias
hypotenuseLength = hypotenuse_length


# ══════════════════════════════════════════════════════════════════════════════
#  5. 2-D GEOMETRY
# ══════════════════════════════════════════════════════════════════════════════

# ── Circle ────────────────────────────────────────────────────────────────────

def circle_area(radius: Number) -> float:
    """Return the area of a circle: π·r².

    Args:
        radius: The radius of the circle (must be non-negative).

    Returns:
        π·r²

    Raises:
        InvalidInputError: If radius is not numeric.
        DomainError: If radius is negative.

    Examples:
        >>> import math
        >>> circle_area(1) == math.pi
        True
    """
    _require_non_negative(radius, "radius")
    return math.pi * radius ** 2


# Backward-compatible alias
circleArea = circle_area


def circle_circumference(radius: Number) -> float:
    """Return the circumference of a circle: 2·π·r.

    Args:
        radius: The radius of the circle (must be non-negative).

    Returns:
        2·π·r

    Raises:
        InvalidInputError: If radius is not numeric.
        DomainError: If radius is negative.

    Examples:
        >>> import math
        >>> circle_circumference(1) == 2 * math.pi
        True
    """
    _require_non_negative(radius, "radius")
    return 2 * math.pi * radius


# Backward-compatible alias
circleCircumference = circle_circumference


def diameter(radius: Number) -> Number:
    """Return the diameter of a circle: 2·r.

    Args:
        radius: The radius of the circle (must be non-negative).

    Returns:
        2·r

    Raises:
        InvalidInputError: If radius is not numeric.
        DomainError: If radius is negative.

    Examples:
        >>> diameter(5)
        10
    """
    _require_non_negative(radius, "radius")
    return 2 * radius


# ── Square ────────────────────────────────────────────────────────────────────

def area_square(side: Number) -> Number:
    """Return the area of a square: side².

    Args:
        side: The length of one side (must be non-negative).

    Returns:
        side²

    Raises:
        InvalidInputError: If side is not numeric.
        DomainError: If side is negative.

    Examples:
        >>> area_square(5)
        25
    """
    _require_non_negative(side, "side")
    return side ** 2


# Backward-compatible alias
areaSquare = area_square


def perimeter_square(side: Number) -> Number:
    """Return the perimeter of a square: 4·side.

    Args:
        side: The length of one side (must be non-negative).

    Returns:
        4·side

    Raises:
        InvalidInputError: If side is not numeric.
        DomainError: If side is negative.

    Examples:
        >>> perimeter_square(5)
        20
    """
    _require_non_negative(side, "side")
    return 4 * side


# Backward-compatible alias
perimeterSquare = perimeter_square


# ── Rectangle ─────────────────────────────────────────────────────────────────

def area_rectangle(length: Number, width: Number) -> Number:
    """Return the area of a rectangle: length·width.

    Args:
        length: The length of the rectangle (must be non-negative).
        width:  The width of the rectangle (must be non-negative).

    Returns:
        length·width

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> area_rectangle(6, 4)
        24
    """
    _require_non_negative(length, "length")
    _require_non_negative(width, "width")
    return length * width


# Backward-compatible alias
areaRectangle = area_rectangle


def perimeter_rectangle(length: Number, width: Number) -> Number:
    """Return the perimeter of a rectangle: 2·(length + width).

    Args:
        length: The length of the rectangle (must be non-negative).
        width:  The width of the rectangle (must be non-negative).

    Returns:
        2·(length + width)

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> perimeter_rectangle(6, 4)
        20
    """
    _require_non_negative(length, "length")
    _require_non_negative(width, "width")
    return 2 * (length + width)


# Backward-compatible alias
perimeterRectangle = perimeter_rectangle


# ── Triangle ──────────────────────────────────────────────────────────────────

def area_triangle(base: Number, height: Number) -> float:
    """Return the area of a triangle: ½·base·height.

    Args:
        base:   The base of the triangle (must be non-negative).
        height: The perpendicular height (must be non-negative).

    Returns:
        0.5·base·height

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> area_triangle(10, 5)
        25.0
    """
    _require_non_negative(base, "base")
    _require_non_negative(height, "height")
    return 0.5 * base * height


# Backward-compatible alias
areaTriangle = area_triangle


def perimeter_triangle(side1: Number, side2: Number, side3: Number) -> Number:
    """Return the perimeter of a triangle.

    Also validates the triangle inequality: each side must be strictly less
    than the sum of the other two.

    Args:
        side1: Length of side 1 (must be positive).
        side2: Length of side 2 (must be positive).
        side3: Length of side 3 (must be positive).

    Returns:
        side1 + side2 + side3

    Raises:
        InvalidInputError: If any argument is not numeric.
        DomainError: If any side is non-positive or the triangle inequality fails.

    Examples:
        >>> perimeter_triangle(3, 4, 5)
        12
    """
    for val, name in ((side1, "side1"), (side2, "side2"), (side3, "side3")):
        _require_positive(val, name)
    if (
        side1 >= side2 + side3
        or side2 >= side1 + side3
        or side3 >= side1 + side2
    ):
        raise DomainError(
            f"Sides ({side1}, {side2}, {side3}) do not satisfy the triangle inequality."
        )
    return side1 + side2 + side3


# Backward-compatible alias
perimeterTriangle = perimeter_triangle


# ── Parallelogram ─────────────────────────────────────────────────────────────

def area_parallelogram(base: Number, height: Number) -> Number:
    """Return the area of a parallelogram: base·height.

    Args:
        base:   The base of the parallelogram (must be non-negative).
        height: The perpendicular height (must be non-negative).

    Returns:
        base·height

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> area_parallelogram(8, 5)
        40
    """
    _require_non_negative(base, "base")
    _require_non_negative(height, "height")
    return base * height


# Backward-compatible alias
areaParallelogram = area_parallelogram


def perimeter_parallelogram(base: Number, side: Number) -> Number:
    """Return the perimeter of a parallelogram: 2·(base + side).

    Args:
        base: The length of the base (must be non-negative).
        side: The length of one lateral side (must be non-negative).

    Returns:
        2·(base + side)

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> perimeter_parallelogram(8, 5)
        26
    """
    _require_non_negative(base, "base")
    _require_non_negative(side, "side")
    return 2 * (base + side)


# Backward-compatible alias
perimeterParallelogram = perimeter_parallelogram


# ══════════════════════════════════════════════════════════════════════════════
#  6. 3-D GEOMETRY
# ══════════════════════════════════════════════════════════════════════════════

def volume_sphere(radius: Number) -> float:
    """Return the volume of a sphere: (4/3)·π·r³.

    Args:
        radius: The radius of the sphere (must be non-negative).

    Returns:
        (4/3)·π·r³

    Raises:
        InvalidInputError: If radius is not numeric.
        DomainError: If radius is negative.

    Examples:
        >>> round(volume_sphere(3), 4)
        113.0973
    """
    _require_non_negative(radius, "radius")
    return (4 / 3) * math.pi * radius ** 3


# Backward-compatible alias
volumeSphere = volume_sphere


def surface_area_sphere(radius: Number) -> float:
    """Return the surface area of a sphere: 4·π·r².

    Args:
        radius: The radius of the sphere (must be non-negative).

    Returns:
        4·π·r²

    Raises:
        InvalidInputError: If radius is not numeric.
        DomainError: If radius is negative.

    Examples:
        >>> round(surface_area_sphere(3), 4)
        113.0973
    """
    _require_non_negative(radius, "radius")
    return 4 * math.pi * radius ** 2


# Backward-compatible alias
surfaceAreaSphere = surface_area_sphere


def volume_cylinder(radius: Number, height: Number) -> float:
    """Return the volume of a cylinder: π·r²·h.

    Args:
        radius: The base radius (must be non-negative).
        height: The height (must be non-negative).

    Returns:
        π·r²·h

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> round(volume_cylinder(3, 10), 4)
        282.7433
    """
    _require_non_negative(radius, "radius")
    _require_non_negative(height, "height")
    return math.pi * radius ** 2 * height


# Backward-compatible alias
volumeCylinder = volume_cylinder


def surface_area_cylinder(radius: Number, height: Number) -> float:
    """Return the total surface area of a cylinder: 2·π·r·(r + h).

    Args:
        radius: The base radius (must be non-negative).
        height: The height (must be non-negative).

    Returns:
        2·π·r·(r + h)

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> round(surface_area_cylinder(3, 10), 4)
        244.3456
    """
    _require_non_negative(radius, "radius")
    _require_non_negative(height, "height")
    return 2 * math.pi * radius * (radius + height)


# Backward-compatible alias
surfaceAreaCylinder = surface_area_cylinder


def volume_cone(radius: Number, height: Number) -> float:
    """Return the volume of a cone: (1/3)·π·r²·h.

    Args:
        radius: The base radius (must be non-negative).
        height: The height (must be non-negative).

    Returns:
        (1/3)·π·r²·h

    Raises:
        InvalidInputError: If either argument is not numeric.
        DomainError: If either dimension is negative.

    Examples:
        >>> round(volume_cone(3, 9), 4)
        84.8230
    """
    _require_non_negative(radius, "radius")
    _require_non_negative(height, "height")
    return (1 / 3) * math.pi * radius ** 2 * height


# Backward-compatible alias
volumeCone = volume_cone


def volume_cuboid(length: Number, width: Number, height: Number) -> Number:
    """Return the volume of a cuboid: l·w·h.

    Args:
        length: The length (must be non-negative).
        width:  The width (must be non-negative).
        height: The height (must be non-negative).

    Returns:
        length·width·height

    Raises:
        InvalidInputError: If any argument is not numeric.
        DomainError: If any dimension is negative.

    Examples:
        >>> volume_cuboid(3, 4, 5)
        60
    """
    _require_non_negative(length, "length")
    _require_non_negative(width, "width")
    _require_non_negative(height, "height")
    return length * width * height


# Backward-compatible alias
volumeCuboid = volume_cuboid


def surface_area_cuboid(length: Number, width: Number, height: Number) -> Number:
    """Return the total surface area of a cuboid: 2·(lw + wh + hl).

    Args:
        length: The length (must be non-negative).
        width:  The width (must be non-negative).
        height: The height (must be non-negative).

    Returns:
        2·(length·width + width·height + height·length)

    Raises:
        InvalidInputError: If any argument is not numeric.
        DomainError: If any dimension is negative.

    Examples:
        >>> surface_area_cuboid(3, 4, 5)
        94
    """
    _require_non_negative(length, "length")
    _require_non_negative(width, "width")
    _require_non_negative(height, "height")
    return 2 * (length * width + width * height + height * length)


# Backward-compatible alias
surfaceAreaCuboid = surface_area_cuboid


# ══════════════════════════════════════════════════════════════════════════════
#  7. NUMBER THEORY
# ══════════════════════════════════════════════════════════════════════════════

def factorial(n: int) -> int:
    """Return n! (n factorial).

    Args:
        n: A non-negative integer.

    Returns:
        n! = n × (n-1) × … × 1, with 0! = 1.

    Raises:
        InvalidInputError: If n is not a non-negative integer.

    Examples:
        >>> factorial(5)
        120
        >>> factorial(0)
        1
    """
    _require_non_negative_int(n, "n")
    return math.factorial(n)


def gcd(a: int, b: int) -> int:
    """Return the Greatest Common Divisor of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        gcd(a, b)

    Raises:
        InvalidInputError: If either argument is not an integer.

    Examples:
        >>> gcd(12, 8)
        4
        >>> gcd(100, 75)
        25
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise InvalidInputError("Both 'a' and 'b' must be integers.")
    return math.gcd(a, b)


def lcm(a: int, b: int) -> int:
    """Return the Least Common Multiple of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        lcm(a, b). Returns 0 if either argument is 0.

    Raises:
        InvalidInputError: If either argument is not an integer.

    Examples:
        >>> lcm(4, 6)
        12
        >>> lcm(0, 5)
        0
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise InvalidInputError("Both 'a' and 'b' must be integers.")
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // math.gcd(a, b)


def is_prime(n: int) -> bool:
    """Determine whether n is a prime number.

    Uses trial division up to √n, which is efficient for moderate values.

    Args:
        n: The integer to test.

    Returns:
        True if n is prime, False otherwise.

    Raises:
        InvalidInputError: If n is not an integer.

    Examples:
        >>> is_prime(7)
        True
        >>> is_prime(1)
        False
        >>> is_prime(2)
        True
    """
    if not isinstance(n, int):
        raise InvalidInputError("'n' must be an integer.")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


# Backward-compatible alias
isPrime = is_prime


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed).

    Uses an iterative O(n) approach with O(1) space.

    Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, …

    Args:
        n: The (zero-based) position in the Fibonacci sequence.

    Returns:
        The nth Fibonacci number.

    Raises:
        InvalidInputError: If n is not a non-negative integer.

    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(7)
        13
        >>> fibonacci(10)
        55
    """
    _require_non_negative_int(n, "n")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def is_perfect(n: int) -> bool:
    """Determine whether n is a perfect number.

    A perfect number equals the sum of its proper divisors (excluding itself).
    Examples: 6 (1+2+3), 28 (1+2+4+7+14).

    Args:
        n: A positive integer.

    Returns:
        True if n is perfect, False otherwise.

    Raises:
        InvalidInputError: If n is not an integer.
        DomainError: If n < 1.

    Examples:
        >>> is_perfect(6)
        True
        >>> is_perfect(28)
        True
        >>> is_perfect(10)
        False
    """
    if not isinstance(n, int):
        raise InvalidInputError("'n' must be an integer.")
    if n < 1:
        raise DomainError("'n' must be a positive integer (>= 1).")
    return sum(i for i in range(1, n) if n % i == 0) == n


# Backward-compatible alias
isPerfect = is_perfect


# ══════════════════════════════════════════════════════════════════════════════
#  8. STATISTICS
# ══════════════════════════════════════════════════════════════════════════════

def mean(data: Sequence[Number]) -> float:
    """Return the arithmetic mean (average) of a sequence of numbers.

    Args:
        data: A non-empty sequence of numeric values.

    Returns:
        sum(data) / len(data)

    Raises:
        EmptyDataError: If data is empty.
        InvalidInputError: If data contains non-numeric values.

    Examples:
        >>> mean([1, 2, 3, 4, 5])
        3.0
        >>> mean([10, 20])
        15.0
    """
    _require_non_empty(data, "data")
    for i, val in enumerate(data):
        _require_number(val, f"data[{i}]")
    return statistics.mean(data)


def median(data: Sequence[Number]) -> float:
    """Return the median of a sequence of numbers.

    For an even-length sequence the average of the two middle values is used.

    Args:
        data: A non-empty sequence of numeric values.

    Returns:
        The median value.

    Raises:
        EmptyDataError: If data is empty.
        InvalidInputError: If data contains non-numeric values.

    Examples:
        >>> median([1, 3, 5])
        3
        >>> median([1, 2, 3, 4])
        2.5
    """
    _require_non_empty(data, "data")
    for i, val in enumerate(data):
        _require_number(val, f"data[{i}]")
    return statistics.median(data)


def mode(data: Sequence[Number]) -> Number:
    """Return the mode (most frequent value) of a sequence of numbers.

    Args:
        data: A non-empty sequence of numeric values.

    Returns:
        The most frequently occurring value. If multiple values share the
        highest frequency the first one encountered is returned.

    Raises:
        EmptyDataError: If data is empty.
        InvalidInputError: If data contains non-numeric values.

    Examples:
        >>> mode([1, 2, 2, 3])
        2
    """
    _require_non_empty(data, "data")
    for i, val in enumerate(data):
        _require_number(val, f"data[{i}]")
    frequency: dict[Number, int] = {}
    for val in data:
        frequency[val] = frequency.get(val, 0) + 1
    return max(frequency, key=frequency.get)  # type: ignore[arg-type]


def variance(data: Sequence[Number], population: bool = True) -> float:
    """Return the variance of a sequence of numbers.

    Args:
        data:       A non-empty sequence of numeric values.
        population: If True (default), compute population variance (σ²).
                    If False, compute sample variance (s²) with Bessel's
                    correction (divides by n-1).

    Returns:
        The variance.

    Raises:
        EmptyDataError: If data is empty.
        InvalidInputError: If data contains non-numeric values or if
                           sample variance is requested for a single element.

    Examples:
        >>> variance([2, 4, 4, 4, 5, 5, 7, 9])
        4.0
        >>> round(variance([2, 4, 4, 4, 5, 5, 7, 9], population=False), 4)
        4.5714
    """
    _require_non_empty(data, "data")
    for i, val in enumerate(data):
        _require_number(val, f"data[{i}]")
    if not population and len(data) < 2:
        raise InvalidInputError(
            "Sample variance requires at least 2 data points."
        )
    return statistics.pvariance(data) if population else statistics.variance(data)


def standard_deviation(data: Sequence[Number], population: bool = True) -> float:
    """Return the standard deviation of a sequence of numbers.

    Args:
        data:       A non-empty sequence of numeric values.
        population: If True (default), compute population std dev (σ).
                    If False, compute sample std dev (s).

    Returns:
        The standard deviation.

    Raises:
        EmptyDataError: If data is empty.
        InvalidInputError: If data contains non-numeric values.

    Examples:
        >>> standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        2.0
    """
    return math.sqrt(variance(data, population=population))


# Backward-compatible aliases
standardDeviation = standard_deviation


# ══════════════════════════════════════════════════════════════════════════════
#  9. UNIT CONVERSIONS
# ══════════════════════════════════════════════════════════════════════════════

def celsius_to_fahrenheit(celsius: Number) -> float:
    """Convert a temperature from Celsius to Fahrenheit.

    Formula: F = (C × 9/5) + 32

    Args:
        celsius: Temperature in degrees Celsius.

    Returns:
        Equivalent temperature in degrees Fahrenheit.

    Raises:
        InvalidInputError: If celsius is not numeric.

    Examples:
        >>> celsius_to_fahrenheit(0)
        32.0
        >>> celsius_to_fahrenheit(100)
        212.0
    """
    _require_number(celsius, "celsius")
    return celsius * 9 / 5 + 32


# Backward-compatible alias
celsiusToFahrenheit = celsius_to_fahrenheit


def fahrenheit_to_celsius(fahrenheit: Number) -> float:
    """Convert a temperature from Fahrenheit to Celsius.

    Formula: C = (F − 32) × 5/9

    Args:
        fahrenheit: Temperature in degrees Fahrenheit.

    Returns:
        Equivalent temperature in degrees Celsius.

    Raises:
        InvalidInputError: If fahrenheit is not numeric.

    Examples:
        >>> fahrenheit_to_celsius(32)
        0.0
        >>> fahrenheit_to_celsius(212)
        100.0
    """
    _require_number(fahrenheit, "fahrenheit")
    return (fahrenheit - 32) * 5 / 9


# Backward-compatible alias
fahrenheitToCelsius = fahrenheit_to_celsius


_KM_PER_MILE: float = 1.609_344  # exact by international agreement (1959)


def km_to_miles(km: Number) -> float:
    """Convert kilometres to miles.

    Args:
        km: Distance in kilometres (must be non-negative).

    Returns:
        Equivalent distance in miles.

    Raises:
        InvalidInputError: If km is not numeric.
        DomainError: If km is negative.

    Examples:
        >>> round(km_to_miles(1), 6)
        0.621371
    """
    _require_non_negative(km, "km")
    return km / _KM_PER_MILE


# Backward-compatible alias
kmToMiles = km_to_miles


def miles_to_km(miles: Number) -> float:
    """Convert miles to kilometres.

    Args:
        miles: Distance in miles (must be non-negative).

    Returns:
        Equivalent distance in kilometres.

    Raises:
        InvalidInputError: If miles is not numeric.
        DomainError: If miles is negative.

    Examples:
        >>> round(miles_to_km(1), 5)
        1.60934
    """
    _require_non_negative(miles, "miles")
    return miles * _KM_PER_MILE


# Backward-compatible alias
milesToKm = miles_to_km


def degrees_to_radians(degrees: Number) -> float:
    """Convert an angle from degrees to radians.

    Args:
        degrees: Angle in degrees.

    Returns:
        Equivalent angle in radians.

    Raises:
        InvalidInputError: If degrees is not numeric.

    Examples:
        >>> import math
        >>> degrees_to_radians(180) == math.pi
        True
    """
    _require_number(degrees, "degrees")
    return math.radians(degrees)


# Backward-compatible alias
degreesToRadians = degrees_to_radians


def radians_to_degrees(radians: Number) -> float:
    """Convert an angle from radians to degrees.

    Args:
        radians: Angle in radians.

    Returns:
        Equivalent angle in degrees.

    Raises:
        InvalidInputError: If radians is not numeric.

    Examples:
        >>> import math
        >>> radians_to_degrees(math.pi)
        180.0
    """
    _require_number(radians, "radians")
    return math.degrees(radians)


# Backward-compatible alias
radiansToDegrees = radians_to_degrees


# ══════════════════════════════════════════════════════════════════════════════
#  MODULE METADATA
# ══════════════════════════════════════════════════════════════════════════════

__version__ = "2.0.0"
__author__  = "Abhinav Bhartari"
__license__ = "MIT"
__all__ = [
    # Exceptions
    "MathFunctionError", "DivisionByZeroError", "NegativeRootError",
    "DomainError", "InvalidInputError", "EmptyDataError",
    # Arithmetic
    "add", "subtract", "multiply", "divide", "modulus", "absolute",
    # Powers & roots
    "square", "cube", "power", "square_root", "nth_root",
    # Logarithms
    "log", "log10", "log2",
    # Trigonometry
    "sine", "cosine", "tangent",
    "inverse_sine", "inverse_cosine", "inverse_tangent",
    "hypotenuse_length",
    # 2D Geometry
    "circle_area", "circle_circumference", "diameter",
    "area_square", "perimeter_square",
    "area_rectangle", "perimeter_rectangle",
    "area_triangle", "perimeter_triangle",
    "area_parallelogram", "perimeter_parallelogram",
    # 3D Geometry
    "volume_sphere", "surface_area_sphere",
    "volume_cylinder", "surface_area_cylinder",
    "volume_cone",
    "volume_cuboid", "surface_area_cuboid",
    # Number Theory
    "factorial", "gcd", "lcm", "is_prime", "fibonacci", "is_perfect",
    # Statistics
    "mean", "median", "mode", "variance", "standard_deviation",
    # Unit Conversions
    "celsius_to_fahrenheit", "fahrenheit_to_celsius",
    "km_to_miles", "miles_to_km",
    "degrees_to_radians", "radians_to_degrees",
]