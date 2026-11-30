import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "."

Item {
    id: root

    property string universeText: ""
    property string topologyText: ""
    property string subsetText: ""
    property var analysisResult: ({})
    property var layerOptions: []

    readonly property var regionColors: [
        "#E58A68", "#70C6C5", "#A995E8", "#E2B65F",
        "#D78EB4", "#8EBB83", "#7FADE0", "#D69A70",
        "#A7A1C8", "#C2B16C", "#72B6A2", "#D47D7D"
    ]

    implicitHeight: diagramCard.implicitHeight
    implicitWidth: diagramCard.implicitWidth

    function parseUniverse() {
        var source = universeText.trim()
        if (source.startsWith("{") && source.endsWith("}"))
            source = source.slice(1, -1)
        if (!source.length)
            return []
        return source.split(",").map(function (item) {
            return item.trim()
        }).filter(function (item) { return item.length > 0 })
    }

    function parseSet(source) {
        var value = String(source || "").trim()
        if (value === "∅" || value === "{}" || value.length === 0)
            return []
        if (value === "X" || value === "Y")
            return parseUniverse()
        if (value.startsWith("{") && value.endsWith("}"))
            value = value.slice(1, -1)
        return value.split(",").map(function (item) {
            return item.trim()
        }).filter(function (item) { return item.length > 0 })
    }

    function formatSet(items) {
        return items.length ? "{" + items.join(", ") + "}" : "∅"
    }

    function appendLayer(target, label, members, kind) {
        if (!members || members.length === 0)
            return
        target.push({
            label: label + "  " + formatSet(members),
            members: members,
            kind: kind,
            color: regionColors[target.length % regionColors.length],
            visible: true
        })
    }

    function refreshLayers() {
        var next = []
        var subset = parseSet(subsetText)
        appendLayer(next, "Subset A", subset, "subset")

        if (analysisResult && analysisResult.ok === true) {
            appendLayer(next, "Interior A", parseSet(analysisResult.interior), "interior")
            appendLayer(next, "Closure A", parseSet(analysisResult.closure), "closure")
            appendLayer(next, "Boundary A", parseSet(analysisResult.boundary), "boundary")
        }

        var universe = parseUniverse()
        var lines = topologyText.split(/\r?\n/)
        var openIndex = 0
        var closedIndex = 0
        for (var i = 0; i < lines.length; ++i) {
            var line = lines[i].trim()
            if (!line.length)
                continue
            var openMembers = parseSet(line)
            if (openMembers.length > 0) {
                openIndex += 1
                appendLayer(next, "Open τ" + openIndex, openMembers, "open")
            }

            var complement = universe.filter(function (point) {
                return openMembers.indexOf(point) < 0
            })
            if (complement.length > 0) {
                closedIndex += 1
                appendLayer(next, "Closed F" + closedIndex, complement, "closed")
            }
        }

        layerOptions = next
        diagramCanvas.requestPaint()
    }

    function setLayerVisible(index, isVisible) {
        if (index < 0 || index >= layerOptions.length)
            return
        var updated = layerOptions.slice(0)
        var existing = updated[index]
        updated[index] = {
            label: existing.label,
            members: existing.members,
            kind: existing.kind,
            color: existing.color,
            visible: isVisible
        }
        layerOptions = updated
        diagramCanvas.requestPaint()
    }

    // A stable, gently scattered layout: it looks organic but never jumps
    // around when the user toggles a region or resizes the window.
    function pointAt(index, count, canvasWidth, canvasHeight) {
        var columns = Math.max(1, Math.ceil(Math.sqrt(count * canvasWidth / Math.max(1, canvasHeight))))
        var rows = Math.max(1, Math.ceil(count / columns))
        var cellWidth = (canvasWidth - 64) / columns
        var cellHeight = (canvasHeight - 64) / rows
        var column = index % columns
        var row = Math.floor(index / columns)
        var jitterX = Math.sin((index + 1) * 12.9898) * 0.17
        var jitterY = Math.sin((index + 1) * 78.233) * 0.17
        return {
            x: 32 + (column + 0.5 + jitterX) * cellWidth,
            y: 32 + (row + 0.5 + jitterY) * cellHeight
        }
    }

    function cross(origin, a, b) {
        return (a.x - origin.x) * (b.y - origin.y)
             - (a.y - origin.y) * (b.x - origin.x)
    }

    function convexHull(points) {
        if (points.length <= 1)
            return points.slice(0)
        var sorted = points.slice(0).sort(function (a, b) {
            return a.x === b.x ? a.y - b.y : a.x - b.x
        })
        var lower = []
        for (var i = 0; i < sorted.length; ++i) {
            while (lower.length >= 2 &&
                   cross(lower[lower.length - 2], lower[lower.length - 1], sorted[i]) <= 0)
                lower.pop()
            lower.push(sorted[i])
        }
        var upper = []
        for (var j = sorted.length - 1; j >= 0; --j) {
            while (upper.length >= 2 &&
                   cross(upper[upper.length - 2], upper[upper.length - 1], sorted[j]) <= 0)
                upper.pop()
            upper.push(sorted[j])
        }
        lower.pop()
        upper.pop()
        return lower.concat(upper)
    }

    function drawRegion(ctx, points, color) {
        if (points.length === 0)
            return
        ctx.save()
        ctx.strokeStyle = color
        ctx.fillStyle = color
        ctx.lineWidth = 2
        ctx.lineJoin = "round"
        ctx.lineCap = "round"

        if (points.length === 1) {
            ctx.globalAlpha = 0.13
            ctx.beginPath()
            ctx.arc(points[0].x, points[0].y, 25, 0, Math.PI * 2)
            ctx.fill()
            ctx.globalAlpha = 0.78
            ctx.stroke()
        } else if (points.length === 2) {
            ctx.globalAlpha = 0.12
            ctx.lineWidth = 42
            ctx.beginPath()
            ctx.moveTo(points[0].x, points[0].y)
            ctx.lineTo(points[1].x, points[1].y)
            ctx.stroke()
            ctx.globalAlpha = 0.78
            ctx.lineWidth = 2
            ctx.stroke()
        } else {
            var hull = convexHull(points)
            var centerX = 0
            var centerY = 0
            for (var h = 0; h < hull.length; ++h) {
                centerX += hull[h].x
                centerY += hull[h].y
            }
            centerX /= hull.length
            centerY /= hull.length

            var expanded = []
            for (var e = 0; e < hull.length; ++e) {
                var dx = hull[e].x - centerX
                var dy = hull[e].y - centerY
                var length = Math.max(1, Math.sqrt(dx * dx + dy * dy))
                expanded.push({
                    x: centerX + dx * 1.22 + (dx / length) * 13,
                    y: centerY + dy * 1.22 + (dy / length) * 13
                })
            }

            ctx.beginPath()
            ctx.moveTo((expanded[expanded.length - 1].x + expanded[0].x) / 2,
                       (expanded[expanded.length - 1].y + expanded[0].y) / 2)
            for (var k = 0; k < expanded.length; ++k) {
                var current = expanded[k]
                var following = expanded[(k + 1) % expanded.length]
                ctx.quadraticCurveTo(current.x, current.y,
                                     (current.x + following.x) / 2,
                                     (current.y + following.y) / 2)
            }
            ctx.closePath()
            ctx.globalAlpha = 0.12
            ctx.fill()
            ctx.globalAlpha = 0.78
            ctx.stroke()
        }
        ctx.restore()
    }

    onUniverseTextChanged: refreshLayers()
    onTopologyTextChanged: refreshLayers()
    onSubsetTextChanged: refreshLayers()
    onAnalysisResultChanged: refreshLayers()
    Component.onCompleted: refreshLayers()

    PanelCard {
        id: diagramCard
        anchors.fill: parent
        padding: 18

        ColumnLayout {
            anchors.fill: parent
            spacing: 12

            RowLayout {
                Layout.fillWidth: true
                spacing: 12

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 3
                    Text {
                        text: "TOPOLOGY MAP"
                        color: Palette.textPrimary
                        font.family: Palette.uiFont
                        font.pixelSize: Palette.scaled(14, appearanceController.uiScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 0.8
                    }
                    Text {
                        text: "See how the subsets of your space overlap."
                        color: Palette.textSecondary
                        font.family: Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale)
                        wrapMode: Text.WordWrap
                    }
                }

                Text {
                    text: root.layerOptions.length + " set layers"
                    color: Palette.textSecondary
                    font.family: Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                }
            }

            Canvas {
                id: diagramCanvas
                Layout.fillWidth: true
                Layout.preferredHeight: 330
                Layout.minimumHeight: 240
                antialiasing: true

                onPaint: {
                    var ctx = getContext("2d")
                    ctx.clearRect(0, 0, width, height)
                    ctx.fillStyle = "#24150F"
                    ctx.fillRect(0, 0, width, height)

                    ctx.strokeStyle = "rgba(219, 194, 176, 0.09)"
                    ctx.lineWidth = 1
                    for (var gx = 18; gx < width; gx += 28) {
                        ctx.beginPath()
                        ctx.moveTo(gx, 0)
                        ctx.lineTo(gx, height)
                        ctx.stroke()
                    }
                    for (var gy = 16; gy < height; gy += 28) {
                        ctx.beginPath()
                        ctx.moveTo(0, gy)
                        ctx.lineTo(width, gy)
                        ctx.stroke()
                    }

                    var elements = root.parseUniverse()
                    if (!elements.length) {
                        ctx.fillStyle = "#CBB5A7"
                        ctx.font = "13px sans-serif"
                        ctx.textAlign = "center"
                        ctx.fillText("Enter a finite underlying set to populate the map.",
                                      width / 2, height / 2)
                        return
                    }

                    var positions = []
                    for (var p = 0; p < elements.length; ++p)
                        positions.push(root.pointAt(p, elements.length, width, height))

                    // Draw every enabled set envelope first so points and labels
                    // remain crisp and readable above the overlapping regions.
                    for (var layerIndex = root.layerOptions.length - 1; layerIndex >= 0; --layerIndex) {
                        var layer = root.layerOptions[layerIndex]
                        if (!layer.visible)
                            continue
                        var members = []
                        for (var m = 0; m < elements.length; ++m) {
                            if (layer.members.indexOf(elements[m]) >= 0)
                                members.push(positions[m])
                        }
                        root.drawRegion(ctx, members, layer.color)
                    }

                    for (var i = 0; i < elements.length; ++i) {
                        var point = positions[i]
                        ctx.beginPath()
                        ctx.arc(point.x, point.y, 6.5, 0, Math.PI * 2)
                        ctx.fillStyle = "#F3E6DC"
                        ctx.fill()
                        ctx.lineWidth = 1.5
                        ctx.strokeStyle = "#24150F"
                        ctx.stroke()
                        ctx.fillStyle = "#FFF5ED"
                        ctx.font = "12px sans-serif"
                        ctx.textAlign = point.x > width * 0.78 ? "right" : "left"
                        var labelX = point.x > width * 0.78 ? point.x - 12 : point.x + 12
                        ctx.fillText(elements[i], labelX, point.y - 10)
                    }
                }

                onWidthChanged: requestPaint()
                onHeightChanged: requestPaint()
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                Rectangle { width: 9; height: 9; radius: 5; color: "#F3E6DC" }
                Text {
                    text: "Elements of X"
                    color: Palette.textSecondary
                    font.family: Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: root.parseUniverse().length + " points · "
                          + root.layerOptions.filter(function (layer) { return layer.visible }).length
                          + " regions shown"
                    color: Palette.textSecondary
                    font.family: Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                }
            }

            Rectangle {
                Layout.fillWidth: true
                implicitHeight: visibilityColumn.implicitHeight + 22
                radius: 12
                color: Palette.sidebar
                border.color: Palette.border
                border.width: 1

                ColumnLayout {
                    id: visibilityColumn
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 8

                    RowLayout {
                        Layout.fillWidth: true
                        Text {
                            text: "SET VISIBILITY"
                            color: Palette.textPrimary
                            font.family: Palette.uiFont
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                            font.weight: Font.Bold
                            font.letterSpacing: 0.9
                        }
                        Item { Layout.fillWidth: true }
                        Text {
                            text: "Toggle any region"
                            color: Palette.textSecondary
                            font.family: Palette.uiFont
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                        }
                    }

                    Flow {
                        Layout.fillWidth: true
                        spacing: 6

                        Repeater {
                            model: root.layerOptions
                            delegate: CheckBox {
                                id: layerToggle
                                required property int index
                                required property var modelData
                                width: Math.min(250, visibilityColumn.width - 8)
                                height: 34
                                checked: modelData.visible
                                spacing: 7
                                onToggled: root.setLayerVisible(index, checked)

                                indicator: Rectangle {
                                    implicitWidth: 17
                                    implicitHeight: 17
                                    x: layerToggle.leftPadding
                                    y: (layerToggle.height - height) / 2
                                    radius: 5
                                    color: layerToggle.checked ? modelData.color : "transparent"
                                    border.color: modelData.color
                                    border.width: 1.4

                                    Text {
                                        anchors.centerIn: parent
                                        text: "✓"
                                        color: "#24150F"
                                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale)
                                        font.weight: Font.Bold
                                        visible: layerToggle.checked
                                    }
                                }

                                contentItem: Text {
                                    leftPadding: layerToggle.indicator.width + layerToggle.spacing
                                    text: modelData.label
                                    color: layerToggle.checked ? Palette.textPrimary : Palette.textSecondary
                                    font.family: Palette.uiFont
                                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                                    verticalAlignment: Text.AlignVCenter
                                    elide: Text.ElideRight
                                }
                            }
                        }

                        Text {
                            visible: root.layerOptions.length === 0
                            text: "No non-empty sets to display yet."
                            color: Palette.textSecondary
                            font.family: Palette.uiFont
                            font.pixelSize: Palette.scaled(11, appearanceController.uiScale)
                        }
                    }
                }
            }

            Text {
                Layout.fillWidth: true
                text: "Schematic membership view: each translucent envelope groups the points belonging to a set. Its shape and position are visual aids only; they do not define openness, closedness, distance, or neighborhoods."
                color: Palette.textSecondary
                font.family: Palette.uiFont
                font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                wrapMode: Text.WordWrap
            }
        }
    }
}
