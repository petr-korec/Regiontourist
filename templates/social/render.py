"""Render Regiontourist carousel slides (1080x1350) from a JSON spec via Playwright.
Usage: python3 render.py spec.json out_dir
Spec: {"variant": "a"|"b", "slides": [{"type": "cover"|"place"|"cta", "photo": "/abs/path.jpg", ...}]}
"""
import json, sys, pathlib, base64, subprocess
HERE = pathlib.Path(__file__).resolve().parent
spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
css = (HERE / "base.css").read_text() + (HERE / f"variant-{spec['variant']}.css").read_text()
def uri(p, mime): return f"data:{mime};base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = {n: uri(HERE/"fonts"/f, "font/ttf") for n, f in {
    "Gloock": "Gloock-Regular.ttf", "Sans": "InstrumentSans-Regular.ttf",
    "SansBold": "InstrumentSans-Bold.ttf", "Brico": "BricolageGrotesque-Bold.ttf"}.items()}
ff = "".join(f"@font-face{{font-family:'{n}';src:url({u})}}" for n, u in fonts.items())
logo_w = uri(HERE/"assets/logo-white.svg", "image/svg+xml")
def esc(s): return (s or "").replace("&", "&amp;").replace("<", "&lt;")
total = len(spec["slides"])
for i, s in enumerate(spec["slides"], 1):
    pos = s.get("focus", "50% 50%")
    body = ""
    if s["type"] == "cover":
        body = f"""<div class="kicker">{esc(s.get('kicker'))}</div><h1>{s['title']}</h1><div class="sub">{esc(s.get('sub'))}</div>"""
    elif s["type"] == "place":
        facts = "".join(f"<li>{esc(f)}</li>" for f in s.get("facts", []))
        body = f"""<div class="num">{s['num']:02d}</div><h2>{esc(s['title'])}</h2><div class="loc">{esc(s.get('loc'))}</div><ul class="facts">{facts}</ul>"""
    elif s["type"] == "cta":
        body = f"""<h2>{esc(s['title'])}</h2><div class="sub">{esc(s.get('sub'))}</div><div class="link">{esc(s.get('link'))}</div>"""
    html = f"""<!doctype html><html lang="cs"><head><meta charset="utf-8"><style>{ff}{css}</style></head>
<body><div class="slide {s['type']}" style="background-image:url({uri(s['photo'],'image/jpeg')});background-position:{pos}">
<div class="shade"></div><img class="logo" src="{logo_w}"><div class="content">{body}</div>
<div class="pager">{i}/{total}</div></div></body></html>"""
    (out/f"slide-{i}.html").write_text(html)
subprocess.run(["node", str(HERE/"shoot.js"), str(out)], check=True)
