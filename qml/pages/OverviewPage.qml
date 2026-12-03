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

    signal navigateRequested(int pageIndex)

    property var actions: [
        { title: languageController.languageCode && languageController.translate("Space explorer"), detail: languageController.languageCode && languageController.translate("Build a finite space and inspect its topology."), icon: "network", page: 1, tag: languageController.languageCode && languageController.translate("START HERE") },
        { title: languageController.languageCode && languageController.translate("Set toolkit"), detail: languageController.languageCode && languageController.translate("Work with subsets, operations and set identities."), icon: "layers", page: 2, tag: languageController.languageCode && languageController.translate("SETS") },
        { title: languageController.languageCode && languageController.translate("Exercise & quiz"), detail: languageController.languageCode && languageController.translate("Practice the course with guided questions."), icon: "book-open", page: 3, tag: languageController.languageCode && languageController.translate("PRACTICE") },
        { title: languageController.languageCode && languageController.translate("Metric laboratory"), detail: languageController.languageCode && languageController.translate("Explore distances, balls and metric topologies."), icon: "ruler", page: 4, tag: languageController.languageCode && languageController.translate("METRICS") },
        { title: languageController.languageCode && languageController.translate("Basis laboratory"), detail: languageController.languageCode && languageController.translate("Test bases, subbases and generated topologies."), icon: "grid", page: 5, tag: languageController.languageCode && languageController.translate("STRUCTURE") },
        { title: languageController.languageCode && languageController.translate("Compactness lab"), detail: languageController.languageCode && languageController.translate("Study compactness and finite-intersection ideas."), icon: "compass", page: 6, tag: languageController.languageCode && languageController.translate("CHAPTER 3") }
    ]

    ScrollView {
        id: scroll
        anchors.fill: parent
        clip: true
        contentWidth: availableWidth
        ScrollBar.vertical.policy: ScrollBar.AsNeeded

        ColumnLayout {
            width: scroll.availableWidth
            spacing: Palette.space6

            PageHeading {
                Layout.fillWidth: true
                Layout.topMargin: Palette.space2
                eyebrow: languageController.languageCode && languageController.translate("YOUR MATHEMATICAL WORKSPACE")
                title: languageController.languageCode && languageController.translate("Make abstract spaces visible.")
                description: languageController.languageCode && languageController.translate("A focused place to build topological spaces, explore their structure, and connect every result to its definition.")
            }

            PanelCard {
                Layout.fillWidth: true
                Layout.preferredHeight: root.width > 720 ? 204 : 238
                padding: 24
                surfaceColor: Theme.panelSoft
                outlineColor: Theme.textSecondary

                RowLayout {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    spacing: 24

                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 10
                        Text {
                            text: languageController.languageCode && languageController.translate("BEGIN WITH A SPACE")
                            color: Theme.cyan
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.Bold
                            font.letterSpacing: 1.5
                        }
                        Text {
                            text: languageController.languageCode && languageController.translate("Explore the topology of a set.")
                            color: Theme.textPrimary
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                            font.pixelSize: Palette.scaled(29, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.DemiBold
                            wrapMode: Text.WordWrap
                            Layout.fillWidth: true
                        }
                        Text {
                            text: languageController.languageCode && languageController.translate("Enter X and a topology τ. Validate the axioms, choose a subset, then see how its interior, closure and boundary relate.")
                            color: Theme.textSecondary
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                            wrapMode: Text.WordWrap
                            Layout.fillWidth: true
                        }
                        ActionButton {
                            label: languageController.languageCode && languageController.translate("Open space explorer")
                            iconName: "arrow-up-right"
                            primary: true
                            onClicked: root.navigateRequested(1)
                        }
                    }

                    Rectangle {
                        Layout.preferredWidth: root.width > 720 ? 164 : 0
                        Layout.minimumWidth: 0
                        Layout.maximumWidth: root.width > 720 ? 164 : 0
                        Layout.preferredHeight: 148
                        radius: 22
                        color: Theme.textPrimary
                        border.color: Theme.textSecondary
                        border.width: 1
                        visible: root.width > 720

                        Icon {
                            anchors.centerIn: parent
                            name: "network"
                            iconSize: 76
                            iconOpacity: 0.95
                        }
                        Rectangle {
                            width: 12; height: 12; radius: 6
                            color: Theme.cyan
                            anchors.right: parent.right
                            anchors.top: parent.top
                            anchors.rightMargin: 23
                            anchors.topMargin: 24
                        }
                        Rectangle {
                            width: 9; height: 9; radius: 5
                            color: Theme.terracottaBright
                            anchors.left: parent.left
                            anchors.bottom: parent.bottom
                            anchors.leftMargin: 28
                            anchors.bottomMargin: 26
                        }
                    }
                }
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                Text {
                    text: languageController.languageCode && languageController.translate("QUICK ACTIONS")
                    color: Theme.textPrimary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                    font.weight: Font.Bold
                    font.letterSpacing: 0.8
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: languageController.languageCode && languageController.translate("Choose a workspace")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                }
            }

            GridLayout {
                id: actionGrid
                Layout.fillWidth: true
                columns: width >= 880 ? 3 : (width >= 570 ? 2 : 1)
                columnSpacing: Palette.space3
                rowSpacing: Palette.space3

                Repeater {
                    model: root.actions
                    delegate: Rectangle {
                        id: actionCard
                        required property var modelData
                        Layout.fillWidth: true
                        Layout.preferredHeight: root.width >= 570 ? 116 : 132
                        radius: Palette.radiusLarge
                        color: actionMouse.containsMouse ? Theme.panelRaised : Theme.panel
                        border.color: actionMouse.containsMouse ? Theme.terracottaBright : Theme.border
                        border.width: 1

                        RowLayout {
                            anchors.fill: parent
                            anchors.margins: Palette.space4
                            spacing: Palette.space3

                            Rectangle {
                                Layout.preferredWidth: 44
                                Layout.preferredHeight: 44
                                radius: 13
                                color: Theme.panelSoft
                                border.color: Theme.border
                                border.width: 1
                                Icon {
                                    anchors.centerIn: parent
                                    name: actionCard.modelData.icon
                                    iconSize: 25
                                }
                            }

                            ColumnLayout {
                                Layout.fillWidth: true
                                spacing: 4
                                Text {
                                    text: actionCard.modelData.tag
                                    color: Theme.cyan
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                    font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Bold
                                    font.letterSpacing: 1.0
                                }
                                Text {
                                    text: actionCard.modelData.title
                                    color: Theme.textPrimary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                    font.pixelSize: Palette.scaled(14, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.DemiBold
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                                Text {
                                    text: actionCard.modelData.detail
                                    color: Theme.textSecondary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                            }

                            Icon { name: "arrow-up-right"; iconSize: 17; iconOpacity: 0.75 }
                        }

                        MouseArea {
                            id: actionMouse
                            anchors.fill: parent
                            hoverEnabled: true
                            cursorShape: Qt.PointingHandCursor
                            onClicked: root.navigateRequested(actionCard.modelData.page)
                        }

                        Behavior on color { ColorAnimation { duration: 140 } }
                        Behavior on border.color { ColorAnimation { duration: 140 } }
                    }
                }
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 18
                RowLayout {
                    Layout.fillWidth: true
                    spacing: 14
                    Icon { name: "sparkles"; iconSize: 28 }
                    ColumnLayout {
                        Layout.fillWidth: true
                        spacing: 4
                        Text {
                            text: languageController.languageCode && languageController.translate("A mathematical tool, not just a calculator.")
                            color: Theme.textPrimary
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                            font.pixelSize: Palette.scaled(19, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.DemiBold
                        }
                        Text {
                            text: languageController.languageCode && languageController.translate("TopoLab is designed to make the structure behind each result visible: the set, the topology, and the definitions that connect them.")
                            color: Theme.textSecondary
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                            wrapMode: Text.WordWrap
                            Layout.fillWidth: true
                        }
                    }
                }
            }

            Item { Layout.preferredHeight: Palette.space3 }
        }
    }
}
