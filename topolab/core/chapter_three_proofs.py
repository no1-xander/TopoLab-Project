"""General proof walkthroughs for Chapter 3 — Compact Spaces.

These are mathematical arguments for arbitrary spaces under their stated
hypotheses. The finite computational checkers live in compactness.py and
chapter_three_theorems.py and are deliberately kept separate.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CompactnessProof:
    identifier: str
    source: str
    title: str
    statement: str
    assumptions: tuple[str, ...]
    strategy: str
    steps: tuple[str, ...]
    conclusion: str


_PROOFS = (
    CompactnessProof(
        "finite_intersection_property", "Theorem 3.6",
        "Open-cover compactness and the finite-intersection property",
        "Every open cover has a finite subcover iff every family of closed sets with the finite-intersection property has nonempty total intersection.",
        ("X is a topological space.",),
        "Take complements and use De Morgan's laws.",
        (
            "Suppose first that a closed family {Fᵢ} has the finite-intersection property.",
            "If its total intersection were empty, the open complements X\\Fᵢ would cover X.",
            "A finite subcover would imply that a finite intersection of the corresponding Fᵢ is empty, contradicting the finite-intersection property.",
            "Conversely, if an open cover {Uᵢ} has no finite subcover, every finite intersection of the closed complements X\\Uᵢ is nonempty.",
            "The finite-intersection property for closed families would force the total intersection of those complements to be nonempty, contradicting that the Uᵢ cover X.",
        ),
        "The open-cover finite-subcover property and the closed-set finite-intersection property are equivalent.",
    ),
    CompactnessProof(
        "closed_subspace_compact", "Proposition 3.7",
        "Closed subspaces of compact spaces are compact",
        "If X is compact and F⊆X is closed, then F is compact.",
        ("X is compact.", "F is closed in X."),
        "Enlarge a relative open cover of F to an open cover of X.",
        (
            "Let {Vᵢ} be a cover of F by relatively open sets, and write Vᵢ=F∩Uᵢ with Uᵢ open in X.",
            "The family {Uᵢ} together with X\\F covers X.",
            "Compactness of X gives a finite subcover.",
            "Discard X\\F; the remaining finitely many Uᵢ still cover F, and their intersections with F cover F.",
        ),
        "Every relative open cover of F has a finite subcover, and F is Hausdorff as a subspace of the Hausdorff space X; hence F is compact.",
    ),
    CompactnessProof(
        "compact_hausdorff_subset_closed", "Theorem 3.8",
        "Compact subsets of Hausdorff spaces are closed",
        "If X is Hausdorff and K⊆X is open-cover compact, then K is closed.",
        ("X is Hausdorff.", "K has the open-cover finite-subcover property."),
        "Separate an exterior point from every point of K, then use a finite subcover.",
        (
            "Fix x∈X\\K.",
            "For each y∈K, choose disjoint open neighborhoods Vᵧ of y and Wᵧ of x.",
            "The sets Vᵧ cover K; open-cover compactness gives finitely many Vᵧ₁,…,Vᵧₘ covering K.",
            "The finite intersection W=Wᵧ₁∩…∩Wᵧₘ is open and contains x.",
            "Since each Wᵧⱼ is disjoint from Vᵧⱼ and those Vᵧⱼ cover K, W∩K=∅.",
        ),
        "Every x outside K has an open neighborhood disjoint from K, so X\\K is open and K is closed.",
    ),
    CompactnessProof(
        "compact_subspace_iff_closed", "Corollary 3.9",
        "Compact subsets of a compact space are exactly the closed subsets",
        "If X is compact and F⊆X, then F is compact iff F is closed in X.",
        ("X is compact, hence Hausdorff.", "F⊆X."),
        "Combine the closed-subspace proposition and the compact-subset-closed theorem.",
        (
            "If F is closed in X, Proposition 3.7 says F is compact.",
            "If F is compact, Theorem 3.8 applied to the Hausdorff ambient space X says F is closed.",
        ),
        "F is compact exactly when it is closed in X.",
    ),
    CompactnessProof(
        "continuous_image_open_cover_compact", "Proposition 3.10 / Theorem 3.22",
        "Continuous images preserve open-cover compactness",
        "If K is open-cover compact and f:K→Y is continuous, then f(K) is open-cover compact; if Y is Hausdorff, f(K) is compact.",
        ("K has the open-cover finite-subcover property.", "f:K→Y is continuous.", "Y is Hausdorff for the compactness conclusion."),
        "Pull an open cover of f(K) back to K.",
        (
            "Let {Oᵢ} be an open cover of f(K) by open sets of Y.",
            "Continuity makes each f⁻¹(Oᵢ) open in K.",
            "The family {f⁻¹(Oᵢ)} covers K.",
            "Choose a finite subcover of K; the corresponding finitely many Oᵢ cover f(K).",
            "If Y is Hausdorff, its subspace f(K) is Hausdorff as well.",
        ),
        "The image is open-cover compact, and it is compact when the target is Hausdorff.",
    ),
    CompactnessProof(
        "finite_union_compact", "Proposition 3.10",
        "Finite unions of compact subsets are compact",
        "A finite union of compact subsets of a Hausdorff space is compact.",
        ("X is Hausdorff.", "K₁,…,Kₘ are compact subsets of X.", "m is finite."),
        "Restrict an arbitrary cover to each compact member and combine finite subcovers.",
        (
            "Let {Uᵢ} be an open cover of K₁∪…∪Kₘ.",
            "For each j, the same family covers Kⱼ.",
            "Compactness of Kⱼ gives a finite subfamily covering Kⱼ.",
            "There are finitely many indices j, so the union of these finite subfamilies is finite.",
            "That combined family covers every Kⱼ and therefore their union.",
        ),
        "The finite union has the open-cover property; as a subspace of a Hausdorff space it is Hausdorff, hence compact.",
    ),
    CompactnessProof(
        "intersection_compact_hausdorff", "Remark 3.11",
        "Nonempty intersections of compact subsets in Hausdorff spaces",
        "In a Hausdorff space, a nonempty intersection of compact subsets is compact.",
        ("X is Hausdorff.", "The family {Kᵢ} consists of compact subsets.", "The intersection is nonempty."),
        "Each compact member is closed; the intersection is closed in one compact member.",
        (
            "By Theorem 3.8, every Kᵢ is closed in X.",
            "Choose one member K₀ of the family.",
            "The intersection K=⋂ᵢKᵢ is closed in X, hence closed in K₀.",
            "A closed subspace of the compact space K₀ is compact.",
        ),
        "The nonempty intersection is compact.",
    ),
    CompactnessProof(
        "homeomorphism_preserves_compactness", "Remark 3.11",
        "Compactness is invariant under homeomorphisms",
        "If X and Y are homeomorphic, then X is compact iff Y is compact.",
        ("h:X→Y is a homeomorphism.",),
        "Use the continuous-image theorem for h and h⁻¹.",
        (
            "If X is compact, continuity of h implies h(X)=Y is compact.",
            "If Y is compact, continuity of h⁻¹ implies h⁻¹(Y)=X is compact.",
            "These two implications prove compactness equivalence for X and Y.",
        ),
        "Compactness is preserved in both directions by a homeomorphism.",
    ),
    CompactnessProof(
        "compact_metric_totally_bounded", "Definition 3.12 / Corollary 3.14",
        "Compact metric spaces are totally bounded",
        "Every compact metric space is totally bounded.",
        ("(X,d) is a compact metric space.",),
        "Cover X by all open balls of a fixed radius.",
        (
            "Fix ε>0.",
            "The family {B(x,ε):x∈X} is an open cover of X.",
            "Compactness gives a finite subcover B(x₁,ε),…,B(xₘ,ε).",
            "The finite set of centers {x₁,…,xₘ} is an ε-net.",
        ),
        "For every ε>0 there is a finite ε-net, so X is totally bounded.",
    ),
    CompactnessProof(
        "compact_metric_bounded", "Corollary 3.14",
        "Compact metric spaces are bounded",
        "Every compact metric space is bounded.",
        ("(X,d) is a compact metric space.",),
        "Use a finite 1-net and the triangle inequality.",
        (
            "Total boundedness gives a finite 1-net with centers x₁,…,xₘ.",
            "Every x∈X lies within distance 1 of some center xⱼ.",
            "The finite set of centers has a finite maximum pairwise distance M.",
            "For x,y∈X, choose centers xᵢ,xⱼ within distance 1; then d(x,y)<1+M+1.",
        ),
        "The distance between any two points is bounded by M+2, so X is bounded.",
    ),
    CompactnessProof(
        "compact_sequential_accumulation_equivalence", "Theorem 3.13",
        "Compactness, sequential compactness and accumulation points",
        "For a metric space, compactness, sequential compactness, and the property that every infinite subset has an accumulation point are equivalent.",
        ("(X,d) is a metric space.",),
        "Prove the three implications among the three conditions, using balls and subsequences.",
        (
            "(i)⇒(ii): if a sequence has finite range, one value repeats infinitely often. Otherwise its infinite range must have an accumulation point; choose increasing indices with distance less than 1/k from that point.",
            "(ii)⇒(iii): choose a sequence of distinct points from an infinite subset. A convergent subsequence has a limit, and every neighborhood of that limit meets the subset at a point other than the limit.",
            "(iii)⇒(ii): a sequence with finite range has a constant subsequence. If its range is infinite, an accumulation point of the range lets us recursively choose a subsequence with distances less than 1/k.",
            "(ii)⇒(i): sequential compactness implies total boundedness; otherwise one can construct an ε-separated sequence with no convergent subsequence.",
            "For an open cover, sequential compactness also gives a Lebesgue number δ>0: otherwise choose xₙ whose 1/n-ball lies in no cover member, take a convergent subsequence, and contradict openness of a cover member containing its limit.",
            "A finite δ/2-net and the Lebesgue number give a finite subcover. Every metric space is Hausdorff.",
        ),
        "The three metric-space compactness criteria are equivalent.",
    ),
    CompactnessProof(
        "finite_product_compact_metric", "Theorem 3.16",
        "Finite products of compact metric spaces are compact",
        "If X and Y are compact metric spaces with the max product metric, then X×Y is compact; consequently every finite product is compact.",
        ("(X,dX) and (Y,dY) are compact metric spaces.", "d× is the maximum of the coordinate distances."),
        "Extract convergent subsequences successively in each coordinate.",
        (
            "Start with an arbitrary sequence ((xₙ,yₙ)) in X×Y.",
            "Compactness of X gives a subsequence whose first coordinates converge to x.",
            "From that subsequence, compactness of Y gives a further subsequence whose second coordinates converge to y.",
            "The first coordinates still converge to x along this further subsequence.",
            "The maximum of the two coordinate distances therefore tends to zero, which is convergence in d×.",
            "Induction gives the result for any finite number of factors.",
        ),
        "X×Y and every finite product of compact metric spaces are compact.",
    ),
    CompactnessProof(
        "closed_interval_compact", "Proposition 3.19",
        "Closed intervals are compact",
        "Every closed interval [a,b] in R is compact.",
        ("a≤b.", "R has the usual topology."),
        "Use the supremum of the points up to which a finite subcover exists.",
        (
            "Let U be an open cover of [a,b] and let S contain t∈[a,b] when [a,t] has a finite subcover.",
            "The set S is nonempty because an open member containing a covers an initial interval [a,t] for some t>a (or the degenerate case a=b).",
            "Let c=sup S and choose an open cover member containing c; it contains an interval (c−r,c+r).",
            "A point of S sufficiently close to c from the left, together with this one cover member, gives a finite cover beyond c unless c=b.",
            "Thus c=b; the same neighborhood argument at b completes a finite cover of [a,b].",
        ),
        "Every open cover of [a,b] has a finite subcover, and [a,b] is Hausdorff; hence it is compact.",
    ),
    CompactnessProof(
        "heine_borel", "Theorem 3.18",
        "Heine–Borel theorem on R",
        "For K⊆R with the usual topology, K is compact iff K is closed and bounded.",
        ("K⊆R.", "R has its usual topology."),
        "Use compact-subset closedness and a nested interval cover in one direction; use a containing compact interval in the other.",
        (
            "If K is compact, it is closed because R is Hausdorff.",
            "The intervals (−n,n), n≥1, cover K. A finite subcover exists; since they are nested, one interval contains K, so K is bounded.",
            "Conversely, if K is closed and bounded, choose a<b with K⊆[a,b].",
            "The interval [a,b] is compact by Proposition 3.19.",
            "K is closed in [a,b], so it is compact by the closed-subspace proposition.",
        ),
        "A subset of R is compact exactly when it is closed and bounded.",
    ),
    CompactnessProof(
        "extreme_value_theorem", "Corollary 3.23",
        "Extreme value theorem",
        "A continuous real-valued function on a nonempty compact space attains its minimum and maximum.",
        ("K is nonempty and compact.", "f:K→R is continuous."),
        "The continuous image f(K) is compact in R, hence closed and bounded.",
        (
            "The continuous-image theorem shows f(K) is compact.",
            "By Heine–Borel, f(K) is closed and bounded in R.",
            "A nonempty closed bounded subset of R contains its infimum and supremum.",
            "Since inf f(K) and sup f(K) belong to f(K), they are values f(xmin) and f(xmax) for points in K.",
        ),
        "The function attains a minimum and a maximum and is bounded on K.",
    ),
    CompactnessProof(
        "heine_cantor", "Theorem 3.24",
        "Heine–Cantor theorem",
        "Every continuous map from a compact metric space to a metric space is uniformly continuous.",
        ("(X,dX) is compact metric.", "(Y,dY) is metric.", "f:X→Y is continuous."),
        "Assume uniform continuity fails and extract a convergent subsequence from one of two close sequences.",
        (
            "If uniform continuity fails, there are ε₀>0 and sequences xₙ,yₙ with dX(xₙ,yₙ)<1/n but dY(f(xₙ),f(yₙ))≥ε₀.",
            "Compactness gives a subsequence xₙₖ converging to some x∈X.",
            "Since dX(xₙₖ,yₙₖ)→0, the corresponding yₙₖ also converges to x.",
            "Continuity gives f(xₙₖ)→f(x) and f(yₙₖ)→f(x).",
            "Their distances must then tend to zero, contradicting the lower bound ε₀.",
        ),
        "The map is uniformly continuous.",
    ),
    CompactnessProof(
        "compact_to_hausdorff_bijection", "Proposition 3.25",
        "A compact-to-Hausdorff continuous bijection is a homeomorphism",
        "A continuous bijection from a compact space to a Hausdorff space is a homeomorphism.",
        ("X is compact.", "Y is Hausdorff.", "f:X→Y is continuous and bijective."),
        "Show that f maps closed sets to closed sets.",
        (
            "Let F be closed in X.",
            "A closed subset of compact X is compact.",
            "Continuity makes f(F) compact in Y.",
            "Compact subsets of Hausdorff spaces are closed, so f(F) is closed in Y.",
            "Thus f is a closed bijection, which means its inverse is continuous.",
        ),
        "Both f and f⁻¹ are continuous; hence f is a homeomorphism.",
    ),
    CompactnessProof(
        "local_compactness_hausdorff_closure", "Definition 3.26",
        "Compact-neighborhood and compact-closure formulations",
        "In a Hausdorff space, local compactness is equivalent to each point having an open neighborhood with compact closure.",
        ("X is Hausdorff.",),
        "Use that compact subsets of Hausdorff spaces are closed.",
        (
            "Suppose x has a compact neighborhood K, so x∈V⊆K for some open V.",
            "The compact set K is closed in the Hausdorff space X.",
            "Therefore the closure of V is contained in K; it is closed in K and hence compact.",
            "Conversely, if U is open, x∈U, and the closure of U is compact, then that closure is itself a compact neighborhood of x.",
        ),
        "The two local compactness formulations are equivalent in Hausdorff spaces.",
    ),
    CompactnessProof(
        "compact_implies_locally_compact", "Proposition 3.28",
        "Compact spaces are locally compact",
        "Every compact space is locally compact.",
        ("X is compact.",),
        "Use the whole space as a compact neighborhood.",
        (
            "Fix x∈X.",
            "The set X is compact and open in itself.",
            "Thus x∈X⊆X, giving a compact neighborhood of x.",
        ),
        "Every point has a compact neighborhood, so X is locally compact.",
    ),
    CompactnessProof(
        "locally_compact_open_closed_subspaces", "Proposition 3.28",
        "Open and closed subspaces of locally compact Hausdorff spaces",
        "A closed or open subspace of a locally compact Hausdorff space is locally compact.",
        ("X is locally compact and Hausdorff.", "F⊆X is closed or G⊆X is open."),
        "For closed subspaces intersect compact neighborhoods with the closed set; for open subspaces shrink a relatively compact neighborhood inside the open set.",
        (
            "For a closed subspace F and x∈F, take a compact neighborhood K of x in X and an open neighborhood V with x∈V⊆K.",
            "The set K∩F is closed in compact K, hence compact, and V∩F is a neighborhood of x in F contained in K∩F.",
            "For an open subspace G and x∈G, use the neighborhood-shrinking property of locally compact Hausdorff spaces to choose a relatively compact open neighborhood contained in G.",
            "Its closure in G is compact, so x has a compact neighborhood in G.",
        ),
        "Both the closed subspace F and the open subspace G are locally compact.",
    ),
    CompactnessProof(
        "metric_spaces_hausdorff", "Example 3.3",
        "Every metric space is Hausdorff",
        "Every metric space is Hausdorff.",
        ("(X,d) is a metric space.",),
        "Separate distinct points by balls of radius one third of their distance.",
        (
            "Let x≠y and put r=d(x,y)/3>0.",
            "The open balls B(x,r) and B(y,r) are open neighborhoods of x and y.",
            "If z belonged to both balls, the triangle inequality would give d(x,y)≤d(x,z)+d(z,y)<2r=2d(x,y)/3.",
            "This is impossible because d(x,y)>0.",
        ),
        "The two balls are disjoint, so every pair of distinct points has disjoint open neighborhoods.",
    ),
    CompactnessProof(
        "discrete_spaces_hausdorff", "Example 3.3",
        "Every discrete space is Hausdorff",
        "Every discrete topological space is Hausdorff.",
        ("X has the discrete topology.",),
        "Use singleton neighborhoods.",
        (
            "Let x and y be distinct points of X.",
            "The singletons {x} and {y} are open in the discrete topology.",
            "They are disjoint and contain x and y respectively.",
        ),
        "Every distinct pair has disjoint open neighborhoods; hence X is Hausdorff.",
    ),
    CompactnessProof(
        "indiscrete_nonhausdorff", "Example 3.3",
        "An indiscrete space with at least two points is not Hausdorff",
        "If |X|≥2 and τ={∅,X}, then X is not Hausdorff.",
        ("X has at least two distinct points.", "τ={∅,X}."),
        "Observe that every nonempty open neighborhood is X.",
        (
            "Choose distinct x,y∈X.",
            "The only open set containing x is X, and the only open set containing y is X.",
            "Their only possible open neighborhoods therefore intersect in X and cannot be disjoint.",
        ),
        "The Hausdorff separation condition fails.",
    )
)

def available_compactness_proofs() -> tuple[CompactnessProof, ...]:
    return _PROOFS


def get_compactness_proof(identifier: str) -> CompactnessProof:
    for proof in _PROOFS:
        if proof.identifier == identifier:
            return proof
    raise KeyError(f"No Chapter 3 proof walkthrough named {identifier!r}.")


__all__ = ["CompactnessProof", "available_compactness_proofs", "get_compactness_proof"]
