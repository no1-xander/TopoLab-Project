"""Exact endpoint-aware interval tools for the Chapter 1 real-function examples.

This module models intervals and piecewise-affine functions on R. It is not a
general symbolic algebra system: slopes, intercepts and finite endpoints are
real numbers, and interval images/preimages are computed branch by branch.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Iterable


@dataclass(frozen=True)
class Interval:
    """A nonempty interval; None denotes the corresponding infinite endpoint."""

    lower: float | None
    upper: float | None
    lower_closed: bool = False
    upper_closed: bool = False

    def __post_init__(self) -> None:
        if self.lower is not None and not isfinite(self.lower):
            raise ValueError("Use None, not ±infinity, for an infinite endpoint.")
        if self.upper is not None and not isfinite(self.upper):
            raise ValueError("Use None, not ±infinity, for an infinite endpoint.")
        if self.lower is None and self.lower_closed:
            raise ValueError("An infinite lower endpoint cannot be included.")
        if self.upper is None and self.upper_closed:
            raise ValueError("An infinite upper endpoint cannot be included.")
        if self.lower is not None and self.upper is not None:
            if self.lower > self.upper:
                raise ValueError("The lower endpoint cannot exceed the upper endpoint.")
            if self.lower == self.upper and not (
                self.lower_closed and self.upper_closed
            ):
                raise ValueError("A singleton interval must include its endpoint.")

    def contains(self, value: float) -> bool:
        if self.lower is not None:
            if value < self.lower or (value == self.lower and not self.lower_closed):
                return False
        if self.upper is not None:
            if value > self.upper or (value == self.upper and not self.upper_closed):
                return False
        return True

    def intersect(self, other: "Interval") -> "Interval | None":
        """Return the intersection, or None when the intersection is empty."""
        if self.lower is None:
            lower, lower_closed = other.lower, other.lower_closed
        elif other.lower is None:
            lower, lower_closed = self.lower, self.lower_closed
        elif self.lower > other.lower:
            lower, lower_closed = self.lower, self.lower_closed
        elif other.lower > self.lower:
            lower, lower_closed = other.lower, other.lower_closed
        else:
            lower, lower_closed = self.lower, self.lower_closed and other.lower_closed

        if self.upper is None:
            upper, upper_closed = other.upper, other.upper_closed
        elif other.upper is None:
            upper, upper_closed = self.upper, self.upper_closed
        elif self.upper < other.upper:
            upper, upper_closed = self.upper, self.upper_closed
        elif other.upper < self.upper:
            upper, upper_closed = other.upper, other.upper_closed
        else:
            upper, upper_closed = self.upper, self.upper_closed and other.upper_closed

        if lower is not None and upper is not None:
            if lower > upper:
                return None
            if lower == upper and not (lower_closed and upper_closed):
                return None
        return Interval(lower, upper, lower_closed, upper_closed)

    def notation(self) -> str:
        left = "[" if self.lower_closed else "("
        right = "]" if self.upper_closed else ")"
        lower = "-∞" if self.lower is None else _number(self.lower)
        upper = "+∞" if self.upper is None else _number(self.upper)
        return f"{left}{lower}, {upper}{right}"


def _number(value: float) -> str:
    return str(int(value)) if float(value).is_integer() else str(value)


def affine_image(interval: Interval, slope: float, intercept: float) -> Interval:
    """Compute {slope*x + intercept : x in interval}."""
    if not isfinite(slope) or not isfinite(intercept):
        raise ValueError("Affine slope and intercept must be finite real numbers.")
    if slope == 0:
        return Interval(intercept, intercept, True, True)
    if slope > 0:
        lower = None if interval.lower is None else slope * interval.lower + intercept
        upper = None if interval.upper is None else slope * interval.upper + intercept
        return Interval(lower, upper, interval.lower_closed, interval.upper_closed)
    lower = None if interval.upper is None else slope * interval.upper + intercept
    upper = None if interval.lower is None else slope * interval.lower + intercept
    return Interval(lower, upper, interval.upper_closed, interval.lower_closed)


def affine_preimage(
    target: Interval, slope: float, intercept: float, domain: Interval
) -> Interval | None:
    """Solve slope*x + intercept ∈ target, restricting x to domain."""
    if not isfinite(slope) or not isfinite(intercept):
        raise ValueError("Affine slope and intercept must be finite real numbers.")
    if slope == 0:
        return domain if target.contains(intercept) else None
    pulled_back = affine_image(target, 1 / slope, -intercept / slope)
    return domain.intersect(pulled_back)


@dataclass(frozen=True)
class AffineBranch:
    domain: Interval
    slope: float
    intercept: float

    def __post_init__(self) -> None:
        if not isfinite(self.slope) or not isfinite(self.intercept):
            raise ValueError("Branch slope and intercept must be finite real numbers.")


@dataclass(frozen=True)
class PiecewiseAffineFunction:
    """A piecewise-affine rule whose branch domains are pairwise disjoint."""

    branches: tuple[AffineBranch, ...]

    def __init__(self, branches: Iterable[AffineBranch]):
        selected = tuple(branches)
        if not selected:
            raise ValueError("At least one branch is required.")
        for index, first in enumerate(selected):
            for second in selected[index + 1:]:
                if first.domain.intersect(second.domain) is not None:
                    raise ValueError("Piecewise branch domains must be pairwise disjoint.")
        object.__setattr__(self, "branches", selected)

    def evaluate(self, value: float) -> float:
        matches = [
            branch for branch in self.branches if branch.domain.contains(value)
        ]
        if len(matches) != 1:
            raise ValueError("The input must belong to exactly one branch domain.")
        branch = matches[0]
        return branch.slope * value + branch.intercept

    def image_of_interval(self, source: Interval) -> tuple[Interval, ...]:
        """Return the branchwise image components of a source interval."""
        results = []
        for branch in self.branches:
            piece = source.intersect(branch.domain)
            if piece is not None:
                results.append(affine_image(piece, branch.slope, branch.intercept))
        return tuple(results)

    def preimage_of_interval(self, target: Interval) -> tuple[Interval, ...]:
        """Solve the target condition separately on every branch."""
        results = []
        for branch in self.branches:
            piece = affine_preimage(
                target, branch.slope, branch.intercept, branch.domain
            )
            if piece is not None:
                results.append(piece)
        return tuple(results)


def chapter_one_piecewise_example() -> PiecewiseAffineFunction:
    """Return h(x)=x+2 for x<0 and h(x)=3x−1 for x≥0 from §1.18."""
    return PiecewiseAffineFunction((
        AffineBranch(Interval(None, 0, False, False), 1, 2),
        AffineBranch(Interval(0, None, True, False), 3, -1),
    ))


__all__ = [
    "AffineBranch", "Interval", "PiecewiseAffineFunction",
    "affine_image", "affine_preimage", "chapter_one_piecewise_example",
]
