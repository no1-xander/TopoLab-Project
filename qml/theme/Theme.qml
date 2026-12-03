pragma Singleton
import QtQuick

QtObject {
    property bool light: false

    function setLightMode(enabled) {
        light = Boolean(enabled)
    }

    // Shared semantic palette derived from the supplied TopoLab Figma reference.
    readonly property color canvas: light ? "#F8EFE7" : "#2A1712"
    readonly property color sidebar: "#10100C"
    readonly property color panel: light ? "#F4E5D7" : "#352019"
    readonly property color panelRaised: light ? "#FFF9F2" : "#42271E"
    readonly property color panelSoft: light ? "#EEDDCF" : "#4A2B20"

    readonly property color terracotta: "#AC4B2D"
    readonly property color terracottaBright: "#AC4B2D"
    readonly property color terracottaHover: "#C45B39"
    readonly property color terracottaPressed: "#873B25"
    readonly property color buttonDisabledSurface: light ? "#E8D8CC" : "#3A2922"
    readonly property color buttonDisabledBorder: light ? "#D7BFAE" : "#5B4035"
    readonly property color buttonDisabledText: light ? "#A58C7D" : "#92796C"
    readonly property color parchment: "#F4E5D7"
    readonly property color parchmentMuted: light ? "#806655" : "#D9C1B1"

    readonly property color textPrimary: light ? "#29170F" : "#F8EDE4"
    readonly property color textSecondary: light ? "#72594B" : "#CBB5A7"
    readonly property color textDark: light ? "#29170F" : "#F8EDE4"
    readonly property color cyan: light ? "#087F98" : "#15B4D4"
    readonly property color cyanSoft: light ? "#DCEFF1" : "#174B56"
    readonly property color border: light ? "#D7BFAE" : "#654236"

    // The navigation rail remains espresso in both appearances, as in the app reference.
    readonly property color sidebarText: "#F4E5D7"
    readonly property color sidebarMuted: "#BFA99B"
    readonly property color sidebarBorder: "#493027"
    readonly property color sidebarPanel: "#21130F"
    readonly property color sidebarSelected: "#3A2119"
    readonly property color sidebarHover: "#24150F"

    readonly property color success: light ? "#28764F" : "#82C6A2"
    readonly property color warning: light ? "#93601A" : "#E1B16D"
    readonly property color danger: light ? "#B34C3C" : "#E18B7B"

    readonly property color selectedSurface: light ? "#F1D9CC" : "#493026"
    readonly property color hoverSurface: light ? "#F4E9E0" : "#302019"
    readonly property color selectedBorder: light ? "#C98A70" : "#80513D"
    readonly property color headerSurface: light ? "#F4E5D7" : "#2D1913"
    readonly property color footerSurface: light ? "#EEDDCF" : "#21130F"
    readonly property color statusSurface: light ? "#FFF9F2" : "#2B1A14"
    readonly property color diagramInk: light ? "#29170F" : "#F8EDE4"
    readonly property color diagramMuted: light ? "#72594B" : "#CBB5A7"
    readonly property color diagramSurface: light ? "#FFF9F2" : "#352019"
    readonly property color diagramSurfaceSoft: light ? "#EEDDCF" : "#42271E"
}
