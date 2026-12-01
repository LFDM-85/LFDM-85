#!/usr/bin/env python3
"""Section components below the hero: same palette, grid and type as the hero.

Every SVG shows its final, complete frame when animation is off (static
renderers, prefers-reduced-motion); motion is decoration on top of it.
Called from render_assets.main().
"""
import math

from render_assets import PALETTES, SANS, MONO, OUT, esc, frame  # noqa: F401

W = 1200
M = 56                     # side margin, matches the hero
INNER = W - 2 * M

ON_ACC = {"dark": "#0B1220", "light": "#FFFFFF"}

# 24-unit stroke icons. The last path of an entry may be drawn on a loop.
ICONS = {
    "server": ["M4 4h16v6H4zM4 14h16v6H4z", "M7.5 7h1M7.5 17h1M12 7h5M12 17h5"],
    "pulse": ["M3 12h4l2.5-6 4.5 12 2.5-6H21"],
    "shield": ["M12 3l8 3v6c0 4.6-3.4 8.3-8 9-4.6-.7-8-4.4-8-9V6z", "M8.5 12.2l2.4 2.4 4.6-4.8"],
    "board": ["M3 4h18v16H3zM9 4v16M15 4v16", "M5 8h2M11 8h2M17 8h2M5 11h2M11 11h2"],
    "tree": ["M10 2.5h4v4h-4zM3.5 15.5h5v5h-5zM15.5 15.5h5v5h-5zM12 6.5v4.5M6 15.5V11h12v4.5"],
    "swarm": ["M3 4h8v7H3zM13 4h8v7h-8zM3 13h8v7H3zM13 13h8v7h-8z"],
    "wave": ["M4 10v4M8 7v10M12 4v16M16 8v8M20 10.5v3"],
    "lab": ["M9 3h6M10 3v6.5L4.6 18.8A1.5 1.5 0 0 0 5.9 21h12.2a1.5 1.5 0 0 0 1.3-2.2L14 9.5V3", "M7.3 15h9.4"],
    "search": ["M10.5 4a6.5 6.5 0 1 0 0 13a6.5 6.5 0 1 0 0-13zM15.3 15.3L21 21"],
    "plug": ["M9 2.5v5M15 2.5v5M6 7.5h12v3.5a6 6 0 0 1-12 0zM12 17v4.5"],
    "sync": ["M4 12a8 8 0 0 1 14-5.3M20 3.5v4h-4M20 12a8 8 0 0 1-14 5.3M4 20.5v-4h4"],
    "mic": ["M12 2.5a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0v-6a3 3 0 0 0-3-3zM5.5 11a6.5 6.5 0 0 0 13 0M12 17.5v4"],
    "human": ["M12 3.5a3.5 3.5 0 1 0 0 7a3.5 3.5 0 1 0 0-7zM5 20.5c0-3.9 3.1-7 7-7s7 3.1 7 7"],
    "eye": ["M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z", "M12 9a3 3 0 1 0 0 6a3 3 0 1 0 0-6z"],
    "bolt": ["M13 2.5L4.5 13.5h6.5l-1 8 8.5-11h-6.5z"],
    "check": ["M4 12.5l5 5L20 6.5"],
    "layers": ["M12 3l9 5-9 5-9-5z", "M3 12.5l9 5 9-5M3 16.5l9 5 9-5"],
    "lock": ["M5.5 10.5h13v10h-13zM8 10.5V7.5a4 4 0 0 1 8 0v3", "M12 14.5v2.5"],
    "code": ["M8 7l-5 5 5 5M16 7l5 5-5 5", "M14 4l-4 16"],
    "spark": ["M12 2.5v5M12 16.5v5M2.5 12h5M16.5 12h5", "M5.5 5.5l3 3M15.5 15.5l3 3M5.5 18.5l3-3M15.5 8.5l3-3"],
    "box": ["M12 2.5l8.5 4.7v9.6L12 21.5l-8.5-4.7V7.2z", "M12 12l8.5-4.8M12 12v9.5M12 12L3.5 7.2"],
    "globe": ["M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18zM3 12h18", "M12 3c2.8 3.2 2.8 14.8 0 18M12 3c-2.8 3.2-2.8 14.8 0 18"],
    "link": ["M10 14a4 4 0 0 0 5.7 0l3.1-3.1a4 4 0 0 0-5.7-5.7l-1 1", "M14 10a4 4 0 0 0-5.7 0l-3.1 3.1a4 4 0 0 0 5.7 5.7l1-1"],
    "undo": ["M9 14L4 9l5-5", "M4 9h10.5a5.5 5.5 0 0 1 0 11H11"],
    "disk": ["M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6", "M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"],
}

BASE_CSS = """
.draw{stroke-dasharray:100;animation:draw 5s ease-in-out infinite}
@keyframes draw{0%{stroke-dashoffset:100}35%,88%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
.led{animation:led 2.4s ease-in-out infinite}@keyframes led{50%{opacity:.25}}
.dash{stroke-dasharray:4 6;animation:dash 1.1s linear infinite}@keyframes dash{to{stroke-dashoffset:-20}}
"""


# ---------------------------------------------------------------- primitives
def tw(s, size):
    """Rough advance width of proportional sans text (system fonts vary)."""
    w = 0.0
    for ch in s:
        if ch in "iljtfrI.,:;'|!()[] ·":
            w += .31
        elif ch in "mwMW@%—":
            w += .86
        elif ch.isupper() or ch.isdigit():
            w += .66
        else:
            w += .55
    return w * size


def wrap(s, size, maxw):
    lines, cur = [], ""
    for word in s.split():
        t = f"{cur} {word}".strip()
        if cur and tw(t, size) > maxw:
            lines.append(cur)
            cur = word
        else:
            cur = t
    lines.append(cur)
    return lines


def text_lines(lines, x, y, size, lh, fill, weight=400, anchor="start", cls="sans"):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return "".join(
        f'<text class="{cls}" x="{x:.1f}" y="{y + k * lh:.1f}" font-size="{size}" font-weight="{weight}"{a} fill="{fill}">{esc(t)}</text>'
        for k, t in enumerate(lines))


def mono(s, x, y, size, fill, spread=0.0, weight=700, anchor="start"):
    """Mono text with a fixed advance (textLength) so layout never depends on the font."""
    n = len(s)
    L = n * (0.6 * size + spread)
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return (f'<text class="mono" x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}"{a} '
            f'textLength="{L:.1f}" lengthAdjust="spacing" fill="{fill}">{esc(s)}</text>'), L


def icon(name, x, y, s, col, draw=False, sw=1.8):
    k = s / 24
    paths = ICONS[name]
    out = []
    for j, d in enumerate(paths):
        if draw and j == len(paths) - 1:
            # Faint ghost keeps the glyph legible while the stroke redraws over it.
            out.append(f'<path d="{d}" stroke-opacity=".32"/>')
            out.append(f'<path d="{d}" class="draw" pathLength="100"/>')
        else:
            out.append(f'<path d="{d}"/>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" fill="none" stroke="{col}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{"".join(out)}</g>')


def tile(p, name, x, y, s, tone, draw=False):
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .26:.1f}" fill="{p["chip"]}" stroke="{p["panel_border"]}"/>'
            + icon(name, x + s * .22, y + s * .22, s * .56, p[tone], draw))


def chip(p, x, y, label, size=13, dashed=False, tone="accent2"):
    pad, h = 11, size + 15
    t, L = mono(label, x + pad, y + h / 2 + size * .36, size, p["mute"] if dashed else p["ink2"], weight=600)
    w = L + 2 * pad
    if dashed:
        r = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="none" '
             f'stroke="{p[tone]}" stroke-opacity=".8" stroke-dasharray="4 3"/>')
    else:
        r = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{p["chip"]}" stroke="{p["panel_border"]}"/>'
    return r + t, w, h


def chips_row(p, x, y, labels, size=13, gap=8):
    out, cx = [], x
    for lab in labels:
        s, w, h = chip(p, cx, y, lab, size)
        out.append(s)
        cx += w + gap
    return "".join(out), cx - gap - x


def chips_width(labels, size=13, gap=8):
    return sum(len(l) * .6 * size + 22 for l in labels) + gap * (len(labels) - 1)


def card(p, x, y, w, h, tone=None, glow_id=None):
    s = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="14" fill="{p["panel"]}" stroke="{p["panel_border"]}"/>'
    if glow_id:
        s += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="14" fill="url(#{glow_id})"/>'
    if tone:
        s += f'<rect x="{x + 24:.1f}" y="{y - 1:.1f}" width="44" height="3" rx="1.5" fill="{p[tone]}"/>'
    return s


def glows(p, w, h, spots):
    """Soft ambient light. spots: (cx, cy, r, tone). Adds defs + corner glows for cards."""
    defs = []
    for tone in ("accent", "accent2", "warm"):
        defs.append(f'<radialGradient id="g_{tone}"><stop stop-color="{p[tone]}" stop-opacity="{p["glow"]}"/>'
                    f'<stop offset="1" stop-color="{p[tone]}" stop-opacity="0"/></radialGradient>')
        defs.append(f'<radialGradient id="c_{tone}" cx="0" cy="0" r="1.1"><stop stop-color="{p[tone]}" stop-opacity=".09"/>'
                    f'<stop offset=".6" stop-color="{p[tone]}" stop-opacity="0"/></radialGradient>')
    # Slices join into one canvas, so ambient light fades out before every seam.
    f = min(90 / h, .45)
    defs.append(f'<linearGradient id="gfade" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{h}">'
                f'<stop stop-color="#fff" stop-opacity="0"/><stop offset="{f:.3f}" stop-color="#fff"/>'
                f'<stop offset="{1 - f:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    defs.append(f'<mask id="gmask"><rect width="{w}" height="{h}" fill="url(#gfade)"/></mask>')
    circles = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#g_{t})"/>' for cx, cy, r, t in spots)
    return f'<defs>{"".join(defs)}</defs><g mask="url(#gmask)">{circles}</g>'


def section_head(p, idx, kicker, title, sub, y0=0):
    k = f"{idx} / {kicker}"
    ks, kw = mono(k, M, y0 + 58, 13, p["accent"], spread=2.6)
    x1, x2 = M + kw + 20, W - M
    L = x2 - x1
    sub_lines = wrap(sub, 18, INNER * .86) if sub else []
    svg = (ks
           + f'<path d="M{x1:.1f} {y0 + 53}H{x2}" stroke="{p["border"]}"/>'
           + f'<rect class="scan" opacity="0" x="{x1:.1f}" y="{y0 + 52}" width="90" height="2" rx="1" fill="url(#scanG)"/>'
           + f'<text class="sans" x="{M}" y="{y0 + 106}" font-size="36" font-weight="800" letter-spacing="-.6" fill="{p["ink"]}">{esc(title)}</text>'
           + text_lines(sub_lines, M, y0 + 142, 18, 26, p["mute"]))
    defs = (f'<defs><linearGradient id="scanG"><stop stop-color="{p["accent"]}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{p["accent"]}"/><stop offset="1" stop-color="{p["accent"]}" stop-opacity="0"/></linearGradient></defs>')
    css = (f".scan{{animation:scan 7s ease-in-out infinite}}"
           f"@keyframes scan{{0%{{opacity:0;transform:translateX(0)}}8%,85%{{opacity:1}}100%{{opacity:0;transform:translateX({L - 90:.0f}px)}}}}")
    bottom = y0 + 142 + (len(sub_lines) - 1) * 26 + 40 if sub_lines else y0 + 140
    return defs + svg, css, bottom


def rnd(h):
    """Slice heights are whole grid cells, so the grid runs on unbroken across images."""
    return math.ceil(h / 32 - 1e-9) * 32


SPINE = 28


def spine(p, h, node=None, top=True, bottom=True):
    """The vertical timeline that threads every section of the page together."""
    y1 = 0 if top else node
    y2 = h if bottom else node
    s = f'<path d="M{SPINE} {y1}V{y2}" stroke="{p["border"]}" stroke-width="1.5"/>'
    if node is not None:
        s += (f'<path d="M{SPINE + 9} {node}H{M - 10}" stroke="{p["border"]}"/>'
              f'<circle cx="{SPINE}" cy="{node}" r="6.5" fill="{p["bg0"]}" stroke="{p["accent"]}" stroke-width="1.6"/>'
              f'<circle class="led" cx="{SPINE}" cy="{node}" r="2.6" fill="{p["accent"]}"/>')
    return s


def page(p, h, title, body, css, node=None, top=True, bottom=True):
    h = rnd(h)
    return frame(p, W, h, title, spine(p, h, node, top, bottom) + body, BASE_CSS + css, shape="mid")


# ---------------------------------------------------------------- 01 profile
ABOUT = [
    ("server", "accent", "Ops background",
     "Linux, Proxmox, Docker and networking, run as a production-like homelab where I deploy, secure, back up and fix.",
     "LINUX · PROXMOX · DOCKER"),
    ("pulse", "accent2", "Observability first",
     "Prometheus, Grafana, Loki, Alloy and the Elastic Stack. If I can’t see it, I don’t ship it.",
     "METRICS · LOGS · TRACES"),
    ("shield", "warm", "AI that’s accountable",
     "Multi-agent tooling where every action is scoped, logged, reviewed and, when it matters, approved by a person.",
     "SCOPED · LOGGED · GATED"),
]


def about(p):
    head, css, y = section_head(p, "01", "PROFILE", "The reliable layer first. The AI on top.",
                                "Systems administrator moving into DevOps and AI-assisted operations, based in Aveiro, Portugal. "
                                "I build the reliable layer underneath (Linux, Proxmox, Docker, observability), then AI tooling "
                                "on top of it with guardrails, audit trails and a human approval step built in from day one.")
    gap = 22
    cw = (INNER - 2 * gap) / 3
    wrapped = [wrap(d, 18, cw - 52) for _, _, _, d, _ in ABOUT]
    n = max(map(len, wrapped))
    ch = 136 + (n - 1) * 27 + 84
    out = []
    for i, ((ic, tone, title, _, foot), lines) in enumerate(zip(ABOUT, wrapped)):
        x = M + i * (cw + gap)
        out.append(card(p, x, y, cw, ch, tone, f"c_{tone}"))
        out.append(tile(p, ic, x + 26, y + 28, 54, tone, draw=True))
        out.append(f'<circle class="led" cx="{x + cw - 30:.1f}" cy="{y + 36}" r="4" fill="{p[tone]}"/>')
        out.append(f'<text class="sans" x="{x + 26:.1f}" y="{y + 118}" font-size="24" font-weight="700" fill="{p["ink"]}">{esc(title)}</text>')
        out.append(text_lines(lines, x + 26, y + 150, 18, 27, p["ink2"]))
        out.append(f'<path d="M{x + 26:.1f} {y + ch - 50}H{x + cw - 26:.1f}" stroke="{p["border"]}"/>')
        out.append(mono(foot, x + 26, y + ch - 22, 13, p[tone], spread=1.6)[0])
    H = rnd(y + ch + 40)
    body = glows(p, W, H, [(1080, 120, 360, "accent2"), (160, H - 120, 320, "accent")]) + head + "".join(out)
    return page(p, H, "Profile: ops background, observability first, AI that’s accountable.", body, css, node=53, top=False)


# ---------------------------------------------------------------- 02 building
STACK = [
    ("human", "warm", "HUMAN", "Owns priorities, approves risky actions", ["approval gates", "autonomy levels"]),
    ("board", "accent", "AIOPSBOARD", "Source of truth for all work", ["WIP limits", "policies", "audit trail"]),
    ("tree", "accent2", "HARMONY · HERDR", "Coordinates many AI engines", ["routing", "quotas", "write locks"]),
    ("spark", "ink2", "ENGINES", "Claude · Codex · Gemini · Grok · local", ["planner", "builder", "blind review"]),
    ("server", "mute", "INFRASTRUCTURE", "Where it all runs, observed", ["Proxmox", "Docker", "Prometheus"]),
]


def stack(p):
    head, css, y0 = section_head(p, "02", "CURRENTLY BUILDING", "A control plane for AI coding agents",
                                 "Run the way you’d run production infrastructure: work queues, limits, permissions, logs and review.")
    x0, w, h, gap = 236, 784, 80, 14
    out = []
    for i, (ic, tone, tag, title, tags) in enumerate(STACK):
        y = y0 + i * (h + gap)
        out.append(card(p, x0, y, w, h))
        out.append(f'<rect x="{x0}" y="{y + 16}" width="4" height="{h - 32}" rx="2" fill="{p[tone]}"/>')
        out.append(tile(p, ic, x0 + 22, y + 16, 48, tone))
        out.append(mono(tag, x0 + 88, y + 34, 12, p[tone], spread=2.2)[0])
        out.append(f'<text class="sans" x="{x0 + 88}" y="{y + 60}" font-size="20" font-weight="700" fill="{p["ink"]}">{esc(title)}</text>')
        cwid = chips_width(tags)
        assert x0 + 88 + tw(title, 20) + 24 < x0 + w - 22 - cwid, f"stack row {tag} overflows"
        out.append(chips_row(p, x0 + w - 22 - cwid, y + h / 2 - 14, tags)[0])
    top, bot = y0 + 8, y0 + 5 * (h + gap) - gap - 8
    mid = (top + bot) / 2
    L = bot - top
    rails = (
        f'<path d="M190 {top}V{bot}" stroke="{p["accent"]}" stroke-opacity=".35" stroke-width="2"/>'
        f'<path d="M1066 {top}V{bot}" stroke="{p["warm"]}" stroke-opacity=".35" stroke-width="2"/>'
        f'<path d="M184 {bot - 8}l6 8 6-8" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-linecap="round"/>'
        f'<path d="M1060 {top + 8}l6-8 6 8" fill="none" stroke="{p["warm"]}" stroke-width="2" stroke-linecap="round"/>'
        + mono("WORK FLOWS DOWN", 160, mid, 12, p["accent"], spread=2.2, anchor="middle")[0].replace(
            "<text ", f'<text transform="rotate(-90 160 {mid})" ', 1)
        + mono("EVIDENCE FLOWS UP", 1096, mid, 12, p["warm"], spread=2.2, anchor="middle")[0].replace(
            "<text ", f'<text transform="rotate(90 1096 {mid})" ', 1)
    )
    pk = []
    for j in range(3):
        d = f"{-j * 1.6:.1f}s"
        pk.append(f'<circle class="pkd" opacity="0" style="animation-delay:{d}" cx="190" cy="{top}" r="5" fill="{p["accent"]}"/>')
        pk.append(f'<circle class="pku" opacity="0" style="animation-delay:{d}" cx="1066" cy="{bot}" r="5" fill="{p["warm"]}"/>')
    css += (f".pkd{{animation:pkd 4.8s linear infinite}}.pku{{animation:pku 4.8s linear infinite}}"
            f"@keyframes pkd{{0%{{opacity:0;transform:translateY(0)}}8%,90%{{opacity:1}}100%{{opacity:0;transform:translateY({L}px)}}}}"
            f"@keyframes pku{{0%{{opacity:0;transform:translateY(0)}}8%,90%{{opacity:1}}100%{{opacity:0;transform:translateY(-{L}px)}}}}")
    H = rnd(bot + 8 + 40)
    body = glows(p, W, H, [(1100, 160, 360, "accent"), (120, H - 140, 340, "accent2")]) + head + rails + "".join(pk) + "".join(out)
    return page(p, H, "Control plane for AI agents: human, AIOpsBoard, Harmony and Herdr, AI engines, infrastructure.", body, css, node=53)


PROJECTS = [
    ("board", "accent", "AIOpsBoard",
     "Self-hosted Kanban that AI agents operate over MCP, with WIP limits, policies, approval gates and a full audit trail. One static binary, terminal and web UI.",
     ["Go", "SQLite", "MCP"]),
    ("tree", "accent2", "Harmony",
     "Hierarchical coordinator for several AI engines (planner → builder → blind reviewers) with shared budgets, write locks, cancellation and read-only sandboxes.",
     ["Python", "SQLite"]),
    ("swarm", "warm", "Herdr Swarm Cockpit",
     "One workspace per project with an orchestrator, an agent swarm and a pre-push gate: secrets scan, tests and review. Routes work between models by quota.",
     ["Bash", "Python", "systemd"]),
    ("wave", "accent", "Dobby One",
     "A Linux terminal and voice assistant that drives the AI CLIs you already use and asks before it acts. Long-term memory lives in a Markdown vault.",
     ["Python", "voice", "Markdown"]),
]

PRINCIPLES = [
    ("board", "accent", "The board records work; it never executes it."),
    ("eye", "accent2", "No agent approves its own output."),
    ("human", "warm", "Only the project owner raises autonomy."),
    ("undo", "accent", "Every change is small, reversible and logged."),
]


def projects(p):
    css = ".blip{animation:led 1.8s ease-in-out infinite}"
    out = []
    note = "PRIVATE WHILE IN ACTIVE DEVELOPMENT · HAPPY TO WALK THROUGH THEM ON A CALL"
    out.append(icon("lock", M, 30, 18, p["mute"]))
    out.append(mono(note, M + 28, 44, 12, p["mute"], spread=1.4)[0])
    gap = 22
    cw = (INNER - gap) / 2
    wrapped = [wrap(d, 18, cw - 52) for _, _, _, d, _ in PROJECTS]
    n = max(map(len, wrapped))
    ch = 124 + (n - 1) * 27 + 80
    y0 = 68
    for i, ((ic, tone, name, _, tags), lines) in enumerate(zip(PROJECTS, wrapped)):
        x, y = M + (i % 2) * (cw + gap), y0 + (i // 2) * (ch + gap)
        out.append(card(p, x, y, cw, ch, tone, f"c_{tone}"))
        out.append(tile(p, ic, x + 26, y + 26, 54, tone))
        out.append(f'<text class="sans" x="{x + 96:.1f}" y="{y + 56}" font-size="26" font-weight="800" letter-spacing="-.3" fill="{p["ink"]}">{esc(name)}</text>')
        out.append(f'<circle class="blip" cx="{x + 100:.1f}" cy="{y + 76}" r="3.5" fill="{p[tone]}"/>'
                   + mono("IN DEVELOPMENT · PRIVATE", x + 112, y + 80, 11, p["mute"], spread=1.4)[0])
        out.append(text_lines(lines, x + 26, y + 124, 18, 27, p["ink2"]))
        out.append(chips_row(p, x + 26, y + ch - 52, tags)[0])
    py = y0 + 2 * ch + gap + 64
    out.append(mono("DESIGN PRINCIPLES", M, py, 13, p["accent"], spread=2.6)[0])
    colw = INNER / 4
    plines = [wrap(t, 17, colw - 80) for *_, t in PRINCIPLES]
    for k, ((ic, tone, _), lines) in enumerate(zip(PRINCIPLES, plines)):
        x = M + k * colw
        out.append(tile(p, ic, x, py + 24, 46, tone))
        out.append(text_lines(lines, x + 60, py + 44, 17, 24, p["ink2"], weight=500))
    H = rnd(py + 24 + max(46, 20 + (max(map(len, plines)) - 1) * 24 + 10) + 44)
    body = glows(p, W, H, [(600, H - 100, 420, "accent")]) + "".join(out)
    return page(p, H, "Private projects in active development: AIOpsBoard, Harmony, Herdr Swarm Cockpit, Dobby One.", body, css)


# ---------------------------------------------------------------- 03 public work
REPOS = [
    ("observability-stack", "pulse", "accent", "Observability Stack",
     "Docker-based monitoring for Proxmox VE: Prometheus, Grafana, Loki, Tempo, Alloy and Alertmanager, with ready-made dashboards.",
     ["METRICS", "LOGS", "TRACES", "ALERTS"]),
    ("devops-lab", "lab", "accent2", "DevOps Lab",
     "A hands-on lab for Ansible automation, Docker services, Kubernetes experiments and CI/CD pipelines.",
     ["ANSIBLE", "DOCKER", "K8S", "CI/CD"]),
    ("ELK", "search", "warm", "ELK Stack",
     "Elasticsearch, Logstash and Kibana on Docker Compose, adapted from docker-elk for log collection and search.",
     ["ELASTIC", "LOGSTASH", "KIBANA"]),
    ("claude-mods", "plug", "accent", "Claude Mods",
     "Claude Code plugins: per-request token and cache-hit telemetry, a per-turn flow diagram and live sub-step progress.",
     ["AI TOOLING", "TELEMETRY"]),
    ("omarchy-sync-mesh", "sync", "accent2", "Omarchy Sync Mesh",
     "A desktop bar widget that keeps Linux configuration (themes, shortcuts, shell, hooks) in sync across machines through Git.",
     ["LINUX", "GIT", "QML"]),
    ("omarchy-vox-portrait", "mic", "warm", "Vox Portrait",
     "A theme-aware desktop plugin that visualises live microphone input and reveals speech-to-text as it is transcribed.",
     ["QML", "VOICE", "UI"]),
]

SW = W // 2                # a repo slice is half the canvas
CW = SW - M - SPINE        # card width: outer margin M, centre gutter 2 * SPINE


def public_head(p):
    head, css, y = section_head(p, "03", "PUBLIC WORK", "Open infrastructure and tooling",
                                "Monitoring stacks, automation labs and developer tools. Every card opens its repository.")
    H = rnd(y - 8)
    body = glows(p, W, H, [(1100, 60, 300, "accent2")]) + head
    return page(p, H, "Public work: open infrastructure and tooling.", body, css, node=53)


def repo_card(p, idx, repo, ic, tone, name, desc, tags, n_lines):
    """One half of a two-up row. Left halves carry the spine; both share the canvas grid."""
    left = idx % 2 == 0
    lines = wrap(desc, 18, CW - 52)
    ch0 = 132 + (n_lines - 1) * 27 + 84
    H = rnd(ch0 + 24)
    ch, cy = H - 24, 12
    cx = M if left else SPINE
    css = (".nudge{animation:nudge 3.2s ease-in-out infinite}"
           "@keyframes nudge{0%,70%,100%{transform:none}80%{transform:translate(3px,-3px)}}")
    ax = cx + CW - 44
    assert cx + 100 + tw(name, 27) < ax - 30, f"repo name {name} overflows"
    body = (glows(p, SW, H, [])
            + (spine(p, H) if left else "")
            + card(p, cx, cy, CW, ch, tone, f"c_{tone}")
            + tile(p, ic, cx + 26, cy + 26, 56, tone, draw=True)
            + f'<text class="sans" x="{cx + 100}" y="{cy + 58}" font-size="27" font-weight="800" letter-spacing="-.4" fill="{p["ink"]}">{esc(name)}</text>'
            + mono(f"LFDM-85/{repo}", cx + 100, cy + 82, 13, p["mute"], weight=500)[0]
            + f'<circle cx="{ax}" cy="{cy + 52}" r="20" fill="{p["chip"]}" stroke="{p["panel_border"]}"/>'
            + f'<g class="nudge"><path d="M{ax - 6} {cy + 58}l12-12M{ax - 3} {cy + 46}h9v9" fill="none" stroke="{p[tone]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></g>'
            + text_lines(lines, cx + 26, cy + 132, 18, 27, p["ink2"])
            + chips_row(p, cx + 26, cy + ch - 54, tags)[0])
    return frame(p, SW, H, f"{name}: {desc}", body, BASE_CSS + css,
                 shape="mid", ox=0 if left else SW, edges="l" if left else "r")


# ---------------------------------------------------------------- 04 homelab
def homelab(p):
    head, css, hy = section_head(
        p, "04", "THE HOMELAB", "Production-like, held to production standards",
        "Where I practise the full lifecycle: deploy, secure, observe, break, fix and write it down. "
        "My AI agents work here too, under the same rules as any other service.")
    out = []

    def node(x, y, w, h, ic, title, sub, tone, led=True):
        s = card(p, x, y, w, h)
        s += icon(ic, x + 18, y + 18, 24, p[tone])
        if led:
            s += f'<circle class="led" cx="{x + w - 20}" cy="{y + 28}" r="4" fill="{p[tone]}"/>'
        s += f'<text class="sans" x="{x + 18}" y="{y + h - 40}" font-size="19" font-weight="700" fill="{p["ink"]}">{esc(title)}</text>'
        s += f'<text class="sans" x="{x + 18}" y="{y + h - 17}" font-size="15" fill="{p["mute"]}">{esc(sub)}</text>'
        return s

    cy = hy + 172
    # links first, boxes on top: packets vanish "inside" the firewall and reappear
    out.append(f'<path d="M190 {cy}H468" stroke="{p["accent"]}" stroke-opacity=".45" stroke-width="2"/>')
    for j in range(3):
        out.append(f'<circle class="pk" opacity="0" style="animation-delay:{-j * 1.1:.1f}s" cx="190" cy="{cy}" r="4.5" fill="{p["accent"]}"/>')
    css += (".pk{animation:pk 3.3s linear infinite}"
            "@keyframes pk{0%{opacity:0;transform:none}6%,92%{opacity:1}100%{opacity:0;transform:translateX(278px)}}")
    for ty in (hy + 112, hy + 230):
        out.append(f'<path class="dash" d="M848 {ty}H904" stroke="{p["accent2"]}" stroke-width="2"/>')
    out.append(node(M, cy - 60, 134, 120, "globe", "Internet", "WAN", "mute", led=False))
    out.append(node(244, cy - 60, 176, 120, "lock", "Firewall", "OPNsense · ACLs", "warm"))
    hx, hw, hh = 468, 380, 360
    out.append(card(p, hx, hy, hw, hh, "accent"))
    out.append(mono("PROXMOX VE · HOST", hx + 22, hy + 36, 13, p["accent"], spread=2.2)[0])
    nw, nh = 160, 112
    inner = [("server", "Linux VMs", "Debian · Ubuntu", "accent"), ("box", "LXC", "isolated services", "accent"),
             ("layers", "Docker", "Compose stacks", "accent2"), ("spark", "AI agents", "same rules apply", "warm")]
    for k, (ic, t, s, tone) in enumerate(inner):
        x, y = hx + 22 + (k % 2) * (nw + 16), hy + 56 + (k // 2) * (nh + 14)
        out.append(node(x, y, nw, nh, ic, t, s, tone))
    by = hy + 56 + 2 * nh + 14 + 14
    out.append(f'<rect x="{hx + 22}" y="{by}" width="{hw - 44}" height="{hy + hh - 18 - by}" rx="10" fill="{p["chip"]}" stroke="{p["panel_border"]}"/>')
    out.append(icon("disk", hx + 38, by + 8, 18, p["accent"]))
    out.append(mono("BACKUPS · SNAPSHOTS · ALERTING", hx + 66, by + 22, 12, p["ink2"], spread=1.2)[0])
    ox, ow = 904, W - M - 904
    oh = 232
    out.append(card(p, ox, hy, ow, oh, "accent2"))
    out.append(mono("OBSERVABILITY", ox + 22, hy + 36, 13, p["accent2"], spread=2.2)[0])
    for k, t in enumerate(["Prometheus", "Grafana", "Loki · Alloy", "Alertmanager", "Elastic Stack"]):
        yy = hy + 72 + k * 33
        out.append(f'<circle class="led" style="animation-delay:{k * .35:.2f}s" cx="{ox + 28}" cy="{yy - 6}" r="4" fill="{p["accent2"]}"/>')
        out.append(f'<text class="sans" x="{ox + 44}" y="{yy}" font-size="18" fill="{p["ink"]}">{t}</text>')
    ly = hy + oh + 16
    out.append(f'<rect x="{ox}" y="{ly}" width="{ow}" height="{hy + hh - ly}" rx="14" fill="none" stroke="{p["accent2"]}" stroke-opacity=".7" stroke-dasharray="6 5"/>')
    out.append(mono("LEARNING NEXT", ox + 22, ly + 34, 12, p["mute"], spread=2.2)[0])
    out.append(text_lines(["Kubernetes", "OpenShift"], ox + 22, ly + 64, 19, 26, p["ink2"], weight=600))
    cap = "AREAS OF PRACTICE, NOT A LIVE TOPOLOGY"
    out.append(mono(cap, W / 2, hy + hh + 42, 12, p["mute"], spread=2, weight=600, anchor="middle")[0])
    H = rnd(hy + hh + 66)
    body = glows(p, W, H, [(660, hy + 180, 420, "accent"), (1080, H - 120, 300, "accent2")]) + head + "".join(out)
    return page(p, H, "Homelab practice areas: firewall, Proxmox VE host with VMs, LXC, Docker and AI agents, observability, backups; Kubernetes and OpenShift are learning directions.", body, css, node=53)


# ---------------------------------------------------------------- 05 toolbox
TOOLBOX = [
    ("server", "accent", "Systems", ["Linux", "Debian", "Ubuntu", "Arch", "Proxmox VE", "LXC", "systemd", "Bash"], []),
    ("box", "accent2", "Containers & automation", ["Docker", "Compose", "Ansible", "CI/CD"], ["Kubernetes", "OpenShift"]),
    ("lock", "warm", "Networking & security", ["OPNsense", "Firewalling", "Access control", "Secrets hygiene", "OpenSSL"], []),
    ("pulse", "accent", "Observability", ["Prometheus", "Grafana", "Loki", "Tempo", "Alloy", "Alertmanager", "Elastic Stack"], []),
    ("code", "accent2", "Code", ["Python", "Go", "TypeScript", "QML", "SQL"], []),
    ("spark", "warm", "AI engineering", ["MCP servers", "Multi-agent orchestration", "Claude Code", "Codex", "Gemini",
                                         "Local models", "Evaluation loops"], []),
]


def toolbox(p):
    head, css, y = section_head(p, "05", "TOOLBOX", "What I reach for",
                                "Solid chips are daily drivers. Dashed chips are skills I’m actively growing.")
    out = []
    cx0, cx1, size, ch_h, g = 384, W - M, 14, 29, 10
    y += 4
    for r, (ic, tone, label, core, grow) in enumerate(TOOLBOX):
        items = [(c, False) for c in core] + [(c, True) for c in grow]
        rows, cur, x = [], [], cx0
        for lab, dashed in items:
            w = len(lab) * .6 * size + 22
            if cur and x + w > cx1:
                rows.append(cur)
                cur, x = [], cx0
            cur.append((lab, dashed, x))
            x += w + g
        rows.append(cur)
        rh = len(rows) * (ch_h + 10) - 10 + 36
        if r:
            out.append(f'<path d="M{M} {y}H{W - M}" stroke="{p["border"]}"/>')
        out.append(tile(p, ic, M, y + rh / 2 - 21, 42, tone))
        out.append(f'<text class="sans" x="{M + 58}" y="{y + rh / 2 + 7:.1f}" font-size="19" font-weight="700" fill="{p["ink"]}">{esc(label)}</text>')
        for k, row in enumerate(rows):
            for lab, dashed, x in row:
                out.append(chip(p, x, y + 18 + k * (ch_h + 10), lab, size, dashed)[0])
        y += rh
    H = rnd(y + 24)
    body = glows(p, W, H, [(1120, 120, 320, "accent"), (120, H - 120, 300, "warm")]) + head + "".join(out)
    return page(p, H, "Toolbox: systems, containers and automation, networking and security, observability, code, AI engineering.", body, css, node=53)


# ---------------------------------------------------------------- 06 how I work
STEPS = [
    ("layers", "accent", "Understand the system", "See the whole before touching one part of it."),
    ("eye", "accent2", "Make it observable", "Metrics, logs and an audit trail ship with the feature."),
    ("bolt", "warm", "Automate, gate the risky", "A human approves anything destructive or irreversible."),
    ("check", "accent", "Verify, don’t trust", "Whether it came from a colleague, a script or a model."),
]


def process(p):
    head, css, y = section_head(p, "06", "HOW I WORK", "Same discipline for people, scripts and models", "")
    cy = y + 50
    xs = [M + INNER / 8 * (2 * k + 1) for k in range(4)]
    T, travel = 6.0, 70.0
    span = xs[-1] - xs[0]
    out = [f'<path d="M{xs[0]} {cy}H{xs[-1]}" stroke="{p["border"]}" stroke-width="2"/>',
           f'<rect class="beam" opacity="0" x="{xs[0] - 70}" y="{cy - 1.5}" width="140" height="3" rx="1.5" fill="url(#beamG)"/>']
    defs = (f'<defs><linearGradient id="beamG"><stop stop-color="{p["accent"]}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{p["accent"]}"/><stop offset="1" stop-color="{p["accent"]}" stop-opacity="0"/></linearGradient></defs>')
    css += (f".beam{{animation:beam {T}s linear infinite}}"
            f"@keyframes beam{{0%{{opacity:0;transform:none}}4%{{opacity:1}}{travel:.0f}%{{opacity:1;transform:translateX({span:.0f}px)}}"
            f"{travel + 4:.0f}%,100%{{opacity:0;transform:translateX({span:.0f}px)}}}}")
    for k, ((ic, tone, title, desc), x) in enumerate(zip(STEPS, xs)):
        a = travel * k / 3
        css += (f".ring{k}{{animation:ring{k} {T}s linear infinite}}"
                f"@keyframes ring{k}{{0%,{a:.1f}%{{stroke:{p['panel_border']}}}{a + 2:.1f}%,92%{{stroke:{p[tone]}}}100%{{stroke:{p['panel_border']}}}}}")
        out.append(f'<circle cx="{x:.1f}" cy="{cy}" r="38" fill="{p["panel"]}"/>'
                   f'<circle class="ring{k}" cx="{x:.1f}" cy="{cy}" r="38" fill="none" stroke="{p[tone]}" stroke-width="2"/>'
                   + icon(ic, x - 15, cy - 15, 30, p[tone]))
        out.append(mono(f"STEP 0{k + 1}", x, cy + 74, 12, p["mute"], spread=2, anchor="middle")[0])
        out.append(f'<text class="sans" x="{x:.1f}" y="{cy + 106}" font-size="21" font-weight="700" text-anchor="middle" fill="{p["ink"]}">{esc(title)}</text>')
        out.append(text_lines(wrap(desc, 17, INNER / 4 - 22), x, cy + 136, 17, 25, p["mute"], anchor="middle"))
    H = rnd(cy + 136 + 25 + 40)
    body = glows(p, W, H, [(600, cy, 460, "accent2")]) + defs + head + "".join(out)
    return page(p, H, "How I work: understand the system, make it observable, automate and gate the risky, verify don’t trust.", body, css, node=53)


# ---------------------------------------------------------------- contact
def cta(p, mode):
    H = 224
    bx, bw, bh = 812, 332, 68
    by = (H - bh) / 2 + 8
    css = (".nudge{animation:nudge 2.4s ease-in-out infinite}@keyframes nudge{0%,60%,100%{transform:none}75%{transform:translateX(5px)}}"
           ".halo{transform-box:fill-box;transform-origin:center;animation:halo 2.8s ease-out infinite}"
           "@keyframes halo{0%{opacity:.7;transform:scale(1)}100%{opacity:0;transform:scale(1.12,1.5)}}"
           f".sweep{{animation:sweep 4s ease-in-out infinite}}@keyframes sweep{{0%,55%{{transform:translateX(0)}}100%{{transform:translateX({bw + 120}px)}}}}")
    head = mono("GET IN TOUCH", M, 64, 13, p["accent"], spread=2.6)[0]
    body = (glows(p, W, H, [(980, 110, 300, "accent"), (200, 0, 260, "accent2")])
            + f'<defs><clipPath id="bclip"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh / 2}"/></clipPath>'
              f'<linearGradient id="swG"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/>'
              f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
            + head
            + f'<text class="sans" x="{M}" y="{112}" font-size="32" font-weight="800" letter-spacing="-.5" fill="{p["ink"]}">Working on platform, DevOps or</text>'
            + f'<text class="sans" x="{M}" y="{152}" font-size="32" font-weight="800" letter-spacing="-.5" fill="{p["accent"]}">AI-operations problems?</text>'
            + f'<text class="sans" x="{M}" y="{188}" font-size="18" fill="{p["mute"]}">I’m happy to walk through any of the private projects on a call.</text>'
            + f'<rect class="halo" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh / 2}" fill="none" stroke="{p["accent"]}" stroke-width="2"/>'
            + f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh / 2}" fill="url(#acc)"/>'
            + f'<g clip-path="url(#bclip)"><rect class="sweep" x="{bx - 120}" y="{by}" width="90" height="{bh}" fill="url(#swG)" transform="skewX(-20)"/></g>'
            + f'<text class="sans" x="{bx + 36}" y="{by + bh / 2 + 7}" font-size="21" font-weight="800" fill="{ON_ACC[mode]}">Let’s talk on LinkedIn</text>'
            + f'<g class="nudge"><path d="M{bx + bw - 62} {by + bh / 2}h22m-8-8 8 8-8 8" fill="none" stroke="{ON_ACC[mode]}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return page(p, H, "Working on platform, DevOps or AI-operations problems? Let’s talk on LinkedIn.", body, css,
                node=59, bottom=False)


# ---------------------------------------------------------------- nav pills
NAV = [("linkedin", "link", "LinkedIn"), ("building", "board", "Building"), ("work", "code", "Public work"),
       ("homelab", "server", "Homelab"), ("toolbox", "box", "Toolbox")]


NW, NH = W // len(NAV), 64


def nav_slice(p, i, ic, label, primary=False):
    """One cell of the nav bar that sits flush under the hero, as part of the canvas."""
    col = p["accent"] if primary else p["ink"]
    lw = 26 + tw(label, 17) + (20 if primary else 0)
    x0 = (NW - lw) / 2
    arrow = (f'<path d="M{x0 + lw - 12} {NH / 2 + 5}l9-9M{x0 + lw - 10} {NH / 2 - 4}h7v7" fill="none" stroke="{p["accent"]}" '
             f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>' if primary else "")
    body = (f'<path d="M0 .5H{NW}M0 {NH - .5}H{NW}" stroke="{p["border"]}"/>'
            + (f'<path d="M.5 20V{NH - 20}" stroke="{p["border"]}"/>' if i else "")
            + (f'<rect x="{NW / 2 - 22}" y="0" width="44" height="2" fill="url(#acc)"/>' if primary else "")
            + icon(ic, x0, NH / 2 - 9, 18, p["accent"])
            + f'<text class="sans" x="{x0 + 26:.1f}" y="{NH / 2 + 6}" font-size="17" font-weight="600" fill="{col}">{esc(label)}</text>'
            + arrow)
    edges = "l" if i == 0 else "r" if i == len(NAV) - 1 else ""
    return frame(p, NW, NH, label, body, shape="mid", ox=i * NW, edges=edges)


# ---------------------------------------------------------------- write
def write_all():
    n_lines = max(len(wrap(r[4], 18, CW - 52)) for r in REPOS)
    for mode, p in PALETTES.items():
        files = {
            "about": about(p), "ai-stack": stack(p), "projects": projects(p), "work": public_head(p),
            "homelab": homelab(p), "toolbox": toolbox(p), "process": process(p), "cta": cta(p, mode),
        }
        for i, r in enumerate(REPOS):
            files[f"repo-{r[0].lower()}"] = repo_card(p, i, *r, n_lines)
        for i, (key, ic, label) in enumerate(NAV):
            files[f"nav-{key}"] = nav_slice(p, i, ic, label, primary=key == "linkedin")
        for name, svg in files.items():
            (OUT / f"{name}-{mode}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    write_all()
