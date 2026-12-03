
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../theme/Palette.js" as Palette
import "../theme" as Theme
import "../components"

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true

    property var basisResult: ({})
    property var subbasisResult: ({})

    ScrollView {
        id: scrollView

        anchors.fill: parent
        clip: true
        contentWidth: availableWidth
        ScrollBar.vertical.policy: ScrollBar.AsNeeded

        ColumnLayout {
            width: scrollView.availableWidth
            spacing: Palette.pageGap

            PageHeading {
                Layout.fillWidth: true
                eyebrow: languageController.languageCode && languageController.translate("MATHEMATICAL WORKSPACE / 06")
                title: languageController.languageCode && languageController.translate("Basis laboratory")
                description: languageController.languageCode && languageController.translate("Construct bases and subbases, verify their properties, and generate the topologies they induce.")
            }

            // Underlying set
            PanelCard {
                Layout.fillWidth: true
                padding: Palette.cardPadding

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14

                    Text {
                        text: languageController.languageCode && languageController.translate("01 / UNDERLYING SET")
                        color: Theme.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Define the universe X")
                        color: Theme.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                        id: universeInput

                        Layout.fillWidth: true
                        text: "1, 2, 3"
                        placeholderText: languageController.translate("Example: 1, 2, 3")

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                        color: Theme.textPrimary
                        selectByMouse: true

                        background: Rectangle {
                            radius: 9
                            color: Theme.sidebar
                            border.color: universeInput.activeFocus
                                          ? Theme.cyan
                                          : Theme.border
                            border.width: 1
                        }

                        onActiveFocusChanged: {
                            if (activeFocus)
                                mathPad.targetField = universeInput
                        }

                        onTextChanged: {
                            basisResult = ({})
                            subbasisResult = ({})
                        }
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Separate elements with commas. The elements must be letters, numbers, or underscores.")
                        color: Theme.textSecondary
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                        Layout.fillWidth: true
                    }
                }
            }

            // Basis laboratory
            PanelCard {
                Layout.fillWidth: true
                padding: Palette.cardPadding

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14

                    Text {
                        text: languageController.languageCode && languageController.translate("02 / BASIS LABORATORY")
                        color: Theme.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Test a family of subsets")
                        color: Theme.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Enter one subset per line. The application checks the covering and intersection conditions.")
                        color: Theme.textSecondary
                        font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                        Layout.fillWidth: true
                    }

                    TextArea {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextEdit.AlignLeft
                        id: basisInput

                        Layout.fillWidth: true
                        Layout.preferredHeight: 125

                        text: "{1, 2}\n{2, 3}\n{2}"
                        placeholderText: "{1, 2}\n{2, 3}\n{2}"

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                        color: Theme.textPrimary
                        selectByMouse: true
                        wrapMode: TextEdit.NoWrap

                        background: Rectangle {
                            radius: 9
                            color: Theme.sidebar
                            border.color: basisInput.activeFocus
                                          ? Theme.cyan
                                          : Theme.border
                            border.width: 1
                        }

                        onActiveFocusChanged: {
                            if (activeFocus)
                                mathPad.targetField = basisInput
                        }

                        onTextChanged: basisResult = ({})
                    }

                    HoverButton {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 43

                        text: languageController.languageCode && languageController.translate("Check basis and generate topology")

                        onClicked: {
                            basisResult = basisController.analyzeBasis(
                                universeInput.text,
                                basisInput.text
                            )
                        }

                        contentItem: Text {
                            text: parent.text
                            color: Theme.parchment
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.DemiBold
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }

                        background: Rectangle {
                            radius: 9
                            color: parent.down ? Theme.terracotta
                                 : parent.hovered ? Theme.panelSoft : Theme.panelRaised
                            border.color: parent.activeFocus ? Theme.cyan : parent.hovered ? Theme.terracottaBright : Theme.terracotta
                            border.width: 1
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: basisResult.message !== undefined

                        text: languageController.translate(basisResult.message || "")

                        color: basisResult.ok === false
                               ? Theme.warning
                               : basisResult.isBasis
                                 ? Theme.success
                                 : Theme.warning

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                        wrapMode: Text.WordWrap
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: basisResult.isBasis === true

                        text: languageController.languageCode && languageController.translate("GENERATED TOPOLOGY τ")

                        color: Theme.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }

                    Rectangle {
                        Layout.fillWidth: true
                        implicitHeight: topologyColumn.implicitHeight + 20
                        visible: basisResult.isBasis === true

                        radius: 9
                        color: Theme.sidebar
                        border.color: Theme.border
                        border.width: 1

                        ColumnLayout {
                            id: topologyColumn

                            anchors.fill: parent
                            anchors.margins: 10
                            spacing: 9

                            Repeater {
                                model: basisResult.generatedTopology || []

                                delegate: Text {
                                    required property string modelData
                                    LayoutMirroring.enabled: false
                                    horizontalAlignment: Text.AlignLeft

                                    Layout.fillWidth: true
                                    text: modelData
                                    color: Theme.textPrimary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                                    font.pixelSize: Palette.resultScaled(16, appearanceController.uiScale * languageController.fontScale)
                                    wrapMode: Text.WordWrap
                                }
                            }
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: basisResult.ok === false
                                 && basisResult.errors
                                 && basisResult.errors.length > 0

                        text: (basisResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n")

                        color: Theme.warning
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }

            // Subbasis laboratory
            PanelCard {
                Layout.fillWidth: true
                padding: Palette.cardPadding

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14

                    Text {
                        text: languageController.languageCode && languageController.translate("03 / SUBBASIS LABORATORY")
                        color: Theme.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Generate a topology from a subbasis")
                        color: Theme.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Enter a family of subsets. TopoLab calculates all distinct finite intersections, then generates the topology.")
                        color: Theme.textSecondary
                        font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                        Layout.fillWidth: true
                    }

                    TextArea {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextEdit.AlignLeft
                        id: subbasisInput

                        Layout.fillWidth: true
                        Layout.preferredHeight: 110

                        text: "{1, 2}\n{2, 3}"
                        placeholderText: "{1, 2}\n{2, 3}"

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                        color: Theme.textPrimary
                        selectByMouse: true
                        wrapMode: TextEdit.NoWrap

                        background: Rectangle {
                            radius: 9
                            color: Theme.sidebar
                            border.color: subbasisInput.activeFocus
                                          ? Theme.cyan
                                          : Theme.border
                            border.width: 1
                        }

                        onActiveFocusChanged: {
                            if (activeFocus)
                                mathPad.targetField = subbasisInput
                        }

                        onTextChanged: subbasisResult = ({})
                    }

                    HoverButton {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 43

                        text: languageController.languageCode && languageController.translate("Generate topology from subbasis")

                        onClicked: {
                            subbasisResult = basisController.analyzeSubbasis(
                                universeInput.text,
                                subbasisInput.text
                            )
                        }

                        contentItem: Text {
                            text: parent.text
                            color: Theme.parchment
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.DemiBold
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }

                        background: Rectangle {
                            radius: 9
                            color: parent.down
                                   ? Theme.terracotta
                                   : Theme.panelRaised
                            border.color: Theme.terracotta
                            border.width: 1
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: subbasisResult.message !== undefined

                        text: languageController.translate(subbasisResult.message || "")

                        color: subbasisResult.ok === false
                               ? Theme.warning
                               : Theme.success

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                        wrapMode: Text.WordWrap
                    }

                    // Finite intersections
                    Text {
                        Layout.fillWidth: true
                        visible: subbasisResult.ok === true

                        text: languageController.languageCode && languageController.translate("FINITE INTERSECTIONS")

                        color: Theme.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }

                    Rectangle {
                        Layout.fillWidth: true
                        implicitHeight: intersectionsColumn.implicitHeight + 20
                        visible: subbasisResult.ok === true

                        radius: 9
                        color: Theme.sidebar
                        border.color: Theme.border
                        border.width: 1

                        ColumnLayout {
                            id: intersectionsColumn

                            anchors.fill: parent
                            anchors.margins: 10
                            spacing: 9

                            Repeater {
                                model: subbasisResult.finiteIntersections || []

                                delegate: Text {
                                    required property string modelData

                                    Layout.fillWidth: true
                                    text: modelData
                                    color: Theme.textPrimary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                                    font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                                    wrapMode: Text.WordWrap
                                }
                            }
                        }
                    }

                    // Generated topology
                    Text {
                        Layout.fillWidth: true
                        visible: subbasisResult.ok === true

                        text: languageController.languageCode && languageController.translate("GENERATED TOPOLOGY τ")

                        color: Theme.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }

                    Rectangle {
                        Layout.fillWidth: true
                        implicitHeight: subbasisTopologyColumn.implicitHeight + 20
                        visible: subbasisResult.ok === true

                        radius: 9
                        color: Theme.sidebar
                        border.color: Theme.border
                        border.width: 1

                        ColumnLayout {
                            id: subbasisTopologyColumn

                            anchors.fill: parent
                            anchors.margins: 10
                            spacing: 9

                            Repeater {
                                model: subbasisResult.generatedTopology || []

                                delegate: Text {
                                    required property string modelData

                                    Layout.fillWidth: true
                                    text: modelData
                                    color: Theme.textPrimary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                                    font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                                    wrapMode: Text.WordWrap
                                }
                            }
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: subbasisResult.ok === false
                                 && subbasisResult.errors
                                 && subbasisResult.errors.length > 0

                        text: (subbasisResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n")

                        color: Theme.warning
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }

            // Mathematical keyboard
            PanelCard {
                Layout.fillWidth: true
                padding: 12

                MathPad {
                    id: mathPad

                    Layout.fillWidth: true
                    Layout.preferredHeight: 185
                }
            }
        }
    }
}
