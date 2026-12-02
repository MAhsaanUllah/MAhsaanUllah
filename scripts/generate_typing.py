#!/usr/bin/env python3
"""Build assets/typing.svg (animated typewriter, pure SVG, no third-party service)
from typing.json and refresh README between <!-- TYPING:START --> and <!-- TYPING:END -->.
Edit typing.json -> commit -> animation updates."""
import hashlib, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "typing.json").read_text(encoding="utf-8"))
lines = [l[:52] for l in cfg["lines"][:8]]
N = len(lines)
SEC = float(cfg.get("seconds_per_line", 4.5))
DUR = SEC * N
CW, FS, X0 = 18, 30, 112          # char width, font size, text start x
W, H = 1280, 120
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
esc = lambda s: html.escape(s, quote=True)
fmt = lambda xs: ";".join(f"{x:.4f}".rstrip("0").rstrip(".") if isinstance(x, float) else str(x) for x in xs)

def anim(attr, times, vals, extra=""):
    return (f'<animate attributeName="{attr}" dur="{DUR}s" repeatCount="indefinite" calcMode="discrete" '
            f'keyTimes="{fmt(times)}" values="{fmt(vals)}" {extra}/>')

defs, body = "", ""
for i, l in enumerate(lines):
    n, s, slot = len(l), i / N, 1 / N
    t_end, h_end = s + slot * 0.40, s + slot * 0.92
    times, widths = [0.0], [0]
    if s > 0: times.append(s); widths.append(0)
    for k in range(1, n + 1):
        times.append(s + (t_end - s) * k / n); widths.append(k * CW)
    times.append(h_end); widths.append(0)
    times.append(1.0); widths.append(0)
    curs_x = [X0 + w for w in widths]
    vis_t = [0.0] + ([s] if s > 0 else []) + [h_end, 1.0]
    vis_v = [0] + ([0] if s > 0 else []) + [0, 0]
    # cursor visible during slot
    vis_t = sorted(set([0.0, s, h_end, 1.0])); vis_v = [1 if (s <= t < h_end) else 0 for t in vis_t]
    defs += f'<clipPath id="k{i}"><rect x="{X0}" y="30" width="0" height="64">{anim("width", times, widths)}</rect></clipPath>'
    body += (f'<text x="{X0}" y="76" font-family="{MONO}" font-size="{FS}" fill="#E8F7F6" '
             f'textLength="{n*CW}" lengthAdjust="spacing" clip-path="url(#k{i})" xml:space="preserve">{esc(l)}</text>'
             f'<g opacity="0">{anim("opacity", vis_t, vis_v)}'
             f'<rect y="42" width="12" height="38" rx="2" fill="#6FF0E4" x="{X0}">{anim("x", times, curs_x)}'
             f'<animate attributeName="opacity" values="1;1;.15;.15" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite" calcMode="discrete"/></rect></g>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(' · '.join(lines))}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#123641"/><stop offset=".65" stop-color="#0A1C24"/></linearGradient>
<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#6FF0E4" stop-opacity="0"/><stop offset=".5" stop-color="#6FF0E4"/><stop offset="1" stop-color="#6FF0E4" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
{defs}
</defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect y="{H-4}" width="{W}" height="4" fill="url(#shine)"><animateTransform attributeName="transform" type="translate" from="-{W} 0" to="{W} 0" dur="4s" repeatCount="indefinite"/></rect></g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="17.5" fill="none" stroke="#2F8F9A" stroke-width="1.5"/>
<circle cx="44" cy="60" r="6" fill="#8DE59B"><animate attributeName="opacity" values=".3;1;.3" dur="1.8s" repeatCount="indefinite"/></circle>
<text x="66" y="76" font-family="{MONO}" font-size="{FS}" fill="#6FF0E4">&gt;</text>
{body}
</svg>'''
out = ROOT / "assets" / "typing.svg"
out.parent.mkdir(exist_ok=True)
out.write_text(svg, encoding="utf-8")
v = hashlib.md5(svg.encode()).hexdigest()[:8]
readme = ROOT / "README.md"
S, E = "<!-- TYPING:START -->", "<!-- TYPING:END -->"
block = f'{S}\n<p align="center"><img width="100%" alt="{esc(" · ".join(lines))}" src="assets/typing.svg?v={v}" /></p>\n{E}'
if readme.exists() and S in (t := readme.read_text(encoding="utf-8")) and E in t:
    readme.write_text(re.sub(re.escape(S) + r".*?" + re.escape(E), lambda m: block, t, flags=re.S), encoding="utf-8")
    print("typing.svg + README updated")
else:
    print("typing.svg written; TYPING markers not found in README.md")
