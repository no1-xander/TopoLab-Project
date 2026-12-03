import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../components"

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true
    property var metricResult: ({})

    function calculateMetric() {
        metricResult = metricController.analyzeMetric(
            pointsField.text,
            distancesField.text,
            centerField.text,
            radiusField.text
        )
    }

    ScrollView {
        anchors.fill: parent
        clip: true
        contentWidth: availableWidth
        ScrollBar.vertical.policy: ScrollBar.AsNeeded

        ColumnLayout {
            width: parent.width
            spacing: Palette.pageGap

            PageHeading {
                Layout.fillWidth: true
                eyebrow: languageController.languageCode && languageController.translate("CHAPTER 02 / METRIC SPACES")
                title: languageController.languageCode && languageController.translate("Metric laboratory")
                description: languageController.languageCode && languageController.translate("Enter a finite distance table, verify the metric axioms, and calculate open and closed balls and the induced topology.")
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 12

                    Text {
                        text: languageController.languageCode && languageController.translate("01 / UNDERLYING SET")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }
                    TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                        id: pointsField
                        Layout.fillWidth: true
                        text: "a, b, c"
                        placeholderText: "a, b, c"
                        selectByMouse: true
                        onTextChanged: root.metricResult = ({})
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("02 / DISTANCE TABLE")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }
                    Text {
                        Layout.fillWidth: true
                        text: languageController.languageCode && languageController.translate("Enter every ordered pair exactly once, one per line: x, y, d(x,y). The table must include both d(x,y) and d(y,x).")
                        color: Palette.textSecondary
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                    TextArea {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextEdit.AlignLeft
                        id: distancesField
                        Layout.fillWidth: true
                        Layout.preferredHeight: 210
                        text: "a, a, 0\na, b, 1\na, c, 1\nb, a, 1\nb, b, 0\nb, c, 1\nc, a, 1\nc, b, 1\nc, c, 0"
                        selectByMouse: true
                        onTextChanged: root.metricResult = ({})
                        wrapMode: TextEdit.NoWrap
                        color: Palette.textPrimary
                        font.family: "Consolas"
                        font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                        background: Rectangle {
                            color: Palette.sidebar
                            radius: 9
                            border.color: distancesField.activeFocus ? Palette.cyan : Palette.border
                            border.width: 1
                        }
                    }

                    GridLayout {
                        Layout.fillWidth: true
                        columns: width > 620 ? 2 : 1
                        columnSpacing: 14
                        rowSpacing: 10
                        ColumnLayout {
                            Layout.fillWidth: true
                            Text {
                                text: languageController.languageCode && languageController.translate("BALL CENTRE")
                                color: Palette.textSecondary
                                font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                                font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.Bold
                            }
                            TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                                id: centerField
                                Layout.fillWidth: true
                                text: "a"
                                placeholderText: "a"
                                selectByMouse: true
                        onTextChanged: root.metricResult = ({})
                            }
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            Text {
                                text: languageController.languageCode && languageController.translate("RADIUS r > 0")
                                color: Palette.textSecondary
                                font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                                font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.Bold
                            }
                            TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                                id: radiusField
                                Layout.fillWidth: true
                                text: "1"
                                placeholderText: "1"
                                selectByMouse: true
                        onTextChanged: root.metricResult = ({})
                            }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        HoverButton {
                            text: languageController.languageCode && languageController.translate("Verify metric and calculate")
                            highlighted: true
                            onClicked: root.calculateMetric()
                        }
                        HoverButton {
                            text: languageController.languageCode && languageController.translate("Reset discrete example")
                            onClicked: {
                                pointsField.text = "a, b, c"
                                distancesField.text = "a, a, 0\na, b, 1\na, c, 1\nb, a, 1\nb, b, 0\nb, c, 1\nc, a, 1\nc, b, 1\nc, c, 0"
                                centerField.text = "a"
                                radiusField.text = "1"
                                root.calculateMetric()
                            }
                        }
                    }
                }
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 10
                    Text {
                        text: languageController.languageCode && languageController.translate("03 / AXIOM VERIFICATION")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }
                    Text {
                        Layout.fillWidth: true
                        text: languageController.languageCode && languageController.translate(root.metricResult.message || "Run the verification to inspect the result.")
                        color: root.metricResult.ok ? Palette.success : Palette.textSecondary
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                    Text {
                        Layout.fillWidth: true
                        visible: root.metricResult.ok === false && (root.metricResult.errors || []).length > 0
                        text: languageController.translate((root.metricResult.errors || []).join("\n"))
                        color: Palette.warning
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                    Text {
                        Layout.fillWidth: true
                        visible: root.metricResult.ok === true
                        text: languageController.languageCode && languageController.translate("M1 checks: ") + root.metricResult.separationChecks
                              + languageController.translate("    M2 checks: ") + root.metricResult.symmetryChecks
                              + languageController.translate("    M3 checks: ") + root.metricResult.triangleChecks
                        color: Palette.textSecondary
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale)
                    }
                }
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 11
                    Text {
                        text: languageController.languageCode && languageController.translate("04 / METRIC BALLS")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 12
                        ColumnLayout {
                            Layout.fillWidth: true
                            Text { text: languageController.languageCode && languageController.translate("OPEN BALL"); color: Palette.textSecondary; font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                            Text { LayoutMirroring.enabled: false; horizontalAlignment: Text.AlignLeft; text: root.metricResult.openBall || "—"; color: Palette.textPrimary; font.family: languageController.isRtl ? "Segoe UI" : Palette.displayFont; font.pixelSize: Palette.resultScaled(18, appearanceController.uiScale * languageController.fontScale) }
                            MathFormula { LayoutMirroring.enabled: false; Layout.fillWidth: true; Layout.preferredHeight: 32; expression: "d(x,y)<r"; pointSize: 16; centered: true }
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            Text { text: languageController.languageCode && languageController.translate("CLOSED BALL"); color: Palette.textSecondary; font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                            Text { LayoutMirroring.enabled: false; horizontalAlignment: Text.AlignLeft; text: root.metricResult.closedBall || "—"; color: Palette.textPrimary; font.family: languageController.isRtl ? "Segoe UI" : Palette.displayFont; font.pixelSize: Palette.resultScaled(18, appearanceController.uiScale * languageController.fontScale) }
                            MathFormula { LayoutMirroring.enabled: false; Layout.fillWidth: true; Layout.preferredHeight: 32; expression: "d(x,y)\\leq r"; pointSize: 16; centered: true }
                        }
                    }
                }
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 9
                    Text {
                        text: languageController.languageCode && languageController.translate("05 / INDUCED METRIC TOPOLOGY")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.1
                    }
                    Text {
                        Layout.fillWidth: true
                        visible: root.metricResult.ok === true
                        text: languageController.languageCode && languageController.translate("For a finite metric space, each singleton is open. Therefore the induced metric topology is the discrete topology P(X).")
                        color: Palette.textSecondary
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                    Repeater {
                        model: root.metricResult.metricTopology || []
                        delegate: Text {
                            required property string modelData
                            LayoutMirroring.enabled: false
                            horizontalAlignment: Text.AlignLeft
                            Layout.fillWidth: true
                            LayoutMirroring.enabled: false
                            horizontalAlignment: Text.AlignLeft
                            text: languageController.isolateLtr(modelData)
                            color: Palette.textPrimary
                            font.family: languageController.isRtl ? "Segoe UI" : Palette.displayFont
                            font.pixelSize: Palette.resultScaled(16, appearanceController.uiScale * languageController.fontScale)
                        }
                    }
                    Text {
                        Layout.fillWidth: true
                        visible: root.metricResult.ok === true
                        text: languageController.translate(root.metricResult.epsilonNetNote || "")
                        color: Palette.success
                        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }
        }
    }
}
