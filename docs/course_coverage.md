# TopoLab course coverage register

**Source of truth:** the supplied Chapter 1 — Set Theory Reminder, Chapter 2 — Topological Spaces, Chapter 3 — Compact Spaces, Sheets of Exercises N1 and N2 PDFs, and the instructor-provided Sheet N3 photograph (Complete Spaces).

This register separates mathematical material already present in the repository, finite computational implementations, and theorem explanations or infinite-space demonstrations still required. A finite checker is not a substitute for a proof of a theorem about arbitrary spaces.

**Engine audit:** see [docs/engine_audit.md](engine_audit.md) for the historical 2026-11-30 implementation, mathematical-correctness, verification, and QML-integration review. That snapshot covered v0.19.0. Current development is v0.24.0 and includes the separate Sheet N3 Complete Spaces material; all finite checkers remain explicitly distinguished from general proofs.

## Status key

- **Implemented (finite):** a finite mathematical core exists; it may not yet be connected to QML.
- **Partial:** some calculations/examples exist, but the course statement, proof explanation, broader scope, or app integration is incomplete.
- **Planned:** not yet implemented.
- **Explanation/demo required:** the result is general or infinite and should be taught with a proof, symbolic argument, or carefully labelled example rather than exhaustive enumeration.

---

## Chapter 1 — Set Theory Reminder

| Course item | Current status | Remaining work |
|---|---|---|
| Sets, elements, membership | Implemented (finite) | Add guided notation and membership examples |
| Empty set, singleton, finite/infinite sets | Partial | Core now distinguishes ∅, {∅}, {{∅}} exactly; still add the explanation of infinite sets |
| Number systems N, N*, Z, Q, R, C and inclusions | Implemented (reference/core) | Course-aligned reference and classifier cover exact integers/rationals and carefully labelled approximate real/complex inputs; add the teaching panel |
| Subsets and inclusion | Implemented (finite) | Add element-by-element proof demonstration |
| Power set and 2^n cardinality | Implemented (finite) | Add cardinality explanation and size guard |
| Equality by double inclusion | Implemented (finite + proof template) | Checks both inclusions with witnesses and includes a general two-direction proof walkthrough; QML integration remains |
| Universal set and relative complement | Implemented (finite) | Add explicit ambient-universe teaching examples |
| Union, intersection, difference, disjointness | Implemented (finite) | Add family operations and guided examples |
| Arbitrary unions/intersections of families | Partial | Add indexed-family demonstrations and empty-family conventions |
| Set algebra identities | Implemented (finite + proof templates) | All 17 identities have finite checkers and elementwise proof walkthroughs; QML integration remains |
| De Morgan's laws and complement identities | Implemented (finite + proof templates) | Both laws and complement identities have finite checks and membership-based proof walkthroughs; QML integration remains |
| Cartesian products and ordered pairs | Implemented (finite) | Product construction, order-sensitive examples, and the formula |A×B|=|A||B| are supported in core |
| Function definition, domain, codomain, range | Implemented (finite core) | Map-law checker validates an explicit total map X → Y; add a dedicated teaching view |
| Images and preimages | Implemented (finite) | Add domain/codomain-aware examples |
| Image/preimage identities and inclusions (§1.15) | Implemented (finite + proof templates) | All 11 laws have finite checkers and definition-based proof walkthroughs; computation accepts finite families |
| Injective, surjective, bijective maps | Implemented (finite) | Consolidate codomain-aware validation and examples |
| Inverse function versus preimage of a set | Implemented in core + proof library | The inverse-bijection/preimage distinction has an explicit walkthrough; add a side-by-side teaching view |
| Composition and its injectivity/surjectivity implications | Implemented (finite + proof templates) | All four implications are checked and have step-by-step proofs; QML integration remains |
| Images of intervals and preimages of intervals | Implemented (piecewise-affine scope) | Endpoint-aware affine calculations and a branchwise inequality walkthrough support the source example; general nonlinear symbolic solving remains planned |
| Piecewise functions (§1.18) | Implemented (source example + proof walkthrough) | The exact course function is modelled, evaluated, and solved branch by branch for interval preimages |

## Chapter 2 — Topological Spaces

### 2.1 Topological spaces and open sets

| Course item | Current status | Remaining work |
|---|---|---|
| Definition and three topology axioms | Implemented (finite) | Add arbitrary-union explanation and axiom witness display |
| Discrete and indiscrete topologies | Implemented (finite) | Add comparison and course examples |
| Cofinite topology | Implemented (finite + symbolic rule) | Finite construction confirms cofinite=discrete; symbolic rule evaluates U=∅ or X\U finite without enumerating an infinite space |
| Nontrivial topologies | Implemented (finite) | Add guided examples |
| Finer and coarser topologies | Implemented (finite) | Compares open-family inclusion on a common underlying set and reports distinguishing open sets |
| Usual topology on R | Implemented (symbolic basis) | Represents open intervals, intersections, and a smaller interval around any point in an intersection; does not enumerate all opens |

### 2.2 Neighborhoods, interior and bases

| Course item | Current status | Remaining work |
|---|---|---|
| Neighborhoods and neighborhood systems | Implemented (finite + usual-R course examples) | Finite neighborhood systems are computed; usual-R neighborhood examples are included in the N1 exercise walkthrough |
| Interior points and interior | Implemented (finite + general proof) | Largest-open-subset proof walkthrough added |
| Basis definition and conditions | Implemented (finite) | Covering and intersection conditions are checked; general metric-ball basis proof is included |
| Generating topology from a basis | Implemented (finite + general proof) | Generated topology is calculated; arbitrary-family characterization is explained |
| Subbasis and finite intersections | Implemented (finite) | Add examples from rays on R |
| Topology generated by an arbitrary family | Implemented (finite + general proof) | Finite closure algorithm is exposed through the basis controller; general intersection-of-topologies proof is available |

### 2.3 Closed sets, closure and boundary

| Course item | Current status | Remaining work |
|---|---|---|
| Closed sets as complements of opens | Implemented (finite) | Add complement-family explanation |
| Arbitrary intersections of closed sets | Implemented (general proof + finite checker) | Arbitrary-family theorem proof and finite supplied-family verifier are available |
| Finite unions of closed sets | Implemented (general proof + finite checker) | Finite-union proof and finite supplied-family verifier are available |
| Adherent points and closure | Implemented (finite + general proof) | Neighborhood characterization, smallest-closed-superset proof, and examples are available |
| Boundary ∂A = cl(A) minus int(A) | Implemented (finite + proof walkthrough) | Definition is implemented; equivalent form ∂A=cl(A)∩cl(X\A) is checked and proved |
| Accumulation points | Implemented (finite + usual-R examples) | Includes derived sets of open intervals and finite subsets of R |
| Theorem cl(A) = A ∪ A' | Implemented (finite + proof walkthrough) | Exact finite identity checker and the elementwise two-case proof are available |
| Isolated points | Implemented (finite + general proof) | Includes the equivalence with open singletons in the induced subspace |
| Interior/closure complement identities from N1 Ex. 7 | Implemented (finite + proof walkthrough) | Both identities are checked on finite spaces and have definition-based proof walkthroughs |

### 2.4 Induced topology and product topology

| Course item | Current status | Remaining work |
|---|---|---|
| Induced/subspace topology | Implemented (finite) | Add general explanation |
| Restriction of a continuous map (Theorem 4.3) | Implemented (core + general proof) | Finite map restriction and general proof walkthrough are available |
| Product topology and basis U × V | Implemented (finite + general proof) | Constructs finite product topologies and includes the general open-rectangle basis proof |
| Product topology versus Cartesian product of sets | Implemented (finite core) | Product result separates the underlying Cartesian product from its generated family of open subsets |

### 2.5 Hausdorff spaces

| Course item | Current status | Remaining work |
|---|---|---|
| Hausdorff definition | Implemented (finite) | Add theorem/example explanation |
| Finding disjoint neighborhoods | Implemented (finite) | Add proof witness display |
| Discrete and indiscrete examples | Implemented (finite) | Add course-aligned examples |
| Uniqueness of limits in Hausdorff spaces (Theorem 5.3) | Implemented (finite + proof walkthrough) | Checks finite examples and includes the disjoint-neighborhood contradiction proof |

### 2.6 Sequences and convergence

| Course item | Current status | Remaining work |
|---|---|---|
| Convergence by neighborhoods (Definition 6.1) | Implemented (finite sequence model) | Prefix-plus-cycle sequences are checked against every neighborhood with the exact eventual threshold; every finite-space convergence pattern is captured |
| Non-unique limits in non-Hausdorff spaces | Implemented (course example) | The alternating a,b sequence in the three-point indiscrete space converges to every point, matching Example 6.2 |
| First-countable spaces (Definition 6.3) | Implemented (finite) | Validates local bases and constructs the finite family of all open neighborhoods at each point |
| Countable local bases | Implemented (finite) | Local-base membership and refinement conditions are checked explicitly; every finite family is countable |
| Sequential characterization of continuity (Theorem 6.5) | Implemented (finite + proof walkthrough) | Confirms first-countability, returns a constant-sequence counterexample when continuity fails, and includes the countable-local-base proof |

### 2.7 Continuous maps and homeomorphisms

| Course item | Current status | Remaining work |
|---|---|---|
| Continuity by inverse images of open sets | Implemented (finite core + controller) | Open-set preimage witnesses are exposed through the topology controller |
| Continuity by inverse images of closed sets | Implemented (finite core) | Equivalent general criterion has a proof walkthrough; finite criterion is available in the map engine |
| Continuity by neighborhoods | Implemented (finite core) | Pointwise neighborhood criterion is available in the map engine |
| Sequential characterization of continuity | Implemented (finite + proof walkthrough) | Uses the first-countability condition and includes the nested-countable-local-basis proof; finite checker supplies a counterexample witness when applicable |
| Homeomorphisms | Implemented (finite core + controller) | Checks bijectivity and continuity in both directions through the topology controller |
| Inverse-map continuity | Implemented (finite core + controller) | Included in the finite homeomorphism check |

### 2.8 Metric spaces and separability

| Course item | Current status | Remaining work |
|---|---|---|
| Metric definition and three axioms | Implemented (finite) | Metric axioms are checked in the finite metric engine |
| Discrete metric | Implemented (finite + symbolic rule) | Finite metric checks plus the arbitrary-set ball rule B(x,r)={x} for 0<r≤1 and X for r>1 |
| Distance tables | Implemented (finite) | Existing finite interface |
| Open and closed balls | Implemented (finite course examples) | Finite metric ball calculations include the supplied discrete and line-metric examples |
| Metric topology | Implemented (finite + general proof) | Finite metric topology is computed; the general open-ball basis proof is available |
| Uniform continuity (Definition 8.7, Example 8.8) | Implemented (finite example + general definition walkthrough) | Global finite ε–δ witness checker and explanation that δ depends on ε, not on the chosen points |
| Separable spaces and countable dense subsets (Definition 8.9) | Implemented (finite + symbolic theorem) | Finite dense-subset finder, discrete-space criterion, and general proof that Q is a countable dense subset of R |
| d₁ and d∞ equivalence on Rⁿ (Exercise 15.5) | Implemented (symbolic theorem + vector calculator) | Checks concrete inequalities and provides the general ball-inclusion, same-topology, and same-convergent-sequences proof |

### Chapter 2 exercise coverage

- Sheet N1 Exercises 1–10: present in the exercise bank.
- Chapter 2 Exercises 15.1–15.5: added with all 15 subparts, explanations, and keyed quizzes under the CH2 filter.

## Chapter 3 — Compact Spaces

### 3.1 Compactness in topological spaces

| Course item | Current status | Remaining work |
|---|---|---|
| Open covers and finite subcovers | Implemented (finite + general theorem) | Finite cover checks plus general compactness and open-cover proof explanations |
| Hausdorff condition | Implemented (finite + general examples) | Includes general proofs that metric and discrete spaces are Hausdorff and an indiscrete space with at least two points is not |
| Compact = Hausdorff + finite-subcover property | Implemented (definition + finite engine) | Compactness remains distinct from open-cover compactness, matching Definition 3.4 |
| Examples distinguishing the two properties | Implemented (symbolic examples) | Includes R, infinite cofinite, infinite discrete, (0,1), and finite discrete spaces |
| Finite-intersection property (Theorem 3.6) | Implemented (general proof + finite checker) | Complement proof is available; finite families are checked computationally |
| Closed subspaces of compact spaces (Proposition 3.7) | Implemented (general proof + finite checker) | Proof and finite subspace engine are available |
| Compact subsets of Hausdorff spaces are closed (Theorem 3.8) | Implemented (general proof + finite checker) | Finite checker requires a Hausdorff ambient space; general proof uses separating neighborhoods and a finite subcover |
| Compact subset iff closed in a compact space (Corollary 3.9) | Implemented (general proof + finite checker) | Both directions and the compact/Hausdorff assumptions are explicit |
| Continuous images of compact sets (Proposition 3.10) | Implemented (general proof + finite checker) | Checks continuity and open-cover compactness, then tests compactness in the image's induced subspace topology (not merely the ambient codomain) |
| Finite unions of compact subsets (Proposition 3.10) | Implemented (general proof + finite checker) | General finite-subcover proof and finite Hausdorff checker are available |
| Nonempty intersections of compact subsets in Hausdorff spaces (Remark 3.11) | Implemented (general proof + finite checker) | Hausdorff and nonempty-intersection assumptions are enforced |
| Compactness preserved by homeomorphisms (Remark 3.11) | Implemented (general proof + finite checker) | Requires a verified finite homeomorphism |

### 3.2 Compact metric spaces

| Course item | Current status | Remaining work |
|---|---|---|
| Sequential compactness (Definition 3.12) | Implemented (general proof + finite metric checker) | Definition and finite pigeonhole argument are available |
| Total boundedness | Implemented (general proof + finite checker) | Compactness-to-total-boundedness proof and finite ε-net support are available |
| Epsilon-nets | Implemented (finite) | Finite metric engine constructs ε-nets and checks coverage; empty metric-space edge cases are handled vacuously |
| Theorem 3.13: compact iff sequentially compact iff every infinite subset has an accumulation point | Implemented (general proof) | Full implication chain, finite-range case and Lebesgue-number argument are included |
| Compact metric spaces are bounded (Corollary 3.14) | Implemented (general proof) | Derived from total boundedness using a finite 1-net |
| Bounded does not imply compact | Implemented (symbolic counterexample) | Infinite discrete metric space is bounded but not totally bounded |
| Infinite discrete metric example (Example 3.15) | Implemented (symbolic example) | Uses the distance rule and ε-ball behavior without enumerating an infinite set |

### 3.3 Finite products of compact metric spaces

| Course item | Current status | Remaining work |
|---|---|---|
| Product metric d× = max(dX,dY) | Implemented (finite metric calculator + general statement) | Constructs the max metric on finite products |
| Convergence in product metric | Implemented (general proof) | Includes the equivalence with coordinatewise convergence |
| Theorem 3.16: finite products are compact | Implemented (general proof) | Successive subsequence extraction and induction for finitely many factors |
| Repeated finite products | Implemented (general proof) | Finite-product result is extended by induction |
| Closed boxes in R^m (Example 3.17) | Implemented (symbolic example) | Closed boxes are finite products of compact closed intervals |

### 3.4 Compact subsets of the real line

| Course item | Current status | Remaining work |
|---|---|---|
| Closed intervals are compact (Proposition 3.19) | Implemented (general proof) | Includes the supremum-of-covered-initial-segments argument |
| Heine–Borel (Theorem 3.18) | Implemented (general proof + classification) | Both directions and all six source classifications are included |
| Closed-and-bounded classification in R | Implemented (six source examples) | Classifies [0,1], (0,1), [0,∞), Z, {1/n}, and {0}∪{1/n} |
| Why Heine–Borel is not valid for arbitrary metric spaces (Remark 3.21) | Implemented (symbolic counterexample) | Infinite discrete metric space is bounded but not compact |

### 3.5 Continuous functions on compact spaces

| Course item | Current status | Remaining work |
|---|---|---|
| Continuous image of compact space (Theorem 3.22) | Implemented (general proof + finite checker) | Includes the extra Hausdorff condition for compactness of the image |
| Extreme value theorem (Corollary 3.23) | Implemented (general proof + source example) | f(x)=x(1−x) has minimum 0 at 0 and 1, maximum 1/4 at 1/2 |
| Continuous functions on compact spaces are bounded | Implemented (general proof) | Follows from compactness of the image in R and Heine–Borel |
| Heine–Cantor (Theorem 3.24) | Implemented (general proof) | Contradiction proof uses two close sequences and sequential compactness |
| Compact-to-Hausdorff continuous bijection is a homeomorphism (Proposition 3.25) | Implemented (general proof + finite checker) | Closed-map proof and finite homeomorphism checks are available |

### 3.6 Locally compact spaces

| Course item | Current status | Remaining work |
|---|---|---|
| Local compactness (Definition 3.26) | Implemented (general definition + finite checker) | Finite checker finds compact-neighborhood witnesses at every point |
| Compact neighborhoods | Implemented (finite witnesses + symbolic examples) | Witnesses record an open neighborhood inside a compact subspace |
| Compact-closure formulation in Hausdorff spaces | Implemented (general proof) | Equivalence uses compact subsets being closed in Hausdorff spaces |
| Examples R, R^m, discrete spaces, (0,1) | Implemented (symbolic examples) | Uses the compact neighborhoods specified in Example 3.27 |
| Compact spaces are locally compact (Proposition 3.28) | Implemented (general proof) | The whole compact space is a compact neighborhood of each point |
| Open and closed subspaces of locally compact Hausdorff spaces | Implemented (general proof) | Closed-subspace argument and the open-subspace neighborhood-shrinking argument are included |
| Local compactness does not imply compactness | Implemented (symbolic examples) | R and (0,1) are locally compact but not compact |

### Chapter 3 application integration (v0.19.0)

| Feature | Status | Scope / limitation |
|---|---|---|
| Compactness controller | Implemented and registered | Adapts the finite compactness core; does not duplicate mathematical logic |
| Finite-space classification | Implemented in QML | Reports Hausdorffness, open-cover compactness, and compactness under Definition 3.4 separately |
| Induced-subspace analysis | Implemented in QML | Displays the induced topology, closedness in the ambient space, and compactness as a subspace |
| Finite-intersection property | Implemented in QML | Checks every nonempty subfamily of a supplied finite closed family; includes the empty-family convention |
| General compactness theorem proofs | Available in proof library | Not inferred from finite computation; arbitrary infinite-space results remain proof-based |

### Chapter 3 exercise coverage

- Chapter 3 §3.7 Exercises 1–10 are added with study solutions and keyed quizzes under the CH3 filter.
- Sheet N2 Exercises 1–4 are present in the exercise bank.
- The instructor-provided Sheet N3 photograph is now registered separately under Complete Metric Spaces; it is not the Compact Spaces chapter PDF.

---

## Implementation milestones

1. **Finite continuous maps and homeomorphisms:** continuity criteria, continuity at a point, restrictions, inverse continuity. (Implemented in v0.8.0; verification pending.)
2. **Chapter 1 completion:** finite set/map law engines, number-system reference, double-inclusion witnesses, product cardinality, nested empty-set distinctions, and the §1.18 piecewise-affine example are implemented. A reusable proof library now covers the set laws, map identities, composition implications, inverse/preimage distinction, and the piecewise interval example. Remaining work is QML integration and broader symbolic real-function examples.
3. **Chapter 2 completion (v0.17.0):** the finite topology and metric engines, symbolic usual-real/cofinite models, general proof walkthroughs, generated-topology and closed-family service methods, and all five course exercises are implemented.
4. **Chapter 3 theorem laboratory (v0.18.0):** general proof walkthroughs cover the supplied compactness theorems; symbolic examples cover Heine–Borel and local compactness; finite checkers cover continuous images, finite intersections, homeomorphisms, product metrics and compact neighborhoods.

5. **Exercise coverage:** Chapter 2 Exercises 15.1–15.5 and Chapter 3 §3.7 Exercises 1–10 are included. No separate Sheet N3 PDF was among the supplied sources; add it if the instructor issues one.
6. **Integration and verification:** Chapter 3 finite compactness workflows are exposed through the registered controller and QML laboratory in v0.19.0. The 331-test Ubuntu/Python 3.12 CI run passed. Complete the Chapter 1–2 mathematical review and Windows smoke test before freezing the engine and starting the larger UI/UX redesign.

**Completion rule:** a row is complete only when its mathematical behavior, assumptions, source-aligned explanation, tests, and required app integration are present. A finite example checker alone does not complete a general theorem. The v0.9.0 Chapter 1 engines are finite or piecewise-affine computational laboratories; they are not universal symbolic theorem provers.

## Separate exercise sheet — Complete Metric Spaces (Sheet N3)

**Source note:** Sheet N3 was supplied as a photograph headed “Topology — Chapter 3: Complete Spaces”. It is treated as a separate course unit from the existing Chapter 3 — Compact Spaces PDF. No separate lecture-notes PDF for Complete Spaces was supplied; the theory view therefore teaches the definitions and proof arguments needed by the eight exercise parts without claiming to transcribe an unavailable lecture chapter.

| Course item | Current status | Remaining work / scope |
|---|---|---|
| Convergent metric sequence is Cauchy | Implemented (general proof + finite sequence checker) | ε/2 triangle-inequality proof; exact finite eventually-periodic checker |
| Cauchy metric sequence is bounded | Implemented (general proof + finite bound calculator) | Tail controlled relative to x_N; finite prefix handled separately |
| Subsequences of Cauchy sequences are Cauchy | Implemented (general proof) | Increasing subsequence indices preserve the Cauchy threshold |
| Cauchy sequence with convergent subsequence converges | Implemented (general proof) | ε/2 argument via one late subsequence term |
| Completeness of (R, |x−y|) | Implemented (general proof) | Tail infimum/supremum argument using completeness of R |
| Incompleteness of ((0,1), induced metric) | Implemented (general proof + source example) | xₙ=1/(n+1) is Cauchy and converges in R to excluded point 0 |
| Complete subset of a metric space is closed | Implemented (general proof) | Approximate closure points by a sequence in A; use completeness and uniqueness |
| Closed subset of a complete metric space is complete | Implemented (general proof) | Cauchy sequence converges in X and closedness retains its limit |
| Finite metric sequence Cauchy/convergence | Implemented (exact finite model) | Accepts a finite metric space and prefix-plus-cycle sequence; not an arbitrary infinite-sequence decision procedure |
| Complete Spaces theory view and N3 exercises | Implemented in QML / exercise bank | Theory tab plus 3 source-sheet exercises and 8 keyed quizzes; 352-test GitHub Actions run passed on the v1.0.0 preparation branch; Windows runtime review pending |

