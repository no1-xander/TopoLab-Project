# Changelog

All notable TopoLab changes are recorded here. Versions follow major.minor.patch.

## 0.8.0 — 2026-11-30 (milestone branch)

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
- Tests were added but have not yet been run in the project environment. Run the full unittest discovery command before merging this milestone.
