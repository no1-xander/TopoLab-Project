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
    property int selectedLayerIndex: 0

    implicitHeight: diagramCard.implicitHeight
    implicitWidth: diagramCard.implicitWidth

    function parseUniverse() {
        var source = universeText.trim()
        if (source.startsWith("{") && source.endsWith("}"))
            source = source.slice(1, -1)
        if (!source.length)
            return []
        return source.split(",").map(function (item) { return item.trim() }).filter(function (item) { return item.length > 0 })
    }

    function parseSet(source) {
        var value = String(source || "").trim()
        if (value === "∅" || value === "{}" || value.length === 0)
            return []
        if (value === "X" || value === "Y")
            return parseUniverse()
        if (value.startsWith("{") && value.endsWith("}"))
            value = value.slice(1, -1)
        return value.split(",").map(function (item) { return item.trim() }).filter(function (item) { return item.length > 0 })
    }

    function formatSet(items) {
        return items.length ? "{" + items.join(", ") + "}" : "∅"
    }

    function refreshLayers() {
        var next = []
        next.push({ label: "Selected subset A · " + formatSet(parseSet(subsetText)),
                    members: parseSet(subsetText), color: Palette.terracottaBright })
        if (analysisResult && analysisResult.ok === true) {
            next.push({ label: "Interior A · " + (analysisResult.interior || "∅"),
                        members: parseSet(analysisResult.interior), color: Palette.cyan })
            next.push({ label: "Closure A · " + (analysisResult.closure || "∅"),
                        members: parseSet(analysisResult.closure), color: Palette.success })
            next.push({ label: "Boundary A · " + (analysisResult.boundary || "∅"),
                        members: parseSet(analysisResult.boundary), color: Palette.warning })
        }
        var universe = parseUniverse()
        var lines = topologyText.split(/\r?\n/)
        for (var i = 0; i < lines.length; ++i) {
            var line = lines[i].trim()
            if (!line.length)
                continue
            var members = parseSet(line)
            next.push({ label: "Open set τ" + (i + 1) + " · " + formatSet(members),
                        members: members, color: "#9D8AE8" })
            var complement = universe.filter(function (point) { return members.indexOf(point) < 0 })
            next.push({ label: "Closed set · " + formatSet(complement),
                        members: complement, color: "#D18DB4" })
        }
        layerOptions = next
        if (selectedLayerIndex >= layerOptions.length)
            selectedLayerIndex = 0
        if (diagramCanvas)
            diagramCanvas.requestPaint()
    }

    function pointAt(index, count, canvasWidth, canvasHeight) {
        var cx = canvasWidth / 2
        var cy = canvasHeight / 2
        var radius = Math.max(26, Math.min(canvasWidth, canvasHeight) * 0.32)
        if (count === 1)
            return { x: cx, y: cy }
        var angle = -Math.PI / 2 + (2 * Math.PI * index / count)
        var radial = radius * (0.91 + ((index % 3) * 0.045))
        return { x: cx + Math.cos(angle) * radial,
                 y: cy + Math.sin(angle) * radial }
    }

    function cross(origin, a, b) {
        return (a.x - origin.x) * (b.y - origin.y)
                - (a.y - origin.y) * (b.x - origin.x)
    }

    function convexHull(points) {
        if (points.length <= 1)
            return points
        var sorted = points.slice().sort(function (a, b) {
            return a.x === b.x ? a.y - b.y : a.x - b.x
        })
        var lower = []
        for (var i = 0; i < sorted.length; ++i) {
            while (lower.length >= 2 && cross(lower[lower.length - 2], lower[lower.length - 1], sorted[i]) <= 0)
                lower.pop()
            lower.push(sorted[i])
        }
        var upper = []
        for (var j = sorted.length - 1; j >= 0; --j) {
            while (upper.length >= 2 && cross(upper[upper.length - 2], upper[upper.length - 1], sorted[j]) <= 0)
                upper.pop()
            upper.push(sorted[j])
        }
        lower.pop()
        upper.pop()
        return lower.concat(upper)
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
                        font.pixelSize: 14
                        font.weight: Font.Bold
                        font.letterSpacing: 0.8
                    }
                    Text {
                        text: "A visual map of membership and topological operators"
                        color: Palette.textSecondary
                        font.family: Palette.uiFont
                        font.pixelSize: 11
                        wrapMode: Text.WordWrap
                    }
                }

                ComboBox {
                    id: layerSelector
                    Layout.preferredWidth: Math.min(330, parent.width * 0.52)
                    Layout.minimumWidth: 150
                    model: root.layerOptions
                    textRole: "label"
                    currentIndex: root.selectedLayerIndex
                    onActivated: {
                        root.selectedLayerIndex = currentIndex
                        diagramCanvas.requestPaint()
                    }
                    font.family: Palette.uiFont
                    font.pixelSize: 11
                }
            }

            Canvas {
                id: diagramCanvas
                Layout.fillWidth: true
                Layout.preferredHeight: 290
                Layout.minimumHeight: 210
                antialiasing: true

                onPaint: {
                    var ctx = getContext("2d")
                    ctx.clearRect(0, 0, width, height)
                    ctx.fillStyle = "#24150F"
                    ctx.fillRect(0, 0, width, height)

                    ctx.strokeStyle = "rgba(219, 194, 176, 0.09)"
                    ctx.lineWidth = 1
                    for (var gx = 18; gx < width; gx += 28) {
                        ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, height); ctx.stroke()
                    }
                    for (var gy = 16; gy < height; gy += 28) {
                        ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(width, gy); ctx.stroke()
                    }

                    var points = root.parseUniverse()
                    if (!points.length) {
                        ctx.fillStyle = "#CBB5A7"
                        ctx.font = "13px sans-serif"
                        ctx.textAlign = "center"
                        ctx.fillText("Enter a finite underlying set to populate the map.", width / 2, height / 2)
                        return
                    }

                    var selected = root.layerOptions.length && root.selectedLayerIndex < root.layerOptions.length
                                  ? root.layerOptions[root.selectedLayerIndex] : null
                    var selectedMembers = selected ? selected.members : []
                    var selectedPoints = []
                    for (var p = 0; p < points.length; ++p) {
                        if (selectedMembers.indexOf(points[p]) >= 0)
                            selectedPoints.push(root.pointAt(p, points.length, width, height))
                    }

                    ctx.save()
                    ctx.fillStyle = selected ? selected.color + "30" : "rgba(196,91,57,0.16)"
                    ctx.strokeStyle = selected ? selected.color : "#C45B39"
                    ctx.lineWidth = 2
                    if (selectedPoints.length === 1) {
                        ctx.beginPath()
                        ctx.arc(selectedPoints[0].x, selectedPoints[0].y, 25, 0, Math.PI * 2)
                        ctx.fill(); ctx.stroke()
                    } else if (selectedPoints.length === 2) {
                        ctx.beginPath()
                        ctx.moveTo(selectedPoints[0].x, selectedPoints[0].y)
                        ctx.lineTo(selectedPoints[1].x, selectedPoints[1].y)
                        ctx.lineWidth = 34
                        ctx.lineCap = "round"
                        ctx.globalAlpha = 0.23
                        ctx.stroke()
                        ctx.globalAlpha = 1
                        ctx.lineWidth = 2
                        ctx.stroke()
                    } else if (selectedPoints.length >= 3) {
                        var hull = root.convexHull(selectedPoints)
                        if (hull.length >= 3) {
                            ctx.beginPath()
                            ctx.moveTo(hull[0].x, hull[0].y)
                            for (var h = 1; h < hull.length; ++h)
                                ctx.lineTo(hull[h].x, hull[h].y)
                            ctx.closePath()
                            ctx.fill()
                            ctx.stroke()
                        } else {
                            ctx.beginPath()
                            ctx.arc(selectedPoints[0].x, selectedPoints[0].y, 25, 0, Math.PI * 2)
                            ctx.fill(); ctx.stroke()
                        }
                    }
                    ctx.restore()

                    for (var i = 0; i < points.length; ++i) {
                        var point = root.pointAt(i, points.length, width, height)
                        var included = selectedMembers.indexOf(points[i]) >= 0
                        ctx.beginPath()
                        ctx.arc(point.x, point.y, 6.5, 0, Math.PI * 2)
                        ctx.fillStyle = included && selected ? selected.color : "#E9D9CC"
                        ctx.fill()
                        ctx.lineWidth = 1.5
                        ctx.strokeStyle = "#24150F"
                        ctx.stroke()
                        ctx.fillStyle = "#F8EDE4"
                        ctx.font = "12px sans-serif"
                        ctx.textAlign = point.x > width * 0.76 ? "right" : "left"
                        var labelX = point.x > width * 0.76 ? point.x - 11 : point.x + 11
                        ctx.fillText(points[i], labelX, point.y - 9)
                    }
                }

                onWidthChanged: requestPaint()
                onHeightChanged: requestPaint()
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 16
                RowLayout {
                    spacing: 6
                    Rectangle { width: 9; height: 9; radius: 5; color: Palette.terracottaBright }
                    Text { text: "Highlighted membership"; color: Palette.textSecondary; font.pixelSize: 10 }
                }
                RowLayout {
                    spacing: 6
                    Rectangle { width: 9; height: 9; radius: 5; color: Palette.parchmentMuted }
                    Text { text: "Other points in X"; color: Palette.textSecondary; font.pixelSize: 10 }
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: root.parseUniverse().length + " points"
                    color: Palette.textSecondary
                    font.pixelSize: 10
                }
            }

            Text {
                Layout.fillWidth: true
                text: "Schematic finite-space map: point positions are only a layout. Colored regions encode set membership; they do not represent metric neighborhoods or geometric openness."
                color: Palette.textSecondary
                font.family: Palette.uiFont
                font.pixelSize: 10
                wrapMode: Text.WordWrap
            }
        }
    }
}
