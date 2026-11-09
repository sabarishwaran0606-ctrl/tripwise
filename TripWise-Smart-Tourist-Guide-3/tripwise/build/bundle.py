#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build single-file/index.html: one self-contained file with CSS, JS, logo
and the place database all embedded (works offline / by double-click)."""
import base64, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
def r(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()

html = r("index.html")
html = html.replace('<link rel="stylesheet" href="css/style.css" />', "<style>\n" + r("css/style.css") + "\n</style>")

# Embed the database as a global so the app doesn't need to fetch() (file:// safe)
db = r("data/places.json")
embed = '<script>window.TRIPWISE_DB = ' + db + ';</script>\n  '

for f in ["js/i18n.js", "js/app.js"]:
    tag = f'<script src="{f}"></script>'
    # inject the DB right before i18n.js so it's available before app.js runs
    if f == "js/i18n.js":
        html = html.replace(tag, embed + "<script>\n" + r(f) + "\n</script>")
    else:
        html = html.replace(tag, "<script>\n" + r(f) + "\n</script>")

logo = "data:image/svg+xml;base64," + base64.b64encode(r("assets/logo.svg").encode()).decode()
html = html.replace("assets/logo.svg", logo)
html = html.replace('  <link rel="manifest" href="manifest.json" />\n', "")

os.makedirs(os.path.join(ROOT, "single-file"), exist_ok=True)
out = os.path.join(ROOT, "single-file", "index.html")
open(out, "w", encoding="utf-8").write(html)
print("Wrote", out, "(%.0f KB)" % (len(html) / 1024))
