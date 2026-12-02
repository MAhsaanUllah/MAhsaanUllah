#!/usr/bin/env python3
"""Generate animated SVG project cards from your latest GitHub repos
and write them into README.md between PROJECT_CARDS markers.

Run locally for a preview:  python scripts/generate_cards.py --sample
"""
import html, json, os, re, sys, textwrap, urllib.request
from datetime import datetime
from pathlib import Path

USER = os.environ.get("GH_USER", "MAhsaanUllah")
COUNT = int(os.environ.get("CARD_COUNT", "3"))
EXCLUDE = {x.strip().lower() for x in os.environ.get("EXCLUDE_REPOS", "").split(",") if x.strip()}
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "cards"
README = ROOT / "README.md"
START, END = "<!-- PROJECT_CARDS:START -->", "<!-- PROJECT_CARDS:END -->"
ACCENTS = ["#6FF0E4", "#8DE59B", "#6FB8FF", "#C4B5FD", "#FBBF77"]
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

SAMPLE = [
    {"name": "boldoc-ai", "html_url": "https://github.com/x/boldoc-ai", "language": "Python",
     "description": "Multi-tenant AI clinical intake and 1122 emergency deflection platform for Urdu/Punjabi WhatsApp voice notes.",
     "topics": ["fastapi", "alembic", "ai"], "stargazers_count": 3, "pushed_at": "2026-12-01T10:00:00Z", "fork": False, "archived": False},
    {"name": "DispatchAI", "html_url": "https://github.com/x/DispatchAI", "language": "TypeScript",
     "description": "Self-hosted booking agent: books only on a clear yes, hands tricky calls to a human.",
     "topics": ["mcp", "n8n", "docker"], "stargazers_count": 5, "pushed_at": "2026-11-28T10:00:00Z", "fork": False, "archived": False},
    {"name": "ScreenOS", "html_url": "https://github.com/x/ScreenOS", "language": "Python",
     "description": "Resume screening with job rubrics, evidence-backed scores and human-made final decisions.",
     "topics": ["fastapi", "react", "byok"], "stargazers_count": 2, "pushed_at": "2026-11-20T10:00:00Z", "fork": False, "archived": False},
]

def fetch_repos():
    url = f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed&type=owner"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "readme-cards"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def pick(repos):
    out = []
    for r in repos:
        n = r["name"].lower()
        if r.get("fork") or r.get("archived") or n == USER.lower() or n in EXCLUDE:
            continue
        out.append(r)
    out.sort(key=lambda r: r["pushed_at"], reverse=True)
    return out[:COUNT]

def esc(s): return html.escape(s or "", quote=True)

def wrap(text, width=40, lines=3):
    text = " ".join((text or "No description yet.").split())
    parts = textwrap.wrap(text, width)
    if len(parts) > lines:
        parts = parts[:lines]
        parts[-1] = parts[-1][: width - 1].rstrip(" ,.;:") + "…"
    return parts

def card_svg(i, r):
    acc = ACCENTS[i % len(ACCENTS)]
    name = re.sub(r"[-_]+", " ", r["name"])
    size = 34 if len(name) <= 14 else 28 if len(name) <= 19 else 22
    lang = (r.get("language") or "Code").upper()
    desc = wrap(r.get("description"))
    chips = [t for t in (r.get("topics") or [])][:3] or [r.get("language") or "code"]
    x, chip_svg = 28, ""
    for c in chips:
        w = int(len(c) * 8.2 + 26)
        if x + w > 392: break
        chip_svg += (f'<rect x="{x}" y="206" width="{w}" height="28" rx="14" fill="none" stroke="#2F8F9A"/>'
                     f'<text x="{x + w/2}" y="224.5" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#E8F7F6">{esc(c)}</text>')
        x += w + 8
    when = datetime.strptime(r["pushed_at"][:10], "%Y-%m-%d").strftime("%b %Y")
    desc_svg = "".join(f'<text x="28" y="{118 + k*23}" font-family="{SANS}" font-size="16" fill="#9CC3C6">{esc(l)}</text>' for k, l in enumerate(desc))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="300" viewBox="0 0 420 300" role="img" aria-label="{esc(name)}: {esc(r.get("description") or "")}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#123641"/><stop offset=".7" stop-color="#0A1C24"/></linearGradient>
<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="{acc}" stop-opacity="0"/><stop offset=".5" stop-color="{acc}"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="420" height="300" rx="18"/></clipPath>
</defs>
<style>
@keyframes sweep{{from{{transform:translateX(-420px)}}to{{transform:translateX(420px)}}}}
@keyframes pulse{{0%,100%{{opacity:.3}}50%{{opacity:1}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.sweep{{animation:sweep 3.2s ease-in-out infinite}}
.dot{{animation:pulse 1.8s ease-in-out infinite}}
.in{{animation:rise .7s ease-out both}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#c)">
<rect width="420" height="300" fill="url(#bg)"/>
<rect width="420" height="4" fill="{acc}" opacity=".35"/>
<rect class="sweep" width="420" height="4" fill="url(#shine)"/>
</g>
<rect x=".75" y=".75" width="418.5" height="298.5" rx="17.5" fill="none" stroke="#2F8F9A" stroke-width="1.5"/>
<g class="in">
<circle class="dot" cx="33" cy="39" r="5" fill="{acc}"/>
<text x="46" y="44" font-family="{MONO}" font-size="14" letter-spacing=".6" fill="{acc}">{i+1:02d} · {esc(lang)}</text>
<text x="28" y="92" font-family="{SANS}" font-size="{size}" font-weight="700" fill="#E8F7F6">{esc(name)}</text>
{desc_svg}
{chip_svg}
<text x="28" y="272" font-family="{MONO}" font-size="13" fill="{acc}">★ {r.get("stargazers_count", 0)} · updated {when}</text>
<text x="392" y="272" text-anchor="end" font-family="{MONO}" font-size="13" fill="{acc}">view repo →</text>
</g>
</svg>'''

def main():
    repos = SAMPLE if "--sample" in sys.argv else fetch_repos()
    top = pick(repos)
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"): old.unlink()
    links = []
    for i, r in enumerate(top):
        fn = f"{i+1:02d}-{re.sub(r'[^A-Za-z0-9_-]', '', r['name'])}.svg"
        (OUT / fn).write_text(card_svg(i, r), encoding="utf-8")
        v = re.sub(r"\D", "", r["pushed_at"])
        links.append(f'<a href="{r["html_url"]}"><img width="32%" alt="{esc(r["name"])}" src="assets/cards/{fn}?v={v}" /></a>')
    block = START + '\n<p align="center">\n' + "\n".join(links) + "\n</p>\n" + END
    txt = README.read_text(encoding="utf-8") if README.exists() else ""
    if START in txt and END in txt:
        txt = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, txt, flags=re.S)
        README.write_text(txt, encoding="utf-8")
        print("README updated with", len(top), "cards")
    else:
        print("Markers not found in README.md; cards saved to assets/cards/ only")

if __name__ == "__main__":
    main()
