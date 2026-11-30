"""Exact/reference support for the number systems recalled in Chapter 1 §1.4.

Natural numbers follow the course convention N={0,1,2,...}. Floating-point
inputs are treated as approximate real numbers: rationality is deliberately
not inferred from their decimal representation.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from typing import Any


@dataclass(frozen=True)
class NumberSystemInfo:
    symbol: str
    name: str
    definition: str
    examples: tuple[str, ...]
    contained_in: tuple[str, ...]


NUMBER_SYSTEMS = (
    NumberSystemInfo("N*", "positive natural numbers", "{1, 2, 3, ...}", ("1", "2", "17"), ("N",)),
    NumberSystemInfo("N", "natural numbers", "{0, 1, 2, 3, ...}", ("0", "1", "8"), ("Z",)),
    NumberSystemInfo("Z", "integers", "{..., -2, -1, 0, 1, 2, ...}", ("-3", "0", "12"), ("Q",)),
    NumberSystemInfo("Q", "rational numbers", "{a/b : a ∈ Z, b ∈ N*}", ("1/2", "-7/3", "4"), ("R",)),
    NumberSystemInfo("R", "real numbers", "the real number line", ("√2", "π", "-0.5"), ("C",)),
    NumberSystemInfo("C", "complex numbers", "{a + ib : a,b ∈ R, i²=-1}", ("2+i", "-3i", "5"), ()),
)

_NUMBER_ORDER = ("N*", "N", "Z", "Q", "R", "C")


@dataclass(frozen=True)
class NumberClassification:
    value: Any
    memberships: tuple[str, ...]
    note: str


def number_system_reference() -> tuple[NumberSystemInfo, ...]:
    """Return the course-aligned number-system reference in inclusion order."""
    return NUMBER_SYSTEMS


def classify_number(value: int | Fraction | float | complex) -> NumberClassification:
    """Classify a supported numeric value in the course's nested number sets.

    Integers and Fractions are exact. Finite floats are approximate real input;
    only integral floats are safely classified as integers. A complex value
    with zero imaginary part is treated as its real component.
    """
    if isinstance(value, bool):
        raise TypeError("Boolean values are not accepted as mathematical numbers here.")
    note = "Exact classification."
    if isinstance(value, int):
        real_value: int | Fraction | float = value
    elif isinstance(value, Fraction):
        real_value = value
    elif isinstance(value, float):
        if not isfinite(value):
            raise ValueError("Only finite real values can be classified.")
        real_value = value
        note = "Floating-point input is approximate; rationality is not inferred."
    elif isinstance(value, complex):
        if not isfinite(value.real) or not isfinite(value.imag):
            raise ValueError("Only finite complex values can be classified.")
        if value.imag != 0:
            return NumberClassification(value, ("C",), "Non-real complex value.")
        real_value = value.real
        note = "Zero-imaginary complex input is classified by its real component; rationality is not inferred for non-integral floats."
    else:
        raise TypeError("Use int, fractions.Fraction, float, or complex.")

    memberships = []
    is_integer = isinstance(real_value, int) or (
        isinstance(real_value, Fraction) and real_value.denominator == 1
    ) or (isinstance(real_value, float) and real_value.is_integer())
    if is_integer:
        integer_value = int(real_value)
        if integer_value >= 0:
            memberships.append("N")
        if integer_value > 0:
            memberships.append("N*")
        memberships.append("Z")
        if isinstance(real_value, (int, Fraction)):
            memberships.append("Q")
        memberships.extend(("R", "C"))
    elif isinstance(real_value, Fraction):
        memberships.extend(("Q", "R", "C"))
    else:
        memberships.extend(("R", "C"))
    ordered = tuple(symbol for symbol in _NUMBER_ORDER if symbol in memberships)
    return NumberClassification(value, ordered, note)


__all__ = [
    "NUMBER_SYSTEMS", "NumberClassification", "NumberSystemInfo",
    "classify_number", "number_system_reference",
]
