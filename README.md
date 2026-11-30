# TopoLab Project

An interactive topology-learning laboratory built with Python, PySide6, and Qt Quick (QML).

## Current development status

**Version 0.16.0 — Chapter 1 proofs and Chapter 2 metric theorem laboratory**

The Proof Laboratory is now an Exercise & Quiz Laboratory containing all 14 exercises from the supplied Sheets N1 and N2, with part-by-part study explanations and an objectively keyed multiple-choice check for each exercise.

The Set Toolkit, finite topological-space explorer, finite metric engine, finite topological-map engine, and Chapter 1 identity/interval engines are implemented in Python modules. The course coverage register is maintained in docs/course_coverage.md.\n\n- Checks uniform continuity of finite metric maps by constructing a global δ witness for each requested ε, including the exact finite example from Definition 8.7 / Example 8.8.\n- Finds a smallest dense subset of a finite topological space and records the course criterion for separability of a discrete space.\n- Calculates d₁ and d∞ on vectors, verifies d∞≤d₁≤n·d∞, and provides the general proof that these metrics induce the same topology and convergent sequences on Rⁿ.

### Exercise & Quiz Laboratory

- Browse all 10 exercises from Sheet N1 and all 4 exercises from Sheet N2.
- Read each original exercise statement and every listed sub-question.
- Study concise solution explanations for each part.
- Switch to quiz mode and answer a separate multiple-choice question for each of the 40 supplied subquestions.
- Receive immediate correction and a specific explanation, including the right option after a mistake.
- Track per-subquestion attempts and correct answers across sessions.
- The exercise bank is local and works without an AI service or internet connection. The supplied sheets contain 14 numbered exercises and 40 listed subparts.

**Proof-checking limitation:** written proof text is not yet formally verified. The explanations are study solutions, while quiz questions are checked against explicit answer keys. The application does not label a student's free-form proof mathematically correct. Proof drafts are saved locally per exercise part and restored across restarts. The finite-example checker accepts a user-entered universe, topology, and subset; validates the topology axioms; and calculates open/closed sets, interior, closure, boundary, accumulation/isolated points, and Hausdorff status. It is exact for finite spaces of at most 10 points. It does not verify infinite-space claims or free-form proofs.

### Metric Laboratory capabilities

- Checks the metric axioms M1 (separation), M2 (symmetry), and M3 (triangle inequality).
- Requires an explicit distance for every ordered pair in the finite underlying set.
- Calculates open and closed balls for a selected centre and positive radius.
- Generates the metric topology of a finite metric space.
- Constructs finite epsilon-nets, supporting later compactness work.

### Mathematical scope

This release handles finite metric spaces with at most 10 labelled points in the interactive interface. Distances are entered as rows of the form \`x, y, d(x,y)\`; both ordered pairs must be supplied. The core uses numerical real distances and a small floating-point tolerance when checking triangle inequalities. It does not represent arbitrary infinite metric spaces or symbolic distance functions.

A finite metric space is discrete: each singleton is open, so its metric topology is the power set. This is a mathematical consequence of finiteness, not a restriction imposed by the interface.

### Existing finite-set workspace

The Set Toolkit supports union, intersection, difference, complement relative to an explicit universe, power sets, Cartesian products, subset, equality, and disjointness for finite sets of simple labels.

## Run the application

\`\`\`bash
python -m pip install -r requirements.txt
python main.py
\`\`\`

## Run tests

\`\`\`bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
\`\`\`

Run the test suite in the project environment and launch the application on Windows to verify the Qt/QML runtime before treating a revision as locally verified.

### Chapter 1 proof and calculation engines (v0.10.0)

- Verifies all 17 set-algebra and complement identities in §§1.10–1.11 on a supplied finite universe, returning exact left/right difference witnesses. The double-inclusion checker exposes both directions separately.
- Verifies all 11 image/preimage identities and inclusions in §1.15, including finite indexed families and empty-family conventions.
- Checks the four injectivity/surjectivity implications for composition in §1.17.
- Provides the course-aligned N*, N, Z, Q, R, C reference and number classifier; explicitly distinguishes ∅, {∅}, and {{∅}}; and calculates |A×B|=|A||B|.
- Provides endpoint-aware affine interval images/preimages and branchwise evaluation for the course piecewise function in §1.18.
- Includes a reusable proof-walkthrough library with elementwise derivations for the set laws, map identities, composition implications, inverse/preimage distinction, and the §1.18 piecewise interval example.
- Scope: finite set/map checks and piecewise-affine real functions. The calculators do not constitute a general symbolic solver; the walkthroughs are general mathematical explanations.

### Chapter 2 sequence and topology laboratory (v0.13.0)

- Represents an infinite sequence by a finite prefix and a nonempty repeating cycle.
- Checks convergence exactly through every neighborhood and reports the first index after which all terms remain in that neighborhood.
- Reproduces the course's alternating sequence in an indiscrete space, including its multiple limits.
- Constructs and validates local bases; every finite topological space is verified first-countable.
- Checks uniqueness of sequence limits in finite Hausdorff spaces.
- Verifies the sequential continuity criterion in finite first-countable spaces and returns a constant-sequence witness when continuity fails.
- Includes step-by-step proof walkthroughs for Hausdorff uniqueness of limits (Theorem 5.3), first-countability of finite spaces, and sequential characterization of continuity (Theorem 6.5).
- Compares finer/coarser finite topologies and constructs the finite cofinite topology (which equals the discrete topology on a finite set).
- Constructs finite product topologies from the basis of open rectangles U×V and keeps the underlying Cartesian product distinct from its topology. Product exploration is capped at 10 points.
- Provides symbolic models for the usual topology on R using open intervals and local basis refinement, and for the cofinite open-set rule on infinite sets.
- Checks cl(A)=A∪A′, both interior/closure complement identities from Sheet N1 Exercise 7, and the equivalent boundary formula cl(A)∩cl(X\\A); includes matching proof walkthroughs.
- Scope: finite topological spaces and eventually periodic sequence representations. The finite engine captures all finite-space convergence behavior through recurring values; it is not a general symbolic sequence algebra system.

### Finite topological functions engine (v0.8.0)

- Checks continuity through inverse images of all open sets in the finite codomain.
- Checks the equivalent closed-set preimage criterion and the neighborhood criterion at a selected point.
- Constructs the induced subspace and restricted map.
- Checks homeomorphisms by verifying bijectivity and continuity of both the map and its inverse.
- Scope: finite topological spaces only. The engine does not decide continuity for arbitrary functions on infinite spaces.

### Finite compactness engine (v0.7.0)

- Distinguishes open-cover compactness from compactness (Hausdorff plus the finite-subcover property), following Chapter 3 Definitions 3.1–3.4.
- Checks finite open covers of a whole finite space or a selected subset.
- Checks the finite-intersection property for finite families of closed sets and reports the total intersection.
- Constructs induced subspace topologies and checks compactness of finite subspaces.
- Includes guarded checks for compact-subset-closed and finite-union results in Hausdorff finite spaces.
- Scope: this engine calculates finite examples. It does not decide open-cover compactness for arbitrary infinite topological spaces.
