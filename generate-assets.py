#!/usr/bin/env python3
"""Generate the vale-c-style SVG assets for Shreenath Mehta's profile.

Style replicated (not copied assets): near-black / light panels, monospace,
scanlines, corner brackets, yellow (dark) / red (light) accent, SMIL fades.
Re-run:  python generate-assets.py
No dependencies.
"""
import html
from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets"

THEMES = {
    "dark": dict(bg="#0A0A0C", edge="#1E1E23", text="#EDEDEF", dim="#8A8A92",
                 faint="#5A5A62", accent="#F5C400", red="#E03131", rule="#26262B",
                 sweep="#FFFFFF", scan="0.022"),
    "light": dict(bg="#F3F4F6", edge="#DBDDE2", text="#1B1C1F", dim="#6C6E74",
                  faint="#989AA1", accent="#C1272D", red="#C1272D", rule="#D7D9DE",
                  sweep="#000000", scan="0.014"),
}
FONT = "font-family:'FM',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
adv = lambda chars, size, ls=0: chars * (size * 0.6 + ls)


def esc(s):
    return html.escape(s, quote=True)


def fade(begin, dur, inner):
    return (f'<g><animate attributeName="opacity" values="0;0;1" '
            f'keyTimes="0;0.3;1" dur="{dur}s" begin="{begin}s" fill="freeze"/>{inner}</g>')


def cold_open(t, mode):
    text = "YOU ARE BEING PROBED."
    w = adv(len(text), 13, 4)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 36" role="img" aria-label="{esc(text)}">
<title>{esc(text)}</title>
<style>text{{{FONT}}}</style>
<defs><clipPath id="reveal"><rect x="{500 - w/2:.1f}" y="0" width="0" height="36"><animate attributeName="width" values="0;0;{w:.1f}" keyTimes="0;0.2;1" dur="2.2s" begin="0s" fill="freeze"/></rect></clipPath></defs>
<g clip-path="url(#reveal)"><text x="500" y="23" text-anchor="middle" font-size="13" letter-spacing="4" fill="{t['dim']}">{esc(text)}</text></g>
</svg>'''


def header(t, mode):
    corners = "".join(
        f'<path d="{d}" fill="none" stroke="{t["accent"]}" stroke-width="2.5" stroke-dasharray="56" stroke-dashoffset="0">'
        f'<animate attributeName="stroke-dashoffset" values="56;56;0" keyTimes="0;0.083;1" dur="{dur}s" begin="0s" fill="freeze"/></path>'
        for d, dur in [
            ("M 62 30 L 34 30 L 34 58", 0.6), ("M 938 30 L 966 30 L 966 58", 0.7),
            ("M 62 260 L 34 260 L 34 232", 0.8), ("M 938 260 L 966 260 L 966 232", 0.9)])
    live_w = adv(3, 13, 3)
    rows = [
        fade(0, 0.55, f'<text x="74" y="84" font-size="13" letter-spacing="3" fill="{t["faint"]}">PERSONNEL FILE // FEED 001</text>'
             f'<g><animate attributeName="opacity" values="1;0" keyTimes="0;0.55" calcMode="discrete" dur="1.5s" begin="0s" repeatCount="indefinite"/>'
             f'<circle cx="{926 - live_w - 16:.1f}" cy="79.5" r="4.5" fill="{t["red"]}"/>'
             f'<text x="926" y="84" text-anchor="end" font-size="13" letter-spacing="3" fill="{t["red"]}">REC</text></g>'),
        fade(0, 0.75, f'<text x="74" y="134" font-size="30" letter-spacing="1"><tspan fill="{t["dim"]}">SUBJECT:</tspan>'
             f'<tspan fill="{t["text"]}" dx="14">MEHTA, SHREENATH</tspan></text>'),
        fade(0, 0.95, f'<text x="74" y="172" font-size="15" letter-spacing="2" fill="{t["dim"]}">DESIGNATION:</text>'
             f'<rect x="220" y="156" width="110" height="24" fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>'
             f'<text x="231" y="172" font-size="15" letter-spacing="2" fill="{t["accent"]}">OPERATOR</text>'),
        fade(0, 1.15, f'<text x="74" y="204" font-size="15" letter-spacing="2"><tspan fill="{t["dim"]}">CLASS:</tspan>'
             f'<tspan fill="{t["text"]}" dx="12">OFFENSIVE SECURITY</tspan><tspan fill="{t["faint"]}" dx="20">&#183;</tspan>'
             f'<tspan fill="{t["dim"]}" dx="20">AFFIL:</tspan><tspan fill="{t["text"]}" dx="12">B.TECH CSE</tspan></text>'),
        fade(0, 1.35, f'<text x="74" y="236" font-size="15" letter-spacing="2"><tspan fill="{t["dim"]}">LOC:</tspan>'
             f'<tspan fill="{t["text"]}" dx="12">INDIA</tspan><tspan fill="{t["faint"]}" dx="20">&#183;</tspan>'
             f'<tspan fill="{t["dim"]}" dx="20">STATUS:</tspan><tspan fill="{t["text"]}" dx="12">BUILDING</tspan></text>'
             f'<rect x="421" y="222" width="9" height="17" fill="{t["accent"]}"><animate attributeName="opacity" values="1;0" keyTimes="0;0.55" calcMode="discrete" dur="1.1s" begin="0s" repeatCount="indefinite"/></rect>'),
        fade(0, 1.55, f'<text x="926" y="236" text-anchor="end" font-size="12" letter-spacing="2" fill="{t["faint"]}">'
             f'ANALOG INTERFACE // <tspan fill="{t["accent"]}">ROOT ACCESS</tspan></text>'),
    ]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 290" role="img" aria-label="Personnel file: Mehta, Shreenath. Designation: operator. Offensive security, B.Tech CSE, India.">
<title>SUBJECT: MEHTA, SHREENATH / DESIGNATION: OPERATOR</title>
<style>text{{{FONT}}}</style>
<rect width="1000" height="290" rx="8" fill="{t['bg']}"/>
<rect x="1" y="1" width="998" height="288" rx="7" fill="none" stroke="{t['edge']}" stroke-width="1.5"/>
<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.5" fill="{t['sweep']}" opacity="{t['scan']}"/></pattern>
<linearGradient id="sweepgrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['sweep']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['sweep']}" stop-opacity=".05"/><stop offset="1" stop-color="{t['sweep']}" stop-opacity="0"/></linearGradient>
<clipPath id="panel"><rect width="1000" height="290" rx="8"/></clipPath></defs>
<rect width="1000" height="290" rx="8" fill="url(#scan)"/>
<g clip-path="url(#panel)"><rect width="1000" height="80" y="-90" fill="url(#sweepgrad)"><animate attributeName="y" values="-90;320" dur="7s" begin="0s" repeatCount="indefinite"/></rect></g>
{corners}
{''.join(rows)}
</svg>'''


def section(t, mode, num, title, status):
    prefix = adv(2 + 4 + len(title), 16, 4)
    line_x1 = 30 + prefix + 12
    line_x2 = 900 - adv(len(status), 11, 3) - 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 48" role="img" aria-label="Section {num}: {esc(title)}">
<title>{num} // {esc(title)}</title>
<style>text{{{FONT}}}</style>
<path d="M 2 16 L 19 16 L 2 33 Z" fill="{t['accent']}"/>
<text x="30" y="30" font-size="16" letter-spacing="4"><tspan fill="{t['accent']}">{num}</tspan><tspan fill="{t['faint']}"> // </tspan><tspan fill="{t['text']}">{esc(title)}</tspan></text>
<line x1="{line_x1:.1f}" y1="24.5" x2="{line_x2:.1f}" y2="24.5" stroke="{t['rule']}" stroke-width="1.5"/>
<text x="900" y="29" text-anchor="end" font-size="11" letter-spacing="3" fill="{t['faint']}">{esc(status)}</text>
</svg>'''


def footer(t, mode):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 36" role="img" aria-label="EOF — if it runs, it can be broken.">
<title>EOF — IF IT RUNS, IT CAN BE BROKEN.</title>
<style>text{{{FONT}}}</style>
<text x="500" y="23" text-anchor="middle" font-size="13" letter-spacing="4" fill="{t['dim']}"><tspan fill="{t['accent']}">EOF</tspan> — IF IT RUNS, IT CAN BE BROKEN.</text>
</svg>'''


SECTIONS = [
    ("01", "ident", "IDENT", "SUBJECT ACQUIRED"),
    ("02", "capabilities", "CAPABILITIES", "ARSENAL LOADED"),
    ("03", "telemetry", "TELEMETRY", "FEED LIVE"),
    ("04", "signals", "SIGNALS", "RECORDS LOGGED"),
    ("05", "operations", "OPERATIONS", "PROJECTS DEPLOYED"),
    ("06", "irrelevant", "IRRELEVANT", "PROTOCOL BREACH"),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"cold-open-{mode}.svg").write_text(cold_open(t, mode), encoding="utf-8")
        (OUT / f"header-{mode}.svg").write_text(header(t, mode), encoding="utf-8")
        (OUT / f"footer-{mode}.svg").write_text(footer(t, mode), encoding="utf-8")
        for num, slug, title, status in SECTIONS:
            (OUT / f"section-{num}-{slug}-{mode}.svg").write_text(
                section(t, mode, num, title, status), encoding="utf-8")
    print(f"Wrote {3 + len(SECTIONS)} SVGs x2 themes to {OUT}")


if __name__ == "__main__":
    main()
