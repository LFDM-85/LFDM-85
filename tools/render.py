#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools", "brotli", "uharfbuzz"]
# ///
"""Draws the profile as a metro map and cuts it into the SVG slices README.md stacks.

Run:  uv run tools/render.py     (rewrites assets/*.svg and README.md)

One drawing per theme and width (1200 units wide for desktop, 600 for phones) is
built on a single canvas, then cropped into slices so that repository stations and
the LinkedIn button can be links. GitHub allows no web fonts in README images, so
lettering is shaped with HarfBuzz and written as outlines (Hanken Grotesk).
Slices have no background: they sit on GitHub's own ground in either theme.
"""
import io
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONT = Path(__file__).resolve().parent / "fonts" / "hanken-grotesk-latin.woff2"
WEIGHT = {"r": 400, "sb": 600, "xb": 800}
PAL = {
    "dark": dict(ink="#f0f6fc", mut="#9198a1", red="#ff5c4d", blue="#4aa3ff", green="#3fd684", yellow="#ffcf24",
                 on=dict(red="#0d1117", blue="#0d1117", green="#0d1117", yellow="#0d1117", ink="#0d1117")),
    "light": dict(ink="#1f2328", mut="#59636e", red="#d1372a", blue="#0969da", green="#1a7f37", yellow="#f2b600",
                  on=dict(red="#ffffff", blue="#ffffff", green="#ffffff", yellow="#1f2328", ink="#ffffff")),
}
LINKEDIN = "https://www.linkedin.com/in/luisfdmelo/"

# ------------------------------------------------------------------ content
ROLE = ["Systems administrator moving into", "DevOps and AI operations"]
PLACE = "Aveiro, Portugal"
CONTROL = [  # the red line, top to bottom
    ("A person", "sets priorities, approves anything risky"),
    ("AIOpsBoard", "Kanban that AI agents operate over MCP"),
    ("Harmony", "coordinates AI engines: budgets, write locks"),
    ("Herdr Swarm Cockpit", "a workspace per project, with a pre-push gate"),
    ("CHARLIE", "terminal and voice assistant, asks before it acts"),
    ("Engines", "Claude, Codex, Gemini, Grok, local models"),
]
HOMELAB = [  # the blue line; the last two are still being built
    ("Internet", "WAN"), ("OPNsense", "firewall, ACLs"), ("Proxmox VE", "Linux VMs, LXC"),
    ("AI agents", "same rules apply"), ("Docker", "Compose stacks"),
    ("Kubernetes", "learning next"), ("OpenShift", "learning next"),
]
OBSERVE = ["Prometheus", "Grafana", "Loki · Alloy", "Alertmanager", "Elastic Stack"]
REPOS = [  # in line order
    ("observability-stack", "Observability Stack", "Monitoring for Proxmox VE: Prometheus, Grafana, Loki, Tempo, Alloy."),
    ("devops-lab", "DevOps Lab", "Ansible, Docker, Kubernetes experiments and CI/CD pipelines."),
    ("ELK", "ELK Stack", "Elasticsearch, Logstash and Kibana on Docker Compose."),
    ("claude-mods", "Claude Mods", "Claude Code plugins: token telemetry, flow diagram, progress."),
    ("omarchy-sync-mesh", "Omarchy Sync Mesh", "Keeps Linux configuration in sync across machines through Git."),
    ("omarchy-vox-portrait", "Vox Portrait", "Visualises live microphone input and speech-to-text."),
]
TOOLBOX = [
    ("Control", "red", "MCP servers, multi-agent orchestration, Claude Code, Codex, Gemini, local models, evaluation loops"),
    ("Homelab", "blue", "Linux (Debian, Ubuntu, Arch), Proxmox VE, LXC, systemd, Bash, Docker, Compose, Ansible, CI/CD, OPNsense, firewalling, access control, secrets hygiene, OpenSSL"),
    ("Observability", "green", "Prometheus, Grafana, Loki, Tempo, Alloy, Alertmanager, Elastic Stack"),
    ("Code", "ink", "Python, Go, TypeScript, QML, SQL"),
]

# ------------------------------------------------------------------ lettering
_face, _fonts = None, {}


def font(key):
    global _face
    if _face is None:
        tt = TTFont(FONT)
        tt.flavor = None
        buf = io.BytesIO()
        tt.save(buf)
        _face = hb.Face(buf.getvalue())
    if key not in _fonts:
        f = hb.Font(_face)
        f.set_variations({"wght": WEIGHT[key]})
        _fonts[key] = f
    return _fonts[key]


def shape(txt, key):
    buf = hb.Buffer()
    buf.add_str(txt)
    buf.guess_segment_properties()
    hb.shape(font(key), buf, {"kern": True, "liga": True})
    return [(i.codepoint, p.x_advance, p.x_offset) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


def width(txt, size, key="r", track=0.0):
    gl = shape(txt, key)
    return (sum(a for _, a, _ in gl) / font(key).face.upem + track * (len(gl) - 1)) * size


def wrap(txt, size, maxw, key="r"):
    lines, cur = [], ""
    for word in txt.split():
        t = f"{cur} {word}".strip()
        if cur and width(t, size, key) > maxw:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]


class Canvas:
    """Collects drawing elements with their vertical extent, then writes crops of them."""

    def __init__(self, mode, w):
        self.p, self.mode, self.w = PAL[mode], mode, w
        self.glyphs, self.els = {}, []

    def add(self, svg, y0, y1, ids=()):
        self.els.append((y0, y1, svg, set(ids)))

    def col(self, c):
        return self.p.get(c, c)

    def text(self, txt, x, y, size, f="r", fill="ink", anchor="start", track=0.0):
        fnt = font(f)
        upem = fnt.face.upem
        k, tr = size / upem, track * upem
        uses, ids, cx = [], [], 0.0
        for gid, adv, xo in shape(txt, f):
            gid_id = f"{f}{gid}"
            if gid_id not in self.glyphs:
                pen = SVGPathPen(None, ntos=lambda v: str(int(round(v))))
                fnt.draw_glyph_with_pen(gid, pen)
                self.glyphs[gid_id] = pen.getCommands()
            if self.glyphs[gid_id]:
                uses.append(f'<use href="#{gid_id}" x="{round(cx + xo)}"/>')
                ids.append(gid_id)
            cx += adv + tr
        wd = (cx - tr) * k
        x += {"start": 0, "middle": -wd / 2, "end": -wd}[anchor]
        self.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f} -{k:.4f})" fill="{self.col(fill)}">{"".join(uses)}</g>',
                 y - size, y + size * .3, ids)
        return wd

    def para(self, txt, x, y, maxw, size, lh, f="r", fill="ink"):
        lines = wrap(txt, size, maxw, f)
        for i, ln in enumerate(lines):
            self.text(ln, x, y + i * lh, size, f, fill)
        return y + (len(lines) - 1) * lh

    def route(self, pts, col, sw=14, r=44, dash=None):
        """A metro line through pts, with rounded corners."""
        d = f"M{pts[0][0]:g} {pts[0][1]:g}"
        for i in range(1, len(pts) - 1):
            (ax, ay), (bx, by), (cx, cy) = pts[i - 1], pts[i], pts[i + 1]
            la = ((bx - ax) ** 2 + (by - ay) ** 2) ** .5
            lc = ((cx - bx) ** 2 + (cy - by) ** 2) ** .5
            rr = min(r, la / 2, lc / 2)
            d += (f"L{bx - (bx - ax) / la * rr:g} {by - (by - ay) / la * rr:g}"
                  f"Q{bx:g} {by:g} {bx + (cx - bx) / lc * rr:g} {by + (cy - by) / lc * rr:g}")
        d += f"L{pts[-1][0]:g} {pts[-1][1]:g}"
        ys = [p[1] for p in pts]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{self.col(col)}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{da}/>',
                 min(ys) - sw, max(ys) + sw)

    def station(self, x, y, r=9):
        self.add(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{self.p["ink"]}"/>', y - r, y + r)

    def interchange(self, x, y, other):
        self.add(f'<circle cx="{x:g}" cy="{y:g}" r="17" fill="{self.p["ink"]}"/><circle cx="{x:g}" cy="{y:g}" r="7.5" fill="{self.col(other)}"/>', y - 17, y + 17)

    def pill(self, x, y, txt, col, size=19, h=36):
        """A line's name plate; x, y is its top left. Returns its width."""
        w = width(txt, size, "xb") + 34
        if col == "ink":
            self.add(f'<rect x="{x + 1:g}" y="{y + 1:g}" width="{w - 2:.1f}" height="{h - 2}" rx="{h / 2 - 1}" fill="none" stroke="{self.p["ink"]}" stroke-width="2"/>', y, y + h)
            self.text(txt, x + 17, y + h / 2 + size * .35, size, "xb")
        else:
            self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{self.col(col)}"/>', y, y + h)
            self.text(txt, x + 17, y + h / 2 + size * .35, size, "xb", self.p["on"][col])
        return w

    def crop(self, name, x, y, w, h):
        body = [e for e in self.els if e[1] > y and e[0] < y + h]
        ids = set().union(*[e[3] for e in body]) if body else set()
        defs = "".join(f'<path id="{i}" d="{self.glyphs[i]}"/>' for i in sorted(ids))
        (OUT / f"{name}-{self.mode}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:g} {y:g} {w:g} {h:g}" width="{w:g}" height="{h:g}">'
            f'<defs>{defs}</defs>{"".join(e[2] for e in body)}</svg>\n')


def cta(c, x, y, size, h):
    """The one filled button on the sheet; returns its width."""
    w = width("Talk on LinkedIn", size, "xb") + h + 26
    c.add(f'<rect x="{x:g}" y="{y:g}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{c.p["yellow"]}"/>', y, y + h)
    c.text("Talk on LinkedIn", x + h / 2 - 2, y + h / 2 + size * .35, size, "xb", "#0d1117")
    ax, ay, s = x + w - h / 2 + 2, y + h / 2 - 7, 13
    c.add(f'<path d="M{ax - s:g} {ay + s:g}L{ax:g} {ay:g}M{ax - s + 3:g} {ay:g}H{ax:g}V{ay + s - 3:g}" fill="none" stroke="#0d1117" stroke-width="2.6"/>', ay, ay + s)
    return w


# ------------------------------------------------------------------- drawings
def wide(mode):
    """The 1200-unit sheet. Returns the canvas and its rows of (name, x, y, w, h, href, alt)."""
    c = Canvas(mode, 1200)
    c.text("Luís", 56, 196, 168, "xb", track=-0.045)
    c.text("Melo", 56, 344, 168, "xb", track=-0.045)
    for i, ln in enumerate(ROLE):
        c.text(ln, 62, 418 + i * 35, 27, "sb")
    c.text(PLACE, 62, 418 + len(ROLE) * 35 + 4, 22, "r", "mut")
    cta(c, 60, 534, 24, 62)

    RX, BY, GY = 720, 900, 1110                 # red column, blue row, green row
    # control line
    w = c.pill(RX - 22, 34, "Control", "red")
    c.text("private, in development", RX - 22 + w + 14, 59, 19, "r", "mut")
    c.route([(RX, 70), (RX, BY)], "red")
    for i, (name, desc) in enumerate(CONTROL):
        y = 132 + i * 112
        c.station(RX, y)
        c.text(name, RX + 34, y + 4, 28, "xb", track=-0.01)
        c.text(desc, RX + 34, y + 32, 19, "r", "mut")
    # homelab line
    xs = [110, 300, 500, RX, 900, 1030, 1140]
    w = c.pill(56, 770, "Homelab", "blue")
    c.text("areas of practice, not a live topology", 56 + w + 14, 795, 19, "r", "mut")
    c.route([(xs[0], BY), (xs[4], BY)], "blue")
    c.route([(xs[4], BY), (xs[6], BY)], "blue", dash="2 22")
    for i, ((name, desc), x) in enumerate(zip(HOMELAB, xs)):
        up = i % 2 == 0
        if name == "AI agents":
            c.interchange(x, BY, "red")
        elif name != "Docker":
            c.station(x, BY)
        ax = max(x, 62 + width(name, 23, "xb") / 2) if i == 0 else min(x, 1160 - width(name, 23, "xb") / 2)
        c.text(name, ax, BY - 50 if up else BY + 48, 23, "xb", anchor="middle")
        c.text(desc, ax, BY - 26 if up else BY + 72, 18, "r", "mut", anchor="middle")
    # observability line
    gx = [760, 600, 440, 280, 120]
    c.route([(900, BY), (900, GY), (gx[-1], GY)], "green")
    c.interchange(900, BY, "green")
    c.pill(930, 1020, "Observability", "green")
    for name, x in zip(OBSERVE, gx):
        last = name == OBSERVE[-1]
        if not last:
            c.station(x, GY)
        c.text(name, x, GY - 30 if last else GY + 46, 22, "sb", anchor="middle" if not last else "start")
    # public line: three rows of two, each station a link
    rows = [1340, 1490, 1640]
    c.route([(120, GY), (120, rows[0]), (1150, rows[0]), (1150, rows[1]), (50, rows[1]), (50, rows[2]), (820, rows[2])], "yellow")
    c.interchange(120, GY, "yellow")
    c.pill(150, 1206, "Public repositories", "yellow")
    c.text("each station opens its repository", 150 + width("Public repositories", 19, "xb") + 48, 1231, 19, "r", "mut")
    cells = []
    order = [(0, 0), (0, 1), (1, 1), (1, 0), (2, 0), (2, 1)]   # the line snakes: row, column
    for (slug, name, desc), (r, col) in zip(REPOS, order):
        x, y = 200 + col * 560, rows[r]
        c.station(x, y, 10)
        c.text(name, x - 12, y + 44, 25, "xb", track=-0.01)
        c.para(desc, x - 12, y + 72, 380, 18, 24, "r", "mut")
        cells.append((r, col, slug, name, desc))
    # toolbox: the map key
    ty = 1810
    c.text("Toolbox", 56, ty, 40, "xb", track=-0.02)
    y = ty + 54
    for label, col, items in TOOLBOX:
        c.pill(56, y - 25, label, col)
        y = c.para(items, 250, y, 880, 21, 31) + 54
    end = y - 54 + 30

    rows_out = [[("hero", 0, 0, 1200, 520, None, None)],
                [("cta", 0, 520, 480, 100, LINKEDIN, "Talk on LinkedIn"), ("hero-b", 480, 520, 720, 100, None, "")],
                [("network", 0, 620, 1200, 650, None, None)]]
    for r in range(3):
        row = []
        for col in range(2):
            _, _, slug, name, desc = next(k for k in cells if k[0] == r and k[1] == col)
            row.append((f"repo-{slug.lower()}", col * 600, 1270 + r * 150, 600, 150, f"https://github.com/LFDM-85/{slug}", f"{name}: {desc}"))
        rows_out.append(row)
    rows_out.append([("toolbox", 0, 1720, 1200, end - 1720, None, None)])
    return c, rows_out


def narrow(mode):
    """The 600-unit sheet for phones: the same network, run top to bottom."""
    c = Canvas(mode, 600)
    c.text("Luís", 26, 150, 136, "xb", track=-0.045)
    c.text("Melo", 26, 270, 136, "xb", track=-0.045)
    for i, ln in enumerate(ROLE):
        c.text(ln, 30, 332 + i * 34, 26, "sb")
    c.text(PLACE, 30, 332 + len(ROLE) * 34 + 4, 22, "r", "mut")
    cta(c, 26, 448, 20, 56)

    LX = 56
    # control line
    w = c.pill(LX - 22, 560, "Control", "red")
    c.text("private, in development", LX - 22 + w + 12, 585, 19, "r", "mut")
    ys = [650 + i * 104 for i in range(len(CONTROL))]
    ai = ys[-1] + 104 * 4                        # where the homelab line meets it
    c.route([(LX, 596), (LX, ys[-1] + 52), (LX - 26, ys[-1] + 104), (LX - 26, ai)], "red", r=30)
    for (name, desc), y in zip(CONTROL, ys):
        c.station(LX, y)
        c.text(name, LX + 32, y + 2, 26, "xb", track=-0.01)
        c.text(desc, LX + 32, y + 29, 19, "r", "mut")
    # homelab line
    hy = [ys[-1] + 104 * (i + 1) + 0 for i in range(len(HOMELAB))]
    hy = [y + 60 for y in hy]
    ai = hy[3]
    c.els = [e for e in c.els if "stroke-width=\"14\"" not in e[2]]   # redraw the red line now that ai is known
    c.route([(LX, 596), (LX, ys[-1] + 40), (LX - 26, ys[-1] + 92), (LX - 26, ai)], "red", r=30)
    c.pill(LX + 60, hy[0] - 78, "Homelab", "blue")
    c.route([(LX, hy[0]), (LX, hy[4])], "blue")
    c.route([(LX, hy[4]), (LX, hy[6])], "blue", dash="2 22")
    GX = 340
    gy = [hy[4] + 96 + i * 78 for i in range(len(OBSERVE))]
    c.route([(LX, hy[4]), (GX, hy[4]), (GX, gy[-1])], "green", r=36)
    for i, ((name, desc), y) in enumerate(zip(HOMELAB, hy)):
        if name == "AI agents":
            c.add(f'<rect x="{LX - 43:g}" y="{y - 17:g}" width="60" height="34" rx="17" fill="{c.p["ink"]}"/>', y - 17, y + 17)
        elif name == "Docker":
            c.interchange(LX, y, "green")
        else:
            c.station(LX, y)
        if name == "Docker":
            c.text(name, LX + 32, y - 22, 24, "xb")
        else:
            c.text(name, LX + 32, y + 2, 24, "xb")
            c.text(desc, LX + 32, y + 27, 18, "r", "mut")
    c.text("areas of practice, not a live topology", 30, hy[6] + 76, 18, "r", "mut")
    # observability line
    c.pill(GX + 30, hy[4] - 18, "Observability", "green")
    for name, y in zip(OBSERVE, gy):
        if name != OBSERVE[-1]:
            c.station(GX, y)
        c.text(name, GX + 30, y + 8, 22, "sb")
    # public line
    top = max(gy[-1], hy[6] + 76) + 70
    rh = 190
    rows = [top + 110 + i * rh for i in range(3)]
    c.route([(GX, gy[-1]), (GX, top + 40), (24, top + 40), (24, rows[0]), (576, rows[0]), (576, rows[1]), (24, rows[1]), (24, rows[2]), (400, rows[2])], "yellow", r=30)
    c.interchange(GX, gy[-1], "yellow")
    c.pill(30, top - 14, "Public repositories", "yellow")
    cells = []
    order = [(0, 0), (0, 1), (1, 1), (1, 0), (2, 0), (2, 1)]
    for (slug, name, desc), (r, col) in zip(REPOS, order):
        x, y = 70 + col * 290, rows[r]
        c.station(x, y, 10)
        c.text(name, x - 22, y + 42, 20, "xb")
        c.para(desc, x - 22, y + 68, 226, 17, 23, "r", "mut")
        cells.append((r, col, slug, name, desc))
    ty = rows[2] + rh + 20
    c.text("Toolbox", 26, ty, 36, "xb", track=-0.02)
    y = ty + 30
    for label, col, items in TOOLBOX:
        c.pill(26, y, label, col)
        y = c.para(items, 30, y + 68, 540, 20, 29) + 34
    end = y + 10

    r0 = rows[0] - 60
    rows_out = [[("hero", 0, 0, 600, 430, None, None)],
                [("cta", 0, 430, 240, 92, LINKEDIN, ""), ("hero-b", 240, 430, 360, 92, None, "")],
                [("network", 0, 522, 600, r0 - 522, None, None)]]
    for r in range(3):
        rows_out.append([(f"repo-{k[2].lower()}", col * 300, r0 + r * rh, 300, rh, None, None)
                         for col in range(2) for k in cells if k[0] == r and k[1] == col])
    rows_out.append([("toolbox", 0, r0 + 3 * rh, 600, end - r0 - 3 * rh, None, None)])
    return c, rows_out


# ------------------------------------------------------------------- README
def pic(name, w, alt):
    """Wide slices from 601px up, narrow ones below, each in both themes.

    The wide sources come first on purpose: for visitors who force a theme, GitHub
    rewrites every prefers-color-scheme source to always-on or never, which drops
    the width condition. With this order they fall back to the wide sheet.
    """
    a = "./assets/" + name
    return (f'<picture><source media="(min-width: 601px) and (prefers-color-scheme: dark)" srcset="{a}-dark.svg"\n'
            f'/><source media="(min-width: 601px) and (prefers-color-scheme: light)" srcset="{a}-light.svg"\n'
            f'/><source media="(prefers-color-scheme: dark)" srcset="{a}-narrow-dark.svg"\n'
            f'/><source media="(prefers-color-scheme: light)" srcset="{a}-narrow-light.svg"\n'
            f'/><img src="{a}-light.svg" width="{w}%" align="top" alt="{alt}"\n/></picture>')


ALT = {
    "hero": "Luís Melo. " + " ".join(ROLE) + ". " + PLACE + ". The profile is drawn as a metro map. Control line, private and in development: "
            + "; ".join(f"{n}, {d}" for n, d in CONTROL) + ".",
    "network": "Homelab line, areas of practice rather than a live topology: " + "; ".join(f"{n} ({d})" for n, d in HOMELAB)
               + ". The control line meets it at AI agents. Observability line, from Docker: " + ", ".join(OBSERVE)
               + ". The public repositories line starts at Elastic Stack.",
    "toolbox": "Toolbox. " + " ".join(f"{label}: {items}." for label, _, items in TOOLBOX),
}


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    rows_w = None
    for mode in PAL:
        c, rows_w = wide(mode)
        for row in rows_w:
            for name, x, y, w, h, _, _ in row:
                c.crop(name, x, y, w, h)
        c, rows_n = narrow(mode)
        for row in rows_n:
            for name, x, y, w, h, _, _ in row:
                c.crop(name + "-narrow", x, y, w, h)
    parts = []
    for row in rows_w:
        for name, x, y, w, h, href, alt in row:
            p = pic(name, round(w / 12), ALT.get(name, alt or ""))
            parts.append(f'<a href="{href}"\n>{p}</a>' if href else p)
    (ROOT / "README.md").write_text("<div>" + "".join(parts) + "</div>\n")


if __name__ == "__main__":
    main()
