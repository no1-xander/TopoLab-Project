# Windows standalone packaging notes

The deployment spec generated locally by `pyside6-deploy --init` is not committed because it contains machine-specific configuration. After pulling the UI milestone, update the local `pysidedeploy.spec`:

1. Add `qml\components\Icon.qml` and `qml\components\TopologyDiagram.qml` to the comma-separated `[qt] qml_files` list.
2. Preserve the `assets/fonts` data-directory inclusion. It now carries the bundled Readex Pro variable font and its SIL Open Font License alongside the existing English typefaces. Add the icon directory to `[nuitka] extra_args`:

```ini
extra_args = --quiet --noinclude-qt-translations --include-data-dir=assets/fonts=assets/fonts --include-data-dir=assets/icons=assets/icons
```

3. Keep the build in standalone mode for the next verification pass.
4. Run `pyside6-deploy main.py`, then launch the newly generated executable from its `.dist` directory.

The local icon SVGs are loaded at runtime from `assets/icons`; they must be present beside the packaged `qml` directory. Do not reuse an executable from an earlier development version (including 0.24.0) as verification for the current release candidate.
