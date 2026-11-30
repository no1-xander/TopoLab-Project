"""The d₁ and d∞ metric equivalence on Rⁿ (Chapter 2 Exercise 15.5)."""
from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from math import isfinite
from numbers import Real


@dataclass(frozen=True)
class NormInequalityCheck:
    dimension: int
    d1: float
    d_infinity: float
    lower_bound_holds: bool
    upper_bound_holds: bool


def d1_d_infinity_distances(
    first: Iterable[Real], second: Iterable[Real]
) -> NormInequalityCheck:
    """Compute d∞≤d₁≤n d∞ for two vectors in the same Rⁿ."""
    x, y = tuple(first), tuple(second)
    if not x or len(x) != len(y):
        raise ValueError("Vectors must have the same positive dimension.")
    for value in x + y:
        if (
            not isinstance(value, Real)
            or isinstance(value, bool)
            or not isfinite(float(value))
        ):
            raise ValueError("Vector coordinates must be finite real numbers.")
    differences = tuple(abs(float(a) - float(b)) for a, b in zip(x, y))
    d1 = sum(differences)
    d_infinity = max(differences)
    n = len(differences)
    return NormInequalityCheck(
        n, d1, d_infinity,
        d_infinity <= d1,
        d1 <= n * d_infinity,
    )


@dataclass(frozen=True)
class MetricEquivalenceProof:
    dimension: int
    inequalities: tuple[str, str]
    ball_inclusions: tuple[str, str]
    sequence_convergence_equivalence: str
    steps: tuple[str, ...]


def d1_d_infinity_equivalence_proof(dimension: int) -> MetricEquivalenceProof:
    """Return the course proof that d₁ and d∞ induce the same topology."""
    if not isinstance(dimension, int) or isinstance(dimension, bool) or dimension < 1:
        raise ValueError("The dimension n must be a positive integer.")
    return MetricEquivalenceProof(
        dimension,
        ("d∞(x,y) ≤ d₁(x,y)", f"d₁(x,y) ≤ {dimension}·d∞(x,y)"),
        (
            "B_d₁(x, ε) ⊆ B_d∞(x, ε)",
            f"B_d∞(x, ε/{dimension}) ⊆ B_d₁(x, ε)",
        ),
        "A sequence converges in d₁ exactly when it converges in d∞.",
        (
            "For each coordinate i, |xᵢ−yᵢ| is at most the sum of all coordinate differences; taking the maximum gives d∞≤d₁.",
            "Every coordinate difference is at most d∞, and there are n coordinates; summing gives d₁≤n·d∞.",
            "If d₁(x,y)<ε, then d∞(x,y)≤d₁(x,y)<ε, giving the first ball inclusion.",
            "If d∞(x,y)<ε/n, then d₁(x,y)≤n·d∞(x,y)<ε, giving the second ball inclusion.",
            "The two ball inclusions show that each metric topology is contained in the other.",
            "The same inequalities, applied to distances from a sequence term to its proposed limit, give equivalent convergence.",
        ),
    )


__all__ = [
    "MetricEquivalenceProof", "NormInequalityCheck",
    "d1_d_infinity_distances", "d1_d_infinity_equivalence_proof",
]
