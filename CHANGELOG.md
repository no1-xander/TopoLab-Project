# Changelog

## 0.23.4 — 2026-12-01

### Improved
- Introduced a shared HoverButton control and applied it across the application, including the toolbar, mathematical workspaces, exercise controls, and MathPad.
- Standardized hover, pressed, selected, keyboard-focus, and disabled button states while preserving page-specific button layouts.
- Increased mathematical result readability across Space Explorer, Basis, Set Toolkit, Metric, Compactness, and the Exercise & Quiz workspace using a shared result type scale.
- Increased spacing between sidebar navigation items, Space Explorer set-visibility toggles, and Basis/Subbasis result groups so hover surfaces remain visually distinct.
- Added hover and focus feedback to topology-layer checkboxes and exercise-index items.
- Registered the shared button component in the PySide6 project file manifest.

### Verification
- GitHub source updates and static inspection only. A Windows QML launch and visual review are still required; no standalone executable rebuild is included.

## 0.23.3 — 2026-12-01

### Improved
- Added animated hover and pressed feedback to MathPad category and symbol buttons.
- Reserved a small right-side gutter in Space Explorer so the vertical scrollbar is visually separated from the workspace content.
- Increased the size and weight of mathematical result formulas, result explanations, closed-set chips, and open/closed status output for better visibility.

### Verification
- Static source review only. A Windows QML launch and visual review are still required; no standalone executable rebuild is included.

## 0.23.2 — 2026-12-01

### Fixed
- Replaced the read-only `Flow.implicitHeight` assignment in Space Explorer with layout-managed preferred height based on the Flow's content bounds, allowing the workspace to load and the closed-set chips to wrap.
- Guarded the reusable icon component against empty icon names so it no longer attempts to load an invalid `assets/icons/.svg` path.

### Verification
- Static source review only. A Windows QML launch and visual check are required to confirm the runtime behavior; no executable rebuild is included.

## 0.23.1 — 2026-12-01

### Improved
- Replaced the single inline closed-sets text run in Space Explorer with individually styled, wrapping set chips. This keeps large families readable across window widths and prevents long set lists from running together.
- Updated the Application info creator credit and package author metadata to **Salah Eddine Bouragba**.

### Verification
- Static source review only. A Windows QML launch and visual check are still required; no executable rebuild is included.

## 0.23.0 — 2026-12-01

### Improved
- Replaced the topology map's detached membership dots with soft, colored outline shapes around the actual member labels. Each outline encloses only a single element that belongs to the set, so the diagram remains honest for arbitrary finite set families and does not imply false geometric membership.
- Reorganized Space Explorer results into clearly labelled set cards, rendered mathematical notation with the existing STIX-based MathText renderer, and added plain-language explanations for interior, closure, boundary, complement, accumulation points, and isolated points.
- Clarified the empty-set convention: ∅ contains no elements, remains part of topology validation, and is intentionally omitted from the finite-element map.
- Improved neighborhood output with numbered, larger display text.

### Verification
- Static QML/source review only. A Windows launch and visual review are still required; no executable rebuild is included.

All notable TopoLab changes are recorded here. Versions follow major.minor.patch.

## 0.22.4 — 2026-12-01

### Improved
- Removed the remaining anchor-based sizing from Overview card layouts so their containing layout controls their geometry.
- Renamed topology-map drawing helpers and labels to describe point-membership markers rather than geometric regions.

### Verification
- Follow-up static QML review. Windows runtime and visual verification are still required; no executable rebuild is included.

## 0.22.3 — 2026-12-01

### Fixed
- Space Explorer clears dependent results whenever the underlying set, topology, subset, or selected point changes, preventing stale calculations from being mistaken for current results.
- Guarded optional controller result lists and normalized validation-error visibility to a real Boolean.
- Removed anchors from layout-managed nested columns in Space Explorer and the topology diagram.
- Compactness, Metric, Set Toolkit, and the finite-example checker clear old results when their input data changes; Compactness result visibility bindings now evaluate to explicit Booleans.
- Reworked the topology map to mark only actual member points instead of filling convex envelopes that could visually include non-members. Duplicate open and closed layers are suppressed, and the explanatory note now describes the marker encoding.
- Added an in-app recovery panel and accurate page-load status when a workspace fails to load; corrected the engine-status indicator and updated the course footer.

### Verification
- Static source review of all seven pages and nine shared QML components, plus icon/asset reference checks. The Python regression workflow is separate from Windows QML runtime and visual verification. No executable rebuild is included.

## 0.22.2 — 2026-12-01

### Fixed
- Imported Qt Quick Controls in `ActionButton.qml` so its attached `ToolTip` properties resolve and the component can load.
- Removed the duplicate `enabled` declaration from `ActionButton`; it now uses the inherited Qt Quick item property, avoiding a property-cache override warning while preserving disable behavior.
- Replaced the missing `info.svg` reference in the application-info control with the bundled `help-circle.svg` icon.

### Verification
- Source-level QML fixes committed for local Windows launch testing. The Space Explorer and topology-diagram warnings/errors reported separately are not included in this focused Overview-page fix. No executable rebuild is included.

## 0.22.1 — 2026-12-01

### Fixed
- Capped interface text scaling at 115% (85% minimum) to prevent oversized labels from destabilizing the fixed-width sidebar and toolbar layout.
- Added consistent minimum/maximum geometry constraints to the compact toolbar controls and bounded the sidebar width.
- Improved default typography at 100%: body text and labels are more legible, while page titles and section headings receive a stronger but restrained increase.
- Added text elision to the brand and top-bar labels so long text stays within its allocated layout space.
- Increased reusable action and navigation button label sizes while keeping their control dimensions predictable.

### Verification
- Source/UI changes committed for local Windows review. Please test at 85%, 100%, 110%, and 115%; no executable rebuild is included.

## 0.22.0 — 2026-11-30

### Added
- Added application-wide Back and Forward navigation history, including mouse side-button support (Mouse 4/5) and Alt+Left / Alt+Right shortcuts.
- Added a persistent interface text-size preference, adjustable from 85% to 135%, applied to the QML application shell, laboratories, reusable components, and mathematical workspace controls.
- Added compact toolbar navigation controls with enabled/disabled states and contextual tooltips.

### Improved
- Refined hover and border feedback for reusable action buttons and sidebar navigation items.
- Added a shared appearance controller to persist the text-size preference through QSettings.

### Verification
- Source changes are committed but still require a local Windows launch and interaction review. No standalone executable rebuild is included.

## 0.21.0 — 2026-11-30

### Changed
- Removed the inactive workspace search field and adjacent help icon from the top bar.
- Added an Application info dialog with the creator credit, application description, version, and technology stack.
- Refined the top bar, compact-window margins, shared typography scale, page-heading rhythm, card padding, and spacing tokens for a more coherent visual hierarchy.
- Kept the mathematical engines and calculations unchanged.

### Verification
- QML changes are committed but require a Windows source launch and visual review. No standalone executable rebuild is included in this milestone.

## 0.20.0 — 2026-11-30

### Added
- Replaced the legacy Overview page with a dashboard featuring a primary Space Explorer action and quick access to all six mathematical workspaces.
- Added a reusable finite-space topology map to Space Explorer. All non-empty subset/operator/open/closed layers appear together as translucent overlapping membership envelopes; each layer has a visibility checkbox, and all are enabled by default. Empty sets are omitted. Labelled points remain visible over a gently scattered grid.
- Added a local SVG icon collection and a reusable QML `Icon` component; navigation and action buttons now use bundled icons rather than Unicode glyphs.
- Added shared spacing and corner-radius tokens to the QML palette.
- Selected Qt Quick's Basic control style to avoid platform-native Windows control rendering and provide a consistent base for custom styling.
- Added UI and visualization design notes.

### Mathematical scope
- The topology map is a schematic membership visualization for finite spaces. Envelope shapes and point positions are visual aids only; they must not be interpreted as metric neighborhoods or as geometric definitions of openness. Membership is encoded by the set labels and points grouped in each layer.
- The mathematical engine and its finite-space calculations are unchanged.

### Verification
- The prior 0.19.0 Windows standalone executable launched and passed the user's manual navigation/button smoke test.
- This 0.20.0 QML update has not yet been rebuilt or tested locally. Rebuild and test after pulling before treating it as a release.

## 0.19.0 — 2026-11-30

### Added
- Added `CompactnessController`, registered it with the Qt/QML application, and exposed finite Chapter 3 workflows.
- Added the Compactness Laboratory page with finite-space classification, induced-subspace analysis, and finite-intersection-property checking.
- Added controller regression tests, including the empty-family FIP convention and a singleton subspace of a non-Hausdorff ambient space.

### Fixed
- Synchronized `topolab.__version__` with `pyproject.toml` at 0.19.0.
- Corrected the QML navigation metadata and included the new compactness page and service in the project manifest.

### Scope and verification
- The new page labels all computations as finite-instance checks. General compactness theorems remain in the proof library and are not presented as results established by finite enumeration.
- GitHub Actions run [46506961503](https://github.com/no1-xander/TopoLab-Project/actions/runs/46506961503) passed: **331 tests** on Ubuntu/Python 3.12.
- Windows desktop smoke testing remains outstanding.

## 0.18.4 — 2026-11-30

### Fixed
- The QML sidebar version label now reads the Qt application version instead of displaying a stale hard-coded 0.7.0 value.

### Verification scope
- GitHub Actions passed: 323 tests on the 0.18.4 release commit.

## 0.18.5 — 2026-11-30

### Documentation
- Updated the Engine Audit and course coverage register with the corrected compactness behavior, empty metric-space support, current release, and 323-test CI result.

### Verification scope
- Documentation synchronization only; the underlying corrections were verified in 0.18.4.

## 0.18.3 — 2026-11-30

### Fixed
- Finite metric compactness checks now accept the empty metric space under the course's metric definition, where no nonemptiness condition is imposed.
- Max-product metric construction now correctly handles an empty factor; the Cartesian product is the empty metric space.
- Added regression tests for vacuous compactness criteria and empty products.

### Verification scope
- Regression coverage added; CI verification is pending.

## 0.18.2 — 2026-11-30

### Added
- Initial Engine Audit report comparing the supplied course PDFs, mathematical core, exercise bank, tests, services, and QML integration.
- A prioritized engine-completion roadmap and explicit readiness assessment for the later academic project report.

### Fixed
- Qt application version now follows the package `__version__` instead of reporting the stale hard-coded value 0.7.0.

### Audit findings carried forward
- Chapter 3 compactness algorithms and proof walkthroughs exist, but a dedicated compactness controller and QML laboratory are not yet integrated.
- The continuous-image compactness checker needs a correction for images that are Hausdorff as subspaces of a non-Hausdorff codomain.
- Empty metric spaces are rejected by two compactness utilities even though the general compactness statements include the empty case; the input policy needs a decision.
- Windows desktop smoke testing remains outstanding.

### Verification scope
- Documentation and application-version metadata milestone. The mathematical checker correction and Chapter 3 integration remain separate follow-up milestones.

### Fixed
- Continuous-image compactness checks now test the image with its induced subspace topology. A Hausdorff image subspace can be compact even when the ambient codomain is non-Hausdorff; added a regression test for a singleton image.

### Verification scope
- Regression coverage added; CI verification is pending.

## 0.18.1 — 2026-11-30

## 0.18.0 — 2026-11-30

### Added
- General Chapter 3 proof walkthroughs for the finite-intersection property, closed subspaces, compact subsets of Hausdorff spaces, continuous images, finite unions and intersections, homeomorphism invariance, Theorem 3.13, total boundedness, finite products, Heine–Borel, extreme values, Heine–Cantor, and local compactness.
- Symbolic classifications for the six real-line examples, compactness/open-cover-compactness counterexamples, local compactness examples, the extreme-value example, and closed boxes.
- Finite max-product metric construction and finite checkers for continuous images, finite intersections, homeomorphism invariance, and compact neighborhoods.
- All ten Chapter 3 §3.7 exercises with study explanations, keyed quizzes, and a dedicated exercise filter.

### Verification scope
- Theorem proofs are presented as general mathematical walkthroughs. Finite checkers verify only explicitly supplied finite spaces and maps; symbolic examples do not enumerate infinite spaces.

