#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools", "brotli", "uharfbuzz"]
# ///
"""Draws the profile as one engineering sheet, cut into stacked SVG slices.

Run:  uv run tools/render.py     (rewrites assets/*.svg and README.md)

GitHub shows README images with no web fonts, so all lettering is shaped with
HarfBuzz and written as glyph outlines (Sofia Sans, files in tools/fonts).
Slices have no background: they sit on GitHub's own ground in either theme.
"""
import io
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONTS = Path(__file__).resolve().parent / "fonts"

PAL = {
    "light": dict(ink="#1f2328", mut="#59636e", rule="#8c959f", red="#c9341f"),
    "dark": dict(ink="#e6edf3", mut="#9198a1", rule="#656c76", red="#ff7b6b"),
}
FACES = {"r": ("sofia-sans-latin.woff2", 400), "sb": ("sofia-sans-latin.woff2", 600),
         "xb": ("sofia-sans-latin.woff2", 800), "c": ("sofia-sans-condensed-600-latin.woff2", None)}

W = 1200          # sheet width in drawing units
G = 30            # gutter outside the border, holds the zone marks
X0, X1 = 70, 1130  # content edges
CW = X1 - X0
COL2, COL3 = 324, 924  # shared text origins, 24 in from the 300 and 900 zone ticks
NARROW, SUF, KEY = False, "", 15


def layout(narrow):
    """Switches between the 1200-unit sheet and the 600-unit one drawn for phones."""
    global W, G, X0, X1, CW, COL2, NARROW, SUF, KEY
    NARROW = narrow
    W, G, X0, X1, COL2, SUF, KEY = (600, 18, 40, 560, 320, "-narrow", 17) if narrow else (1200, 30, 70, 1130, 324, "", 15)
    CW = X1 - X0
BORDER, OBJ, HAIR = 3, 1.75, 1  # line weights: sheet border, drawn objects, leaders and rules
BODY, LH = 23, 34
SMALL, SLH = 20, 29

_fonts, _blobs = {}, {}


def font(key):
    if key not in _fonts:
        name, wght = FACES[key]
        if name not in _blobs:
            tt = TTFont(FONTS / name)
            tt.flavor = None
            buf = io.BytesIO()
            tt.save(buf)
            _blobs[name] = hb.Face(buf.getvalue())
        f = hb.Font(_blobs[name])
        if wght:
            f.set_variations({"wght": wght})
        _fonts[key] = f
    return _fonts[key]


def shape(txt, key):
    f = font(key)
    buf = hb.Buffer()
    buf.add_str(txt)
    buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": True})
    return [(i.codepoint, p.x_advance, p.x_offset) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


def width(txt, size, key="r", track=0.0):
    gl = shape(txt, key)
    upem = font(key).face.upem
    return (sum(a for _, a, _ in gl) / upem + track * len(gl)) * size


def wrap(txt, size, maxw, key="r"):
    lines, cur = [], ""
    for word in txt.split():
        t = f"{cur} {word}".strip()
        if cur and width(t, size, key) > maxw:
            lines.append(cur)
            cur = word
        else:
            cur = t
    lines.append(cur)
    return lines


def balanced(txt, size, maxw, key="r"):
    """Wraps to the fewest lines, then narrows the measure so the last line is not a stub."""
    lines = wrap(txt, size, maxw, key)
    w = maxw
    while len(lines) > 1 and w > maxw * .6:
        w -= 8
        trial = wrap(txt, size, w, key)
        if len(trial) > len(lines):
            break
        lines = trial
    return lines


class Slice:
    def __init__(self, mode, w=None, left=True, right=True):
        self.p, self.w, self.left, self.right = PAL[mode], w or W, left, right
        self.defs, self.out = {}, []

    # ---- lettering
    def text(self, txt, x, y, size, f="r", fill="ink", anchor="start", track=0.0, rot=None):
        fnt = font(f)
        upem = fnt.face.upem
        k = size / upem
        tr = track * upem
        uses, cx = [], 0.0
        for gid, adv, xo in shape(txt, f):
            gid_id = f"{f}{gid}"
            if gid_id not in self.defs:
                pen = SVGPathPen(None, ntos=lambda v: str(int(round(v))))
                fnt.draw_glyph_with_pen(gid, pen)
                self.defs[gid_id] = pen.getCommands()
            if self.defs[gid_id]:
                uses.append(f'<use href="#{gid_id}" x="{round(cx + xo)}"/>')
            cx += adv + tr
        wd = (cx - tr) * k
        dx = {"start": 0, "middle": -wd / 2, "end": -wd}[anchor]
        if rot is None:
            tf = f"translate({x + dx:.1f} {y:.1f}) scale({k:.4f} -{k:.4f})"
        else:
            tf = f"translate({x:.1f} {y:.1f}) rotate({rot}) translate({dx:.1f} 0) scale({k:.4f} -{k:.4f})"
        self.out.append(f'<g transform="{tf}" fill="{self.p[fill]}">{"".join(uses)}</g>')
        return wd

    def para(self, txt, x, y, maxw, size=BODY, lh=LH, f="r", fill="ink"):
        """Sets wrapped text; y is the first baseline. Returns the last baseline."""
        lines = balanced(txt, size, maxw, f)
        for i, ln in enumerate(lines):
            self.text(ln, x, y + i * lh, size, f, fill)
        return y + (len(lines) - 1) * lh

    def key(self, txt, x, y, fill="mut", anchor="start", rot=None, size=None):
        size = size or KEY
        return self.text(txt.upper(), x, y, size, "c", fill, anchor, track=0.07, rot=rot)

    # ---- linework
    def line(self, x1, y1, x2, y2, sw=OBJ, col="ink", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" stroke="{self.p[col]}" stroke-width="{sw}"{d}/>')

    def rect(self, x, y, w, h, sw=OBJ, col="ink", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="none" stroke="{self.p[col]}" stroke-width="{sw}"{d}/>')

    def head(self, x, y, ang, col="ink", s=9):
        """Filled arrowhead with its tip at x, y, pointing along ang degrees."""
        self.out.append(f'<path transform="translate({x:g} {y:g}) rotate({ang})" d="M0 0L-{s} -{s * .42:.1f}L-{s} {s * .42:.1f}Z" fill="{self.p[col]}"/>')

    def out_arrow(self, x, y, col="ink", s=13, sw=2):
        """The 'opens elsewhere' mark: a diagonal with a corner, top right at x, y."""
        self.out.append(f'<path d="M{x - s:g} {y + s:g}L{x:g} {y:g}M{x - s + 3:g} {y:g}H{x:g}V{y + s - 3:g}" fill="none" stroke="{self.p[col]}" stroke-width="{sw}"/>')

    def swatch(self, x, y, n=18):
        """The mark for a private repository: a small hatched square, top left at x, y."""
        self.rect(x, y, n, n, 1.25)
        for c in range(6, 2 * n - 3, 6):
            a = (x, y + n - c, x + c, y + n) if c <= n else (x + c - n, y, x + n, y + 2 * n - c)
            self.line(*a, 1)

    def notes(self, items, y, lh=38):
        """A numbered general-notes block; items are (lead, text) with lead set in semibold. Returns the last baseline."""
        if NARROW:                               # lead on its own line, text wrapped under it
            for i, (lead, txt) in enumerate(items):
                self.text(str(i + 1), X0, y, 22, "sb", "mut")
                if lead:
                    self.text(lead, X0 + 34, y, 22, "sb")
                    y += 31
                y = self.para(txt, X0 + 34, y, CW - 34, 21, 30) + 42
            return y - 42
        for i, (lead, txt) in enumerate(items):
            self.text(str(i + 1), X0, y + i * lh, 22, "sb", "mut")
            x = X0 + 36
            if lead:
                x += self.text(lead, x, y + i * lh, 22, "sb") + 14
            self.text(txt, x, y + i * lh, 22)
        return y + (len(items) - 1) * lh

    def dot(self, x, y, r=3.2, col="ink"):
        self.out.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{self.p[col]}"/>')

    # ---- sheet furniture
    def zone(self, letter, y=96):
        for gx in ([G / 2] if self.left else []) + ([self.w - G / 2] if self.right else []):
            self.line(gx - G / 2, .5, gx + G / 2, .5, HAIR, "rule")
            self.key(letter, gx, y, anchor="middle", size=16)

    def columns(self, y_text, y0, y1):
        step = 150                               # the sheet module: every vertical sits on one of these
        for i in range(W // step):
            if i:
                self.line(i * step, y0, i * step, y1, HAIR, "rule")
            self.key(str(i + 1), (i + .5) * step, y_text, anchor="middle", size=16)

    def heading(self, title, sub=None, y=76, maxw=800):
        maxw = min(maxw, CW)
        self.text(title, X0, y + 30, 36 if NARROW else 40, "xb", track=-0.012)
        y += 30
        if sub:
            y = self.para(sub, X0, y + 46, maxw)
        return y

    def save(self, name, mode, h, top=None, bottom=None):
        """top / bottom: y of the sheet's closing border line, when this slice has one."""
        y0, y1 = (top or 0), (bottom or h)
        if self.left:
            self.line(G, y0, G, y1, BORDER)
        if self.right:
            self.line(self.w - G, y0, self.w - G, y1, BORDER)
        for yy in (top, bottom):
            if yy is not None:
                self.line(G - BORDER / 2, yy, self.w - G + BORDER / 2, yy, BORDER)
        defs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in self.defs.items() if d)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h:g}" width="{self.w}" height="{h:g}" fill="none">'
               f'<defs>{defs}</defs>{"".join(self.out)}</svg>\n')
        (OUT / f"{name}{SUF}-{mode}.svg").write_text(svg)


# ------------------------------------------------------------------ content
LEAD = ("I build the reliable layer first: Linux, Proxmox, Docker and the observability to see it. "
        "Then I put AI tooling on top, with guardrails, an audit trail and a human approval step built in from day one.")
ABOUT = [
    ("Operations background", "Linux, Proxmox, Docker and networking, run as a production-like homelab where I deploy, secure, back up and fix."),
    ("Observability first", "Metrics, logs and traces with Prometheus, Grafana, Loki, Alloy and the Elastic Stack."),
    ("AI that’s accountable", "Multi-agent tooling where every action is scoped, logged, reviewed and, when it matters, approved by a person."),
]
NAV = [("work", "Zone E", "Public work", "#work", "Jump to: public repositories"),
       ("homelab", "Zone F", "Homelab", "#homelab", "Jump to: the homelab"),
       ("toolbox", "Zone G", "Toolbox", "#toolbox", "Jump to: toolbox"),
       ("linkedin", "Contact", "LinkedIn", "https://www.linkedin.com/in/luisfdmelo/", "LinkedIn profile")]
STACK = [  # label, leader note, private project?
    ("A person", "Owns priorities, approves risky actions and sets autonomy levels.", False),
    ("AIOpsBoard", "Source of truth for all work: WIP limits, policies, audit trail.", True),
    ("Harmony · Herdr", "Coordinate many AI engines: routing, quotas, write locks.", True),
    ("Claude · Codex · Gemini · Grok · local", "The engines, working as planner, builder and blind reviewer.", False),
    ("Infrastructure", "Where it all runs, observed: Proxmox, Docker, Prometheus.", False),
]
PROJECTS = [
    ("AIOpsBoard", "Self-hosted Kanban that AI agents operate over MCP, with WIP limits, policies, approval gates and a full audit trail. One static binary, terminal and web UI.", "Go, SQLite, MCP"),
    ("Harmony", "Hierarchical coordinator for several AI engines (planner, builder, blind reviewers) with shared budgets, write locks, cancellation and read-only sandboxes.", "Python, SQLite"),
    ("Herdr Swarm Cockpit", "One workspace per project with an orchestrator, an agent swarm and a pre-push gate: secrets scan, tests and review. Routes work between models by quota.", "Bash, Python, systemd"),
    ("CHARLIE", "A Linux terminal and voice assistant that drives the AI CLIs you already use and asks before it acts. Long-term memory lives in a Markdown vault.", "Python, voice, Markdown"),
]
RULES = ["The board records work; it never executes it.", "No agent approves its own output.",
         "Only the project owner raises autonomy.", "Every change is small, reversible and logged."]
REPOS = [
    ("observability-stack", "Observability Stack", "Docker-based monitoring for Proxmox VE: Prometheus, Grafana, Loki, Tempo, Alloy and Alertmanager, with ready-made dashboards."),
    ("devops-lab", "DevOps Lab", "A hands-on lab for Ansible automation, Docker services, Kubernetes experiments and CI/CD pipelines."),
    ("ELK", "ELK Stack", "Elasticsearch, Logstash and Kibana on Docker Compose, adapted from docker-elk for log collection and search."),
    ("claude-mods", "Claude Mods", "Claude Code plugins: per-request token and cache-hit telemetry, a per-turn flow diagram and live sub-step progress."),
    ("omarchy-sync-mesh", "Omarchy Sync Mesh", "A desktop bar widget that keeps Linux configuration (themes, shortcuts, shell, hooks) in sync across machines through Git."),
    ("omarchy-vox-portrait", "Vox Portrait", "A theme-aware desktop plugin that visualises live microphone input and reveals speech-to-text as it is transcribed."),
]
TOOLBOX = [
    ("Systems", ["Linux", "Debian", "Ubuntu", "Arch", "Proxmox VE", "LXC", "systemd", "Bash"], []),
    ("Containers & automation", ["Docker", "Compose", "Ansible", "CI/CD"], ["Kubernetes", "OpenShift"]),
    ("Networking & security", ["OPNsense", "Firewalling", "Access control", "Secrets hygiene", "OpenSSL"], []),
    ("Observability", ["Prometheus", "Grafana", "Loki", "Tempo", "Alloy", "Alertmanager", "Elastic Stack"], []),
    ("Code", ["Python", "Go", "TypeScript", "QML", "SQL"], []),
    ("AI engineering", ["MCP servers", "Multi-agent orchestration", "Claude Code", "Codex", "Gemini", "Local models", "Evaluation loops"], []),
]
STEPS = [
    ("Understand the system", "See the whole before touching one part of it."),
    ("Make it observable", "Metrics, logs and an audit trail ship with the feature."),
    ("Automate, gate the risky", "A human approves anything destructive or irreversible."),
    ("Verify, don’t trust", "Whether it came from a colleague, a script or a model."),
]
REVISED = "December 2026"


# ------------------------------------------------------------------- slices
def title(mode):
    s = Slice(mode)
    top = G
    s.columns(G - 9 if not NARROW else 13, 0, G)
    role = "Systems administrator, moving into DevOps and AI-assisted operations"
    if NARROW:
        s.text("Luís Melo", X0, top + 104, 88, "xb", track=-0.02)
        s.line(G, top + 138, W - G, top + 138)
        s.key("Role", X0, top + 168)
        s.para(role, X0, top + 198, CW, 22, 28, "sb")
        s.line(G, top + 250, W - G, top + 250)
        s.key("Based in", X0, top + 280)
        s.text("Aveiro, Portugal", X0, top + 309, 22, "sb")
        s.line(300, top + 250, 300, top + 332)
        s.key("Revised", COL2, top + 280)
        s.text(REVISED, COL2, top + 309, 22, "sb")
        s.line(G, top + 332, W - G, top + 332)
        end = s.para(LEAD, X0, top + 388, CW, 24, 36)
        s.zone("A", 60 + top)
        s.save("title", mode, end + 48, top=top)
        return
    bx = 600                                   # right edge of the title block, on the centre tick
    s.text("Luís Melo", X0, top + 112, 96, "xb", track=-0.02)
    s.line(G, top + 150, bx, top + 150)
    s.key("Role", X0, top + 178)
    s.text("Systems administrator, moving into DevOps", X0, top + 207, 22, "sb")
    s.text("and AI-assisted operations", X0, top + 235, 22, "sb")
    s.line(G, top + 258, bx, top + 258)
    s.key("Based in", X0, top + 286)
    s.text("Aveiro, Portugal", X0, top + 315, 22, "sb")
    s.line(300, top + 258, 300, top + 338)
    s.key("Revised", COL2, top + 286)
    s.text(REVISED, COL2, top + 315, 22, "sb")
    h = top + 338                              # the row of link cells below closes the block
    s.line(bx, top, bx, h)
    s.para(LEAD, bx + 44, top + 84, X1 - bx - 44, 27, 40)
    s.zone("A", 60 + top)
    s.save("title", mode, h, top=top)


def nav(mode, i):
    name, k, label, _, _ = NAV[i]
    last = i == len(NAV) - 1
    w, h = W // len(NAV), 92
    s = Slice(mode, w, left=i == 0, right=last)
    x0 = G if i == 0 else 0
    x1 = w - G if last else w
    s.line(x0, 1, x1, 1)
    s.line(x0, h - 1, x1, h - 1)
    if not last:
        s.line(w - OBJ / 2, 1, w - OBJ / 2, h - 1)
    pad = 14 if NARROW else 24
    tx = (G + pad if NARROW else X0) if i == 0 else pad
    red = name == "linkedin"
    s.key(k, tx, 36)
    wd = s.text(label, tx, 66, 20 if NARROW else 23, "sb", "red" if red else "ink")
    if NARROW:
        pass                                     # no room for the arrows at this width
    elif red:
        s.out_arrow(tx + wd + 24, 50, "red", 12)
    else:
        ax = x1 - 32                             # a down arrow: this cell jumps down the sheet
        s.line(ax, 38, ax, 60, HAIR)
        s.head(ax, 65, 90, s=8)
    s.save(f"nav-{name}", mode, h)


def building(mode):
    s = Slice(mode)
    y = s.heading("What I’m building", "A control plane for AI coding agents, run the way production infrastructure is run: "
                  "work queues, limits, permissions, logs and review.")
    dy = y + 56
    if NARROW:                                  # each layer carries its own note; no room for leaders
        ly, first_h = dy, 0
        for i, (label, note, private) in enumerate(STACK):
            lines = balanced(note, SMALL, CW - 44)
            lh = 74 + (len(lines) - 1) * 26 + 24
            if i == 0:
                first_h = lh
            else:
                s.rect(X0, ly, CW, lh)
            s.text(label, X0 + 22, ly + 42, 25, "sb", "ink" if i else "red")
            for j, ln in enumerate(lines):
                s.text(ln, X0 + 22, ly + 74 + j * 26, SMALL)
            if private:
                s.swatch(X1 - 40, ly + 24)
            ly += lh
        s.rect(X0, dy, CW, first_h, 3, "red")
        s.key("Work flows down, evidence flows up", X0, ly + 34)
        s.swatch(X0, ly + 56)
        s.text("Hatched: a private repository, listed below.", X0 + 30, ly + 71, 19, "r", "mut")
        s.zone("B")
        s.save("building", mode, ly + 71 + 56)
        return
    sx, sw_, lh = 150, 600, 84                  # the stack spans zones 2 to 5
    nx = sx + sw_ + 56
    for i, (label, note, private) in enumerate(STACK):
        ly = dy + i * lh
        red = i == 0
        if not red:
            s.rect(sx, ly, sw_, lh)
        s.text(label, sx + 26, ly + lh / 2 + 10, 28, "sb", "red" if red else "ink")
        if private:
            s.swatch(sx + sw_ - 44, ly + lh / 2 - 9)
        s.dot(sx + sw_, ly + lh / 2)
        s.line(sx + sw_, ly + lh / 2, nx - 14, ly + lh / 2, HAIR)
        lines = balanced(note, SMALL, X1 - nx)
        ty = ly + lh / 2 + 7 - (len(lines) - 1) * 13
        for j, ln in enumerate(lines):
            s.text(ln, nx, ty + j * 26, SMALL)
    s.rect(sx, dy, sw_, lh, 3, "red")           # the person is drawn last, over the shared edge
    s.dot(sx + sw_, dy + lh / 2, col="red")
    by = dy + len(STACK) * lh
    for ax, label, down in ((88, "Work flows down", True), (124, "Evidence flows up", False)):
        s.line(ax, dy + 8, ax, by - 8, HAIR)
        s.head(ax, by if down else dy, 90 if down else -90)
        s.key(label, ax - 9, (dy + by) / 2, rot=-90, anchor="middle")
    s.swatch(sx, by + 30)
    s.text("Hatched: a private repository, listed in the table below.", sx + 30, by + 45, 18, "r", "mut")
    s.zone("B")
    s.save("building", mode, by + 45 + 60)


def projects(mode):
    s = Slice(mode)
    y = s.heading("The projects behind it") + 46
    s.swatch(X0, y - 16)
    s.text("All four are private while in active development.", X0 + 30, y, 21 if NARROW else BODY)
    ty = y + 52
    s.line(X0, ty, X1, ty)
    if NARROW:
        ry = ty
        for i, (name, desc, built) in enumerate(PROJECTS):
            s.text(name, X0, ry + 40, 23, "sb")
            end = s.para(desc, X0, ry + 72, CW, SMALL, SLH)
            s.text(built, X0, end + 32, 19, "r", "mut")
            ry = end + 56
            last = i == len(PROJECTS) - 1
            s.line(X0, ry, X1, ry, OBJ if last else HAIR, "ink" if last else "rule")
    else:
        cols = (X0, COL2, COL3)
        for x, k in zip(cols, ("Project", "What it does", "Built with")):
            s.key(k, x, ty + 27)
        s.line(X0, ty + 42, X1, ty + 42, HAIR)
        ry = ty + 42
        for i, (name, desc, built) in enumerate(PROJECTS):
            s.text(name, cols[0], ry + 38, 23, "sb")
            end = s.para(desc, cols[1], ry + 38, cols[2] - cols[1] - 40, SMALL, SLH)
            s.text(built, cols[2], ry + 38, 19)
            ry = end + 26
            last = i == len(PROJECTS) - 1
            s.line(X0, ry, X1, ry, OBJ if last else HAIR, "ink" if last else "rule")
    s.text("Rules all four follow", X0, ry + 72, 24, "sb")
    end = s.notes([(None, r) for r in RULES], ry + 116)
    s.zone("C")
    s.save("projects", mode, end + 64)


def background(mode):
    s = Slice(mode)
    y = s.heading("Background")
    ry = y + 40
    s.line(X0, ry, X1, ry)
    for n, (term, desc) in enumerate(ABOUT):
        s.text(term, X0, ry + 40, 22, "sb")
        if NARROW:
            end = s.para(desc, X0, ry + 72, CW, 21, 30)
        else:
            end = s.para(desc, COL2, ry + 40, X1 - COL2, 22, 32)
        ry = end + 24
        last = n == len(ABOUT) - 1
        s.line(X0, ry, X1, ry, OBJ if last else HAIR, "ink" if last else "rule")
    s.zone("D")
    s.save("background", mode, ry + 64)


def work(mode):
    s = Slice(mode)
    y = s.heading("Public repositories", "Monitoring stacks, automation labs and desktop tooling. Each cell opens its repository.")
    s.zone("E")
    s.save("work", mode, y + 48)


def repo(mode, i):
    slug, name, desc = REPOS[i]
    left = i % 2 == 0
    w = W // 2
    pad = 16 if NARROW else 28
    tw_ = w - X0 - 2 * pad                       # text measure inside a cell
    dsz, dlh, dy = (18, 25, 78) if NARROW else (SMALL, SLH, 124)
    rows = max(len(wrap(d, dsz, tw_ - (0 if NARROW else 10))) for _, _, d in REPOS)
    h = dy + (rows - 1) * dlh + (30 if NARROW else 40)
    s = Slice(mode, w, left=left, right=not left)
    x0, x1 = (X0, w) if left else (0, w - X0)
    s.line(x0, OBJ / 2, x1, OBJ / 2)
    if i >= len(REPOS) - 2:
        s.line(x0, h - OBJ / 2, x1, h - OBJ / 2)
    s.line(X0 if left else w - X0, 0, X0 if left else w - X0, h)
    if left:
        s.line(w - OBJ / 2, 0, w - OBJ / 2, h)
    tx = x0 + pad
    if NARROW:
        s.text(name, tx, 46, 21, "xb")
        for j, ln in enumerate(wrap(desc, dsz, tw_)):
            s.text(ln, tx, dy + j * dlh, dsz)
    else:
        s.text(name, tx, 54, 27, "xb")
        s.out_arrow(tx + tw_, 34)
        s.text(f"LFDM-85/{slug}", tx, 82, 17, "r", "mut")
        s.para(desc, tx, dy, tw_ - 10, dsz, dlh)
    s.save(f"repo-{slug.lower()}", mode, h)


def homelab(mode):
    s = Slice(mode)
    y = s.heading("The homelab", "Where I practise the full lifecycle: deploy, secure, observe, break, fix and write it down. "
                  "My AI agents work here too, under the same rules as any other service.")
    dy = y + 56

    def box(x, yy, w, h, t, sub, sw=OBJ):
        s.rect(x, yy, w, h, sw)
        s.text(t, x + 18, yy + 36, 21, "sb")
        s.text(sub, x + 18, yy + 62, 17, "r", "mut")

    def host(hx, hy, hw):
        s.rect(hx, hy, hw, 300, 2.5)
        s.key("Proxmox VE host", hx + 20, hy + 31, "ink")
        cw = (hw - 40 - 14) / 2
        for i, (t, sub) in enumerate((("Linux VMs", "Debian · Ubuntu"), ("LXC", "isolated services"),
                                      ("Docker", "Compose stacks"), ("AI agents", "same rules apply"))):
            box(hx + 20 + (i % 2) * (cw + 14), hy + 48 + (i // 2) * 98, cw, 84, t, sub)
        s.line(hx + 20, hy + 250, hx + hw - 20, hy + 250, HAIR, "rule")
        s.text("Backups · snapshots · alerting", hx + 20, hy + 279, 18)

    def side(ox, oy, ow):
        s.rect(ox, oy, ow, 190)
        s.key("Observability", ox + 18, oy + 31, "ink")
        for i, t in enumerate(("Prometheus", "Grafana", "Loki · Alloy", "Alertmanager", "Elastic Stack")):
            s.text(t, ox + 18, oy + 64 + i * 27, SMALL)
        s.rect(ox, oy + 208, ow, 92, OBJ, "ink", "6 5")
        s.key("Learning next", ox + 18, oy + 238)
        s.text("Kubernetes, OpenShift", ox + 18, oy + 270, 19, "sb")

    if NARROW:                                  # the same drawing, read top to bottom
        cx = W / 2

        def down(y0):
            s.line(cx, y0, cx, y0 + 28, HAIR)
            s.head(cx, y0 + 36, 90, s=8)
            return y0 + 36

        box(X0, dy, CW, 80, "Internet", "WAN")
        yy = down(dy + 80)
        box(X0, yy, CW, 80, "Firewall", "OPNsense · ACLs")
        yy = down(yy + 80)
        host(X0, yy, CW)
        yy = down(yy + 300)
        side(X0, yy, CW)
        end = yy + 300 + 40
    else:
        my = dy + 150
        box(X0, my - 42, 136, 84, "Internet", "WAN")
        box(262, my - 42, 184, 84, "Firewall", "OPNsense · ACLs")
        for a, b in ((X0 + 136, 262), (446, 506)):
            s.line(a, my, b - 8, my)
            s.head(b, my, 0)
        host(506, dy, 350)
        s.line(856, dy + 95, 912 - 8, dy + 95, HAIR)   # metrics and logs leave the host
        s.head(912, dy + 95, 0, s=8)
        side(912, dy, X1 - 912)
        end = dy + 340
    s.text("Areas of practice, not a live topology.", X0, end, 18, "r", "mut")
    s.zone("F")
    s.save("homelab", mode, end + 64)


def toolbox(mode):
    s = Slice(mode)
    y = s.heading("Toolbox", "What I reach for daily. A dashed underline marks what I’m still learning.")
    ry = y + 52
    s.line(X0, ry, X1, ry)
    ix, sz = (X0 if NARROW else COL2), (21 if NARROW else 22)
    for n, (cat, daily, growing) in enumerate(TOOLBOX):
        s.text(cat, X0, ry + 40, 22, "sb")
        x, yy = ix, ry + (72 if NARROW else 40)
        items = [(t, False) for t in daily] + [(t, True) for t in growing]
        for j, (t, grow) in enumerate(items):
            lbl = t + ("," if j < len(items) - 1 else "")
            wd = width(lbl, sz)
            if x + wd > X1 and x > ix:
                x, yy = ix, yy + 32
            s.text(lbl, x, yy, sz)
            if grow:
                s.line(x, yy + 7, x + width(t, sz), yy + 7, 1.5, "ink", "4 3")
            x += wd + width(" ", sz) + 3
        ry = yy + 24
        last = n == len(TOOLBOX) - 1
        s.line(X0, ry, X1, ry, OBJ if last else HAIR, "ink" if last else "rule")
    s.zone("G")
    s.save("toolbox", mode, ry + 64)


def process(mode):
    s = Slice(mode)
    y = s.heading("How I work", "The same four steps for people, scripts and models.")
    end = s.notes([(t + ".", d) for t, d in STEPS], y + 62)
    s.zone("H")
    s.save("process", mode, end + 64)


def contact(mode):
    s = Slice(mode)
    q = "Working on platform, DevOps or AI-operations problems?"
    y = 110
    if NARROW:
        for ln in balanced(q, 32, CW, "xb"):
            s.text(ln, X0, y, 32, "xb", track=-0.012)
            y += 40
        y -= 40
    else:
        s.text(q, X0, y, 36, "xb", track=-0.012)
    wd = s.text("Talk to me on LinkedIn", X0, y + 52, 27, "sb", "red")
    s.line(X0, y + 61, X0 + wd, y + 61, OBJ, "red")
    s.out_arrow(X0 + wd + 26, y + 34, "red", 13)
    end = s.para("I’m happy to walk through any of the private projects on a call.", X0, y + 102, CW, BODY)
    h = end + 64 + G
    s.columns(h - (9 if not NARROW else 4), h - G, h)
    s.zone("J")
    s.save("contact", mode, h, bottom=h - G)


# ------------------------------------------------------------------- README
def pic(name, width, alt):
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
            f'/><img src="{a}-light.svg" width="{width}" align="top" alt="{alt}"\n/></picture>')


def link(href, inner):
    return f'<a href="{href}"\n>{inner}</a>'


def anchor(name):
    return f'<a name="{name}"\n></a>'


def readme():
    stack = "; ".join(f"{a}: {b[0].lower()}{b[1:].rstrip('.')}" for a, b, _ in STACK)
    tools = ". ".join(f"{c}: {', '.join(d + g)}" for c, d, g in TOOLBOX)
    parts = [
        pic("title", "100%", "Luís Melo. Role: systems administrator, moving into DevOps and AI-assisted operations. Based in Aveiro, Portugal. "
            + LEAD),
        *[link(href, pic(f"nav-{n}", "25%", alt)) for n, _, _, href, alt in NAV],
        anchor("building"),
        pic("building", "100%", "What I’m building: a control plane for AI coding agents, run the way production infrastructure is run. "
            "A layered drawing, top to bottom. " + stack + ". Work flows down, evidence flows up."),
        pic("projects", "100%", "The projects behind it. All four are private while in active development. "
            + " ".join(f"{n}: {d} Built with {b}." for n, d, b in PROJECTS) + " Rules all four follow: " + " ".join(RULES)),
        pic("background", "100%", "Background. " + " ".join(f"{t}: {d}" for t, d in ABOUT)),
        anchor("work"),
        pic("work", "100%", "Public repositories: monitoring stacks, automation labs and desktop tooling."),
        *[link(f"https://github.com/LFDM-85/{slug}", pic(f"repo-{slug.lower()}", "50%", f"{n}: {d}")) for slug, n, d in REPOS],
        anchor("homelab"),
        pic("homelab", "100%", "The homelab: Internet to an OPNsense firewall, into a Proxmox VE host running Linux VMs, LXC containers, Docker stacks "
            "and AI agents, with backups, snapshots and alerting. Prometheus, Grafana, Loki, Alloy, Alertmanager and the Elastic Stack observe it. "
            "Learning next: Kubernetes and OpenShift. Areas of practice, not a live topology."),
        anchor("toolbox"),
        pic("toolbox", "100%", "Toolbox. " + tools + ". Kubernetes and OpenShift are still being learned."),
        pic("process", "100%", "How I work: " + " ".join(f"{i + 1}, {t.lower()}: {d}" for i, (t, d) in enumerate(STEPS))),
        link("https://www.linkedin.com/in/luisfdmelo/", pic("contact", "100%", "Working on platform, DevOps or AI-operations problems? "
             "Talk to me on LinkedIn. I’m happy to walk through any of the private projects on a call.")),
    ]
    (ROOT / "README.md").write_text("<div>" + "".join(parts) + "</div>\n")


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for narrow, mode in ((n, m) for n in (False, True) for m in PAL):
        layout(narrow)
        title(mode)
        for i in range(len(NAV)):
            nav(mode, i)
        building(mode)
        projects(mode)
        background(mode)
        work(mode)
        for i in range(len(REPOS)):
            repo(mode, i)
        homelab(mode)
        toolbox(mode)
        process(mode)
        contact(mode)
    readme()


if __name__ == "__main__":
    main()
