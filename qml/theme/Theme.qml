pragma Singleton
import QtQuick

QtObject {
    property bool light: false

    function setLightMode(enabled) {
        light = Boolean(enabled)
    }

    // Warm parchment surfaces preserve TopoLab's academic, terracotta identity.
    readonly property color canvas: light ? "#F8EFE7" : "#2A1712"
    readonly property color sidebar: light ? "#F1E4D9" : "#1D100C"
    readonly property color panel: light ? "#F2E5DA" : "#352019"
    readonly property color panelRaised: light ? "#F7EDE4" : "#42271E"
    readonly property color panelSoft: light ? "#EAD9CC" : "#4A2B20"

    readonly property color terracotta: "#AC4B2D"
    readonly property color terracottaBright: light ? "#B95332" : "#C45B39"
    readonly property color terracottaHover: light ? "#C76543" : "#D16A47"
    readonly property color parchment: light ? "#F4E5D7" : "#F4E5D7"
    readonly property color parchmentMuted: light ? "#9A7765" : "#D9C1B1"

    readonly property color textPrimary: light ? "#29170F" : "#F8EDE4"
    readonly property color textSecondary: light ? "#72594B" : "#CBB5A7"
    readonly property color textDark: light ? "#29170F" : "#F8EDE4"
    readonly property color cyan: light ? "#087F98" : "#15B4D4"
    readonly property color cyanSoft: light ? "#DCEFF1" : "#174B56"
    readonly property color border: light ? "#DDC8B8" : "#654236"

    readonly property color success: light ? "#28764F" : "#82C6A2"
    readonly property color warning: light ? "#93601A" : "#E1B16D"
    readonly property color danger: light ? "#B34C3C" : "#E18B7B"

    readonly property color selectedSurface: light ? "#F1D9CC" : "#493026"
    readonly property color hoverSurface: light ? "#F4E9E0" : "#302019"
    readonly property color selectedBorder: light ? "#C98A70" : "#80513D"
    readonly property color headerSurface: light ? "#F1E4D9" : "#2D1913"
    readonly property color footerSurface: light ? "#EDE0D5" : "#21130F"
    readonly property color statusSurface: light ? "#F8EDE4" : "#2B1A14"
    readonly property color diagramInk: light ? "#29170F" : "#F8EDE4"
    readonly property color diagramMuted: light ? "#72594B" : "#CBB5A7"
    readonly property color diagramSurface: light ? "#F7EDE4" : "#352019"
    readonly property color diagramSurfaceSoft: light ? "#EAD9CC" : "#42271E"
}
