.pragma library

// TopoLab's visual identity: warm terracotta, deep espresso, parchment, cyan.
// Typography is intentionally split: a modern UI face and an academic display face.

var canvas = "#2A1712"
var sidebar = "#1D100C"
var panel = "#352019"
var panelRaised = "#42271E"
var panelSoft = "#4A2B20"
var terracotta = "#AC4B2D"
var terracottaBright = "#C45B39"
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

// Windows includes Segoe UI and Georgia. These are used for interface text;
// equations are rendered separately with Matplotlib's bundled STIX math fonts.
var uiFont = "Plus Jakarta Sans"
var displayFont = "Newsreader"

// Shared type scale in QML pixels. The user can adjust it from the toolbar.
var uiScale = 1.0
function scaled(value) { return Math.max(8, Math.round(value * uiScale)) }

var labelSize = 10
var bodySize = 13
var bodyLargeSize = 15
var titleSize = 32
var formulaSize = 23
var sectionTitleSize = 18
var helperSize = 12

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
