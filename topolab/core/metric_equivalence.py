"""The l1 and l-infinity metrics on R^n (Chapter 2, Exercise 15.5).

The vector calculator checks concrete inputs. The theorem object records the
dimension-independent inequalities and their consequences for balls,
topologies, and convergent sequences.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from math import isfinite
from numbers import Real


def _validated_vectors(first: Sequence[Real], second: Sequence[Real]) -> tuple[tuple[float, ...], tuple[float, ...]]:
    x = tuple(first)
    y = tuple(second)
    if not x or len(x) != len(y):
        raise ValueError("Vectors must have the same positive dimension.")
    for vector in (x, y):
        if any(
            not isinstance(value, Real)
            or isinstance(value, bool)
            or not isfinite(float(value))
            for value in vector
        ):
            raise ValueError("Vector coordinates must be finite real numbers.")
    return tuple(float(value) for value in x), tuple(float(value) for value in y)


def d1_distance(first: Sequence[Real], second: Sequence[Real]) -> float:
    """Compute d1(x,y)=Σ|xi−yi| on R^n."""
    x, y = _validated_vectors(first, second)
    return sum(abs(a - b) for a, b in zip(x, y))


def dinf_distance(first: Sequence[Real], second: Sequence[Real]) -> float:
    """Compute d∞(x,y)=max_i|xi−yi| on R^n."""
    x, y = _validated_vectors(first, second)
    return max(abs(a - b) for a, b in zip(x, y))


@dataclass(frozen=True)
class NormInequalityCheck:
    dimension: int
    d1: float
    dinf: float
    lower_bound_holds: bool
    upper_bound_holds: bool


def check_l1_linf_inequalities(
    first: Sequence[Real],
    second: Sequence[Real],
) -> NormInequalityCheck:
    """Check d∞(x,y) ≤ d1(x,y) ≤ n d∞(x,y) for concrete vectors."""
    x, y = _validated_vectors(first, second)
    dimension = len(x)
    d1 = sum(abs(a - b) for a, b in zip(x, y))
    dinf = max(abs(a - b) for a, b in zip(x, y))
    return NormInequalityCheck(
        dimension, d1, dinf,
        dinf <= d1,
        d1 <= dimension * dinf,
    )


@dataclass(frozen=True)
class MetricBallInclusion:
    dimension: int
    outer_radius: float
    inner_linf_radius: float
    statement: str


def l1_linf_ball_inclusion(
    dimension: int,
    radius: Real,
) -> MetricBallInclusion:
    """Return radii for B∞(x,r/n) ⊆ B1(x,r) ⊆ B∞(x,r)."""
    if not isinstance(dimension, int) or isinstance(dimension, bool) or dimension < 1:
        raise ValueError("Dimension must be a positive integer.")
    if not isinstance(radius, Real) or isinstance(radius, bool):
        raise ValueError("Radius must be a positive real number.")
    if not isfinite(float(radius)) or radius <= 0:
        raise ValueError("Radius must be a positive finite real number.")
    value = float(radius)
    return MetricBallInclusion(
        dimension, value, value / dimension,
        f"B∞(x, {value}/{dimension}) ⊆ B1(x, {value}) ⊆ B∞(x, {value})",
    )


@dataclass(frozen=True)
class MetricEquivalenceTheorem:
    dimension: int
    lower_inequality: str
    upper_inequality: str
    ball_inclusion: str
    same_topology: bool
    same_convergent_sequences: bool
    proof_steps: tuple[str, ...]


def l1_linf_metric_equivalence(dimension: int) -> MetricEquivalenceTheorem:
    """Return the symbolic theorem for the two standard metrics on R^n.

    This is a general proof object, not a numerical test over a finite sample.
    """
    if not isinstance(dimension, int) or isinstance(dimension, bool) or dimension < 1:
        raise ValueError("Dimension must be a positive integer.")
    return MetricEquivalenceTheorem(
        dimension,
        "d∞(x,y) ≤ d1(x,y)",
        f"d1(x,y) ≤ {dimension}·d∞(x,y)",
        f"B∞(x,r/{dimension}) ⊆ B1(x,r) ⊆ B∞(x,r) for every r>0",
        True,
        True,
        (
            "For each coordinate i, |xi−yi| is at most the sum of all coordinate differences; taking the maximum gives d∞(x,y)≤d1(x,y).",
            "Each of the n coordinate differences is at most their maximum; adding them gives d1(x,y)≤n·d∞(x,y).",
            "If d∞(x,y)<r/n, then d1(x,y)≤n·d∞(x,y)<r, so B∞(x,r/n)⊆B1(x,r).",
            "If d1(x,y)<r, then d∞(x,y)≤d1(x,y)<r, so B1(x,r)⊆B∞(x,r).",
            "The two ball inclusions show that each metric generates the same open sets as the other; hence the induced topologies coincide.",
            "For a sequence, d∞≤d1 makes d1-convergence imply d∞-convergence, while d1≤n·d∞ makes d∞-convergence imply d1-convergence.",
        ),
    )


__all__ = [
    "MetricBallInclusion", "MetricEquivalenceTheorem", "NormInequalityCheck",
    "check_l1_linf_inequalities", "d1_distance", "dinf_distance",
    "l1_linf_ball_inclusion", "l1_linf_metric_equivalence",
]
