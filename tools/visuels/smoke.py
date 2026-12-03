#!/usr/bin/env python
"""Smoke test of every explorer of visuels/ (used by Claude ; optional, needs playwright and a Chrome binary).

    python tools/visuels/smoke.py                 # every page
    python tools/visuels/smoke.py bandits kmeans  # some pages

Loads each page in a headless Chrome, clicks every button, tries every option of every select, sweeps every slider to
its bounds and middle, toggles every checkbox, edits every number field, and drags, clicks and right-clicks the canvas ;
reports the JavaScript errors (page errors and console errors). Not part of pytest : Colab and the infrastructure tests
have no browser ; run it after writing or changing an explorer.
"""
import asyncio
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[2] / "visuels"
CHROME = next((c for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser") if Path(c).exists()), None)

JS = """
async () => {
  const errs = [];
  const fire = (el, type) => el.dispatchEvent(new Event(type, {bubbles: true}));
  try {
    for (const b of document.querySelectorAll('button')) { b.click(); await new Promise(r => setTimeout(r, 5)); }
    for (const s of document.querySelectorAll('select')) { for (const o of s.options) { s.value = o.value; fire(s, 'change'); await new Promise(r => setTimeout(r, 5)); } }
    for (const r of document.querySelectorAll('input[type=range]')) { for (const v of [r.min, r.max, (Number(r.min) + Number(r.max)) / 2]) { r.value = v; fire(r, 'input'); fire(r, 'change'); } }
    for (const c of document.querySelectorAll('input[type=checkbox]')) { c.click(); fire(c, 'change'); await new Promise(r => setTimeout(r, 5)); c.click(); fire(c, 'change'); }
    for (const n of document.querySelectorAll('input[type=number]')) { n.value = '0'; fire(n, 'input'); n.value = '3'; fire(n, 'input'); }
    const cv = document.querySelector('canvas');
    if (cv) { const r = cv.getBoundingClientRect(); for (const [fx, fy] of [[0.3, 0.4], [0.6, 0.6], [0.8, 0.2]]) { const o = {bubbles: true, clientX: r.left + fx * r.width, clientY: r.top + fy * r.height}; cv.dispatchEvent(new MouseEvent('mousedown', o)); window.dispatchEvent(new MouseEvent('mousemove', {bubbles: true, clientX: o.clientX + 20, clientY: o.clientY + 10})); cv.dispatchEvent(new MouseEvent('mousemove', o)); window.dispatchEvent(new MouseEvent('mouseup', o)); cv.dispatchEvent(new MouseEvent('click', o)); cv.dispatchEvent(new MouseEvent('contextmenu', o)); } }
  } catch (e) { errs.push(String(e)); }
  return errs;
}
"""


async def main():
    bad = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else await p.chromium.launch()
        wanted = sys.argv[1:]
        pages = [q for q in sorted(ROOT.glob("*.html")) if not wanted or q.stem in wanted]
        for path in pages:
            pg = await b.new_page(viewport={"width": 1100, "height": 900})
            errs = []
            pg.on("pageerror", lambda e, errs=errs: errs.append(str(e)))
            pg.on("console", lambda m, errs=errs: errs.append(m.text) if m.type == "error" else None)
            await pg.goto("file://" + str(path))
            await pg.wait_for_timeout(200)
            more = await pg.evaluate(JS)
            await pg.wait_for_timeout(300)
            errs += more
            # stop any running timers
            await pg.close()
            if errs:
                bad[path.name] = errs[:5]
            print(("✗ " if errs else "✓ ") + path.name + (" : " + errs[0][:120] if errs else ""))
        await b.close()
    print(f"\n{len(bad)} page(s) avec erreurs sur {len(pages)}")
    return 1 if bad else 0


sys.exit(asyncio.run(main()))
