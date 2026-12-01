#!/usr/bin/env python3
"""Render the profile SVGs (dark + light) from one palette.

Usage: python3 tools/render_assets.py   (writes into assets/)
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

PALETTES = {
    "dark": dict(
        bg0="#0B1220", bg1="#111C2E", grid="#7AA2C8", grid_op=".07",
        border="#24344A", ink="#F1F5FB", ink2="#B7C6D8", mute="#7F93AB",
        accent="#5EEAD4", accent2="#A5B4FC", warm="#FBBF24",
        panel="#0E1726", panel_border="#2A3C55", chip="#13233A", glow=".20",
    ),
    "light": dict(
        bg0="#F8FAFC", bg1="#EEF3F9", grid="#64748B", grid_op=".07",
        border="#D5DEE9", ink="#0F172A", ink2="#334155", mute="#64748B",
        accent="#0F9F8C", accent2="#4F46E5", warm="#B45309",
        panel="#FFFFFF", panel_border="#D5DEE9", chip="#F1F5F9", glow=".13",
    ),
}

SANS = "Inter,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def frame(p, w, h, title, body, extra_css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{esc(title)}</title>
<style>
.sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
{extra_css}
</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{p['bg0']}"/><stop offset="1" stop-color="{p['bg1']}"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{p['grid']}" stroke-opacity="{p['grid_op']}"/></pattern>
<linearGradient id="acc" x1="0" x2="1"><stop stop-color="{p['accent']}"/><stop offset="1" stop-color="{p['accent2']}"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="18" fill="url(#grid)"/>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="17.5" fill="none" stroke="{p['border']}"/>
{body}
</svg>
"""


HERO_SCRIPT = [
    ("cmd", "whoami"),
    ("out", "sysadmin → devops → ai platform engineering", "ink2"),
    ("cmd", "aiopsboard status --project homelab"),
    ("out", "agents 3 · WIP 2/3 · policy ok · audit ✓", "accent"),
    ("cmd", "harmony review --engines claude,codex,gemini"),
    ("out", "3 blind reviews · 0 secrets · tests ✓", "ink2"),
    ("gate",),
    ("cmd", "ship --to homelab"),
    ("out", "deployed · audit trail updated · rollback ready", "accent2"),
    ("prompt",),
]

HERO_TILES = [
    ("5", "AI engines,", "one work queue", "accent"),
    ("4", "platforms in", "active build", "accent2"),
    ("1", "human gate on", "risky actions", "warm"),
    ("0", "agents approve", "their own work", "accent"),
]

HERO_TICKER = ["LINUX", "PROXMOX VE", "DOCKER", "KUBERNETES", "ANSIBLE", "PROMETHEUS",
               "GRAFANA", "LOKI", "ALLOY", "OPNSENSE", "GO", "PYTHON", "MCP", "SQLITE",
               "SYSTEMD", "CLAUDE CODE", "CODEX", "GEMINI"]


def hero_terminal(p, tx, ty, lh, T=16.0, CW=8.4):
    """Looping terminal story. Static state (no animation) = final frame."""
    pct = lambda t: f"{t / T * 100:.2f}"
    css, rows, t = [], [], 0.4
    for i, step in enumerate(HERO_SCRIPT):
        y, kind = ty + i * lh, step[0]
        if kind == "cmd":
            cmd = step[1]
            n, x0 = len(cmd), tx + 2 * CW
            s, e = t, t + n * 0.05
            css.append(f"@keyframes a{i}{{0%,{pct(s)}%{{opacity:0}}{pct(s+.01)}%,100%{{opacity:1}}}}")
            css.append(f"@keyframes c{i}{{0%,{pct(s)}%{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
                       f"{pct(e)}%,100%{{transform:translateX({n*CW:.1f}px)}}}}")
            css.append(f"@keyframes k{i}{{0%,{pct(s)}%{{opacity:0}}{pct(s+.01)}%,{pct(e+.3)}%{{opacity:1}}{pct(e+.31)}%,100%{{opacity:0}}}}")
            rows.append(
                f'<text xml:space="preserve" class="mono" style="animation:a{i} {T}s linear infinite" x="{tx}" y="{y}" '
                f'font-size="14" textLength="{(n+2)*CW:.1f}" lengthAdjust="spacing" fill="{p["ink"]}">'
                f'<tspan fill="{p["accent"]}">$ </tspan>{esc(cmd)}</text>'
                f'<g style="transform:translateX({n*CW:.1f}px);animation:c{i} {T}s linear infinite">'
                f'<rect x="{x0:.1f}" y="{y-15}" width="{n*CW+6:.1f}" height="21" fill="{p["panel"]}"/>'
                f'<rect opacity="0" style="animation:k{i} {T}s linear infinite" x="{x0:.1f}" y="{y-14}" '
                f'width="{CW:.1f}" height="18" fill="{p["accent"]}"/></g>'
            )
            t = e + 0.35
        elif kind == "out":
            css.append(f"@keyframes o{i}{{0%,{pct(t)}%{{opacity:0;transform:translateX(-6px)}}"
                       f"{pct(t+.4)}%,100%{{opacity:1;transform:none}}}}")
            rows.append(
                f'<text xml:space="preserve" class="mono" style="animation:o{i} {T}s ease-out infinite" '
                f'x="{tx+2*CW:.1f}" y="{y}" font-size="14" fill="{p[step[2]]}">{esc(step[1])}</text>'
            )
            t += 0.6
        elif kind == "gate":
            g = t
            css.append(f"@keyframes gp{{0%,{pct(g)}%{{opacity:0}}{pct(g+.2)}%,{pct(g+1.6)}%{{opacity:1}}{pct(g+1.7)}%,100%{{opacity:0}}}}")
            css.append(f"@keyframes gk{{0%,{pct(g+1.6)}%{{opacity:0}}{pct(g+1.8)}%,100%{{opacity:1}}}}")
            gx = tx + 2 * CW
            rows.append(
                f'<text xml:space="preserve" class="mono" opacity="0" style="animation:gp {T}s linear infinite" '
                f'x="{gx:.1f}" y="{y}" font-size="14" fill="{p["warm"]}">◷ human gate · waiting for owner…</text>'
                f'<text xml:space="preserve" class="mono" style="animation:gk {T}s linear infinite" '
                f'x="{gx:.1f}" y="{y}" font-size="14" font-weight="700" fill="{p["warm"]}">✓ human gate · approved by owner</text>'
            )
            t = g + 2.2
        else:
            css.append(f"@keyframes pr{{0%,{pct(t)}%{{opacity:0}}{pct(t+.01)}%,100%{{opacity:1}}}}")
            rows.append(
                f'<g style="animation:pr {T}s linear infinite">'
                f'<text class="mono" x="{tx}" y="{y}" font-size="14" fill="{p["accent"]}">$</text>'
                f'<rect class="blink" x="{tx+2*CW:.1f}" y="{y-14}" width="{CW:.1f}" height="18" fill="{p["ink"]}"/></g>'
            )
    assert t < T * 0.9, f"terminal script too long for loop: {t:.1f}s"
    css.append(f".tf{{animation:tf {T}s linear infinite}}@keyframes tf{{0%,93%{{opacity:1}}97%,100%{{opacity:0}}}}")
    return "".join(rows), "\n".join(css)


def hero(p):
    W, H = 1200, 470
    # --- metric tiles
    tiles = []
    for j, (num, l1, l2, c) in enumerate(HERO_TILES):
        x, y = 56 + j * 138, 300
        tiles.append(
            f'<g class="tile" style="animation-delay:{.25 + j*.12:.2f}s">'
            f'<rect x="{x}" y="{y}" width="128" height="88" rx="12" fill="{p["panel"]}" stroke="{p["panel_border"]}"/>'
            f'<rect x="{x+16}" y="{y+14}" width="22" height="3" rx="1.5" fill="{p[c]}"/>'
            f'<text class="sans" x="{x+16}" y="{y+50}" font-size="30" font-weight="800" fill="{p[c]}">{num}</text>'
            f'<text class="sans" x="{x+16}" y="{y+66}" font-size="12" fill="{p["ink2"]}">{esc(l1)}</text>'
            f'<text class="sans" x="{x+16}" y="{y+80}" font-size="12" fill="{p["mute"]}">{esc(l2)}</text></g>'
        )
    # --- ticker (two copies, seamless loop)
    items, x = [], 0
    for word in HERO_TICKER:
        wl = len(word) * 10
        items.append(f'<text x="{x}" y="444" textLength="{wl}" lengthAdjust="spacing">{esc(word)}</text>'
                     f'<text x="{x + wl + 24}" y="443" font-size="9" text-anchor="middle" fill="{p["accent"]}">◆</text>')
        x += wl + 48
    period = x
    strip = "".join(items)
    ticker = (f'<g mask="url(#tmask)"><g class="tick mono" font-size="12" font-weight="700" fill="{p["mute"]}">'
              f'<g>{strip}</g><g transform="translate({period} 0)">{strip}</g></g></g>')
    # --- rotating headline word
    words = ["runs itself.", "watches itself.", "explains itself."]
    rot = "".join(
        f'<text xml:space="preserve" class="sans"{"" if k == 0 else " opacity=\"0\""} style="animation:w{k} 9s ease-in-out infinite" '
        f'x="56" y="206" font-size="26" font-weight="600"><tspan fill-opacity="0" fill="{p["ink"]}">Infrastructure that </tspan>'
        f'<tspan fill="{p["accent"]}">{w}</tspan></text>'
        for k, w in enumerate(words)
    )
    term_rows, term_css = hero_terminal(p, tx=684, ty=108, lh=27)
    css = f"""
.gl1{{animation:drift 18s ease-in-out infinite alternate}}
.gl2{{animation:drift 22s ease-in-out infinite alternate-reverse}}
@keyframes drift{{to{{transform:translate(90px,40px)}}}}
.ping{{transform-box:fill-box;transform-origin:center;animation:ping 2s ease-out infinite}}
@keyframes ping{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(2.4);opacity:0}}}}
.pulse{{animation:pulse 1.6s ease-in-out infinite}}@keyframes pulse{{50%{{opacity:.25}}}}
@keyframes w0{{0%,28%{{opacity:1;transform:none}}33%{{opacity:0;transform:translateY(-10px)}}34%,94%{{opacity:0;transform:translateY(10px)}}100%{{opacity:1;transform:none}}}}
@keyframes w1{{0%,28%{{opacity:0;transform:translateY(10px)}}33%,61%{{opacity:1;transform:none}}66%,100%{{opacity:0;transform:translateY(-10px)}}}}
@keyframes w2{{0%,61%{{opacity:0;transform:translateY(10px)}}66%,94%{{opacity:1;transform:none}}100%{{opacity:0;transform:translateY(-10px)}}}}
.tile{{animation:up .8s cubic-bezier(.2,.7,.2,1) both}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}}}
.blink{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
.tick{{animation:tick 55s linear infinite}}@keyframes tick{{to{{transform:translateX(-{period}px)}}}}
{term_css}
"""
    body = f"""
<defs>
<clipPath id="fclip"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<clipPath id="tclip"><rect x="662" y="74" width="496" height="308"/></clipPath>
<radialGradient id="glowA"><stop stop-color="{p['accent']}" stop-opacity="{p['glow']}"/><stop offset="1" stop-color="{p['accent']}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB"><stop stop-color="{p['accent2']}" stop-opacity="{p['glow']}"/><stop offset="1" stop-color="{p['accent2']}" stop-opacity="0"/></radialGradient>
<linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="420" y2="0" gradientTransform="translate(-900 0)">
<stop offset="0" stop-color="{p['ink']}"/><stop offset=".42" stop-color="{p['ink']}"/><stop offset=".5" stop-color="{p['accent']}"/><stop offset=".58" stop-color="{p['ink']}"/><stop offset="1" stop-color="{p['ink']}"/>
<animateTransform attributeName="gradientTransform" type="translate" values="-600 0;600 0;600 0" keyTimes="0;.45;1" dur="6s" repeatCount="indefinite"/>
</linearGradient>
<linearGradient id="tfadeG"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="tmask"><rect y="410" width="{W}" height="60" fill="url(#tfadeG)"/></mask>
</defs>
<g clip-path="url(#fclip)">
<circle class="gl1" cx="250" cy="90" r="340" fill="url(#glowA)"/>
<circle class="gl2" cx="1000" cy="430" r="380" fill="url(#glowB)"/>
</g>
<rect x="56" y="38" width="316" height="28" rx="14" fill="{p['chip']}" stroke="{p['panel_border']}"/>
<circle class="ping" cx="74" cy="52" r="4" fill="none" stroke="{p['accent']}" stroke-width="1.5"/>
<circle cx="74" cy="52" r="4" fill="{p['accent']}"/>
<text class="sans" x="86" y="56" font-size="11.5" font-weight="700" textLength="270" lengthAdjust="spacing" fill="{p['ink2']}">ALL SYSTEMS NOMINAL · AVEIRO, PT</text>
<text class="sans" x="52" y="140" font-size="70" font-weight="800" letter-spacing="-2" fill="url(#shine)">Luís Melo</text>
<rect x="56" y="160" width="64" height="4" rx="2" fill="url(#acc)"/>
<text class="sans" x="56" y="206" font-size="26" font-weight="600" fill="{p['ink']}">Infrastructure that</text>
{rot}
<text class="sans" x="56" y="240" font-size="26" font-weight="600" fill="{p['ink']}">AI agents that answer to humans.</text>
<text class="sans" x="56" y="276" font-size="16" fill="{p['mute']}">Systems Administrator → DevOps → AI-assisted operations</text>
{''.join(tiles)}
<rect x="660" y="40" width="500" height="344" rx="14" fill="{p['panel']}" stroke="{p['panel_border']}"/>
<path d="M660 54a14 14 0 0 1 14-14h472a14 14 0 0 1 14 14v20H660z" fill="{p['chip']}"/>
<circle cx="682" cy="57" r="5.5" fill="#F87171"/><circle cx="700" cy="57" r="5.5" fill="#FBBF24"/><circle cx="718" cy="57" r="5.5" fill="#34D399"/>
<text class="mono" x="900" y="61" font-size="12" text-anchor="middle" fill="{p['mute']}">luis@homelab: ~</text>
<circle class="pulse" cx="1108" cy="57" r="3.5" fill="{p['accent']}"/>
<text class="sans" x="1118" y="61" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="{p['mute']}">LIVE</text>
<g class="tf" clip-path="url(#tclip)">{term_rows}</g>
<path d="M24 410H1176" stroke="{p['border']}"/>
{ticker}
"""
    return frame(p, W, H, "Luís Melo — Infrastructure that runs itself. AI agents that answer to humans.", body, css)


def stack(p):
    layers = [
        ("HUMAN", "Owns priorities and approves risky actions", "approval gates · autonomy levels set by the owner", p["warm"]),
        ("AIOPSBOARD", "Source of truth for work", "cards · WIP limits · policies · audit trail — Go, SQLite, MCP", p["accent"]),
        ("HARMONY · HERDR", "Coordination of many AI engines", "routing · quotas · write locks · read-only sandboxes — Python, systemd", p["accent2"]),
        ("ENGINES", "Claude · Codex · Gemini · Grok · local models", "planner · builder · tester · blind reviewers · security", p["ink2"]),
        ("INFRASTRUCTURE", "Where it all runs, observed", "Proxmox · Linux · Docker · Prometheus · Grafana · Loki", p["mute"]),
    ]
    x0, y0, w, h, gap = 230, 74, 790, 62, 14
    out = []
    for i, (tag, title, sub, col) in enumerate(layers):
        y = y0 + i * (h + gap)
        out.append(
            f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="12" fill="{p["panel"]}" stroke="{p["panel_border"]}"/>'
            f'<rect x="{x0}" y="{y}" width="6" height="{h}" rx="3" fill="{col}"/>'
            f'<text class="sans" x="{x0+28}" y="{y+26}" font-size="11.5" font-weight="700" letter-spacing="1.8" fill="{col}">{tag}</text>'
            f'<text class="sans" x="{x0+28}" y="{y+47}" font-size="16" font-weight="600" fill="{p["ink"]}">{esc(title)}</text>'
            f'<text class="sans" x="{x0+w-24}" y="{y+38}" font-size="13" text-anchor="end" fill="{p["mute"]}">{esc(sub)}</text>'
        )
    bottom = y0 + 5 * (h + gap) - gap
    arrows = f"""
<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{p['accent']}"/></marker>
<marker id="ah2" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{p['warm']}"/></marker></defs>
<path class="flow" d="M180 {y0+10}V{bottom-10}" stroke="{p['accent']}" stroke-width="2" stroke-dasharray="6 6" marker-end="url(#ah)"/>
<text class="sans" x="160" y="{(y0+bottom)//2}" font-size="12" font-weight="700" letter-spacing="1.6" fill="{p['accent']}" text-anchor="middle" transform="rotate(-90 160 {(y0+bottom)//2})">WORK FLOWS DOWN</text>
<path class="flow2" d="M1070 {bottom-10}V{y0+10}" stroke="{p['warm']}" stroke-width="2" stroke-dasharray="6 6" marker-end="url(#ah2)"/>
<text class="sans" x="1090" y="{(y0+bottom)//2}" font-size="12" font-weight="700" letter-spacing="1.6" fill="{p['warm']}" text-anchor="middle" transform="rotate(90 1090 {(y0+bottom)//2})">EVIDENCE FLOWS UP</text>
"""
    css = """
.flow{animation:dash 1.4s linear infinite}.flow2{animation:dash 1.4s linear infinite}
@keyframes dash{to{stroke-dashoffset:-24}}
"""
    head = f'<text class="sans" x="56" y="46" font-size="13" font-weight="700" letter-spacing="2.4" fill="{p["accent"]}">HOW MY AI TOOLING FITS TOGETHER</text>'
    return frame(p, 1200, bottom + 40, "Layered architecture: human, AIOpsBoard, Harmony and Herdr, AI engines, infrastructure.", head + arrows + "".join(out), css)


def footer(p):
    body = f"""
<text class="sans" x="600" y="54" font-size="20" font-weight="600" text-anchor="middle" fill="{p['ink']}">Secure <tspan fill="{p['accent']}">·</tspan> Automate <tspan fill="{p['accent']}">·</tspan> Observe <tspan fill="{p['accent']}">·</tspan> Verify</text>
<rect x="568" y="72" width="64" height="3" rx="1.5" fill="url(#acc)"/>
"""
    return frame(p, 1200, 100, "Secure. Automate. Observe. Verify.", body)


def main():
    OUT.mkdir(exist_ok=True)
    for mode, p in PALETTES.items():
        for name, fn in (("hero", hero), ("ai-stack", stack), ("footer", footer)):
            (OUT / f"{name}-{mode}.svg").write_text(fn(p), encoding="utf-8")
    print("wrote", sorted(f.name for f in OUT.glob("*-*.svg")))


if __name__ == "__main__":
    main()
