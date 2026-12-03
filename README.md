# TopoLab Project

An interactive topology-learning laboratory built with Python, PySide6, and Qt Quick (QML).

**Author:** Salah Eddine Bouragba

## Current development status

**Development version 0.24.0 — Complete Metric Spaces (not yet released; 352 automated tests passed on the v1.0.0 preparation branch (348 on the v0.24.0 baseline))**

The current technical review is documented in [docs/engine_audit.md](docs/engine_audit.md); course-by-course implementation status remains in [docs/course_coverage.md](docs/course_coverage.md).

The latest 0.23.4 pass introduces a shared hover-aware button component across the application, strengthens result typography in every mathematical workspace, and adds breathing room between sidebar, topology-layer, exercise-index, and Basis/Subbasis controls. Hover, pressed, selected, focus, and disabled states are more consistent. This source update still requires a Windows visual check; no executable rebuild is included.

The current UI/UX milestone adds in-app Back/Forward navigation with mouse side buttons (Mouse 4/5) and Alt+Left/Alt+Right shortcuts, plus a persistent interface text-size control (85%–135%). The preference is shared across the QML interface and stored between sessions. Navigation buttons, action buttons, and sidebar items provide clearer hover and tooltip feedback. See [docs/ui_ux_redesign.md](docs/ui_ux_redesign.md) for the redesign roadmap. The top bar now uses an Application info dialog instead of the inactive search and help controls. The dialog credits the creator and presents the application identity and technical stack. Typography, spacing tokens, page headings, card padding, and compact-window margins have been refined for a more consistent interface. The Overview page is now a workspace dashboard with direct actions for every laboratory. Space Explorer includes a finite-space topology map that displays all non-empty subsets, interior, closure, boundary, open sets, and closed sets simultaneously with individual visibility checkboxes. Colored outline shapes wrap only the element labels that belong to each set; they do not imply geometric neighborhoods. Mathematical results use rendered set notation and plain-language explanations. The interface uses a bundled local SVG icon collection and shared spacing tokens. See [docs/visualization_and_ui_direction.md](docs/visualization_and_ui_direction.md) and [docs/windows_packaging.md](docs/windows_packaging.md) for the visual rules and updated standalone-build requirements.

**Important:** this UI milestone is committed but still requires a fresh Windows QML launch and visual review before release. No executable rebuild is included.

The Proof Laboratory is now an Exercise & Quiz Laboratory containing all 32 exercises from Sheets N1, N2, N3, and Chapters 2–3, with part-by-part study explanations and an objectively keyed multiple-choice check for each exercise. Sheet N3 is the instructor's Complete Spaces sheet and is kept separate from Chapter 3 — Compact Spaces.

The Set Toolkit, finite topological-space explorer, finite metric engine, finite topological-map engine, and Chapter 1 identity/interval engines are implemented in Python modules. The course coverage register is maintained in docs/course_coverage.md.

- Checks uniform continuity of finite metric maps by constructing a global δ witness for each requested ε, including the exact finite example from Definition 8.7 / Example 8.8.
- Finds a smallest dense subset of a finite topological space, records the discrete-space separability criterion, and includes the general proof that Q is a countable dense subset of R.
- Generates the smallest topology containing an arbitrary finite family, and checks finite families of closed sets under unions and intersections.
- Includes general proof walkthroughs for arbitrary intersections and finite unions of closed sets, generated topologies, restriction of continuous maps, interior, closure, isolated points, and metric-ball bases.
- Includes symbolic derived-set examples for open intervals and finite subsets of R.
- Adds general Chapter 3 proof walkthroughs for the finite-intersection property, compact-subspace preservation, compact subsets of Hausdorff spaces, Theorem 3.13, finite products, Heine–Borel, the extreme value theorem, Heine–Cantor, and local compactness.
- Classifies the six real-line examples from Chapter 3, demonstrates the distinction between compactness and open-cover compactness, and records the source examples of locally compact spaces.
- Constructs finite max-product metrics and checks finite continuous-image, intersection, homeomorphism, and local-compactness results.
- Calculates d₁ and d∞ on vectors, verifies d∞≤d₁≤n·d∞, and provides the general proof that these metrics induce the same topology and convergent sequences on Rⁿ.


### Complete Metric Spaces laboratory (development v0.24.0)

- Adds eight general proof walkthroughs matching the eight parts of Sheet N3: convergent implies Cauchy; Cauchy implies bounded; subsequences preserve the Cauchy property; a Cauchy sequence with a convergent subsequence converges; completeness of R; incompleteness of (0,1); complete subsets are closed; closed subsets of complete spaces are complete.
- Adds a dedicated Complete Spaces theory view with source labels, assumptions, proof strategies, step-by-step arguments, and conclusions.
- Adds all three Sheet N3 exercises and eight keyed quizzes to the exercise bank under a separate N3 filter. The existing Chapter 3 Compact Spaces materials remain unchanged.
- Adds an exact finite-metric sequence checker for eventually periodic sequences: Cauchy status, convergence to a proposed limit, an explicit boundedness radius, and completeness of finite metric spaces.
- Scope: the sequence checker is exact for its finite metric / eventually periodic input model. It does not numerically sample an arbitrary infinite sequence and claim to prove it Cauchy or convergent. General infinite-space statements are presented through their mathematical proof walkthroughs.
- Verification status: automated CI and a fresh Windows QML launch are still required; this development branch is not a stable release.

### Exercise & Quiz Laboratory

- Browse all 10 exercises from Sheet N1, all 4 exercises from Sheet N2, all 3 exercises from Sheet N3 (Complete Spaces), all 5 Chapter 2 exercises (15.1–15.5), and all 10 Chapter 3 §3.7 exercises.
- Read each original exercise statement and every listed sub-question.
- Study concise solution explanations for each part.
- Switch to quiz mode and answer a separate multiple-choice question for each of the 73 supplied subquestions.
- Receive immediate correction and a specific explanation, including the right option after a mistake.
- Track per-subquestion attempts and correct answers across sessions.
- The exercise bank is local and works without an AI service or internet connection. The supplied exercise sources contain 32 numbered exercises and 73 listed subparts. Sheet N3 was transcribed from the instructor's supplied photograph; no separate Complete Spaces lecture PDF was provided.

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

### Chapter 3 compactness theorem laboratory (v0.18.0)

- Adds the Chapter 3 proof library for compactness, FIP, preservation results, sequential compactness, product compactness, Heine–Borel, extreme values, Heine–Cantor, and local compactness.
- Adds symbolic classifications for the six Heine–Borel examples, open-cover compactness distinctions, local compactness examples, the source extreme-value example, and closed boxes.
- Adds a finite max-product metric, finite compactness criteria, finite continuous-image/intersection/homeomorphism checkers, and compact-neighborhood witnesses.
- Adds all ten §3.7 exercises with study explanations, keyed quizzes, and a dedicated Chapter 3 filter.
- Scope: general theorem explanations are kept separate from finite checkers; finite computations do not claim to decide arbitrary infinite-space compactness.

### Chapter 2 theorem and exercise completion (v0.17.0)

- Adds the five course exercises 15.1–15.5 with all 15 subparts, study solutions, keyed quizzes, and a dedicated Chapter 2 filter in the exercise interface.
- Adds finite generation of the topology induced by an arbitrary family and exposes it through the basis controller.
- Adds a finite closed-family checker for unions and intersections, with empty-family conventions, exposed through the topology controller.
- Adds general proof walkthroughs for arbitrary intersections and finite unions of closed sets, arbitrary generated topologies, rational density and separability of R, restriction continuity, interior, closure, isolated points, and metric-ball bases.
- Adds usual-real-space derived-set examples for open intervals and finite subsets.
- Scope: finite family checkers remain finite verifiers; general results are presented as proof walkthroughs rather than inferred from finite computation.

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
