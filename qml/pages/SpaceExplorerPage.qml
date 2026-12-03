
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../theme/Palette.js" as Palette
import "../components"

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true

    property var validationResult: ({})
    property var analysisResult: ({})
    property var pointResult: ({})
    property var hausdorffResult: ({})

    ScrollView {
        id: scrollView

        anchors.fill: parent
        clip: true
        contentWidth: availableWidth - 14
        ScrollBar.vertical.policy: ScrollBar.AsNeeded

        ColumnLayout {
            width: scrollView.availableWidth - 14
            spacing: Palette.pageGap

            PageHeading {
                Layout.fillWidth: true
                eyebrow: languageController.languageCode && languageController.translate("MATHEMATICAL WORKSPACE / 01")
                title: languageController.languageCode && languageController.translate("Space explorer")
                description: languageController.languageCode && languageController.translate("Define a finite topological space, validate its topology, and explore its topological operators.")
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
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Define the universe X")
                        color: Palette.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                        id: universeInput

                        Layout.fillWidth: true
                        placeholderText: languageController.translate("Example: a, b, c")
                        text: "a, b, c"
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                        color: Palette.textPrimary
                        selectByMouse: true

                        background: Rectangle {
                            radius: 9
                            color: Palette.sidebar
                            border.color: universeInput.activeFocus
                                          ? Palette.cyan
                                          : Palette.border
                            border.width: 1
                        }

                        onActiveFocusChanged: {
                            if (activeFocus)
                                mathPad.targetField = universeInput
                        }

                        onTextChanged: {
                            root.validationResult = ({})
                            root.analysisResult = ({})
                            root.pointResult = ({})
                            root.hausdorffResult = ({})
                        }
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Separate elements using commas. Example: a, b, c")
                        color: Palette.textSecondary
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                    }
                }
            }

            // Proposed topology
            PanelCard {
                Layout.fillWidth: true
                padding: Palette.cardPadding

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14

                    Text {
                        text: languageController.languageCode && languageController.translate("02 / TOPOLOGY FAMILY")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Define the family of open sets τ")
                        color: Palette.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Enter one subset per line. Use ∅ for the empty set (no elements), and X for the whole universe.")
                        color: Palette.textSecondary
                        font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                        Layout.fillWidth: true
                    }

                    TextArea {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextEdit.AlignLeft
                        id: topologyInput

                        Layout.fillWidth: true
                        Layout.preferredHeight: 135

                        text: "∅\n{a}\n{a,b}\nX"
                        placeholderText: "∅\n{a}\n{a,b}\nX"

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                        color: Palette.textPrimary
                        selectByMouse: true
                        wrapMode: TextEdit.NoWrap

                        background: Rectangle {
                            radius: 9
                            color: Palette.sidebar
                            border.color: topologyInput.activeFocus
                                          ? Palette.cyan
                                          : Palette.border
                            border.width: 1
                        }

                        onActiveFocusChanged: {
                            if (activeFocus)
                                mathPad.targetField = topologyInput
                        }

                        onTextChanged: {
                            root.validationResult = ({})
                            root.analysisResult = ({})
                            root.pointResult = ({})
                            root.hausdorffResult = ({})
                        }
                    }

                    HoverButton {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 43

                        text: languageController.languageCode && languageController.translate("Validate topology")

                        onClicked: {
                            validationResult =
                                topologyController.validateTopology(
                                    universeInput.text,
                                    topologyInput.text
                                )

                            analysisResult = ({})
                            pointResult = ({})
                            hausdorffResult = ({})
                        }

                        contentItem: Text {
                            text: parent.text
                            color: Palette.parchment
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.DemiBold
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }

                        background: Rectangle {
                            radius: 9
                            color: parent.down ? Palette.terracotta
                                 : parent.hovered ? Palette.panelSoft : Palette.panelRaised
                            border.color: parent.activeFocus ? Palette.cyan : parent.hovered ? Palette.terracottaBright : Palette.terracotta
                            border.width: 1
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: validationResult.message !== undefined

                        text: languageController.translate(validationResult.message || "")
                        color: validationResult.isTopology
                               ? Palette.success
                               : Palette.warning
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                        wrapMode: Text.WordWrap
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: (validationResult.errors || []).length > 0

                        text: (validationResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n")

                        color: Palette.textSecondary
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }

            // Subset analysis
            PanelCard {
                Layout.fillWidth: true
                padding: Palette.cardPadding

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14

                    Text {
                        text: languageController.languageCode && languageController.translate("03 / TOPOLOGICAL OPERATORS")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Explore a subset A")
                        color: Palette.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                        id: subsetInput

                        Layout.fillWidth: true
                        placeholderText: languageController.translate("Example: {b}")
                        text: "{b}"
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                        color: Palette.textPrimary
                        selectByMouse: true

                        background: Rectangle {
                            radius: 9
                            color: Palette.sidebar
                            border.color: subsetInput.activeFocus
                                          ? Palette.cyan
                                          : Palette.border
                            border.width: 1
                        }

                        onActiveFocusChanged: {
                            if (activeFocus)
                                mathPad.targetField = subsetInput
                        }

                        onTextChanged: root.analysisResult = ({})
                    }

                    HoverButton {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 43

                        text: languageController.languageCode && languageController.translate("Calculate operators")
                        enabled: validationResult.isTopology === true

                        onClicked: {
                            analysisResult =
                                topologyController.analyzeSubset(
                                    universeInput.text,
                                    topologyInput.text,
                                    subsetInput.text
                                )
                        }

                        contentItem: Text {
                            text: parent.text
                            color: Palette.parchment
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.DemiBold
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }

                        background: Rectangle {
                            radius: 9
                            color: !parent.enabled ? Palette.panelRaised : parent.down ? Palette.terracotta : parent.hovered ? Palette.terracottaBright : Palette.terracotta
                            border.color: parent.activeFocus ? Palette.cyan : parent.hovered ? Palette.parchment : Palette.border
                            border.width: 1
                        }
                    }

                    GridLayout {
                        Layout.fillWidth: true
                        columns: 3
                        columnSpacing: 9
                        rowSpacing: 9
                        visible: root.analysisResult.ok === true

                        SetResultCard {
                            Layout.fillWidth: true
                            label: languageController.languageCode && languageController.translate("INTERIOR")
                            value: String(root.analysisResult.interior || "∅")
                            explanation: "Largest open subset contained in A."
                        }
                        SetResultCard {
                            Layout.fillWidth: true
                            label: languageController.languageCode && languageController.translate("CLOSURE")
                            value: String(root.analysisResult.closure || "∅")
                            explanation: "Smallest closed set containing A."
                            accent: Palette.success
                        }
                        SetResultCard {
                            Layout.fillWidth: true
                            label: languageController.languageCode && languageController.translate("BOUNDARY")
                            value: String(root.analysisResult.boundary || "∅")
                            explanation: "Closure of A, excluding its interior."
                            accent: Palette.warning
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: root.analysisResult.ok === true
                        text: languageController.languageCode && languageController.translate("ADDITIONAL PROPERTIES")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 0.7
                    }

                    GridLayout {
                        Layout.fillWidth: true
                        columns: 2
                        columnSpacing: 9
                        rowSpacing: 9
                        visible: root.analysisResult.ok === true

                        SetResultCard {
                            Layout.fillWidth: true
                            label: languageController.languageCode && languageController.translate("COMPLEMENT IN X")
                            value: String(root.analysisResult.complement || "∅")
                            explanation: "All points of X that are not in A."
                            accent: Palette.warning
                        }
                        SetResultCard {
                            Layout.fillWidth: true
                            label: languageController.languageCode && languageController.translate("ACCUMULATION POINTS")
                            value: String(root.analysisResult.accumulationPoints || "∅")
                            explanation: "Every neighbourhood meets A at a point other than itself."
                        }
                        SetResultCard {
                            Layout.fillWidth: true
                            label: languageController.languageCode && languageController.translate("ISOLATED POINTS")
                            value: String(root.analysisResult.isolatedPoints || "∅")
                            explanation: "Points with a neighbourhood meeting A only there."
                            accent: Palette.success
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            radius: 11
                            color: Palette.sidebar
                            border.color: Palette.border
                            implicitHeight: 92
                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 12
                                spacing: 6
                                Text {
                                    text: languageController.languageCode && languageController.translate("OPEN / CLOSED STATUS")
                                    color: Palette.cyan
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Bold
                                }
                                Text {
                                    Layout.fillWidth: true
                                    text: languageController.translate("Open: ") + languageController.translate(root.analysisResult.isOpen ? "Yes" : "No")
                                          + "     " + languageController.translate("Closed: ") + languageController.translate(root.analysisResult.isClosed ? "Yes" : "No")
                                          + "\n" + languageController.translate("Clopen (both): ") + languageController.translate(root.analysisResult.isClopen ? "Yes" : "No")
                                    color: Palette.textPrimary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                    font.pixelSize: Palette.resultScaled(14, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Medium
                                    wrapMode: Text.WordWrap
                                }
                            }
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            Layout.columnSpan: 2
                            radius: 11
                            color: Palette.sidebar
                            border.color: Palette.border
                            implicitHeight: Math.max(76, closedSetsFlow.implicitHeight + 54)

                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 12
                                spacing: 9

                                RowLayout {
                                    Layout.fillWidth: true
                                    spacing: 8

                                    Text {
                                        text: languageController.languageCode && languageController.translate("CLOSED SETS IN τ")
                                        color: Palette.cyan
                                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                                        font.weight: Font.Bold
                                        font.letterSpacing: 0.5
                                    }

                                    Item { Layout.fillWidth: true }

                                    Text {
                                        text: (root.analysisResult.closedSets || []).length + " " + languageController.translate("sets")
                                        color: Palette.textSecondary
                                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                        font.pixelSize: Palette.resultScaled(10, appearanceController.uiScale * languageController.fontScale)
                                    }
                                }

                                Flow {
                                    id: closedSetsFlow
                                    Layout.fillWidth: true
                                    spacing: 12
                                    flow: Flow.LeftToRight
                                    Layout.preferredHeight: childrenRect.height

                                    Repeater {
                                        model: root.analysisResult.closedSets || []

                                        delegate: Rectangle {
                                            required property var modelData
                                            property string setLabel: String(modelData)

                                            radius: 8
                                            color: Palette.panelRaised
                                            border.color: Palette.border
                                            border.width: 1
                                            implicitWidth: setChipText.implicitWidth + 22
                                            implicitHeight: 36

                                            RowLayout {
                                                id: setChipText
                                                anchors.centerIn: parent
                                                LayoutMirroring.enabled: false
                                                spacing: 5

                                                Text {
                                                    visible: parent.parent.setLabel === "∅"
                                                    text: "∅"
                                                    color: Palette.cyan
                                                    font.family: "Segoe UI Symbol"
                                                    font.pixelSize: Palette.scaled(19, appearanceController.uiScale * languageController.fontScale)
                                                    font.weight: Font.Black
                                                    font.bold: true
                                                    verticalAlignment: Text.AlignVCenter
                                                }

                                                Text {
                                                    text: parent.parent.setLabel === "∅"
                                                          ? languageController.translate("Empty set")
                                                          : languageController.isolateLtr(parent.parent.setLabel)
                                                    color: Palette.textPrimary
                                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                                                    font.pixelSize: Palette.scaled(14, appearanceController.uiScale * languageController.fontScale)
                                                    font.weight: Font.DemiBold
                                                    verticalAlignment: Text.AlignVCenter
                                                }
                                            }
                                        }
                                    }

                                    Text {
                                        visible: (root.analysisResult.closedSets || []).length === 0
                                        text: languageController.languageCode && languageController.translate("No closed sets were returned.")
                                        color: Palette.textSecondary
                                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                                    }
                                }
                            }
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: analysisResult.ok === false

                        text: analysisResult.errors
                              ? (analysisResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n")
                              : languageController.translate(analysisResult.message || "")

                        color: Palette.warning
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }

            // Finite-space visual map
            TopologyDiagram {
                Layout.fillWidth: true
                Layout.preferredHeight: 610
                Layout.minimumHeight: 560
                visible: root.validationResult.isTopology === true
                universeText: universeInput.text
                topologyText: topologyInput.text
                subsetText: subsetInput.text
                analysisResult: root.analysisResult
            }

            // Neighborhood laboratory
            PanelCard {
                Layout.fillWidth: true
                padding: Palette.cardPadding

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14

                    Text {
                        text: languageController.languageCode && languageController.translate("04 / NEIGHBORHOOD LABORATORY")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Explore the neighborhoods of a point")
                        color: Palette.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    TextField {
            LayoutMirroring.enabled: false
            horizontalAlignment: TextInput.AlignLeft
                        id: pointInput
                        Layout.fillWidth: true

                        text: "b"
                        placeholderText: languageController.translate("Example: b")

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(15, appearanceController.uiScale * languageController.fontScale)
                        color: Palette.textPrimary
                        selectByMouse: true

                        background: Rectangle {
                            radius: 9
                            color: Palette.sidebar
                            border.color: pointInput.activeFocus
                                          ? Palette.cyan
                                          : Palette.border
                            border.width: 1
                        }

                        onActiveFocusChanged: {
                            if (activeFocus)
                                mathPad.targetField = pointInput
                        }

                        onTextChanged: root.pointResult = ({})
                    }

                    HoverButton {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 43

                        text: languageController.languageCode && languageController.translate("Calculate neighborhoods")
                        enabled: root.validationResult.isTopology === true

                        onClicked: {
                            root.pointResult = topologyController.analyzePoint(
                                universeInput.text,
                                topologyInput.text,
                                pointInput.text
                            )
                        }

                        contentItem: Text {
                            text: parent.text
                            color: Palette.parchment
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }

                        background: Rectangle {
                            radius: 9
                            color: parent.enabled
                                   ? Palette.terracotta
                                   : Palette.panelRaised
                            border.color: Palette.border
                            border.width: 1
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: root.pointResult.ok === true

                        text: languageController.languageCode && languageController.translate("Neighborhoods of ") + root.pointResult.point +
                              " (each line is a set containing the selected point):\n\n"
                              + (root.pointResult.neighborhoods || []).map(function (n, i) {
                                  return (i + 1) + ".  " + n
                              }).join("\n")

                        color: Palette.success
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                        font.pixelSize: Palette.resultScaled(15, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: root.pointResult.ok === false

                        text: (root.pointResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n")

                        color: Palette.warning
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }


            PanelCard {
                Layout.fillWidth: true
                padding: Palette.cardPadding

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 14

                    Text {
                        text: languageController.languageCode && languageController.translate("05 / HAUSDORFF LABORATORY")
                        color: Palette.cyan
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 1.2
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Test the separation property")
                        color: Palette.textPrimary
                        font.pixelSize: Palette.scaled(Palette.sectionTitleSize, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                    }

                    Text {
                        text: languageController.languageCode && languageController.translate("Check whether every pair of distinct points has disjoint open neighborhoods.")
                        color: Palette.textSecondary
                        font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                        Layout.fillWidth: true
                    }

                    HoverButton {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 43

                        text: languageController.languageCode && languageController.translate("Check Hausdorff property")
                        enabled: root.validationResult.isTopology === true

                        onClicked: {
                            root.hausdorffResult = topologyController.analyzeHausdorff(
                                universeInput.text,
                                topologyInput.text
                            )
                        }

                        contentItem: Text {
                            text: parent.text
                            color: Palette.parchment
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }

                        background: Rectangle {
                            radius: 9
                            color: parent.enabled
                                   ? Palette.terracotta
                                   : Palette.panelRaised
                            border.color: Palette.border
                            border.width: 1
                        }
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: root.hausdorffResult.ok === true

                        text: languageController.translate(root.hausdorffResult.message +
                              (root.hausdorffResult.isHausdorff
                               ? "\nAll distinct pairs have been separated."
                               : "\nPairs that cannot be separated: " +
                                 (root.hausdorffResult.inseparablePairs || []).join(", ")))

                        color: root.hausdorffResult.isHausdorff
                               ? Palette.success
                               : Palette.warning

                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }

                    Text {
                        Layout.fillWidth: true
                        visible: root.hausdorffResult.ok === false

                        text: (root.hausdorffResult.errors || []).map(function(item) { return languageController.translate(item) }).join("\n")

                        color: Palette.warning
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }
            }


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
