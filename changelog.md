## Unreleased — Figma-aligned appearance and Theory workspace repair

### Improved
- Refined the shared light/dark semantic palette using the supplied TopoLab Figma tokens: espresso sidebar `#10100C`, terracotta `#AC4B2D`, hover terracotta `#C45B39`, parchment `#F4E5D7`, and cyan `#15B4D4`.
- Kept the existing TopoLab workspace structure and navigation intact; the espresso navigation rail remains consistent in both appearances while the workspace surfaces adapt between light and dark.
- Fixed the Exercise & Quiz layout so the inactive study/quiz row no longer reserves the entire vertical workspace while Theory is selected. Theory now receives the available height, with its lessons arranged in the existing two-column grid and an explicit scroll content height.

## Unreleased — responsive exercise layouts and French interface coverage

### Improved
- Centered shared action-button content and the main-window Application info action, enlarged shared interface icons slightly, and removed right-edge text ellipses from navigation, action controls, the application header, and topology-map labels.
- Reworked the Exercise & Quiz mode selector into a wrapping flow so longer labels stay inside their buttons; Complete Spaces theory lessons now use a responsive two-column grid on wider windows and one column on narrow windows.
- Added a persistent light/dark appearance setting and a shared reactive QML theme. Light mode uses the approved warm-parchment canvas **#F8EFE7**, with softer beige surfaces rather than near-white cards. Native Qt controls now inherit the same text, input, selection, and button palette instead of falling back to stark platform black/white. Diagram surfaces and their text now adapt correctly in dark mode as well.
- Allowed action buttons, navigation entries, metric cards, exercise-index rows, and topology-map toggles to grow with wrapped text so larger text settings do not clip longer labels.
- Added French translations for every static QML translation key, including the topology-map legend and empty-state guidance, plus French dynamic translations for line-numbered metric errors, Set Toolkit validation, and quiz feedback.
- Applied the bundled Readex Pro font consistently to Arabic UI text throughout the QML interface and Qt application fallback.
- Added regression tests for French static-key coverage, dynamic feedback, wrapped/centered action controls, and the two-column theory layout.
- Fixed the QML singleton import form for the shared appearance theme: import the directory without a namespace alias so `Theme.*` resolves to the singleton type rather than an empty namespace; added a regression assertion.

### Remaining localization work
- The French exercise-bank statements, subquestions, solution explanations, quiz prompts/options, and Complete Spaces theory lessons are not yet fully translated. They must be translated and covered by dedicated tests before the French localization can be considered complete or v1.0.0 can move to release verification.
- Windows runtime rendering and visual review remain required; CI validates the Python regression suite, not the final QML appearance. In particular, verify contrast and spacing across all laboratories in both themes.

# TopoLab — Changelog

## Unreleased — Arabic typography, empty-set rendering, and localization

### Improved
- Bundled the official Readex Pro variable font and its SIL Open Font License; Arabic interface text now uses Readex Pro without requiring a system-wide font installation.
- Reworked standalone empty-set output into a larger, bold symbol in result cards, MathPad, closed-set chips, and induced-topology results.

## Unreleased — Arabic localization, mixed-direction math, and exercise coverage

### Improved
- Completed Arabic localization for the visible exercise/quiz content and Complete Spaces theory view, including source labels, assumptions, proof strategies, proof steps, and conclusions.
- Routed remaining QML status labels and example placeholders through the language controller; localized Set Toolkit explanations and dynamic validation messages.
- Added regression checks for Arabic coverage of static QML translation keys, displayed exercise/quiz content, all Complete Spaces theory lessons, and dynamic line-numbered errors.
- Fixed a singleton-tuple data bug in the open-unit-interval completeness proof so its single assumption remains one item instead of being split into characters.
- Removed an accidental tracked diff-summary artifact and reconciled historical audit counts with the current 32-exercise / 73-quiz repository state.
- Added Arabic translations for the topology map title, legends, empty-state message, set-layer labels, and explanatory notes.
- Added Arabic translations for exercise titles, topics, statements, and subquestions across N1–N3 and the Chapter 2–3 exercise sets; translated all 73 quiz prompts and explanations, the prose answer choices, and all exercise-bank solution explanations.
- Added Arabic translations for common mathematical validation, metric-input, topology, set-operation, map/function, MathPad, set-result, formula-fallback, and quiz-feedback messages.
- Added Unicode bidirectional isolates for parenthesized and mixed-bracket intervals such as (0;1), [0,1), and (0,1], set-builder expressions, Greek symbols, Latin identifiers, and compact formulas; sentence punctuation stays outside the isolated run. Added a script-detection helper for QML text alignment.
- Kept formula rendering, metric expressions, mathematical sets, generated set lists, and mathematical input controls left-to-right instead of mirroring them with the surrounding interface; added script-aware alignment so formula-only exercise and quiz text stays LTR while Arabic prose aligns RTL. Free-writing proof drafts now align to the right in Arabic mode while remaining left-aligned in English/French.
- Added a modest Arabic typography scale adjustment, improved page-heading line spacing and hierarchy, and switched the application fallback font to bundled Readex Pro when Arabic is selected.
- Localized the author credit as صلاح الدين بورقبة in Arabic.

### Scope and verification notes
- Mathematical notation and user-entered expressions remain unchanged.
- The visible exercise bank, all 73 quiz prompts/options/explanations, and all 12 Complete Spaces theory lessons (four core definitions plus eight proof walkthroughs) now have Arabic entries. General Chapter 1–3 proof-library modules that are not currently surfaced by the QML interface remain outside this localization pass; unknown source strings still fall back to their original wording.
- The topology diagram's content is not mirrored; only the surrounding interface layout follows RTL.
- Windows runtime rendering and visual review remain required. CI validates the Python regression suite, not the final QML appearance.

## Unreleased — Live interface localization and Settings refinement

### Added
- Replaced the missing SVG settings glyph with a Unicode gear rendered inside the shared modern HoverButton style.
- Combined interface text scaling and language selection in the Settings popup.
- Added live English, French, and Arabic interface switching, with the preference persisted in QSettings.
- Added French and Arabic translations for the main shell, navigation, page headings, primary controls, mathematical input panel, and reusable UI components.
- Exposed the localized topology, set-theory, and metric-space glossary through the language controller.
- Added Arabic right-to-left mirroring for the application shell, navigation, page layouts, and dialogs.
- Kept mathematical entry controls left-to-right and selected bundled Readex Pro for Arabic UI text.

### Scope note
- User-authored mathematical input, symbols, formulas, and set notation remain unchanged.
- Exercise-bank statements, theorem walkthrough content, and some controller-generated explanations still use their source wording where no translation entry exists; this update localizes the main interface, not every academic text passage.
- Windows runtime rendering and visual RTL review are still required before treating this work as fully verified.

## Unreleased — Settings and language preferences

### Added
- Replaced the standalone “Aa” toolbar control with a settings gear and a unified settings panel.
- Moved interface text scaling into Settings, retaining the existing 85%–115% range and Reset action.
- Added English 🇬🇧, Français 🇫🇷, and العربية 🇩🇿 language choices.
- Persisted the selected language preference through QSettings.

### Scope note
- The language selector currently saves the preference. Connecting the translation resources to all pages and implementing Arabic right-to-left layout remain follow-up work.

This is the single canonical project history. Git commit history remains the authoritative record for exact implementation dates and individual changes.

## v0.24.0 — Complete Metric Spaces
**Date:** 2026-12-02  
**Status:** Development milestone; not a stable release and not v1.0.0.

### Added
- Complete Spaces theory view in the Exercise & Quiz Laboratory.
- Eight proof walkthroughs covering the results introduced through the Complete Spaces exercise sheet.
- Sheet N3: three exercises and eight subparts, with part-by-part explanations and eight keyed quizzes.
- A separate N3 filter, keeping Chapter 3 — Compact Spaces distinct from Complete Spaces.
- A finite-metric computational checker for eventually periodic sequence representations.

### Mathematical scope
- General theorems for arbitrary metric spaces are presented as proof walkthroughs.
- Computational sequence checks are exact only for finite metric spaces with eventually periodic sequence representations.
- No standalone Complete Spaces lecture PDF was supplied; the lesson content is based on the instructor's Sheet N3 and states its assumptions.

### Verification
- GitHub Actions: 348 tests passed on Python 3.12 at the v0.24.0 baseline; the current v1.0.0 preparation branch passes 352 tests.
- Windows Qt/QML launch and visual review remain pending.
- No v1.0.0 release has been published.

## v0.23.4 — Shared interface refinements
**Date:** 2026-12-01

### Improved
- Introduced a shared HoverButton control across the toolbar, mathematical workspaces, exercise controls, and MathPad.
- Standardized hover, pressed, selected, keyboard-focus, and disabled states.
- Improved mathematical result readability in Space Explorer, Basis, Set Toolkit, Metric, Compactness, and Exercise & Quiz.
- Increased spacing in navigation, visibility toggles, result groups, topology checkboxes, and exercise indexes.
- Registered the shared button component in the PySide6 project manifest.

### Verification
- Source updates and static inspection only; Windows QML launch and visual review were still required.
- No standalone executable rebuild was included.

## v0.23.3 — MathPad and workspace polish
**Date:** 2026-12-01

- Added animated hover and pressed feedback to MathPad category and symbol buttons.
- Added a visual gutter between Space Explorer content and its vertical scrollbar.
- Improved the size and weight of mathematical results, formulas, explanations, closed-set chips, and open/closed status output.
- Static source review only; Windows QML launch and visual review remained required.

## v0.23.0–v0.22.0 — Versioned development milestones
**Dates:** 2026-12-01

- Recorded successive package-version milestones through v0.22.0, v0.22.2, v0.22.3, and v0.22.4.
- These commits establish the version progression in Git history; the corresponding commits did not preserve a complete feature-by-feature changelog in the available project notes.

## v0.20.0 — Compactness development milestone
**Date:** 2026-11-30

- Recorded the v0.20.0 project-version milestone.
- The repository's compactness implementation and its mathematical scope are documented in the v0.7.0 entry below; this entry is retained as a historical version marker rather than a claim that all compactness work first appeared here.

## v0.19.0 — Compactness integration milestone
**Date:** 2026-11-30

- Recorded the compactness integration milestone in the project history.

## v0.18.1 and v0.18.0 — Development milestones
**Date:** 2026-11-30

- Recorded package-version milestones v0.18.0 and v0.18.1.
- Detailed feature notes for these version bumps were not preserved in the available changelog.

## v0.17.0 — Package-version milestone
**Date:** 2026-11-30

- Recorded the package version at v0.17.0.

## v0.9.0 — Chapter 1 mathematical engines
**Date:** 2026-11-30

- Recorded the Chapter 1 engine milestone in Git history.

## v0.7.0 — Finite compactness engine

### Added
- Finite open-cover checks and open-cover compactness.
- Hausdorff-plus-open-cover compactness checks.
- Finite-intersection-property checks.
- Induced subspaces and compact subspaces.
- Guarded finite-union and compact-subset-closed checks.
- Dedicated tests for open-cover compactness, the Hausdorff distinction, finite FIP, and subspaces.

### Mathematical scope
- Finite-space calculations only.
- The engine does not decide arbitrary infinite open-cover problems.

## v0.6.0 — Per-part quizzes, saved drafts, and finite examples

### Added
- 40 multiple-choice questions covering the subquestions in Sheets N1 and N2.
- Per-subquestion feedback and persisted attempt/correct counters.
- Atomic local JSON persistence for proof drafts.
- Finite topology validation and calculations for open/closed sets, interior, closure, boundary, accumulation points, isolated points, and Hausdorff status (up to 10 points).
- Tests for quiz coverage, persistence, and finite examples.

### Scope
- Finite examples do not decide arbitrary infinite-space claims.
- Free-form proof drafts are saved but are not formally proof-checked.

## v0.5.0 — Course exercise and quiz laboratory

### Added
- Source-grounded exercise bank containing all 10 exercises from Sheet N1 and all 4 exercises from Sheet N2, including their 40 listed subparts.
- Part-by-part study explanations.
- Quiz mode with 14 multiple-choice checks and explanatory feedback.
- ExerciseController and tests for exercise-bank completeness and quiz structure.

### Scope
- Free-form proof text is not formally verified.
- Quiz answers are checked against explicit answer keys.

## v0.4.0 — Finite metric-space laboratory

### Added
- FiniteMetricSpace validation of separation, symmetry, and the triangle inequality.
- Open-ball and closed-ball calculations.
- Induced-topology generation; every finite metric space is discrete.
- Finite epsilon-net construction and total-boundedness checks.
- MetricController and controller tests.

### Changed
- Replaced the Metric Laboratory placeholder with an interactive finite metric workspace.
- Registered MetricController with the Qt application.

### Scope
- The interface accepts at most 10 labelled points and numerical ordered-pair distances.
- Infinite metric spaces and symbolic distance functions are outside this workspace.

## v0.3.0 — Interactive finite Set Toolkit

### Added
- Interactive union, intersection, difference, complement, power set, Cartesian product, subset, equality, and disjointness operations.
- Input validation and rendering limits for large finite results.
- SetController and controller tests.

### Changed
- Connected the Set Toolkit QML page to the Python controller.

### Scope
- The interface accepts finite sets of simple labels; intervals, infinite sets, and symbolic expressions are outside its input grammar.

## v0.2.0 — Finite set-theory core

- Added finite set operations, finite-family unions and intersections, Cartesian products, cardinality, and finite-map image/preimage operations and properties.
- Added tests for the finite set engine.

## v0.1.1 — Typography and mathematical notation

- Added reusable mathematical formula rendering and improved typography.

## v0.1.0 — Initial interface foundation
**Project origin:** 2026-11-07

- Initial PySide6 / Qt Quick application shell.
- Navigation, reusable components, and initial workspace pages.
- Initial project setup recorded in Git.

---

## Historical record notes

- The documented version sequence is not continuous: the available project history records v0.1.0–v0.7.0, v0.9.0, v0.17.0–v0.20.0, v0.22.0–v0.23.4, and v0.24.0. Missing version numbers are not invented here.
- Some intermediate commits only recorded package-version changes and did not preserve detailed feature notes. Those milestones are identified as such instead of guessing their contents.
- GitHub commit history preserves the full source-control history, including changes not described individually in this file.

## Versioning convention

- **PATCH:** fixes and small refinements.
- **MINOR:** a substantial new mathematical capability or module.
- **MAJOR:** a stable, integrated release suitable for the final university demonstration.

A v1.0.0 release must wait until the user has completed local Windows testing and approved the stable release.
