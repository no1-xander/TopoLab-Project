# Changelog

All notable TopoLab changes are recorded here. Versions follow major.minor.patch.

## 0.18.0 — 2026-11-30

### Added
- General Chapter 3 proof walkthroughs for the finite-intersection property, closed subspaces, compact subsets of Hausdorff spaces, continuous images, finite unions and intersections, homeomorphism invariance, Theorem 3.13, total boundedness, finite products, Heine–Borel, extreme values, Heine–Cantor, and local compactness.
- Symbolic classifications for the six real-line examples, compactness/open-cover-compactness counterexamples, local compactness examples, the extreme-value example, and closed boxes.
- Finite max-product metric construction and finite checkers for continuous images, finite intersections, homeomorphism invariance, and compact neighborhoods.
- All ten Chapter 3 §3.7 exercises with study explanations, keyed quizzes, and a dedicated exercise filter.

### Verification scope
- Theorem proofs are presented as general mathematical walkthroughs. Finite checkers verify only explicitly supplied finite spaces and maps; symbolic examples do not enumerate infinite spaces.


## 0.17.0 — 2026-11-30

### Added
- All five Chapter 2 course exercises (15.1–15.5), including all 15 subparts, study explanations, keyed quizzes, and a dedicated exercise-bank filter in QML.
- Finite generation of the smallest topology containing an arbitrary family, exposed through the basis controller.
- Finite closed-family union/intersection checker, including empty-family conventions, exposed through the topology controller.
- General proof walkthroughs for arbitrary intersections and finite unions of closed sets, arbitrary generated topologies, density of Q in R, restriction continuity, interior, closure, isolated points, and metric-ball bases.
- Symbolic derived-set examples for open intervals and finite subsets of R.

### Verification scope
- Finite family algorithms are tested on explicitly represented finite spaces. General theorem statements are supported by separate proof walkthroughs and are not claimed to be proved by finite enumeration.


## 0.16.0 — 2026-11-30

### Added
- Finite uniform-continuity checker that constructs a global δ witness for each ε, aligned with Chapter 2 Definition 8.7 and Example 8.8.
- Finite dense-subset finder and symbolic countability criterion for discrete-space separability.
- d₁ and d∞ vector calculators and inequality checker for Rⁿ.
- General proof of d∞≤d₁≤n·d∞, the metric-ball inclusions, equality of induced topologies, and equivalence of sequence convergence (Exercise 15.5).

## 0.15.0 — 2026-11-30

### Added
- Finite checks for the closure/accumulation theorem cl(A)=A∪A′.
- Both interior/closure complement identities from Sheet N1 Exercise 7.
- Equivalent boundary characterization ∂A=cl(A)∩cl(X\A).
- General proof walkthroughs for the closure decomposition, complement identities, and boundary characterization.

## 0.14.0 — 2026-11-30

### Added
- Symbolic open-interval basis model for the usual topology on R, including local refinement inside intersections.
- Symbolic cofinite-topology open-set rule, avoiding impossible enumeration of an infinite underlying set.

### Scope
- Infinite topologies are represented by their defining rules and basis behavior, not by enumerating their open sets.

## 0.13.0 — 2026-11-30

### Added
- Finer/coarser topology comparison on a common finite universe, with distinguishing open-set witnesses.
- Finite cofinite-topology construction, explicitly demonstrating its equality with the discrete topology on finite sets.
- Finite product topology generated from open rectangles U×V.
- Generalized finite topological spaces and operators to support hashable points such as ordered pairs.

### Scope
- Product topology computation is capped at 10 product points because the exact open-subset search is exponential.
- Infinite cofinite and usual-real topologies still require symbolic treatment rather than finite enumeration.

## 0.12.0 — 2026-11-30

### Added
- Chapter 2 proof walkthroughs for convergence by neighborhoods, first-countability of finite spaces, uniqueness of limits in Hausdorff spaces (Theorem 5.3), the indiscrete multiple-limit example, and sequential continuity (Theorem 6.5).
- Theorem 6.5 reverse-direction proof using a nested countable local basis.

### Verification
- The preceding sequence-engine snapshot passed 221 automated tests; this release adds six proof-library tests.

## 0.11.0 — 2026-11-30

### Added
- Finite topological sequence engine using a finite prefix and repeating cycle, with neighborhood-by-neighborhood eventual convergence evidence.
- Chapter 2 Example 6.2 alternating sequence in an indiscrete space, converging to every point.
- Local-base validation and explicit first-countability witnesses for finite spaces.
- Finite Hausdorff limit-uniqueness checks.
- Sequential continuity checker for finite first-countable spaces, including a constant-sequence witness when continuity fails.

### Scope
- Finite topological spaces only. The sequence representation is designed to capture all convergence behavior on finite spaces, not arbitrary symbolic sequences on infinite spaces.
- General proof walkthroughs for Theorems 5.3 and 6.5 and the remaining Chapter 2 topics are still pending.

## 0.10.0 — 2026-11-30

### Added
- Reusable Chapter 1 proof walkthroughs for inclusion, double inclusion, all set-algebra and complement laws, image/preimage identities, and composition implications.
- Explicit teaching explanation distinguishing the inverse function from the preimage of a set.
- Branch-by-branch inequality proof for the course piecewise-affine function in §1.18.
- Automated GitHub Actions regression testing; the full pytest suite passed with 197 tests on the v0.9.0 engine snapshot.

### Scope
- Proof walkthroughs explain general mathematical arguments; finite checkers remain finite-instance verifiers.
- QML integration and broader symbolic real-function support remain future work.

## 0.9.0 — 2026-11-30

### Added
- Finite verification of all 17 set-algebra and complement laws in Chapter 1 §§1.10–1.11, with exact discrepancy witnesses.
- Finite verification of the 11 image/preimage identities and inclusions in §1.15, including indexed finite families.
- Verification of the four composition implications for injectivity and surjectivity in §1.17.
- Endpoint-aware interval arithmetic and branchwise image/preimage calculations for the course piecewise-affine example in §1.18.
- Course-aligned number-system reference/classifier, double-inclusion witnesses, nested empty-set distinctions, and Cartesian-product cardinality.
- Dedicated unit tests for the new set-law, map-law, and interval-function modules.

### Scope and verification
- The identity engines verify concrete finite instances; they do not replace general mathematical proofs.
- The interval engine handles affine branches with explicit interval domains, not arbitrary symbolic real functions.
- Tests have been added but have not yet been run in the project environment.


## 0.8.0 — 2026-11-30

### Added
- Finite topological-map continuity checking by inverse images of open sets.
- Equivalent continuity check using inverse images of closed sets.
- Pointwise continuity checking through neighborhood systems.
- Restriction of a finite map to an induced subspace.
- Finite homeomorphism checking, including continuity of the inverse.
- Focused unit tests for the new finite function-space engine.
- A course coverage register mapping the supplied Chapters 1–3 and exercise sheets to implementation status.

### Scope and verification
- The new algorithms apply to explicitly represented finite topological spaces.
- They do not decide continuity or homeomorphism for arbitrary infinite spaces.
- Tests were added but have not yet been run in the project environment. Run `python -m unittest discover -s tests -v` to verify the release.
