import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../components"

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true
    property var operationFormulas: [
        "A \\cup B", "A \\cap B", "A \\setminus B",
        "E \\setminus A", "\\mathcal{P}(A)", "A \\times B",
        "A \\subseteq B", "A = B", "A \\cap B = \\varnothing"
    ]
    property var resultData: ({
        "ok": false, "result": "",
        "message": "Choose an operation and calculate.", "explanation": ""
    })

    function runCalculation() {
        resultData = setController.calculate(
            operationBox.currentIndex, firstSetField.text,
            secondSetField.text, universeField.text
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
                eyebrow: languageController.languageCode && languageController.translate("CHAPTER 01 / INTERACTIVE WORKSPACE")
                title: languageController.languageCode && languageController.translate("Set theory toolkit")
                description: languageController.languageCode && languageController.translate("Calculate finite set operations directly with the Chapter 1 mathematical engine. Enter elements separated by commas, for example: a, b, c.")
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14
                    Text {
                        text: languageController.languageCode && languageController.translate("OPERATION")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }
                    ComboBox {
                        id: operationBox
                        Layout.fillWidth: true
                        model: [
                            "Union  ·  A ∪ B",
                            "Intersection  ·  A ∩ B",
                            "Difference  ·  A \\ B",
                            "Complement  ·  E \\ A",
                            "Power set  ·  P(A)",
                            "Cartesian product  ·  A × B",
                            "Subset test  ·  A ⊆ B",
                            "Equality test  ·  A = B",
                            "Disjointness test"
                        ]
                        onCurrentIndexChanged: root.resultData = ({
                            "ok": false, "result": "",
                            "message": "Press Calculate to run the selected operation.",
                            "explanation": ""
                        })
                    }
                    MathFormula {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 48
                        expression: root.operationFormulas[operationBox.currentIndex] || ""
                        pointSize: 25
                        formulaColor: Palette.cyan
                    }
                    GridLayout {
                        Layout.fillWidth: true
                        columns: width > 680 ? 2 : 1
                        columnSpacing: 14
                        rowSpacing: 12
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 6
                            Text {
                                text: languageController.languageCode && languageController.translate("SET A")
                                color: Palette.textSecondary
                                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.DemiBold
                            }
                            TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                                id: firstSetField
                                Layout.fillWidth: true
                                text: "a, b"
                                placeholderText: "a, b, c"
                                selectByMouse: true
                                onTextChanged: root.resultData = ({ ok: false, result: "", message: "Inputs changed. Press Calculate to update the result.", explanation: "" })
                            }
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            visible: operationBox.currentIndex !== 3
                                     && operationBox.currentIndex !== 4
                            spacing: 6
                            Text {
                                text: languageController.languageCode && languageController.translate("SET B")
                                color: Palette.textSecondary
                                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.DemiBold
                            }
                            TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                                id: secondSetField
                                Layout.fillWidth: true
                                text: "b, c"
                                placeholderText: "b, c"
                                selectByMouse: true
                                onTextChanged: root.resultData = ({ ok: false, result: "", message: "Inputs changed. Press Calculate to update the result.", explanation: "" })
                            }
                        }
                        ColumnLayout {
                            Layout.fillWidth: true
                            visible: operationBox.currentIndex === 3
                            spacing: 6
                            Text {
                                text: languageController.languageCode && languageController.translate("UNIVERSE E")
                                color: Palette.textSecondary
                                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.DemiBold
                            }
                            TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                                id: universeField
                                Layout.fillWidth: true
                                text: "a, b, c, d"
                                placeholderText: "a, b, c, d"
                                selectByMouse: true
                                onTextChanged: root.resultData = ({ ok: false, result: "", message: "Inputs changed. Press Calculate to update the result.", explanation: "" })
                            }
                        }
                    }
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 12
                        HoverButton {
                            text: languageController.languageCode && languageController.translate("Calculate")
                            highlighted: true
                            onClicked: root.runCalculation()
                        }
                        HoverButton {
                            text: languageController.languageCode && languageController.translate("Reset example")
                            onClicked: {
                                firstSetField.text = "a, b"
                                secondSetField.text = "b, c"
                                universeField.text = "a, b, c, d"
                                operationBox.currentIndex = 0
                                root.runCalculation()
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
                    RowLayout {
                        Layout.fillWidth: true
                        Text {
                            text: languageController.languageCode && languageController.translate("RESULT")
                            color: Palette.cyan
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.Bold
                            font.letterSpacing: 1.2
                        }
                        Item { Layout.fillWidth: true }
                        Rectangle {
                            radius: 8
                            color: root.resultData.ok ? Palette.cyanSoft : Palette.panelRaised
                            implicitWidth: statusLabel.implicitWidth + 18
                            implicitHeight: statusLabel.implicitHeight + 8
                            Text {
                                id: statusLabel
                                anchors.centerIn: parent
                                text: languageController.translate(root.resultData.ok ? "CALCULATED" : "READY")
                                color: root.resultData.ok ? Palette.success : Palette.textSecondary
                                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                font.pixelSize: Palette.resultScaled(9, appearanceController.uiScale * languageController.fontScale)
                                font.weight: Font.Bold
                            }
                        }
                    }
                    Text {
                        Layout.fillWidth: true
                        text: languageController.translate(root.resultData.message || "")
                        color: root.resultData.ok ? Palette.success : Palette.warning
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                    TextArea {
                        LayoutMirroring.enabled: false
                        horizontalAlignment: TextEdit.AlignLeft
                        Layout.fillWidth: true
                        Layout.preferredHeight: Math.max(110, contentHeight + 28)
                        readOnly: true
                        selectByMouse: true
                        wrapMode: TextEdit.Wrap
                        text: root.resultData.result ? languageController.isolateLtr(root.resultData.result) : languageController.translate("Your result will appear here.")
                        color: Palette.textPrimary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(16, appearanceController.uiScale * languageController.fontScale)
                        background: Rectangle {
                            color: Palette.sidebar
                            radius: 10
                            border.color: Palette.border
                            border.width: 1
                        }
                    }
                    Text {
                        Layout.fillWidth: true
                        visible: (root.resultData.explanation || "").length > 0
                        text: languageController.translate(root.resultData.explanation || "")
                        color: Palette.textSecondary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 16
                Text {
                    Layout.fillWidth: true
                    text: languageController.languageCode && languageController.translate("Scope note: this workspace currently computes finite sets whose elements are simple labels. It does not enumerate infinite sets, intervals, or symbolic expressions. The power-set and Cartesian-product views include size limits to keep the interface responsive.")
                    color: Palette.parchmentMuted
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                    wrapMode: Text.WordWrap
                }
            }
        }
    }
}
