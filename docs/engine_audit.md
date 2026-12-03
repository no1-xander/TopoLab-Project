# TopoLab Engine Audit

**Historical audit snapshot:** 2026-11-30  
**Repository:** `no1-xander/TopoLab-Project`  
**Audited branch at that time:** `main`  
**Version at audit snapshot:** `0.19.0`  
**Current development version (2026-12-03):** `0.24.0`  
**Historical implementation commit (331 tests passed):** `884ab77495bcc4a84e6c3fd16cac8ea4287a3e9c`

> This report records the 0.19.0 engine audit, not a fresh certification of the current 0.24.0 tree. Later Complete Spaces, exercise-bank, UI, and localization work is tracked in the changelog and current release-preparation review.

## 1. Executive summary

TopoLab already contains a substantial mathematical foundation for the three supplied course chapters. Its strongest areas are finite set/topology/metric computation, source-aligned exercise material, and separate proof walkthroughs for general theorems. The current repository contains 32 numbered exercises and 73 keyed quiz questions. The original 2026-11-30 audit snapshot covered 29 exercises and 65 quiz questions; Sheet N3 (Complete Spaces) was added afterward.

The main remaining engineering challenge is keeping the **mathematics present in the Python core** aligned with what students can reach through the QML application. In the 0.19.0 milestone, the Chapter 3 finite compactness core was exposed through a dedicated controller and Compactness Laboratory page, including space classification, induced-subspace analysis, and finite-family FIP checks.

The static review found and corrected a false negative in the finite continuous-image compactness checker: it had treated a non-Hausdorff codomain as sufficient reason to report that the image was not compact. It now checks Hausdorffness and compactness in the image's induced subspace topology. A regression test covers a one-point image inside a two-point indiscrete codomain.

A confirmed release-consistency issue was found during the audit: the package version had remained at 0.18.1 while `pyproject.toml` was at 0.18.5. The Qt application already reads the package version, and the QML sidebar reads `Qt.application.version`; release 0.19.0 now synchronizes both package and project metadata.

**Overall assessment:** the mathematical engine broadly covers the supplied curriculum and the Chapter 3 finite compactness workflow is now integrated into the application. The continuous-image correction, empty metric-space handling, version synchronization, compactness controller, and QML page are implemented in 0.19.0. The 331-test automated CI suite passes for the 0.19.0 integration. A local Windows smoke test remains outstanding before calling the engine frozen.

## 2. Audit scope and source material

This historical audit used the five PDFs supplied at that time:

1. Chapter 1 — Set Theory Reminder
2. Chapter 2 — Topological Spaces
3. Chapter 3 — Compact Spaces
4. Sheet of Exercises N1
5. Sheet of Exercises N2

No separate Sheet N3 PDF was present at the time of the historical audit. Sheet N3 (Complete Spaces) was added later from an instructor-provided photograph and is included in the current exercise bank.

The review compared the source headings, definitions, theorem statements, examples, and exercise lists with the repository's course coverage register, core modules, proof libraries, exercise bank, QML pages, service registration, tests, and release metadata.

### Audit method

Each topic is assessed along four separate dimensions:

- **Mathematical implementation:** whether a corresponding algorithm, symbolic model, or theorem explanation exists.
- **Scope and assumptions:** whether the implementation clearly states finite/infinite scope and checks the hypotheses required by the theorem.
- **Verification:** whether relevant automated tests exist and the current CI baseline is green.
- **Application integration:** whether the capability is registered and reachable from the actual QML application.

A function existing in a Python file is not, by itself, evidence that the feature is complete for a student-facing application. Likewise, a finite computation is not a proof of a theorem for arbitrary or infinite spaces.

## 3. Repository and architecture snapshot

The application uses Python, PySide6, and Qt Quick/QML.

### Core mathematical modules reviewed

- Chapter 1: `chapter_one_proofs.py`, set-law and map-law engines, number-system reference, and interval-function calculations.
- Chapter 2: finite topological spaces and operators, finite maps, sequences, metrics, symbolic topology models, theorem examples, and `chapter_two_proofs.py`.
- Chapter 3: `compactness.py`, `chapter_three_theorems.py`, and `chapter_three_proofs.py`.

### Current QML-facing services

The service package contains controllers for topology, bases, sets, metrics, and exercises, along with the math renderer and draft storage. The application registers these objects with the QML context.

**Finding (resolved in 0.19.0):** `CompactnessController` is registered in `app.py` and exposes finite space, subset, and FIP analyses to QML.

### Current QML pages

The current navigation loads:

- Overview
- Space Explorer
- Set Toolkit
- Exercise & Quiz
- Metric Laboratory
- Basis Laboratory
- Compactness Laboratory

The Compactness Laboratory exposes finite-space compactness classification, induced-subspace compactness/closedness, and finite-family FIP verification. General proof walkthroughs remain conceptually distinct from these finite checkers.

## 4. Course coverage assessment

### Chapter 1 — Set Theory Reminder

**Assessment: broad core coverage; teaching and UI integration remain incomplete.**

The repository contains finite set operations, power sets, relative complements, Cartesian products, set identities, map validation, image/preimage calculations, composition implications, and a proof-walkthrough library. The course's piecewise-affine example in §1.18 is represented branch by branch, including interval-image/preimage work.

Important boundaries recorded by the project are appropriate:

- Finite set/map checkers verify explicit finite instances; they are not universal theorem provers.
- The interval engine handles affine branches and the supplied course example; it is not a general nonlinear symbolic solver.
- Some foundational ideas, especially infinite sets and indexed-family conventions, still need clearer teaching views.
- Several Chapter 1 proof and calculation features remain in the core without dedicated QML teaching panels.

### Chapter 2 — Topological Spaces

**Assessment: strong course coverage, with a mixture of finite computation and general proof explanations.**

The repository includes finite topology validation, discrete/indiscrete/cofinite examples, topology comparisons, bases and generated topologies, subspaces, product topologies, closed sets, interior, closure, boundary, accumulation and isolated points, Hausdorff checks, sequences, first-countability, continuity, homeomorphisms, metrics, uniform continuity, and separability.

The source's first-countability hypothesis for the sequential characterization of continuity is important. The proof library records that hypothesis and provides the countable-local-basis argument. Finite sequential checkers are explicitly limited to finite spaces and their finite-prefix/eventually-periodic sequence representation.

The five Chapter 2 exercises (15.1–15.5) are included with their listed subparts, study explanations, and keyed quizzes.

Remaining work is primarily better student-facing teaching flow and a final review of edge cases and source alignment, rather than the absence of a basic Chapter 2 engine.

### Chapter 3 — Compact Spaces

**Assessment: broad theorem and example coverage in the core; application integration incomplete; one checker requires correction.**

The repository contains general proof walkthroughs and symbolic examples for:

- Open covers, finite subcovers, and the distinction between open-cover compactness and compactness as defined in the course.
- The finite-intersection property.
- Closed subspaces of compact spaces and compact subsets of Hausdorff spaces.
- Continuous images, finite unions, nonempty intersections, and homeomorphism invariance.
- Sequential compactness, total boundedness, and Theorem 3.13.
- Max product metrics and finite products of compact metric spaces.
- Closed intervals and Heine–Borel classifications.
- Extreme values and the Heine–Cantor theorem.
- Local compactness and the supplied local-compactness examples.

The finite checker in `compactness.py` is appropriately documented as finite. In particular, `is_open_cover_compact` returns true for a valid topology on a finite underlying set, while `is_compact` additionally requires Hausdorffness. This matches the course's Definition 3.4.

The finite compactness core is exposed through the registered controller and Compactness Laboratory page. The continuous-image checker correction is recorded in Section 6.

## 5. Exercise and quiz coverage

The current exercise bank contains **32 numbered exercises** (the historical audit snapshot contained 29):

| Source | Exercises | Listed subparts |
|---|---:|---:|
| Sheet N1 | 10 | Included in the exercise bank |
| Sheet N2 | 4 | Included in the exercise bank |
| Sheet N3 — Complete Spaces | 3 | 8 |
| Chapter 2, Exercises 15.1–15.5 | 5 | 15 |
| Chapter 3, §3.7 Exercises 1–10 | 10 | 10 exercise entries; individual part counts are stored in the bank |
| **Total** | **32** | **73 quiz entries** |

Automated tests check all 32 exercise entries, the sheet filters, and the presence of a solution and keyed quiz for every stored exercise part. The 0.24.0 baseline recorded 348 passing tests; the v1.0.0 release-preparation branch adds four localization regression tests and passes 352. The exercise bank's explanations are study material; the application does not formally verify free-form student proofs.

The supplied N1 and N2 PDFs are the source for their respective exercise entries. Sheet N3 was transcribed from the instructor-provided photograph; the Chapter 2 and Chapter 3 exercise material is taken from the supplied chapter PDFs.

## 6. Confirmed findings and risks

### E-01 — Chapter 3 compactness application integration

**Severity:** High — integration gap  
**Status:** Corrected in 0.19.0; controller tests and CI passed (331 tests)

The compactness core is now exposed through `topolab/services/compactness_controller.py`, registered by `topolab/app.py`, and reachable from `qml/pages/CompactnessLabPage.qml` through the main navigation. The page provides three finite-instance workflows: space classification, induced-subspace analysis, and the finite-intersection property for a supplied finite closed family.

**Scope boundary:** the page explicitly labels its computations as finite-instance checks. General results such as Heine–Borel and Heine–Cantor remain in the theorem/proof material and are not claimed to be established by finite enumeration.

### E-02 — Continuous-image checker could report a false negative for compactness

**Severity:** High — mathematical correctness  
**Status:** Corrected in 0.18.2; regression test passed in CI

The original implementation of `continuous_image_compactness_check` incorrectly forced `image_is_compact` to false whenever the entire codomain was not Hausdorff. The relevant course definition asks whether the **image subspace** is Hausdorff, not whether every point of the ambient codomain can be separated from every other point.

For example, a one-point image inside a two-point indiscrete codomain has a one-point subspace topology. A one-point space is Hausdorff and compact, even though the whole codomain is not Hausdorff. The original conditional incorrectly reported that image as noncompact.

**Correction:** the checker now computes `is_compact_subspace(codomain, selected_image)` directly. The separate `target_is_hausdorff` field remains a report about the ambient codomain. A regression test confirms that a singleton image is compact in its induced topology even when the two-point indiscrete codomain is not Hausdorff.

### E-07 — Empty metric spaces were excluded from compactness utilities

**Severity:** Low — mathematical edge case  
**Status:** Corrected in 0.18.3; regression tests passed in CI

The general finite metric model can validate an empty underlying set vacuously, but `finite_metric_compactness_check` and `finite_product_metric` reject empty spaces. Under the usual definitions, the empty metric space is compact, and a product with an empty factor is empty and compact. The course's compactness definition does not state a nonempty-space restriction.

**Correction:** the course defines a metric by its axioms for a set X and does not impose a nonempty condition. The finite metric compactness checker now handles the empty metric space vacuously, and max-product construction accepts an empty factor, producing the empty metric space. Regression tests cover both cases.

### E-03 — Qt application version is stale

**Severity:** Medium — release consistency  
**Status:** Fully corrected in 0.18.4

The Qt application metadata now imports `__version__` from the package. A second stale value remained in `qml/Main.qml`, where the sidebar displayed a hard-coded 0.7.0 label. The QML label now reads `Qt.application.version`, so both runtime metadata and the visible footer follow the release version.

### E-04 — Local Windows runtime verification is outstanding

**Severity:** Medium — release verification  
**Status:** Not yet verified in this audit

The latest GitHub Actions run is green for the regression suite, but CI runs the automated test suite on Ubuntu. This does not establish that the full Qt/QML application starts correctly on the user's Windows 11 machine, that all pages load, or that the visual controls behave correctly.

**Recommended correction:** perform a controlled Windows smoke test after the controller/page integration, recording startup, navigation, input validation, and representative mathematical workflows.

### E-05 — General proof walkthroughs are not formal proof checking

**Severity:** Scope clarification  
**Status:** Documented limitation

The proof libraries provide structured statements, assumptions, strategies, steps, and conclusions. They are educational explanations, not proof assistants and not automated verification of arbitrary written proofs.

**Recommended correction:** preserve this distinction in the UI and in the eventual project presentation.

### E-06 — Finite computation must remain visibly distinct from infinite-space theorems

**Severity:** Scope and pedagogy  
**Status:** Existing design principle; maintain during integration

Finite topology and metric algorithms are useful for exact examples and counterexamples, but they cannot establish arbitrary infinite-space statements by enumeration. The project already documents this distinction in several core modules and the README.

**Recommended correction:** make the distinction visible in every future compactness tool: label finite checkers as finite-instance tools, and show general theorem proofs separately.

## 7. Verification baseline

At the prior 0.18.5 baseline, 323 tests passed on GitHub Actions (Ubuntu, Python 3.12). The 0.19.0 integration adds eight controller tests. GitHub Actions run `46506961503` completed successfully on commit `984fecd7b4dbb76aa7b2bf338d297fad0dc84b99`; **331 tests passed** on Ubuntu with Python 3.12. The Windows desktop smoke test remains outstanding; Linux CI does not establish that the application starts and behaves correctly on the target Windows laptop.

## 8. Recommended engine-completion roadmap

The work should proceed in this order, before major UI/UX redesign:

1. **Chapter 1 and Chapter 2 mathematical audit.** Review parser boundaries, empty-set/family conventions, function domain/codomain assumptions, sequence representations, metric validation, and finite-size limits. Record and test any defects found.
2. **Windows runtime verification.** Perform a smoke test covering application startup, all navigation pages, invalid-input handling, and representative set, topology, metric, and compactness calculations.
3. **Chapter 3 final review.** Check the proof walkthroughs and finite compactness workflows against the supplied chapter, including assumptions and boundary cases.
4. **Documentation and engine freeze.** Reconcile the audit and coverage register, publish the final verification baseline, and freeze the engine before beginning the larger UI/UX refinement phase.

## 9. Readiness decision

**Engine status: in progress — not yet frozen.**

TopoLab has enough mathematical content to support a serious academic project presentation, provided the presentation is precise about the difference between implemented core modules, general proof explanations, finite computational checkers, and student-facing application features.

It would be premature to present the application as a complete topology solver. A more accurate description at this stage is:

> An interactive topology-learning laboratory with finite computational tools, course-aligned exercises, and general theorem walkthroughs, currently undergoing broader mathematical verification and Windows runtime testing; its Chapter 3 finite compactness laboratory is integrated.

This wording is suitable as a starting point for the later LaTeX project report and can be updated as the remaining milestones are completed.
