#!/usr/bin/env python3
"""Build a release of the Woodshed Hour web app from the shared source page.

src/woodshed-hour.html is the same page that runs as a Claude artifact: page
content only, with its <title> and <style> at the top, and the release number
in   const APP_VERSION='X.Y.Z', APP_RELEASED='YYYY-MM-DD';

This script:
  1. wraps the source into index.html (the live app) with the manifest, icons,
     iPhone meta tags and the offline service worker;
  2. names the offline cache after the version, so phones pick up each release;
  3. archives the release at versions/X.Y.Z/index.html (with a banner and no
     service worker), and rebuilds versions/index.html, the list of releases.

Usage:  python3 build.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src" / "woodshed-hour.html"
OUT = ROOT / "index.html"
SW = ROOT / "sw.js"
VERSIONS = ROOT / "versions"

RESET = ("<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);"
         "padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}"
         "body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}"
         "img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style>")

def head(prefix, extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#EEF0EA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121713" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Woodshed">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="manifest" href="{prefix}manifest.webmanifest">
<link rel="icon" href="{prefix}icons/icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="{prefix}icons/apple-touch-icon.png">
{RESET}{extra}
</head>
<body>
"""

LIVE_TAIL = """
<script>
/* offline support: cache the app so it opens without a connection */
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => { navigator.serviceWorker.register('sw.js').catch(() => {}); });
}
</script>
</body>
</html>
"""

def archive_banner(version, released):
    return f"""<style>.arch{{position:sticky;top:env(safe-area-inset-top,0px);z-index:30;background:#9C6A22;color:#FFFDF7;font:500 14px/1.4 -apple-system,BlinkMacSystemFont,sans-serif;padding:10px max(16px,env(safe-area-inset-left,0px));display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;justify-content:space-between}}.arch a{{color:#FFFDF7;font-weight:700}}</style>
<div class="arch" role="status"><span>Archived version {version} ({released}). It uses the same saved practice data as the current app, so download a backup before trying it.</span><a href="../../">Back to the current version</a></div>
"""

def main():
    body = SRC.read_text(encoding="utf-8")
    m = re.search(r"const APP_VERSION='(\d+\.\d+\.\d+)', APP_RELEASED='(\d{4}-\d{2}-\d{2})'", body)
    if not m:
        raise SystemExit("APP_VERSION / APP_RELEASED not found in the source")
    version, released = m.groups()

    OUT.write_text(head("") + body + LIVE_TAIL, encoding="utf-8")

    sw = SW.read_text(encoding="utf-8")
    SW.write_text(re.sub(r"const CACHE = '[^']*';", f"const CACHE = 'woodshed-{version}';", sw), encoding="utf-8")

    folder = VERSIONS / version
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(head("../../") + archive_banner(version, released) + body + "\n</body>\n</html>\n", encoding="utf-8")

    rows = []
    for d in sorted((p for p in VERSIONS.iterdir() if p.is_dir()),
                    key=lambda p: tuple(int(x) for x in p.name.split(".")), reverse=True):
        txt = (d / "index.html").read_text(encoding="utf-8")
        rel = re.search(r"APP_RELEASED='([^']*)'", txt)
        rows.append(f'<li><a href="{d.name}/">Version {d.name}</a> <span>{rel.group(1) if rel else ""}</span></li>')
    (VERSIONS / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Woodshed Hour versions</title>
<style>:root{{--bg:#EEF0EA;--fg:#1D2520;--muted:#5A655D;--accent:#9C6A22}}@media (prefers-color-scheme:dark){{:root{{--bg:#121713;--fg:#E5E9E1;--muted:#9AA59C;--accent:#D39A4C;color-scheme:dark}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 -apple-system,BlinkMacSystemFont,sans-serif;padding:24px max(16px,env(safe-area-inset-left,0px))}}main{{max-width:640px;margin:0 auto}}
a{{color:var(--accent);font-weight:600}}li{{margin:8px 0}}li span,p{{color:var(--muted)}}</style></head>
<body><main><h1>Woodshed Hour versions</h1>
<p>Every release, newest first. Archived versions share your saved practice data with the current app, so download a backup before opening one. What changed in each is in the change log on GitHub.</p>
<p><a href="../">Open the current version</a></p>
<ul>{''.join(rows)}</ul></main></body></html>
""", encoding="utf-8")

    print(f"built version {version} ({released}): index.html, sw.js cache, versions/{version}/")

if __name__ == "__main__":
    main()
