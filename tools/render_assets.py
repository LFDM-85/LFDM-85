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
        panel="#0E1726", panel_border="#2A3C55", chip="#13233A",
    ),
    "light": dict(
        bg0="#F8FAFC", bg1="#EEF3F9", grid="#64748B", grid_op=".07",
        border="#D5DEE9", ink="#0F172A", ink2="#334155", mute="#64748B",
        accent="#0F9F8C", accent2="#4F46E5", warm="#B45309",
        panel="#FFFFFF", panel_border="#D5DEE9", chip="#F1F5F9",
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
@media (prefers-reduced-motion: reduce){{*{{animation:none!important;opacity:1!important}}}}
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


def hero(p):
    lines = [
        ("$", "whoami", None),
        (None, "sysadmin → devops → ai platform engineering", "ink2"),
        ("$", "aiopsboard status --project homelab", None),
        (None, "agents 3 · WIP 2/3 · policy ok · audit ✓", "accent"),
        ("$", "harmony run review --engines claude,codex,gemini", None),
        (None, "3 blind reviews · 0 secrets · human gate: pending", "warm"),
    ]
    tx, ty = 690, 128
    rows = []
    for i, (prompt, text, color) in enumerate(lines):
        y = ty + i * 34
        delay = 0.35 + i * 0.45
        fill = p[color] if color else p["ink"]
        pre = f'<tspan fill="{p["accent"]}">$ </tspan>' if prompt else '<tspan fill="' + p["mute"] + '">  </tspan>'
        rows.append(
            f'<text xml:space="preserve" class="mono ln" style="animation-delay:{delay:.2f}s" x="{tx}" y="{y}" '
            f'font-size="14.5" fill="{fill}">{pre}{esc(text)}</text>'
        )
    cursor_y = ty + len(lines) * 34
    css = """
.ln{animation:in .5s ease both}
@keyframes in{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}
.cur{animation:blink 1.1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
"""
    chips = ["Linux", "Proxmox", "Docker", "Kubernetes", "Go", "Python", "MCP"]
    cx, chip_svg = 56, []
    for c in chips:
        w = 18 + len(c) * 8.2
        chip_svg.append(
            f'<rect x="{cx}" y="328" width="{w:.0f}" height="28" rx="14" fill="{p["chip"]}" stroke="{p["panel_border"]}"/>'
            f'<text class="sans" x="{cx + w/2:.0f}" y="347" font-size="13" text-anchor="middle" fill="{p["ink2"]}">{c}</text>'
        )
        cx += w + 8
    body = f"""
<text class="sans" x="56" y="70" font-size="13" font-weight="700" letter-spacing="2.4" fill="{p['accent']}">LFDM-85 · AVEIRO, PORTUGAL</text>
<text class="sans" x="52" y="150" font-size="68" font-weight="800" letter-spacing="-2" fill="{p['ink']}">Luís Melo</text>
<rect x="56" y="172" width="64" height="4" rx="2" fill="url(#acc)"/>
<text class="sans" x="56" y="218" font-size="24" font-weight="600" fill="{p['ink']}">Infrastructure that runs itself.</text>
<text class="sans" x="56" y="250" font-size="24" font-weight="600" fill="{p['ink']}">AI agents that answer to humans.</text>
<text class="sans" x="56" y="292" font-size="16" fill="{p['mute']}">Systems Administrator · DevOps · AI-assisted operations</text>
{''.join(chip_svg)}
<g>
<rect x="660" y="56" width="500" height="320" rx="14" fill="{p['panel']}" stroke="{p['panel_border']}"/>
<path d="M660 70a14 14 0 0 1 14-14h472a14 14 0 0 1 14 14v22H660z" fill="{p['chip']}"/>
<circle cx="682" cy="74" r="5.5" fill="#F87171"/><circle cx="700" cy="74" r="5.5" fill="#FBBF24"/><circle cx="718" cy="74" r="5.5" fill="#34D399"/>
<text class="mono" x="910" y="79" font-size="12" text-anchor="middle" fill="{p['mute']}">luis@homelab: ~</text>
{''.join(rows)}
<text class="mono" x="{tx}" y="{cursor_y}" font-size="14.5" fill="{p['accent']}">$ <tspan class="cur" fill="{p['ink']}">▍</tspan></text>
</g>
"""
    return frame(p, 1200, 410, "Luís Melo — Infrastructure that runs itself. AI agents that answer to humans.", body, css)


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
