# TopoLab UI/UX Redesign Roadmap

**Milestone:** 0.22.0 — Interaction and accessibility foundation  
**Status:** In progress  
**Scope:** Desktop application interface only. Mathematical controllers and theorem logic remain unchanged.

## Product direction

TopoLab should feel like a focused mathematical desktop workspace: visually calm, precise, responsive, and interactive. GeoGebra is a reference for discoverability and direct manipulation, not a visual template to copy. Mathematical meaning and correctness take priority over decorative effects.

## Delivered in 0.22.0

- Back/Forward navigation history, including Mouse 4 and Mouse 5.
- Keyboard navigation with Alt+Left and Alt+Right.
- Persistent text-size preference from 85% to 135%.
- Shared typography scaling across the QML shell, pages, and reusable components.
- Improved hover, border, disabled, and tooltip feedback for common navigation and action controls.

## Next design passes

### 1. Interaction consistency
- Establish shared button variants and consistent hover, pressed, focused, disabled, and busy states.
- Add clear success, warning, and error feedback after mathematical actions.
- Add keyboard focus visibility and shortcuts for common workspace actions.
- Review undo, redo, reset, and history semantics individually for each tool rather than implying that every calculation is reversible.

### 2. Mathematical workspace ergonomics
- Improve the Space Explorer's input-to-result flow and keep important outputs visible.
- Make visualization controls discoverable, including layer visibility and reset/view controls.
- Consider direct manipulation only where the underlying mathematical model supports an unambiguous interpretation.
- Distinguish schematic visual aids from mathematically exact diagrams.

### 3. Layout and accessibility
- Review every laboratory at narrow, default, and wide window sizes.
- Ensure larger text does not clip controls, labels, equations, or cards.
- Standardize spacing, alignment, card density, and empty states.
- Check keyboard navigation, tooltip usefulness, and contrast of muted text.

### 4. Final polish and verification
- Review loading, validation, empty, success, and error states.
- Test navigation history and text-size persistence on Windows.
- Run the existing test suite and a full manual interaction pass.
- Only after approval, prepare a separate packaging milestone for the standalone executable.

## Design principles

1. Function before animation.
2. Every clickable control should communicate its state.
3. Preserve mathematical terminology and avoid misleading geometric metaphors.
4. Keep user preferences persistent and easy to reset.
5. Never rebuild or replace the standalone executable as part of a source-only UI milestone.
