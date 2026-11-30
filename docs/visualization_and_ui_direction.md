# TopoLab interface and visualization direction

## Dashboard

The Overview page is the application's launchpad, not a project-status report. It provides a primary route into Space Explorer and quick actions for every existing laboratory.

## Finite topology map

The Space Explorer embeds a reusable finite-space map after a valid topology has been validated. Users can switch the highlighted layer between:

- a selected subset;
- its interior, closure, and boundary after subset analysis;
- each supplied open set;
- the complements of the supplied open sets (closed sets).

The point layout is deterministic for a given ordering of the underlying set. A light grid, point labels, a layer selector, and a legend make the map readable.

### Mathematical limitation

The map is a schematic membership visualization. Point positions are layout coordinates only. Individual highlighted point markers indicate exactly which finite points belong to the selected set; they do not define a metric, a geometric topology, or metric neighborhoods. This distinction is displayed in the application itself.

For general topological spaces, openness is defined by membership in the topology, not by whether a drawn region looks geometrically open. Metric-neighborhood visuals should only be added in a metric-specific context where the metric is explicitly available.

## UI foundations

- Local SVG icon assets are stored in `assets/icons` and loaded through the reusable `Icon.qml` component.
- `Palette.js` contains shared typography, spacing, and radius tokens.
- The dashboard and navigation use the shared icon component rather than Unicode glyphs as interface icons.
- The visualizer is a reusable QML component and does not modify the mathematical engine.
