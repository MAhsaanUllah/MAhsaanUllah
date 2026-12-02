#!/usr/bin/env python3
"""Build assets/stack.svg from stack.json and refresh the <img> tag in README.md
between <!-- STACK:START --> and <!-- STACK:END --> (adds ?v=hash so GitHub refreshes the image).
Edit stack.json -> commit -> the panel updates itself."""
import hashlib, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "stack.json").read_text(encoding="utf-8"))
groups = cfg["groups"][:5]
W = 1280
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
esc = lambda s: html.escape(s, quote=True)

n = max(len(g["items"]) for g in groups)
H = 32 + 44 + 28 + 28 + n * 42 + 28
colw = (W - 80) / len(groups)
body, k = "", 0
for gi, g in enumerate(groups):
    x0 = 40 + gi * colw
    body += f'<text x="{x0}" y="132" font-family="{MONO}" font-size="14" letter-spacing="1" fill="{g["color"]}">{esc(g["name"])}</text>'
    for ii, it in enumerate(g["items"]):
        w = int(len(it) * 8.6 + 26)
        y = 148 + ii * 42
        body += (f'<g class="chip" style="animation-delay:{0.05*k:.2f}s">'
                 f'<rect x="{x0}" y="{y}" width="{w}" height="34" rx="10" fill="#6FF0E4" fill-opacity=".05" stroke="#2F8F9A"/>'
                 f'<text x="{x0+13}" y="{y+22}" font-family="{MONO}" font-size="15" fill="#E8F7F6">{esc(it)}</text></g>')
        k += 1

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stack: {esc(', '.join(i for g in groups for i in g['items']))}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#123641"/><stop offset=".6" stop-color="#0A1C24"/></linearGradient>
<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#6FF0E4" stop-opacity="0"/><stop offset=".5" stop-color="#6FF0E4"/><stop offset="1" stop-color="#6FF0E4" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>
<style>
@keyframes sweep{{from{{transform:translateX(-{W}px)}}to{{transform:translateX({W}px)}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.sweep{{animation:sweep 4s ease-in-out infinite}}
.chip{{animation:rise .6s ease-out both}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="4" fill="#6FF0E4" opacity=".3"/><rect class="sweep" width="{W}" height="4" fill="url(#shine)"/></g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="19.5" fill="none" stroke="#2F8F9A" stroke-width="1.5"/>
<text x="40" y="76" font-family="{SANS}" font-size="34" font-weight="700" fill="#E8F7F6"><tspan fill="#6FF0E4">+</tspan> {esc(cfg.get("title", "Stack"))}</text>
{body}
</svg>'''
out = ROOT / "assets" / "stack.svg"
out.parent.mkdir(exist_ok=True)
out.write_text(svg, encoding="utf-8")
v = hashlib.md5(svg.encode()).hexdigest()[:8]

readme = ROOT / "README.md"
S, E = "<!-- STACK:START -->", "<!-- STACK:END -->"
alt = esc("Tech stack: " + ", ".join(i for g in groups for i in g["items"]))
block = f'{S}\n<img width="100%" alt="{alt}" src="assets/stack.svg?v={v}" />\n{E}'
if readme.exists() and S in (t := readme.read_text(encoding="utf-8")) and E in t:
    readme.write_text(re.sub(re.escape(S) + r".*?" + re.escape(E), lambda m: block, t, flags=re.S), encoding="utf-8")
    print("stack.svg + README updated")
else:
    print("stack.svg written; STACK markers not found in README.md")
