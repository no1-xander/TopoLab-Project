"""Finite verification laboratory for Chapter 1 set-algebra laws.

Each check compares the two sides of a course identity on an explicitly
supplied finite universe. The returned set differences are counterexample
witnesses for that particular instance; they are not a proof over arbitrary
sets.
"""
from __future__ import annotations

from collections.abc import Hashable, Iterable
from dataclasses import dataclass
from typing import TypeVar

from .sets import complement, intersection, union

T = TypeVar("T", bound=Hashable)


@dataclass(frozen=True)
class SetLawCheck:
    """A reproducible finite check with exact witness sets."""

    law: str
    formula: str
    left: frozenset
    right: frozenset
    holds: bool
    left_only: frozenset
    right_only: frozenset
    explanation: str


_LAWS = {
    "union_empty": ("A ∪ ∅ = A", "Union with the empty set changes nothing."),
    "intersection_empty": ("A ∩ ∅ = ∅", "No element can belong to both A and the empty set."),
    "union_universe": ("A ∪ E = E", "Every element of A already belongs to the ambient universe E."),
    "intersection_universe": ("A ∩ E = A", "Intersecting with the ambient universe keeps exactly A."),
    "idempotent_union": ("A ∪ A = A", "Repeating the same membership condition does not add elements."),
    "idempotent_intersection": ("A ∩ A = A", "An element belongs to A and A exactly when it belongs to A."),
    "associative_union": ("(A ∪ B) ∪ C = A ∪ (B ∪ C)", "Membership means belonging to at least one of A, B, C, independent of grouping."),
    "associative_intersection": ("(A ∩ B) ∩ C = A ∩ (B ∩ C)", "Membership means belonging to all of A, B, C, independent of grouping."),
    "distributive_intersection_union": ("A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)", "x ∈ A and (x ∈ B or x ∈ C) is equivalent to (x ∈ A and x ∈ B) or (x ∈ A and x ∈ C)."),
    "distributive_union_intersection": ("A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)", "x ∈ A or (x ∈ B and x ∈ C) is equivalent to (x ∈ A or x ∈ B) and (x ∈ A or x ∈ C)."),
    "complement_empty": ("∅ᶜ = E", "Every element of E is outside the empty set."),
    "complement_universe": ("Eᶜ = ∅", "No element of E lies outside E."),
    "double_complement": ("(Aᶜ)ᶜ = A", "Taking the complement twice restores membership in A."),
    "complement_intersection": ("A ∩ Aᶜ = ∅", "No element can both belong and not belong to A."),
    "complement_union": ("A ∪ Aᶜ = E", "Every element of E either belongs to A or does not belong to A."),
    "de_morgan_union": ("(A ∪ B)ᶜ = Aᶜ ∩ Bᶜ", "Not (A or B) is equivalent to (not A) and (not B)."),
    "de_morgan_intersection": ("(A ∩ B)ᶜ = Aᶜ ∪ Bᶜ", "Not (A and B) is equivalent to (not A) or (not B)."),
}

def available_set_laws() -> tuple[str, ...]:
    """Return the stable identifiers of all implemented Chapter 1 laws."""
    return tuple(_LAWS)


def check_set_law(
    law: str,
    universe: Iterable[T],
    A: Iterable[T] = (),
    B: Iterable[T] = (),
    C: Iterable[T] = (),
) -> SetLawCheck:
    """Check one Chapter 1 identity on finite subsets of an ambient universe.

    Raises ValueError for unknown laws or inputs that are not subsets of E.
    """
    E, a, b, c = map(frozenset, (universe, A, B, C))
    for label, subset in (("A", a), ("B", b), ("C", c)):
        if not subset.issubset(E):
            raise ValueError(f"{label} must be a subset of the stated universe E.")
    if law not in _LAWS:
        raise ValueError(f"Unknown set law {law!r}. Use available_set_laws().")

    ca, cb = complement(a, E), complement(b, E)
    operations = {
        "union_empty": (union(a, ()), a),
        "intersection_empty": (intersection(a, ()), frozenset()),
        "union_universe": (union(a, E), E),
        "intersection_universe": (intersection(a, E), a),
        "idempotent_union": (union(a, a), a),
        "idempotent_intersection": (intersection(a, a), a),
        "associative_union": (union(union(a, b), c), union(a, union(b, c))),
        "associative_intersection": (intersection(intersection(a, b), c), intersection(a, intersection(b, c))),
        "distributive_intersection_union": (intersection(a, union(b, c)), union(intersection(a, b), intersection(a, c))),
        "distributive_union_intersection": (union(a, intersection(b, c)), intersection(union(a, b), union(a, c))),
        "complement_empty": (complement((), E), E),
        "complement_universe": (complement(E, E), frozenset()),
        "double_complement": (complement(ca, E), a),
        "complement_intersection": (intersection(a, ca), frozenset()),
        "complement_union": (union(a, ca), E),
        "de_morgan_union": (complement(union(a, b), E), intersection(ca, cb)),
        "de_morgan_intersection": (complement(intersection(a, b), E), union(ca, cb)),
    }
    left, right = operations[law]
    formula, explanation = _LAWS[law]
    return SetLawCheck(
        law=law, formula=formula, left=left, right=right,
        holds=left == right, left_only=left - right,
        right_only=right - left, explanation=explanation,
    )


@dataclass(frozen=True)
class DoubleInclusionCheck:
    """The two directions and their exact finite counterexample witnesses."""

    A_subset_B: bool
    B_subset_A: bool
    equal: bool
    A_without_B: frozenset
    B_without_A: frozenset


def check_double_inclusion(A: Iterable[T], B: Iterable[T]) -> DoubleInclusionCheck:
    """Check A=B by separately checking A⊆B and B⊆A."""
    first, second = frozenset(A), frozenset(B)
    first_only, second_only = first - second, second - first
    return DoubleInclusionCheck(
        A_subset_B=not first_only,
        B_subset_A=not second_only,
        equal=not first_only and not second_only,
        A_without_B=first_only,
        B_without_A=second_only,
    )


__all__ = [
    "DoubleInclusionCheck", "SetLawCheck", "available_set_laws",
    "check_double_inclusion", "check_set_law",
]
