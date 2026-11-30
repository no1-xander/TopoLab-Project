# TopoLab interface and visualization direction

## Dashboard

The Overview page is the application's launchpad, not a project-status report. It provides a primary route into Space Explorer and quick actions for every existing laboratory.

## Finite topology map

The Space Explorer embeds a reusable finite-space map after a valid topology has been validated. It displays all non-empty set layers together rather than making the learner inspect one layer at a time:

- the selected subset;
- its interior, closure, and boundary after subset analysis;
- every supplied non-empty open set;
- every non-empty complement of a supplied open set (closed sets).

Empty sets are omitted from both the diagram and its visibility controls. Every displayed set has a checkbox, and all layers are enabled by default. The learner can hide or restore any region without changing the mathematical input or calculations.

Each set is represented by a translucent, colour-coded membership envelope. The points of the underlying set remain visible and labelled above the envelopes. The point layout is deterministic but gently scattered over a grid, so it feels organic while remaining stable as the user toggles layers or resizes the window. Envelopes may overlap because sets may share elements.

### Mathematical limitation

This is a schematic membership visualization, not a geometric model of a general topological space. Envelope shape and position are visual aids only; they do not define openness, closedness, distance, or neighborhoods. The labels and the underlying point membership are the mathematical information.

Metric-neighborhood visuals should only be added in a metric-specific context where the metric is explicitly available.

## UI foundations

- Local SVG icon assets are stored in `assets/icons` and loaded through the reusable `Icon.qml` component.
- `Palette.js` contains shared typography, spacing, and radius tokens.
- The dashboard and navigation use the shared icon component rather than Unicode glyphs as interface icons.
- The visualizer is a reusable QML component and does not modify the mathematical engine.
