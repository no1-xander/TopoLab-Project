"""Source-aligned proof walkthroughs for Chapter 1.

These are reusable mathematical explanations, not formal proof checkers. Each
walkthrough states its assumptions and follows the element-chasing style used
in the course.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class ProofWalkthrough:
    identifier: str
    section: str
    title: str
    statement: str
    assumptions: tuple[str, ...]
    strategy: str
    steps: tuple[str, ...]
    conclusion: str


_PROOFS = (
    ProofWalkthrough(
        "subset_definition", "§1.5", "Proving an inclusion",
        "A ⊆ B",
        ("A and B are sets.",),
        "Element chasing: start with an arbitrary element of A.",
        ("Let x be arbitrary and assume x ∈ A.",
         "Use the definitions and hypotheses to show x ∈ B.",
         "Since x was arbitrary, every element of A belongs to B."),
        "Therefore A ⊆ B."
    ),
    ProofWalkthrough(
        "double_inclusion", "§1.7", "Equality by double inclusion",
        "A = B ⇔ (A ⊆ B and B ⊆ A)",
        ("A and B are sets.",),
        "Prove the two inclusions separately.",
        ("First prove A ⊆ B: take arbitrary x ∈ A and show x ∈ B.",
         "Then prove B ⊆ A: take arbitrary x ∈ B and show x ∈ A.",
         "The two inclusions show that A and B contain exactly the same elements."),
        "Hence A = B."
    ),
    ProofWalkthrough(
        "union_empty", "§1.10", "Union with the empty set",
        "A ∪ ∅ = A",
        ("A is a set.",),
        "Translate membership in the union into a logical disjunction.",
        ("For arbitrary x, x ∈ A ∪ ∅ iff (x ∈ A or x ∈ ∅).",
         "The statement x ∈ ∅ is always false, so this is equivalent to x ∈ A."),
        "The two sets have the same elements, so A ∪ ∅ = A."
    ),
    ProofWalkthrough(
        "intersection_empty", "§1.10", "Intersection with the empty set",
        "A ∩ ∅ = ∅",
        ("A is a set.",),
        "Use the fact that the empty set has no elements.",
        ("If x ∈ A ∩ ∅, then x ∈ ∅.",
         "No such x exists, so A ∩ ∅ has no elements."),
        "Therefore A ∩ ∅ = ∅."
    ),
    ProofWalkthrough(
        "union_universe", "§1.10", "Union with the universe",
        "A ∪ E = E",
        ("A ⊆ E.",),
        "Use the ambient-universe assumption.",
        ("Since A ⊆ E, every element of A already belongs to E.",
         "Thus A ∪ E contains exactly the elements of E."),
        "Therefore A ∪ E = E."
    ),
    ProofWalkthrough(
        "intersection_universe", "§1.10", "Intersection with the universe",
        "A ∩ E = A",
        ("A ⊆ E.",),
        "Use the definition of intersection and A ⊆ E.",
        ("If x ∈ A ∩ E, then x ∈ A.",
         "Conversely, if x ∈ A, the assumption A ⊆ E gives x ∈ E, hence x ∈ A ∩ E."),
        "Both inclusions hold, so A ∩ E = A."
    ),
    ProofWalkthrough(
        "idempotent_union", "§1.10", "Idempotent union",
        "A ∪ A = A",
        ("A is a set.",),
        "Translate membership into 'or'.",
        ("For arbitrary x, x ∈ A ∪ A iff (x ∈ A or x ∈ A).",
         "A statement or itself is equivalent to that statement."),
        "Therefore A ∪ A = A."
    ),
    ProofWalkthrough(
        "idempotent_intersection", "§1.10", "Idempotent intersection",
        "A ∩ A = A",
        ("A is a set.",),
        "Translate membership into 'and'.",
        ("For arbitrary x, x ∈ A ∩ A iff (x ∈ A and x ∈ A).",
         "A statement and itself is equivalent to that statement."),
        "Therefore A ∩ A = A."
    ),
    ProofWalkthrough(
        "associative_union", "§1.10", "Associativity of union",
        "(A ∪ B) ∪ C = A ∪ (B ∪ C)",
        ("A, B and C are subsets of a common ambient set.",),
        "Compare membership on both sides.",
        ("For arbitrary x, membership in the left side means (x ∈ A or x ∈ B) or x ∈ C.",
         "By associativity of logical 'or', this is equivalent to x ∈ A or (x ∈ B or x ∈ C).",
         "The last statement is exactly membership in the right side."),
        "The two sides have the same elements."
    ),
    ProofWalkthrough(
        "associative_intersection", "§1.10", "Associativity of intersection",
        "(A ∩ B) ∩ C = A ∩ (B ∩ C)",
        ("A, B and C are subsets of a common ambient set.",),
        "Compare membership on both sides.",
        ("For arbitrary x, membership in the left side means (x ∈ A and x ∈ B) and x ∈ C.",
         "By associativity of logical 'and', this is equivalent to x ∈ A and (x ∈ B and x ∈ C).",
         "The last statement is exactly membership in the right side."),
        "The two sides have the same elements."
    ),
    ProofWalkthrough(
        "distributive_intersection_union", "§1.10", "Intersection distributes over union",
        "A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)",
        ("A, B and C are subsets of a common ambient set.",),
        "Translate set operations into logical 'and' and 'or'.",
        ("For arbitrary x, x ∈ A ∩ (B ∪ C) iff x ∈ A and (x ∈ B or x ∈ C).",
         "By the distributive law of logic, this is equivalent to (x ∈ A and x ∈ B) or (x ∈ A and x ∈ C).",
         "This is exactly x ∈ (A ∩ B) ∪ (A ∩ C)."),
        "The two sides have the same elements."
    ),
    ProofWalkthrough(
        "distributive_union_intersection", "§1.10", "Union distributes over intersection",
        "A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)",
        ("A, B and C are subsets of a common ambient set.",),
        "Translate set operations into logical 'and' and 'or'.",
        ("For arbitrary x, x ∈ A ∪ (B ∩ C) iff x ∈ A or (x ∈ B and x ∈ C).",
         "By the distributive law of logic, this is equivalent to (x ∈ A or x ∈ B) and (x ∈ A or x ∈ C).",
         "This is exactly x ∈ (A ∪ B) ∩ (A ∪ C)."),
        "The two sides have the same elements."
    ),
    ProofWalkthrough(
        "complement_empty", "§1.11", "Complement of the empty set",
        "∅ᶜ = E",
        ("Complements are taken relative to the fixed universe E.",),
        "Use the definition of relative complement.",
        ("An element x belongs to ∅ᶜ exactly when x ∈ E and x ∉ ∅.",
         "The second condition is always true, so this is equivalent to x ∈ E."),
        "Thus ∅ᶜ = E."
    ),
    ProofWalkthrough(
        "complement_universe", "§1.11", "Complement of the universe",
        "Eᶜ = ∅",
        ("Complements are taken relative to E.",),
        "Use the definition of relative complement.",
        ("An element of Eᶜ would have to belong to E and not belong to E.",
         "That is impossible, so Eᶜ has no elements."),
        "Thus Eᶜ = ∅."
    ),
    ProofWalkthrough(
        "double_complement", "§1.11", "Double complement",
        "(Aᶜ)ᶜ = A",
        ("A ⊆ E and all complements are relative to E.",),
        "Negate the membership condition twice.",
        ("For arbitrary x ∈ E, x ∈ (Aᶜ)ᶜ iff x ∉ Aᶜ.",
         "By the definition of Aᶜ, this is equivalent to 'it is not the case that x ∉ A'.",
         "This is equivalent to x ∈ A."),
        "The two sets have the same elements."
    ),
    ProofWalkthrough(
        "complement_intersection", "§1.11", "A set and its complement are disjoint",
        "A ∩ Aᶜ = ∅",
        ("A ⊆ E.",),
        "Assume an element belongs to the intersection and derive a contradiction.",
        ("If x ∈ A ∩ Aᶜ, then x ∈ A and x ∈ Aᶜ.",
         "The second condition means x ∈ E and x ∉ A.",
         "Thus x ∈ A and x ∉ A, which is impossible."),
        "There are no elements in the intersection, so A ∩ Aᶜ = ∅."
    ),
    ProofWalkthrough(
        "complement_union", "§1.11", "A set union its complement",
        "A ∪ Aᶜ = E",
        ("A ⊆ E.",),
        "Use the law of excluded middle for membership.",
        ("Every x ∈ E either belongs to A or does not belong to A.",
         "In the second case, x belongs to Aᶜ.",
         "Therefore every element of E belongs to A ∪ Aᶜ; also A ∪ Aᶜ ⊆ E."),
        "Both inclusions hold, so A ∪ Aᶜ = E."
    ),
    ProofWalkthrough(
        "de_morgan_union", "§1.11", "De Morgan's law for a union",
        "(A ∪ B)ᶜ = Aᶜ ∩ Bᶜ",
        ("A and B are subsets of E; complements are relative to E.",),
        "Negate the membership condition for a union.",
        ("For arbitrary x ∈ E, x ∈ (A ∪ B)ᶜ iff x ∉ A ∪ B.",
         "This means x ∉ A and x ∉ B.",
         "That is equivalent to x ∈ Aᶜ and x ∈ Bᶜ, hence x ∈ Aᶜ ∩ Bᶜ."),
        "The two sides have the same elements."
    ),
    ProofWalkthrough(
        "de_morgan_intersection", "§1.11", "De Morgan's law for an intersection",
        "(A ∩ B)ᶜ = Aᶜ ∪ Bᶜ",
        ("A and B are subsets of E; complements are relative to E.",),
        "Negate the membership condition for an intersection.",
        ("For arbitrary x ∈ E, x ∈ (A ∩ B)ᶜ iff it is not the case that x ∈ A and x ∈ B.",
         "By De Morgan's rule in logic, this means x ∉ A or x ∉ B.",
         "That is equivalent to x ∈ Aᶜ ∪ Bᶜ."),
        "The two sides have the same elements."
    ),
    ProofWalkthrough(
        "image_union", "§1.15", "Image of a union",
        "f(A₁ ∪ A₂) = f(A₁) ∪ f(A₂)",
        ("f : X → Y; A₁,A₂ ⊆ X.",),
        "Prove both inclusions using the definition of image.",
        ("If y ∈ f(A₁ ∪ A₂), then y=f(x) for some x∈A₁∪A₂.",
         "Thus x∈A₁ or x∈A₂, so y∈f(A₁) or y∈f(A₂).",
         "Conversely, if y belongs to either image, it is f(x) for an x in A₁ or A₂, hence x∈A₁∪A₂ and y∈f(A₁∪A₂)."),
        "Both inclusions give the stated equality."
    ),
    ProofWalkthrough(
        "image_intersection", "§1.15", "Image of an intersection",
        "f(A₁ ∩ A₂) ⊆ f(A₁) ∩ f(A₂)",
        ("f : X → Y; A₁,A₂ ⊆ X.",),
        "Start with an element of the image of the intersection.",
        ("If y∈f(A₁∩A₂), then y=f(x) for some x∈A₁∩A₂.",
         "Hence x∈A₁ and x∈A₂, so y∈f(A₁) and y∈f(A₂).",
         "Therefore y∈f(A₁)∩f(A₂). The reverse inclusion can fail if f is not injective."),
        "Thus the inclusion holds; equality is not guaranteed for an arbitrary map."
    ),
    ProofWalkthrough(
        "preimage_union", "§1.15", "Preimage of a union",
        "f⁻¹(B₁ ∪ B₂) = f⁻¹(B₁) ∪ f⁻¹(B₂)",
        ("f : X → Y; B₁,B₂ ⊆ Y.",),
        "Use the definition of preimage and logical 'or'.",
        ("For x∈X, x∈f⁻¹(B₁∪B₂) iff f(x)∈B₁∪B₂.",
         "This is equivalent to f(x)∈B₁ or f(x)∈B₂.",
         "That is exactly x∈f⁻¹(B₁)∪f⁻¹(B₂)."),
        "The two preimages are equal."
    ),
    ProofWalkthrough(
        "preimage_intersection", "§1.15", "Preimage of an intersection",
        "f⁻¹(B₁ ∩ B₂) = f⁻¹(B₁) ∩ f⁻¹(B₂)",
        ("f : X → Y; B₁,B₂ ⊆ Y.",),
        "Use the definition of preimage and logical 'and'.",
        ("For x∈X, x∈f⁻¹(B₁∩B₂) iff f(x)∈B₁∩B₂.",
         "This is equivalent to f(x)∈B₁ and f(x)∈B₂.",
         "That is exactly x∈f⁻¹(B₁)∩f⁻¹(B₂)."),
        "The two preimages are equal."
    ),
    ProofWalkthrough(
        "preimage_difference", "§1.15", "Preimage of a difference",
        "f⁻¹(B₁ \\ B₂) = f⁻¹(B₁) \\ f⁻¹(B₂)",
        ("f : X → Y; B₁,B₂ ⊆ Y.",),
        "Translate set difference into 'belongs to the first set and not the second'.",
        ("For x∈X, x∈f⁻¹(B₁\\B₂) iff f(x)∈B₁ and f(x)∉B₂.",
         "This is equivalent to x∈f⁻¹(B₁) and x∉f⁻¹(B₂)."),
        "Therefore the preimages of the difference and the difference of preimages are equal."
    ),
    ProofWalkthrough(
        "image_family_union", "§1.15", "Image of a union of a family",
        "f(⋃ᵢ Aᵢ) = ⋃ᵢ f(Aᵢ)",
        ("f : X → Y; every Aᵢ is a subset of X.",),
        "Apply the binary image argument to the membership condition 'for at least one index'.",
        ("If y∈f(⋃ᵢAᵢ), then y=f(x) for some x belonging to at least one Aᵢ.",
         "Thus y belongs to at least one f(Aᵢ).",
         "Conversely, membership in some f(Aᵢ) supplies an x in that Aᵢ, hence in the union."),
        "The equality holds for an arbitrary indexed family."
    ),
    ProofWalkthrough(
        "image_family_intersection", "§1.15", "Image of an intersection of a family",
        "f(⋂ᵢ Aᵢ) ⊆ ⋂ᵢ f(Aᵢ)",
        ("f : X → Y; every Aᵢ is a subset of X.",),
        "Use one common preimage point for the left-hand side.",
        ("If y∈f(⋂ᵢAᵢ), there is one x belonging to every Aᵢ with y=f(x).",
         "The same x shows y∈f(Aᵢ) for every index i.",
         "Hence y belongs to the intersection of all f(Aᵢ)."),
        "The inclusion holds; equality can fail without additional assumptions such as injectivity."
    ),
    ProofWalkthrough(
        "preimage_family_union", "§1.15", "Preimage of a union of a family",
        "f⁻¹(⋃ᵢ Bᵢ) = ⋃ᵢ f⁻¹(Bᵢ)",
        ("f : X → Y; every Bᵢ is a subset of Y.",),
        "Translate membership in the union into existence of an index.",
        ("For x∈X, x∈f⁻¹(⋃ᵢBᵢ) iff f(x) belongs to at least one Bᵢ.",
         "This is equivalent to x belonging to at least one f⁻¹(Bᵢ)."),
        "The equality holds for arbitrary indexed unions."
    ),
    ProofWalkthrough(
        "preimage_family_intersection", "§1.15", "Preimage of an intersection of a family",
        "f⁻¹(⋂ᵢ Bᵢ) = ⋂ᵢ f⁻¹(Bᵢ)",
        ("f : X → Y; every Bᵢ is a subset of Y.",),
        "Translate membership in the intersection into a universal condition.",
        ("For x∈X, x∈f⁻¹(⋂ᵢBᵢ) iff f(x) belongs to every Bᵢ.",
         "This is equivalent to x belonging to every f⁻¹(Bᵢ)."),
        "The equality holds for arbitrary indexed intersections."
    ),
    ProofWalkthrough(
        "image_preimage_inclusion", "§1.15", "Image of a preimage",
        "f(f⁻¹(B)) ⊆ B",
        ("f : X → Y; B ⊆ Y.",),
        "Take an element of the left-hand side and unfold both definitions.",
        ("If y∈f(f⁻¹(B)), then y=f(x) for some x∈f⁻¹(B).",
         "By the definition of preimage, f(x)∈B.",
         "Since y=f(x), we have y∈B."),
        "Therefore f(f⁻¹(B)) ⊆ B; equality holds when B ⊆ f(X)."
    ),
    ProofWalkthrough(
        "subset_preimage_image", "§1.15", "A subset of the preimage of its image",
        "A ⊆ f⁻¹(f(A))",
        ("f : X → Y; A ⊆ X.",),
        "Start with an arbitrary point of A.",
        ("If x∈A, then by definition f(x)∈f(A).",
         "Therefore x∈f⁻¹(f(A))."),
        "Thus A ⊆ f⁻¹(f(A)); equality holds when f is injective on the relevant domain."
    ),
    ProofWalkthrough(
        "inverse_vs_preimage", "§1.16", "Inverse function versus preimage",
        "The inverse function f⁻¹ : Y → X exists when f is bijective; the preimage f⁻¹(B) is defined for every map.",
        ("f : X → Y.",),
        "Keep the input type and output type in view.",
        ("The inverse function takes one point y∈Y and returns its unique preimage x∈X; uniqueness requires bijectivity.",
         "The preimage of a subset B⊆Y is the set of all x∈X such that f(x)∈B.",
         "The preimage construction does not require injectivity, surjectivity, or an inverse function."),
        "The shared notation f⁻¹ is context-dependent: point input for an inverse function, set input for a preimage."
    ),
    ProofWalkthrough(
        "injective_composition", "§1.17", "Composition of injective maps",
        "If f : X → Y and g : Y → Z are injective, then g∘f is injective.",
        ("f and g are injective.",),
        "Assume two composite values are equal and work backwards.",
        ("Suppose (g∘f)(x₁)=(g∘f)(x₂).",
         "Injectivity of g gives f(x₁)=f(x₂).",
         "Injectivity of f then gives x₁=x₂."),
        "Therefore g∘f is injective."
    ),
    ProofWalkthrough(
        "surjective_composition", "§1.17", "Composition of surjective maps",
        "If f : X → Y and g : Y → Z are surjective, then g∘f is surjective.",
        ("f maps onto Y and g maps onto Z.",),
        "Start with an arbitrary target point z∈Z.",
        ("Since g is surjective, choose y∈Y with g(y)=z.",
         "Since f is surjective, choose x∈X with f(x)=y.",
         "Then (g∘f)(x)=g(f(x))=g(y)=z."),
        "Every z∈Z is attained, so g∘f is surjective."
    ),
    ProofWalkthrough(
        "composition_injective_implies_first", "§1.17", "Injective composition forces the first map to be injective",
        "If g∘f is injective, then f is injective.",
        ("f : X → Y and g : Y → Z; g∘f is injective.",),
        "Assume equal f-values and use injectivity of the composition.",
        ("Suppose f(x₁)=f(x₂).",
         "Applying g gives g(f(x₁))=g(f(x₂)).",
         "Injectivity of g∘f gives x₁=x₂."),
        "Thus f is injective."
    ),
    ProofWalkthrough(
        "composition_surjective_implies_second", "§1.17", "Surjective composition forces the second map to be surjective",
        "If g∘f is surjective, then g is surjective.",
        ("f : X → Y, g : Y → Z; g∘f maps onto Z.",),
        "Start with an arbitrary z∈Z and use surjectivity of the composition.",
        ("Choose x∈X such that g(f(x))=z.",
         "Set y=f(x), which belongs to Y.",
         "Then g(y)=z."),
        "Every z∈Z is attained by g, so g is surjective."
    ),
    ProofWalkthrough(
        "piecewise_interval_preimage", "§1.18", "Preimage of an interval under a piecewise function",
        "For h(x)=x+2 when x<0 and h(x)=3x−1 when x≥0, find h⁻¹([-1,2]).",
        ("The two branch domains are (-∞,0) and [0,+∞).",),
        "Solve the target inequality on each branch, then take the union.",
        ("On x<0: -1≤x+2≤2, so -3≤x≤0; intersecting with x<0 gives [-3,0).",
         "On x≥0: -1≤3x−1≤2, so 0≤x≤1; intersecting with x≥0 gives [0,1].",
         "Combine the valid branch solutions: [-3,0) ∪ [0,1] = [-3,1]."),
        "The preimage is [-3,1]."
    ),
)


def available_proof_walkthroughs(section: str | None = None) -> tuple[ProofWalkthrough, ...]:
    """List walkthroughs in course order, optionally filtered by section."""
    if section is None:
        return _PROOFS
    return tuple(proof for proof in _PROOFS if proof.section == section)


def get_proof_walkthrough(identifier: str) -> ProofWalkthrough:
    """Retrieve a walkthrough by its stable identifier."""
    for proof in _PROOFS:
        if proof.identifier == identifier:
            return proof
    raise KeyError(f"No Chapter 1 proof walkthrough named {identifier!r}.")


__all__ = [
    "ProofWalkthrough", "available_proof_walkthroughs",
    "get_proof_walkthrough",
]
