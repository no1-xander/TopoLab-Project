"""Finite verifiers for Chapter 1 image, preimage and composition laws."""
from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import TypeVar

from .sets import compose, image, intersection_all, is_injective, is_surjective, preimage, union_all

X = TypeVar("X", bound=Hashable)
Y = TypeVar("Y", bound=Hashable)
Z = TypeVar("Z", bound=Hashable)


@dataclass(frozen=True)
class MapLawCheck:
    law: str
    formula: str
    left: frozenset
    right: frozenset
    relation: str
    holds: bool
    left_only: frozenset
    right_only: frozenset
    explanation: str


_MAP_LAWS = {
    "image_union": ("f(A₁ ∪ A₂) = f(A₁) ∪ f(A₂)", "Images preserve unions exactly."),
    "image_intersection": ("f(A₁ ∩ A₂) ⊆ f(A₁) ∩ f(A₂)", "An element coming from the intersection comes from each set; the reverse inclusion can fail when f is not injective."),
    "preimage_union": ("f⁻¹(B₁ ∪ B₂) = f⁻¹(B₁) ∪ f⁻¹(B₂)", "A point maps into a union exactly when it maps into at least one member."),
    "preimage_intersection": ("f⁻¹(B₁ ∩ B₂) = f⁻¹(B₁) ∩ f⁻¹(B₂)", "A point maps into an intersection exactly when its image belongs to every set."),
    "preimage_difference": ("f⁻¹(B₁ \\ B₂) = f⁻¹(B₁) \\ f⁻¹(B₂)", "A point maps into B₁ but not B₂ exactly when it belongs to the corresponding difference of preimages."),
    "image_family_union": ("f(⋃ᵢ Aᵢ) = ⋃ᵢ f(Aᵢ)", "The image of a union of a finite family is the union of its images."),
    "image_family_intersection": ("f(⋂ᵢ Aᵢ) ⊆ ⋂ᵢ f(Aᵢ)", "A point in the image of the intersection has one preimage in every Aᵢ; equality need not hold."),
    "preimage_family_union": ("f⁻¹(⋃ᵢ Bᵢ) = ⋃ᵢ f⁻¹(Bᵢ)", "Preimages preserve arbitrary unions."),
    "preimage_family_intersection": ("f⁻¹(⋂ᵢ Bᵢ) = ⋂ᵢ f⁻¹(Bᵢ)", "Preimages preserve arbitrary intersections."),
    "image_preimage_inclusion": ("f(f⁻¹(B)) ⊆ B", "Every value reached from a point mapping into B belongs to B."),
    "subset_preimage_image": ("A ⊆ f⁻¹(f(A))", "Every point of A maps into the image of A."),
}


def available_map_laws() -> tuple[str, ...]:
    return tuple(_MAP_LAWS)


def _subset(value: Iterable, universe: frozenset, label: str) -> frozenset:
    selected = frozenset(value)
    if not selected.issubset(universe):
        raise ValueError(f"{label} must be a subset of its stated ambient set.")
    return selected


def _report(law: str, left: frozenset, right: frozenset, relation: str, explanation: str) -> MapLawCheck:
    formula, _ = _MAP_LAWS[law]
    holds = left == right if relation == "=" else left.issubset(right)
    return MapLawCheck(
        law, formula, left, right, relation, holds,
        left - right, right - left, explanation,
    )


def check_map_law(
    law: str,
    mapping: Mapping[X, Y],
    domain: Iterable[X],
    codomain: Iterable[Y],
    A: Iterable[X] = (),
    B: Iterable[X] = (),
    C: Iterable[Y] = (),
    D: Iterable[Y] = (),
    family_A: Sequence[Iterable[X]] | None = None,
    family_B: Sequence[Iterable[Y]] | None = None,
) -> MapLawCheck:
    """Check a Chapter 1 image/preimage law for a finite, total map X → Y."""
    Xset, Yset = frozenset(domain), frozenset(codomain)
    if frozenset(mapping) != Xset:
        raise ValueError("The mapping must be defined on exactly the stated domain X.")
    if not frozenset(mapping.values()).issubset(Yset):
        raise ValueError("Every map value must belong to the stated codomain Y.")
    a = _subset(A, Xset, "A")
    b = _subset(B, Xset, "B")
    c = _subset(C, Yset, "C")
    d = _subset(D, Yset, "D")
    explanation = _MAP_LAWS[law][1] if law in _MAP_LAWS else ""
    if law not in _MAP_LAWS:
        raise ValueError(f"Unknown map law {law!r}. Use available_map_laws().")

    if law in {"image_union", "image_intersection"}:
        left = image(mapping, a | b if law == "image_union" else a & b)
        right = image(mapping, a, ) | image(mapping, b) if law == "image_union" else image(mapping, a) & image(mapping, b)
        relation = "=" if law == "image_union" else "⊆"
    elif law in {"preimage_union", "preimage_intersection", "preimage_difference"}:
        left_target = c | d if law == "preimage_union" else c & d if law == "preimage_intersection" else c - d
        left = preimage(mapping, left_target)
        right = preimage(mapping, c) | preimage(mapping, d) if law == "preimage_union" else preimage(mapping, c) & preimage(mapping, d) if law == "preimage_intersection" else preimage(mapping, c) - preimage(mapping, d)
        relation = "="
    elif law in {"image_family_union", "image_family_intersection"}:
        family = tuple(_subset(item, Xset, "Each member of family_A") for item in (family_A or ()))
        left_domain = union_all(family) if law == "image_family_union" else intersection_all(family, Xset)
        left = image(mapping, left_domain)
        right = union_all(image(mapping, item) for item in family) if law == "image_family_union" else intersection_all((image(mapping, item) for item in family), Yset)
        relation = "=" if law == "image_family_union" else "⊆"
    elif law in {"preimage_family_union", "preimage_family_intersection"}:
        family = tuple(_subset(item, Yset, "Each member of family_B") for item in (family_B or ()))
        target = union_all(family) if law == "preimage_family_union" else intersection_all(family, Yset)
        left = preimage(mapping, target)
        right = union_all(preimage(mapping, item) for item in family) if law == "preimage_family_union" else intersection_all((preimage(mapping, item) for item in family), Xset)
        relation = "="
    elif law == "image_preimage_inclusion":
        left, right, relation = image(mapping, preimage(mapping, c)), c, "⊆"
    else:  # subset_preimage_image
        left, right, relation = a, preimage(mapping, image(mapping, a)), "⊆"
    return _report(law, left, right, relation, explanation)


@dataclass(frozen=True)
class CompositionLawCheck:
    law: str
    formula: str
    holds: bool
    antecedent: bool
    conclusion: bool
    composed_map: dict
    explanation: str


def check_composition_law(
    law: str,
    first: Mapping[X, Y],
    second: Mapping[Y, Z],
    domain: Iterable[X],
    middle: Iterable[Y],
    codomain: Iterable[Z],
) -> CompositionLawCheck:
    """Check one injectivity/surjectivity implication from Chapter 1 §1.17."""
    Xset, Yset, Zset = frozenset(domain), frozenset(middle), frozenset(codomain)
    if frozenset(first) != Xset or not frozenset(first.values()).issubset(Yset):
        raise ValueError("The first map must be a total map from X into Y.")
    if frozenset(second) != Yset or not frozenset(second.values()).issubset(Zset):
        raise ValueError("The second map must be a total map from Y into Z.")
    composite = compose(first, second)
    properties = {
        "injective_composition": ("f and g injective ⇒ g∘f injective", is_injective(first) and is_injective(second), is_injective(composite), "The composition of two injective maps is injective."),
        "surjective_composition": ("f and g surjective ⇒ g∘f surjective", is_surjective(first, Yset) and is_surjective(second, Zset), is_surjective(composite, Zset), "The composition of two surjective maps is surjective."),
        "composition_injective_implies_first": ("g∘f injective ⇒ f injective", is_injective(composite), is_injective(first), "If f(x₁)=f(x₂), then applying g gives equal composite values; injectivity of the composite forces x₁=x₂."),
        "composition_surjective_implies_second": ("g∘f surjective ⇒ g surjective", is_surjective(composite, Zset), is_surjective(second, Zset), "Every z reached by g∘f is in the image of g, so surjectivity of the composite forces g(Y)=Z."),
    }
    if law not in properties:
        raise ValueError("Unknown composition law. Choose one of: " + ", ".join(properties))
    formula, antecedent, conclusion, explanation = properties[law]
    return CompositionLawCheck(law, formula, (not antecedent) or conclusion, antecedent, conclusion, composite, explanation)


__all__ = [
    "CompositionLawCheck", "MapLawCheck", "available_map_laws",
    "check_composition_law", "check_map_law",
]
