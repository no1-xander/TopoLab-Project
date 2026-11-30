"""Proof walkthroughs for the sequence and separation results in Chapter 2."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TopologyProofWalkthrough:
    identifier: str
    section: str
    title: str
    statement: str
    assumptions: tuple[str, ...]
    strategy: str
    steps: tuple[str, ...]
    conclusion: str


_PROOFS = (
    TopologyProofWalkthrough(
        "hausdorff_limit_uniqueness", "Theorem 5.3",
        "Uniqueness of limits in Hausdorff spaces",
        "In a Hausdorff space, a sequence has at most one limit.",
        ("(X,τ) is Hausdorff.", "The same sequence (xₙ) converges to x and to y."),
        "Assume the two proposed limits are distinct and use disjoint neighborhoods.",
        ("Suppose x≠y. Since X is Hausdorff, choose disjoint open neighborhoods U of x and V of y.",
         "Because xₙ→x, there is N₁ such that xₙ∈U for every n≥N₁.",
         "Because xₙ→y, there is N₂ such that xₙ∈V for every n≥N₂.",
         "For n≥max(N₁,N₂), the term xₙ must belong to U∩V=∅, which is impossible."),
        "Therefore x=y, so a sequence has at most one limit."
    ),
    TopologyProofWalkthrough(
        "sequence_convergence_definition", "Definition 6.1",
        "Convergence through neighborhoods",
        "xₙ→x iff every neighborhood U of x contains all sufficiently late terms.",
        ("(X,τ) is a topological space.", "x∈X."),
        "Translate the definition into an eventual-membership condition.",
        ("Choose an arbitrary neighborhood U of x.",
         "Find an index N such that xₙ∈U for every n≥N.",
         "The index may depend on U; the requirement is that every neighborhood has such an index."),
        "The sequence converges to x exactly when this condition holds for every neighborhood U of x."
    ),
    TopologyProofWalkthrough(
        "first_countability_finite_spaces", "Definition 6.3",
        "Finite spaces are first-countable",
        "Every finite topological space is first-countable.",
        ("X is finite.", "(X,τ) is a topology on X."),
        "At each point, use all open neighborhoods as a finite local basis.",
        ("Fix x∈X and let Bₓ be the family of all open sets containing x.",
         "The family Bₓ is finite because X has only finitely many subsets.",
         "If V is any neighborhood of x, by definition there is an open U with x∈U⊆V.",
         "That open set U belongs to Bₓ and is contained in V."),
        "Thus Bₓ is a finite, hence countable, local basis at every x; X is first-countable."
    ),
    TopologyProofWalkthrough(
        "sequential_continuity_first_countable", "Theorem 6.5",
        "Continuity characterized by sequences",
        "If X is first-countable, f is continuous at x iff xₙ→x implies f(xₙ)→f(x).",
        ("f:X→Y.", "X is first-countable.", "x∈X."),
        "Prove the forward implication from continuity; prove the reverse by constructing a sequence from a countable local basis.",
        ("Assume first that f is continuous at x. For a neighborhood V of f(x), choose a neighborhood U of x with f(U)⊆V. Since xₙ→x, eventually xₙ∈U, hence eventually f(xₙ)∈V.",
         "Conversely, suppose f is not continuous at x. Then some neighborhood V of f(x) contains no set f(U) for a neighborhood U of x.",
         "Choose a countable local basis U₁,U₂,... at x and replace it by the nested basis Wₙ=U₁∩...∩Uₙ.",
         "For every n, Wₙ is a neighborhood of x, so choose xₙ∈Wₙ with f(xₙ)∉V.",
         "The nested local-basis property gives xₙ→x, but f(xₙ) never enters V, so f(xₙ) does not converge to f(x)."),
        "Therefore preservation of every convergent sequence is equivalent to continuity at x when the domain is first-countable."
    ),
    TopologyProofWalkthrough(
        "indiscrete_multiple_limits", "Example 6.2",
        "A sequence can have many limits without Hausdorffness",
        "In a nonempty indiscrete space, every sequence converges to every point.",
        ("τ={∅,X}.", "The sequence terms all belong to X."),
        "Observe that the only neighborhood of any point is X.",
        ("Fix any x∈X. The only open set containing x is X.",
         "A neighborhood of x must contain an open set containing x, so the only neighborhood is X itself.",
         "Every sequence term belongs to X, hence every term lies in this neighborhood."),
        "The sequence converges to every x∈X; uniqueness of limits therefore requires the Hausdorff hypothesis."
    ),
    TopologyProofWalkthrough(
        "closure_accumulation_decomposition", "Theorem 3.8",
        "Closure equals the set together with its accumulation points",
        "cl(A) = A ∪ A′",
        ("A⊆X.",),
        "Separate the cases x∈A and x∉A.",
        ("If x∈A, every neighborhood of x meets A because it contains x; hence x∈cl(A).",
         "If x∈cl(A) and x∉A, every neighborhood meets A and none of those intersections can use x, so every neighborhood meets A\\{x}; thus x∈A′.",
         "Conversely, if x∈A′, every neighborhood meets A\\{x} and therefore meets A, so x∈cl(A)."),
        "The closure consists exactly of A and its accumulation points."
    ),
    TopologyProofWalkthrough(
        "interior_complement_identity", "Sheet N1 Exercise 7(3)",
        "Interior of the complement",
        "int(X\\A) = X\\cl(A)",
        ("A⊆X.",),
        "Negate the neighborhood characterization of closure.",
        ("x∈int(X\\A) iff there is an open neighborhood U of x with U⊆X\\A.",
         "This is equivalent to having a neighborhood of x disjoint from A.",
         "That is exactly x∉cl(A)."),
        "The two sets are equal."
    ),
    TopologyProofWalkthrough(
        "closure_complement_identity", "Sheet N1 Exercise 7(3)",
        "Closure of the complement",
        "cl(X\\A) = X\\int(A)",
        ("A⊆X.",),
        "Use the definitions of closure and interior.",
        ("x∈cl(X\\A) iff every neighborhood of x meets X\\A.",
         "This means no neighborhood of x is contained in A.",
         "Equivalently, x is not an interior point of A."),
        "The two sets are equal."
    ),
    TopologyProofWalkthrough(
        "boundary_intersection_characterization", "Definition 3.5",
        "Boundary as an intersection of closures",
        "∂A = cl(A) ∩ cl(X\\A)",
        ("A⊆X.", "∂A=cl(A)\\int(A)."),
        "Replace the complement of the interior by the closure of the complement.",
        ("By the definition of boundary, ∂A=cl(A)\\int(A).",
         "The complement identity gives X\\int(A)=cl(X\\A).",
         "Therefore cl(A)\\int(A)=cl(A)∩cl(X\\A)."),
        "Hence the boundary is the intersection of the closures of A and its complement."
    ),
    TopologyProofWalkthrough(
        "l1_linf_metric_equivalence", "Exercise 15.5",
        "Equivalence of d₁ and d∞ on Rⁿ",
        "d∞(x,y) ≤ d₁(x,y) ≤ n·d∞(x,y); the metrics induce the same topology and the same convergent sequences.",
        ("x,y∈Rⁿ.", "n≥1."),
        "Compare the largest coordinate difference with the sum of all coordinate differences, then compare their metric balls.",
        ("For every coordinate i, |xᵢ−yᵢ|≤Σⱼ|xⱼ−yⱼ|. Taking the maximum over i gives d∞(x,y)≤d₁(x,y).",
         "Each of the n coordinate differences is at most their maximum. Adding them gives d₁(x,y)≤n·d∞(x,y).",
         "If d∞(x,y)<r/n, then d₁(x,y)≤n·d∞(x,y)<r; hence B∞(x,r/n)⊆B₁(x,r).",
         "If d₁(x,y)<r, then d∞(x,y)≤d₁(x,y)<r; hence B₁(x,r)⊆B∞(x,r).",
         "These inclusions show that the two metrics generate exactly the same open sets.",
         "If a sequence converges in d₁, the inequality d∞≤d₁ gives convergence in d∞. If it converges in d∞, the inequality d₁≤n·d∞ gives convergence in d₁."),
        "The two metrics induce the same topology on Rⁿ, and a sequence converges for one exactly when it converges for the other."
    )
)


def available_topology_proofs() -> tuple[TopologyProofWalkthrough, ...]:
    return _PROOFS


def get_topology_proof(identifier: str) -> TopologyProofWalkthrough:
    for proof in _PROOFS:
        if proof.identifier == identifier:
            return proof
    raise KeyError(f"No Chapter 2 proof walkthrough named {identifier!r}.")


__all__ = [
    "TopologyProofWalkthrough", "available_topology_proofs",
    "get_topology_proof",
]
