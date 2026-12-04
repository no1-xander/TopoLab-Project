import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Window
import "theme/Palette.js" as Palette
import "theme"
import "components"

ApplicationWindow {
    id: window
    visible: true
    width: 1440
    height: 920
    minimumWidth: 980
    minimumHeight: 700
    title: languageController.languageCode && languageController.translate("TopoLab — Interactive Topology Laboratory")
    color: Theme.canvas

    // Give native Qt Quick Controls the same palette as custom QML components.
    // Without this, ComboBox, TextArea, dialogs, and menus can fall back to
    // the platform's stark black/white defaults.
    palette.window: Theme.canvas
    palette.windowText: Theme.textPrimary
    palette.base: Theme.inputSurface
    palette.alternateBase: Theme.panelRaised
    palette.text: Theme.inputText
    palette.button: Theme.panelRaised
    palette.buttonText: Theme.textPrimary
    palette.brightText: Theme.textPrimary
    palette.highlight: Theme.cyan
    palette.highlightedText: Theme.textDark
    palette.placeholderText: Theme.inputPlaceholder
    palette.toolTipBase: Theme.panelRaised
    palette.toolTipText: Theme.textPrimary
    palette.mid: Theme.border
    palette.dark: Theme.sidebar
    palette.light: Theme.panelSoft

    property string creatorName: languageController.isRtl ? "صلاح الدين بورقبة" : "Salah Eddine Bouragba"
    property string appDescription: languageController.languageCode && languageController.translate("An interactive laboratory for learning and exploring topology.")
    property real uiScale: appearanceController.uiScale

    Component.onCompleted: Theme.setLightMode(appearanceController.isLight)

    property int activePage: 0
    property var backHistory: []
    property var forwardHistory: []
    readonly property bool canGoBack: backHistory.length > 0
    readonly property bool canGoForward: forwardHistory.length > 0

    function navigateTo(pageIndex) {
        if (pageIndex < 0 || pageIndex >= pageFiles.length || pageIndex === activePage)
            return
        var back = backHistory.slice(0)
        back.push(activePage)
        backHistory = back.slice(-40)
        forwardHistory = []
        activePage = pageIndex
    }

    function goBack() {
        if (!canGoBack)
            return
        var back = backHistory.slice(0)
        var previous = back.pop()
        var forward = forwardHistory.slice(0)
        forward.push(activePage)
        backHistory = back
        forwardHistory = forward.slice(-40)
        activePage = previous
    }

    function goForward() {
        if (!canGoForward)
            return
        var forward = forwardHistory.slice(0)
        var next = forward.pop()
        var back = backHistory.slice(0)
        back.push(activePage)
        backHistory = back.slice(-40)
        forwardHistory = forward
        activePage = next
    }
    property var pageTitles: [
        languageController.languageCode && languageController.translate("Overview"),
        languageController.languageCode && languageController.translate("Space explorer"),
        languageController.languageCode && languageController.translate("Set toolkit"),
        languageController.languageCode && languageController.translate("Exercise & quiz"),
        languageController.languageCode && languageController.translate("Metric laboratory"),
        languageController.languageCode && languageController.translate("Basis laboratory"),
        languageController.languageCode && languageController.translate("Compactness laboratory")
    ]
    property var pageSubtitles: [
        languageController.languageCode && languageController.translate("A workspace for mathematical exploration"),
        languageController.languageCode && languageController.translate("Define X and inspect a proposed topology"),
        languageController.languageCode && languageController.translate("Build the set operations used throughout topology"),
        languageController.languageCode && languageController.translate("Study course exercises and test your understanding"),
        languageController.languageCode && languageController.translate("Explore distances, balls, and metric topologies"),
        languageController.languageCode && languageController.translate("Validate bases, explore subbases, and generate topologies"),
        languageController.languageCode && languageController.translate("Study compactness, induced subspaces, and the finite-intersection property"),
    ]
    property var pageFiles: [
        "pages/OverviewPage.qml",
        "pages/SpaceExplorerPage.qml",
        "pages/SetToolkitPage.qml",
        "pages/ProofLabPage.qml",
        "pages/MetricLabPage.qml",
        "pages/BasisLabPage.qml",
        "pages/CompactnessLabPage.qml"
    ]

    Rectangle {
        anchors.fill: parent
        color: Theme.canvas

        RowLayout {
            anchors.fill: parent
            layoutDirection: languageController.isRtl ? Qt.RightToLeft : Qt.LeftToRight
            spacing: 0

            // Left navigation rail.
            Rectangle {
                id: sidebar
                Layout.preferredWidth: window.width < 1180 ? 220 : 252
                Layout.minimumWidth: 216
                Layout.maximumWidth: 252
                Layout.fillHeight: true
                color: Theme.sidebar
                border.width: 0

                ColumnLayout {
                    LayoutMirroring.enabled: languageController.isRtl
                    LayoutMirroring.childrenInherit: true
                    anchors.fill: parent
                    anchors.leftMargin: 18
                    anchors.rightMargin: 18
                    anchors.topMargin: 21
                    anchors.bottomMargin: 16
                    spacing: 7

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 11
                        Rectangle {
                            width: 39; height: 39; radius: 12
                            color: Theme.terracotta
                            border.color: "#D17A58"; border.width: 1
                            Text { anchors.centerIn: parent; text: "τ"; color: Theme.sidebarText; font.pixelSize: Palette.scaled(27, appearanceController.uiScale * languageController.fontScale); font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont }
                        }
                        ColumnLayout {
                            spacing: 1
                            Text { Layout.fillWidth: true; text: "TopoLab"; color: Theme.sidebarText; font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont; font.pixelSize: Palette.scaled(22, appearanceController.uiScale * languageController.fontScale); font.weight: Font.DemiBold; font.letterSpacing: 0.2; wrapMode: Text.WordWrap }
                            Text { Layout.fillWidth: true; text: languageController.languageCode && languageController.translate("INTERACTIVE TOPOLOGY LAB"); color: Theme.sidebarMuted; font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale); font.letterSpacing: 0.8; wrapMode: Text.WordWrap }
                        }
                    }

                    Rectangle {
                        Layout.fillWidth: true
                        Layout.topMargin: 21
                        Layout.bottomMargin: 18
                        height: 1
                        color: Theme.sidebarBorder
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("WORKSPACE")
                        color: Theme.sidebarMuted
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.5
                        Layout.leftMargin: 8
                        Layout.bottomMargin: 9
                    }

                    NavItem { Layout.fillWidth: true; label: languageController.languageCode && languageController.translate("Overview"); iconName: "home"; active: window.activePage === 0; onActivated: window.navigateTo(0) }

                    Text {
                        text: languageController.languageCode && languageController.translate("MATHEMATICAL TOOLS")
                        color: Theme.sidebarMuted
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.5
                        Layout.leftMargin: 8
                        Layout.topMargin: 21
                        Layout.bottomMargin: 9
                    }

                    NavItem { Layout.fillWidth: true; label: languageController.languageCode && languageController.translate("Space explorer"); iconName: "network"; active: window.activePage === 1; onActivated: window.navigateTo(1) }
                    NavItem { Layout.fillWidth: true; label: languageController.languageCode && languageController.translate("Basis laboratory"); iconName: "grid"; active: window.activePage === 5; onActivated: window.navigateTo(5) }
                    NavItem { Layout.fillWidth: true; label: languageController.languageCode && languageController.translate("Set toolkit"); iconName: "layers"; active: window.activePage === 2; onActivated: window.navigateTo(2) }
                    NavItem { Layout.fillWidth: true; label: languageController.languageCode && languageController.translate("Exercise & quiz"); iconName: "book-open"; active: window.activePage === 3; onActivated: window.navigateTo(3) }
                    NavItem { Layout.fillWidth: true; label: languageController.languageCode && languageController.translate("Metric laboratory"); iconName: "ruler"; active: window.activePage === 4; onActivated: window.navigateTo(4) }
                    NavItem { Layout.fillWidth: true; label: languageController.languageCode && languageController.translate("Compactness laboratory"); iconName: "compass"; active: window.activePage === 6; onActivated: window.navigateTo(6) }

                    Item { Layout.fillHeight: true }

                    Rectangle {
                        Layout.fillWidth: true
                        height: 1
                        color: Theme.sidebarBorder
                        Layout.bottomMargin: 13
                    }

                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: Math.max(76, statusContent.implicitHeight + 22)
                        radius: 12
                        color: Theme.sidebarPanel
                        border.color: Theme.sidebarBorder
                        border.width: 1
                        ColumnLayout {
                            id: statusContent
                            anchors.fill: parent
                            anchors.margins: 11
                            spacing: 4
                            RowLayout {
                                Text { text: languageController.languageCode && languageController.translate("ENGINE STATUS"); color: Theme.sidebarMuted; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.letterSpacing: 1.1; font.weight: Font.Bold }
                                Item { Layout.fillWidth: true }
                                Rectangle { width: 6; height: 6; radius: 3; color: Theme.success }
                            }
                            Text { text: languageController.languageCode && languageController.translate("Interactive math workspace"); color: Theme.sidebarText; font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale); font.weight: Font.DemiBold }
                            Text { text: languageController.languageCode && languageController.translate("Finite-space engine: ready"); color: Theme.sidebarMuted; font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale) }
                        }
                    }
                    Text {
                        text: languageController.languageCode && languageController.translate("TOPOLAB  ·  VERSION ") + Qt.application.version
                        color: Theme.sidebarMuted
                        font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                        font.letterSpacing: 0.8
                        Layout.topMargin: 13
                        Layout.leftMargin: 3
                    }
                }
            }

            // Main content region.
            ColumnLayout {
                id: mainArea
                LayoutMirroring.enabled: languageController.isRtl
                LayoutMirroring.childrenInherit: true
                Layout.fillWidth: true
                Layout.fillHeight: true
                spacing: 0

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: Math.max(84, pageHeaderContent.implicitHeight + 24)
                    color: Theme.headerSurface
                    border.width: 0

                    RowLayout {
                        id: pageHeaderContent
                        anchors.fill: parent
                        layoutDirection: languageController.isRtl ? Qt.RightToLeft : Qt.LeftToRight
                        anchors.leftMargin: window.width < 1180 ? 18 : 27
                        anchors.rightMargin: window.width < 1180 ? 18 : 28
                        spacing: 18

                        ColumnLayout {
                            Layout.fillWidth: true
                            Layout.minimumWidth: 120
                            Layout.maximumWidth: 520
                            spacing: 3
                            Text {
                                text: window.pageTitles[window.activePage]
                                color: Theme.textPrimary
                                font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                                font.pixelSize: Palette.scaled(22, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.DemiBold
                                wrapMode: Text.WordWrap
                                Layout.fillWidth: true
                            }
                            Text {
                                text: window.pageSubtitles[window.activePage]
                                color: Theme.textSecondary
                                font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                                wrapMode: Text.WordWrap
                                Layout.fillWidth: true
                            }
                        }

                        Item { Layout.fillWidth: true }

                        HoverButton {
                            Layout.preferredWidth: 36
                            Layout.minimumWidth: 36
                            Layout.maximumWidth: 36
                            Layout.preferredHeight: 36
                            Layout.minimumHeight: 36
                            Layout.maximumHeight: 36
                            enabled: window.canGoBack
                            onClicked: window.goBack()
                            ToolTip.visible: hovered
                            ToolTip.text: languageController.languageCode && languageController.translate("Go back (Alt+Left / Mouse 4)")
                            background: Rectangle {
                                radius: 10
                                color: parent.down ? Theme.panelSoft : (parent.hovered && parent.enabled ? Theme.panelRaised : "transparent")
                                border.color: parent.hovered && parent.enabled ? Theme.terracottaBright : Theme.border
                                border.width: 1
                                opacity: parent.enabled ? 1 : 0.42
                            }
                            contentItem: Text {
                                text: "‹"
                                color: Theme.textPrimary
                                font.pixelSize: Palette.scaled(27, appearanceController.uiScale * languageController.fontScale)
                                horizontalAlignment: Text.AlignHCenter
                                verticalAlignment: Text.AlignVCenter
                            }
                        }

                        HoverButton {
                            Layout.preferredWidth: 36
                            Layout.preferredHeight: 36
                            enabled: window.canGoForward
                            onClicked: window.goForward()
                            ToolTip.visible: hovered
                            ToolTip.text: languageController.languageCode && languageController.translate("Go forward (Alt+Right / Mouse 5)")
                            background: Rectangle {
                                radius: 10
                                color: parent.down ? Theme.panelSoft : (parent.hovered && parent.enabled ? Theme.panelRaised : "transparent")
                                border.color: parent.hovered && parent.enabled ? Theme.terracottaBright : Theme.border
                                border.width: 1
                                opacity: parent.enabled ? 1 : 0.42
                            }
                            contentItem: Text {
                                text: "›"
                                color: Theme.textPrimary
                                font.pixelSize: Palette.scaled(27, appearanceController.uiScale * languageController.fontScale)
                                horizontalAlignment: Text.AlignHCenter
                                verticalAlignment: Text.AlignVCenter
                            }
                        }

                        HoverButton {
                            id: settingsButton
                            Layout.preferredWidth: 40
                            Layout.minimumWidth: 40
                            Layout.maximumWidth: 40
                            Layout.preferredHeight: 40
                            Layout.minimumHeight: 40
                            Layout.maximumHeight: 40
                            ToolTip.visible: hovered
                            ToolTip.text: languageController.languageCode && languageController.translate("Settings")
                            onClicked: settingsPopup.open()
                            contentItem: Text {
                                text: "⚙"
                                color: Theme.textPrimary
                                font.family: "Segoe UI Symbol"
                                font.pixelSize: 21
                                horizontalAlignment: Text.AlignHCenter
                                verticalAlignment: Text.AlignVCenter
                            }
                        }

                        HoverButton {
                            Layout.preferredWidth: 174
                            Layout.minimumWidth: 154
                            Layout.maximumWidth: 174
                            Layout.preferredHeight: Math.max(40, appInfoContent.implicitHeight + 18)
                            Layout.minimumHeight: 40
                            onClicked: appInfoDialog.open()
                            background: Rectangle {
                                radius: Palette.radiusMedium
                                color: parent.down ? Theme.panelSoft : Theme.panelRaised
                                border.color: parent.hovered ? Theme.terracottaBright : Theme.border
                                border.width: 1
                                Behavior on color { ColorAnimation { duration: 140 } }
                            }
                            contentItem: RowLayout {
                                id: appInfoContent
                                anchors.fill: parent
                                anchors.leftMargin: 10
                                anchors.rightMargin: 10
                                spacing: 8
                                Icon {
                                    name: "help-circle"
                                    iconSize: 20
                                    iconOpacity: 0.95
                                    Layout.alignment: Qt.AlignVCenter
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate("Application info")
                                    color: Theme.textPrimary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                    font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.DemiBold
                                    horizontalAlignment: Text.AlignHCenter
                                    verticalAlignment: Text.AlignVCenter
                                    wrapMode: Text.WordWrap
                                    elide: Text.ElideNone
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                }
                            }
                        }
                    }

                    Rectangle {
                        anchors.bottom: parent.bottom
                        width: parent.width
                        height: 1
                        color: Theme.border
                    }
                }

                Item {
                    id: pageHost
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    Layout.margins: window.width < 1180 ? 16 : 25

                    Loader {
                        id: pageLoader
                        anchors.fill: parent
                        source: window.pageFiles[window.activePage]
                        asynchronous: false
                        onStatusChanged: {
                            if (status === Loader.Error)
                                console.error("TopoLab could not load workspace:", source)
                        }
                    }

                    Rectangle {
                        anchors.fill: parent
                        visible: pageLoader.status === Loader.Error
                        color: Theme.canvas

                        ColumnLayout {
                            anchors.centerIn: parent
                            width: Math.min(460, parent.width - 48)
                            spacing: 14

                            Text {
                                text: languageController.languageCode && languageController.translate("This workspace could not be loaded.")
                                color: Theme.textPrimary
                                font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                                font.pixelSize: Palette.scaled(24, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.DemiBold
                                wrapMode: Text.WordWrap
                                Layout.fillWidth: true
                            }
                            Text {
                                text: languageController.languageCode && languageController.translate("TopoLab is still running. Check the application terminal for the QML error, then return to Overview or try another workspace.")
                                color: Theme.textSecondary
                                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                                wrapMode: Text.WordWrap
                                Layout.fillWidth: true
                            }
                            ActionButton {
                                label: languageController.languageCode && languageController.translate("Return to Overview")
                                primary: true
                                onClicked: window.navigateTo(0)
                            }
                        }
                    }
                }

                Connections {
                    target: pageLoader.item
                    ignoreUnknownSignals: true
                    function onNavigateRequested(pageIndex) {
                        if (pageIndex >= 0 && pageIndex < window.pageFiles.length)
                            window.navigateTo(pageIndex)
                    }
                }

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 29
                    color: Theme.footerSurface
                    RowLayout {
                        anchors.fill: parent
                        layoutDirection: languageController.isRtl ? Qt.RightToLeft : Qt.LeftToRight
                        anchors.leftMargin: 27
                        anchors.rightMargin: 27
                        Text {
                            text: pageLoader.status === Loader.Ready ? languageController.translate("PAGE READY")
                                  : pageLoader.status === Loader.Error ? languageController.translate("PAGE ERROR")
                                  : pageLoader.status === Loader.Loading ? languageController.translate("LOADING") : languageController.translate("STARTING")
                            color: pageLoader.status === Loader.Error ? Theme.danger
                                   : pageLoader.status === Loader.Ready ? Theme.success
                                   : Theme.warning
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.Bold
                            font.letterSpacing: 1
                        }
                        Text { text: "·"; color: Theme.textSecondary; font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale) }
                        Text { text: languageController.languageCode && languageController.translate("Local session"); color: Theme.textSecondary; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale) }
                        Item { Layout.fillWidth: true }
                        Text { text: languageController.languageCode && languageController.translate("COURSE WORKSPACE  /  CHAPTERS 1–3"); color: Theme.textSecondary; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.letterSpacing: 0.7 }
                    }
                }
            }
        }
    }

    Popup {
        id: settingsPopup
        parent: Overlay.overlay
        x: languageController.isRtl ? 170 : window.width - width - 170
        y: 72
        width: 318
        padding: 18
        background: Rectangle {
            color: Theme.panel
            radius: Palette.radiusLarge
            border.color: Theme.border
            border.width: 1
        }

        contentItem: ColumnLayout {
            LayoutMirroring.enabled: languageController.isRtl
            LayoutMirroring.childrenInherit: true
            spacing: 13

            RowLayout {
                Layout.fillWidth: true
                Text {
                    text: languageController.languageCode && languageController.translate("Settings")
                    color: Theme.textPrimary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                    font.pixelSize: Palette.scaled(17, appearanceController.uiScale * languageController.fontScale)
                    font.weight: Font.DemiBold
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: "⚙"
                    color: Theme.terracottaBright
                    font.pixelSize: Palette.scaled(17, appearanceController.uiScale * languageController.fontScale)
                }
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.border
            }

            Text {
                text: languageController.languageCode && languageController.translate("Appearance")
                color: Theme.textPrimary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                font.weight: Font.DemiBold
            }

            HoverButton {
                Layout.fillWidth: true
                text: languageController.languageCode && languageController.translate(
                    appearanceController.isLight ? "Switch to dark mode" : "Switch to light mode"
                )
                highlighted: appearanceController.isLight
                onClicked: appearanceController.setLightMode(!appearanceController.isLight)
            }

            Text {
                Layout.fillWidth: true
                text: languageController.languageCode && languageController.translate("Use the light or dark appearance for the workspace.")
                color: Theme.textSecondary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                wrapMode: Text.WordWrap
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.border
            }

            Text {
                text: languageController.languageCode && languageController.translate("Font size")
                color: Theme.textPrimary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                font.weight: Font.DemiBold
            }

            RowLayout {
                Layout.fillWidth: true
                Text {
                    text: languageController.languageCode && languageController.translate("Interface text size")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: Math.round(window.uiScale * 100) + "%"
                    color: Theme.cyan
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                    font.weight: Font.Bold
                }
            }

            Slider {
                id: fontScaleSlider
                Layout.fillWidth: true
                from: 0.85
                to: 1.15
                stepSize: 0.05
                value: window.uiScale
                onMoved: appearanceController.setUiScale(value)
            }

            RowLayout {
                Layout.fillWidth: true
                Text {
                    text: languageController.languageCode && languageController.translate("Compact")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: languageController.languageCode && languageController.translate("Large")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                }
                HoverButton {
                    text: languageController.languageCode && languageController.translate("Reset")
                    onClicked: appearanceController.setUiScale(1.0)
                    background: Rectangle {
                        radius: 7
                        color: parent.down ? Theme.panelSoft : parent.hovered ? Theme.panelSoft : Theme.panelRaised
                        border.color: parent.activeFocus ? Theme.cyan : parent.hovered ? Theme.terracottaBright : Theme.border
                    }
                    contentItem: Text {
                        text: parent.text
                        color: Theme.textPrimary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        horizontalAlignment: Text.AlignHCenter
                        verticalAlignment: Text.AlignVCenter
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.border
            }

            Text {
                text: languageController.languageCode && languageController.translate("Language")
                color: Theme.textPrimary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                font.weight: Font.DemiBold
            }

            ComboBox {
                id: languageSelector
                Layout.fillWidth: true
                model: ["🇬🇧  English", "🇫🇷  Français", "🇩🇿  العربية"]
                currentIndex: languageController.languageCode === "fr" ? 1
                              : languageController.languageCode === "ar" ? 2 : 0
                onActivated: {
                    languageController.setLanguage(index === 1 ? "fr" : index === 2 ? "ar" : "en")
                }
            }

            Text {
                Layout.fillWidth: true
                text: languageController.languageCode && languageController.translate("Your language preference is saved and applied immediately.")
                color: Theme.textSecondary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                wrapMode: Text.WordWrap
            }

            Connections {
                target: languageController
                function onLanguageChanged() {
                    languageSelector.currentIndex = languageController.languageCode === "fr" ? 1
                                                    : languageController.languageCode === "ar" ? 2 : 0
                }
            }
        }
    }

    Shortcut { sequence: "Alt+Left"; onActivated: window.goBack() }
    Shortcut { sequence: "Alt+Right"; onActivated: window.goForward() }

    Connections {
        target: navigationController
        function onBackRequested() { window.goBack() }
        function onForwardRequested() { window.goForward() }
    }

    Connections {
        target: appearanceController
        function onThemeChanged() { Theme.setLightMode(appearanceController.isLight) }
    }

    Dialog {
        id: appInfoDialog
        parent: Overlay.overlay
        anchors.centerIn: parent
        modal: true
        title: languageController.languageCode && languageController.translate("About TopoLab")
        width: Math.min(440, window.width - 40)
        padding: 24

        background: Rectangle {
            color: Theme.panel
            radius: Palette.radiusLarge
            border.color: Theme.border
            border.width: 1
        }

        contentItem: ColumnLayout {
            LayoutMirroring.enabled: languageController.isRtl
            LayoutMirroring.childrenInherit: true
            spacing: 12

            RowLayout {
                Layout.fillWidth: true
                spacing: 13

                Rectangle {
                    Layout.preferredWidth: 48
                    Layout.preferredHeight: 48
                    radius: 14
                    color: Theme.terracotta
                    Text {
                        anchors.centerIn: parent
                        text: "τ"
                        color: Theme.textPrimary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                        font.pixelSize: Palette.scaled(31, appearanceController.uiScale * languageController.fontScale)
                    }
                }

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 2
                    Text {
                        text: "TopoLab"
                        color: Theme.textPrimary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                        font.pixelSize: Palette.scaled(25, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }
                    Text {
                        text: languageController.languageCode && languageController.translate("INTERACTIVE TOPOLOGY LABORATORY")
                        color: Theme.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }
                }
            }

            Text {
                Layout.fillWidth: true
                text: window.appDescription
                color: Theme.textSecondary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(Palette.bodyLargeSize, appearanceController.uiScale * languageController.fontScale)
                wrapMode: Text.WordWrap
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.border
            }

            Text {
                text: languageController.languageCode && languageController.translate("CREATED BY")
                color: Theme.cyan
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(Palette.labelSize, appearanceController.uiScale * languageController.fontScale)
                font.weight: Font.Bold
                font.letterSpacing: 1.2
            }

            Text {
                text: window.creatorName
                color: Theme.textPrimary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                font.pixelSize: Palette.scaled(21, appearanceController.uiScale * languageController.fontScale)
                font.weight: Font.DemiBold
            }

            Text {
                text: languageController.languageCode && languageController.translate("Version ") + Qt.application.version + (languageController.languageCode && languageController.translate("  ·  Built with Python, PySide6 and Qt Quick"))
                color: Theme.textSecondary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                wrapMode: Text.WordWrap
                Layout.fillWidth: true
            }
        }

        footer: DialogButtonBox {
            standardButtons: DialogButtonBox.Ok
            alignment: Qt.AlignRight
            onAccepted: appInfoDialog.accept()
            background: Rectangle { color: "transparent" }
            delegate: HoverButton {
                background: Rectangle {
                    radius: 8
                    color: parent.down ? Theme.terracotta : parent.hovered ? Theme.terracottaBright : Theme.terracotta
                    border.color: parent.activeFocus ? Theme.cyan : "transparent"
                    border.width: parent.activeFocus ? 1.4 : 0
                }
                contentItem: Text {
                    text: parent.text
                    color: Theme.textPrimary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                    font.weight: Font.DemiBold
                    horizontalAlignment: Text.AlignHCenter
                    verticalAlignment: Text.AlignVCenter
                }
            }
        }
    }
}
