pragma Singleton
import QtQuick

QtObject {
    property bool light: false

    function setLightMode(enabled) { light = Boolean(enabled) }

    readonly property color canvas: light ? "#F8EFE7" : "#2A1712"
    readonly property color sidebar: "#10100C"
    readonly property color panel: light ? "#F2E2D5" : "#352019"
    readonly property color panelRaised: light ? "#FFF9F2" : "#42271E"
    readonly property color panelSoft: light ? "#E9D5C6" : "#4A2B20"

    readonly property color terracotta: "#AC4B2D"
    readonly property color terracottaBright: "#AC4B2D"
    readonly property color terracottaHover: "#C45B39"
    readonly property color terracottaPressed: "#873B25"
    readonly property color buttonDisabledSurface: light ? "#E8D8CC" : "#3A2922"
    readonly property color buttonDisabledBorder: light ? "#CDB5A5" : "#5B4035"
    readonly property color buttonDisabledText: light ? "#72594B" : "#B29A8B"
    readonly property color parchment: "#F4E5D7"
    readonly property color parchmentMuted: light ? "#654638" : "#D9C1B1"

    readonly property color textPrimary: light ? "#24130D" : "#F8EDE4"
    readonly property color textSecondary: light ? "#62483B" : "#CBB5A7"
    readonly property color textDark: light ? "#24130D" : "#F8EDE4"
    readonly property color cyan: light ? "#006B83" : "#15B4D4"
    readonly property color cyanSoft: light ? "#D4E9EB" : "#174B56"
    readonly property color border: light ? "#C7AA96" : "#654236"

    readonly property color inputSurface: light ? "#FFFCF8" : "#21130F"
    readonly property color inputText: light ? "#24130D" : "#F8EDE4"
    readonly property color inputPlaceholder: light ? "#72594B" : "#BFA99B"
    readonly property color inputBorder: light ? "#BFA18D" : "#654236"

    readonly property color sidebarText: "#F4E5D7"
    readonly property color sidebarMuted: "#BFA99B"
    readonly property color sidebarBorder: "#493027"
    readonly property color sidebarPanel: "#21130F"
    readonly property color sidebarSelected: "#3A2119"
    readonly property color sidebarHover: "#24150F"

    readonly property color success: light ? "#216342" : "#82C6A2"
    readonly property color warning: light ? "#80500E" : "#E1B16D"
    readonly property color danger: light ? "#9D352B" : "#E18B7B"

    readonly property color selectedSurface: light ? "#EED5C7" : "#493026"
    readonly property color hoverSurface: light ? "#F1E2D7" : "#302019"
    readonly property color selectedBorder: light ? "#B66C4E" : "#80513D"
    readonly property color headerSurface: light ? "#F2E2D5" : "#2D1913"
    readonly property color footerSurface: light ? "#E9D5C6" : "#21130F"
    readonly property color statusSurface: light ? "#FFF9F2" : "#2B1A14"
    readonly property color diagramInk: light ? "#24130D" : "#F8EDE4"
    readonly property color diagramMuted: light ? "#62483B" : "#CBB5A7"
    readonly property color diagramSurface: light ? "#FFFCF8" : "#352019"
    readonly property color diagramSurfaceSoft: light ? "#E9D5C6" : "#42271E"
}
