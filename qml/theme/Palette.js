.pragma library

// TopoLab's visual identity: warm terracotta, deep espresso, parchment, cyan.
// Typography is intentionally split: a modern UI face and an academic display face.

var canvas = "#2A1712"
var sidebar = "#10100C"
var panel = "#352019"
var panelRaised = "#42271E"
var panelSoft = "#4A2B20"
var terracotta = "#AC4B2D"
var terracottaBright = "#AC4B2D"
var terracottaHover = "#C45B39"
var parchment = "#F4E5D7"
var parchmentMuted = "#D9C1B1"
var textPrimary = "#F8EDE4"
var textSecondary = "#CBB5A7"
var textDark = "#29170F"
var cyan = "#15B4D4"
var cyanSoft = "#174B56"
var border = "#654236"
var success = "#82C6A2"
var warning = "#E1B16D"
var danger = "#E18B7B"

// English uses Plus Jakarta Sans and Newsreader; Arabic uses bundled Readex Pro.
// equations are rendered separately with Matplotlib's bundled STIX math fonts.
var uiFont = "Plus Jakarta Sans"
var displayFont = "Newsreader"

// Shared type scale in QML pixels. The user can adjust it from the toolbar.
// A restrained optical boost improves readability at the default 100% setting.
// The controller caps user scaling at 115% so fixed workspace geometry remains stable.
function scaled(value, scale) {
    var boost = value >= 24 ? 3 : (value >= 18 ? 2 : (value >= 11 ? 1 : 0.5))
    var safeScale = Math.min(1.15, Math.max(0.85, scale))
    return Math.max(9, Math.round((value + boost) * safeScale))
}

var labelSize = 11
var bodySize = 14
var bodyLargeSize = 16
var titleSize = 35
var formulaSize = 25
var sectionTitleSize = 20
var helperSize = 13

// Shared spacing and shape tokens for consistent, responsive QML layouts.
var space1 = 4
var space2 = 8
var space3 = 12
var space4 = 16
var space5 = 20
var space6 = 24
var space7 = 28
var space8 = 32
var pageGap = 20
var cardPadding = 20
var controlHeight = 44

var radiusSmall = 8
var radiusMedium = 12
var radiusLarge = 17


// Result typography is deliberately more prominent than supporting interface copy.
// It preserves the user's text-scale preference while keeping outputs comfortably legible.
function resultScaled(base, scale) {
    return scaled(Math.max(14, base * 1.08), scale)
}
