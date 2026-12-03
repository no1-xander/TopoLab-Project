import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../components"

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true
    property var spaceResult: ({})
    property var subsetResult: ({})
    property var fipResult: ({})

    function analyzeSpace() {
        spaceResult = compactnessController.analyzeSpace(universeField.text, topologyField.text)
        subsetResult = ({})
        fipResult = ({})
    }
    function analyzeSubset() {
        subsetResult = compactnessController.analyzeSubset(universeField.text, topologyField.text, subsetField.text)
        spaceResult = ({})
        fipResult = ({})
    }
    function analyzeFIP() {
        fipResult = compactnessController.analyzeFIP(universeField.text, topologyField.text, familyField.text)
        spaceResult = ({})
        subsetResult = ({})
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
                eyebrow: languageController.languageCode && languageController.translate("CHAPTER 03 / COMPACT SPACES")
                title: languageController.languageCode && languageController.translate("Compactness laboratory")
                description: languageController.languageCode && languageController.translate("Investigate compactness in finite topological spaces, construct induced subspaces, and test the finite-intersection property.")
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 11
                    Text { text: languageController.languageCode && languageController.translate("01 / DEFINE THE TOPOLOGICAL SPACE"); color: Palette.cyan; font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont; font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold; font.letterSpacing: 1.1 }
                    Text { text: languageController.languageCode && languageController.translate("Underlying set X"); color: Palette.textPrimary; font.pixelSize: Palette.scaled(14, appearanceController.uiScale * languageController.fontScale); font.weight: Font.DemiBold }
                    TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                        id: universeField
                        Layout.fillWidth: true
                        text: "a, b"
                        placeholderText: "a, b, c"
                        selectByMouse: true
                        onTextChanged: {
                            root.spaceResult = ({})
                            root.subsetResult = ({})
                            root.fipResult = ({})
                        }
                    }
                    Text { text: languageController.languageCode && languageController.translate("Topology τ — enter one open set per line. Use ∅ for the empty set and X for the whole space."); color: Palette.textSecondary; font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; Layout.fillWidth: true }
                    TextArea {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextEdit.AlignLeft
                        id: topologyField
                        Layout.fillWidth: true
                        Layout.preferredHeight: 145
                        text: "∅\n{a}\n{b}\nX"
                        selectByMouse: true
                        color: Palette.textPrimary
                        font.family: "Consolas"
                        background: Rectangle { color: Palette.sidebar; radius: 9; border.color: topologyField.activeFocus ? Palette.cyan : Palette.border; border.width: 1 }
                        onTextChanged: {
                            root.spaceResult = ({})
                            root.subsetResult = ({})
                            root.fipResult = ({})
                        }
                    }
                    RowLayout {
                        Layout.fillWidth: true
                        HoverButton { text: languageController.languageCode && languageController.translate("Analyze compactness"); highlighted: true; onClicked: root.analyzeSpace() }
                        HoverButton {
                            text: languageController.languageCode && languageController.translate("Load indiscrete example")
                            onClicked: { universeField.text = "a, b"; topologyField.text = "∅\nX"; root.analyzeSpace() }
                        }
                        HoverButton {
                            text: languageController.languageCode && languageController.translate("Load discrete example")
                            onClicked: { universeField.text = "a, b"; topologyField.text = "∅\n{a}\n{b}\nX"; root.analyzeSpace() }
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
                    Text { text: languageController.languageCode && languageController.translate("02 / SPACE CLASSIFICATION"); color: Palette.cyan; font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold; font.letterSpacing: 1.1 }
                    Text { Layout.fillWidth: true; text: languageController.translate(root.spaceResult.message || "Analyze a valid finite topology to see the result."); color: root.spaceResult.ok ? Palette.success : Palette.textSecondary; font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    Text { Layout.fillWidth: true; visible: root.spaceResult.ok === false; text: (root.spaceResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n"); color: Palette.warning; font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    GridLayout {
                        Layout.fillWidth: true
                        columns: width > 600 ? 3 : 1
                        rowSpacing: 8
                        Repeater {
                            model: [
                                { label: languageController.languageCode && languageController.translate("Hausdorff"), key: "isHausdorff" },
                                { label: languageController.languageCode && languageController.translate("Open-cover compact"), key: "isOpenCoverCompact" },
                                { label: languageController.languageCode && languageController.translate("Compact (course definition)"), key: "isCompact" }
                            ]
                            delegate: Rectangle {
                                required property var modelData
                                Layout.fillWidth: true
                                implicitHeight: 58
                                radius: 9
                                color: Palette.sidebar
                                border.color: Palette.border
                                Column {
                                    anchors.fill: parent
                                    anchors.margins: 9
                                    spacing: 4
                                    Text { text: modelData.label; color: Palette.textSecondary; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale) }
                                    Text { text: root.spaceResult.ok ? languageController.translate(root.spaceResult[modelData.key] ? "YES" : "NO") : "—"; color: root.spaceResult.ok ? (root.spaceResult[modelData.key] ? Palette.success : Palette.warning) : Palette.textSecondary; font.pixelSize: Palette.resultScaled(15, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                                }
                            }
                        }
                    }
                    Text { Layout.fillWidth: true; visible: root.spaceResult.ok === true; text: languageController.translate(root.spaceResult.scopeNote || ""); color: Palette.textSecondary; font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                }
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 10
                    Text { text: languageController.languageCode && languageController.translate("03 / SUBSPACE COMPACTNESS"); color: Palette.cyan; font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold; font.letterSpacing: 1.1 }
                    Text { text: languageController.languageCode && languageController.translate("Subset A"); color: Palette.textPrimary; font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale) }
                    TextField { id: subsetField; Layout.fillWidth: true; text: "{a}"; placeholderText: "{a, b}"; selectByMouse: true; onTextChanged: root.subsetResult = ({}) }
                    HoverButton { text: languageController.languageCode && languageController.translate("Analyze induced subspace"); highlighted: true; onClicked: root.analyzeSubset() }
                    Text { Layout.fillWidth: true; text: languageController.translate(root.subsetResult.message || "Enter A ⊆ X and analyze its induced topology."); color: root.subsetResult.ok ? Palette.success : Palette.textSecondary; font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    Text { Layout.fillWidth: true; visible: root.subsetResult.ok === false; text: (root.subsetResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n"); color: Palette.warning; font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    Text { visible: root.subsetResult.ok === true; text: languageController.languageCode && languageController.translate("Induced topology τ_A"); color: Palette.textSecondary; font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                    Repeater {
                        model: root.subsetResult.inducedTopology || []
                        delegate: Text {
                            required property string modelData
                            LayoutMirroring.enabled: false
                            horizontalAlignment: Text.AlignLeft
                            text: modelData
                            color: modelData === "∅" ? Palette.cyan : Palette.textPrimary
                            font.family: modelData === "∅" ? "Segoe UI Symbol" : (languageController.isRtl ? "Readex Pro" : Palette.displayFont)
                            font.pixelSize: Palette.resultScaled(modelData === "∅" ? 22 : 16, appearanceController.uiScale * languageController.fontScale)
                            font.weight: modelData === "∅" ? Font.Black : Font.Normal
                            font.bold: modelData === "∅"
                        }
                    }
                    Text { Layout.fillWidth: true; visible: root.subsetResult.ok === true; text: languageController.translate("Closed in X: ") + languageController.translate(root.subsetResult.isClosed ? "YES" : "NO") + "     " + languageController.translate("Compact as a subspace: ") + languageController.translate(root.subsetResult.isCompact ? "YES" : "NO"); color: Palette.textPrimary; font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale) }
                    Text { Layout.fillWidth: true; visible: root.subsetResult.ok === true; text: languageController.translate("Compact-subset-is-closed theorem applies: ") + languageController.translate(root.subsetResult.compactClosedTheoremApplies ? "YES (ambient X is Hausdorff)" : "NO (ambient X is not Hausdorff)"); color: Palette.textSecondary; font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                }
            }

            PanelCard {
                Layout.fillWidth: true
                padding: 20
                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 10
                    Text { text: languageController.languageCode && languageController.translate("04 / FINITE-INTERSECTION PROPERTY"); color: Palette.cyan; font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold; font.letterSpacing: 1.1 }
                    Text { text: languageController.languageCode && languageController.translate("Enter a finite family of closed subsets, one per line."); color: Palette.textSecondary; font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    TextArea {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextEdit.AlignLeft
                        id: familyField
                        Layout.fillWidth: true
                        Layout.preferredHeight: 110
                        text: "{a}\n{a, b}"
                        selectByMouse: true
                        onTextChanged: root.fipResult = ({})
                        color: Palette.textPrimary
                        font.family: "Consolas"
                        background: Rectangle { color: Palette.sidebar; radius: 9; border.color: familyField.activeFocus ? Palette.cyan : Palette.border; border.width: 1 }
                    }
                    HoverButton { text: languageController.languageCode && languageController.translate("Check FIP"); highlighted: true; onClicked: root.analyzeFIP() }
                    Text { Layout.fillWidth: true; text: languageController.translate(root.fipResult.message || "The checker verifies closedness and all nonempty finite intersections in your entered family."); color: root.fipResult.ok ? (root.fipResult.hasFIP ? Palette.success : Palette.warning) : Palette.textSecondary; font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    Text { Layout.fillWidth: true; visible: root.fipResult.ok === true; text: languageController.translate("Total intersection: ") + languageController.isolateLtr(root.fipResult.totalIntersection) + "     " + languageController.translate("Nonempty: ") + languageController.translate(root.fipResult.totalIntersectionNonempty ? "YES" : "NO") + "     " + languageController.translate("Checks: ") + root.fipResult.finiteIntersectionChecks; color: Palette.textPrimary; font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    Text { Layout.fillWidth: true; visible: root.fipResult.ok === false || (root.fipResult.errors || []).length > 0; text: (root.fipResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n"); color: Palette.warning; font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                    Text { Layout.fillWidth: true; visible: root.fipResult.ok === true; text: languageController.translate(root.fipResult.scopeNote || ""); color: Palette.textSecondary; font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                }
            }

            Text {
                Layout.fillWidth: true
                text: languageController.languageCode && languageController.translate("Mathematical scope: this page computes explicit finite examples. General results such as Heine–Borel, Heine–Cantor, and compactness of arbitrary infinite spaces belong to the proof library and cannot be established by finite enumeration.")
                color: Palette.textSecondary
                font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                wrapMode: Text.WordWrap
            }
        }
    }
}
