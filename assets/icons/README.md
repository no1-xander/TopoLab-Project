# TopoLab icon collection

This directory contains the small, bundled SVG line icons used by the QML interface.

- The icons are local assets; the application does not fetch icons from the network.
- Keep the viewBox at 24 × 24 and use simple strokes so icons remain crisp at different UI sizes.
- Add new icons here and reference them through `qml/components/Icon.qml`.
- The collection is intentionally consistent: rounded line caps, rounded joins, and a warm parchment stroke.

The SVGs are decorative interface assets. Mathematical notation belongs in the math-rendering components, not in this icon set.
