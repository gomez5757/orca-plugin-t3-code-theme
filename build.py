import json, math, re, sys, os

SRC = sys.argv[1]
OUT = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(SRC))


def oklch_hex(s):
    L, C, H = map(float, re.findall(r"[\d.]+", s)[:3])
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    rgb = [4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
           -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
           -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_]
    out = ""
    for c in rgb:
        c = max(0.0, min(1.0, c))
        c = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
        out += "%02x" % round(c * 255)
    return "#" + out


MAP = {
    "--background": "canvas", "--editor-surface": "codeBackground", "--foreground": "text",
    "--card": "surfaceRaised", "--card-foreground": "text",
    "--popover": "surfaceOverlay", "--popover-foreground": "text",
    "--primary": "accent", "--primary-foreground": "accentForeground",
    "--secondary": "secondary", "--secondary-foreground": "secondaryForeground",
    "--muted": "surface", "--muted-foreground": "textMuted",
    "--accent": "sidebarRowHover", "--accent-foreground": "text",
    "--border": "border", "--input": "border", "--ring": "focus",
    "--sidebar": "sidebar", "--sidebar-foreground": "sidebarForeground",
    "--sidebar-primary": "accent", "--sidebar-primary-foreground": "accentForeground",
    "--sidebar-accent": "sidebarRowActive", "--sidebar-accent-foreground": "sidebarForeground",
    "--sidebar-border": "sidebarBorder", "--sidebar-ring": "focus",
    "--worktree-sidebar": "sidebar", "--worktree-sidebar-foreground": "sidebarForeground",
    "--worktree-sidebar-accent": "sidebarRowHover", "--worktree-sidebar-accent-foreground": "sidebarForeground",
    "--worktree-sidebar-border": "sidebarBorder", "--worktree-sidebar-active": "sidebarRowSelected",
    "--worktree-sidebar-ring": "focus",
    "--tab-bar": "chrome", "--tab-active": "canvas", "--tab-active-foreground": "text",
    "--tab-active-indicator": "accent", "--tab-inactive": "chrome", "--tab-inactive-foreground": "textMuted",
    "--chat-user-message": "messageSurface", "--chat-muted-foreground": "textMuted",
    "--chat-inline-code": "surfaceRaised", "--chat-inline-code-foreground": "codeForeground",
    "--chat-code-block": "codeBackground", "--chat-selection": "terminalSelection",
    "--text-link": "accent", "--editor-selection": "terminalSelection",
}

ANSI = {
    "dark": dict(black="#1e1e1e", red="#f14c4c", green="#23d18b", yellow="#f5f543", blue="#3b8eea",
                 magenta="#d670d6", cyan="#29b8db", white="#cccccc", brightBlack="#666666",
                 brightRed="#f14c4c", brightGreen="#23d18b", brightYellow="#f5f543", brightBlue="#3b8eea",
                 brightMagenta="#d670d6", brightCyan="#29b8db", brightWhite="#e5e5e5"),
    "light": dict(black="#000000", red="#cd3131", green="#107c10", yellow="#949800", blue="#0451a5",
                  magenta="#bc05bc", cyan="#0598bc", white="#555555", brightBlack="#666666",
                  brightRed="#cd3131", brightGreen="#14ce14", brightYellow="#b5ba00", brightBlue="#0451a5",
                  brightMagenta="#bc05bc", brightCyan="#0598bc", brightWhite="#a5a5a5"),
}

for mode in ("dark", "light"):
    c = {k: oklch_hex(v) for k, v in src[mode].items()}
    if mode == "light" and c["textMuted"].lower() == "#737373":
        c["textMuted"] = "#707070"
    theme = {"base": mode, "tokens": {t: c[k] for t, k in MAP.items()}}
    json.dump(theme, open(f"{OUT}/themes/{mode}.json", "w"), indent=2)
    term = {"schemaVersion": 1, "mode": mode, "terminal": {
        "background": c["terminalBackground"], "foreground": c["terminalForeground"],
        "cursor": c["terminalCursor"], "selectionBackground": c["terminalSelection"], **ANSI[mode]}}
    os.makedirs(f"{OUT}/terminal", exist_ok=True)
    json.dump(term, open(f"{OUT}/terminal/{mode}.json", "w"), indent=2)
    print(mode, c["canvas"], c["text"], c["accent"])
