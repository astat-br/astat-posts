"""Navegação no celular: desce a lista, toca no indicador, desce até o mapa, toca em Baixar e em CSV."""
import os
from playwright.sync_api import sync_playwright
OUT = "/home/claude/base/fr7"; os.makedirs(OUT, exist_ok=True)
n = [0]
TAP = """(([x,y,r,a])=>{let d=document.getElementById('__tap');if(!d){d=document.createElement('div');d.id='__tap';
d.style.cssText='position:fixed;z-index:2147483647;border-radius:50%;pointer-events:none;background:rgba(249,178,27,.5);border:3px solid #F9B21B';document.body.appendChild(d);}
d.style.left=(x-r)+'px';d.style.top=(y-r)+'px';d.style.width=d.style.height=(2*r)+'px';d.style.opacity=a;})"""
def shot(pg, k=1):
    for _ in range(k):
        pg.screenshot(path=f"{OUT}/{n[0]:05d}.jpg", type="jpeg", quality=88); n[0] += 1
def hold(pg, s): shot(pg, round(s * 30))
def scroll(pg, y1, s):
    y0 = pg.evaluate("window.scrollY"); N = round(s * 30)
    for i in range(1, N + 1):
        t = i / N; e = t * t * (3 - 2 * t); pg.evaluate(f"window.scrollTo(0,{y0 + (y1 - y0) * e})"); shot(pg)
def tap(pg, loc):
    bb = loc.bounding_box(); x, y = bb["x"] + min(bb["width"] / 2, 110), bb["y"] + bb["height"] / 2
    for i in range(10):
        pg.evaluate(TAP, [x, y, 12 + i * 2.6, 1 - i / 11]); shot(pg)
    pg.evaluate(TAP, [x, y, 0, 0]); loc.click()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 390, "height": 780}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg.goto("https://dados.astat.com.br/", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(2500)
    hold(pg, 0.6)
    ty = pg.evaluate("(()=>{const e=[...document.querySelectorAll('a')].find(a=>a.innerText.includes('Estabelecimentos por mil habitantes'));return e.getBoundingClientRect().top+scrollY-420})()")
    scroll(pg, ty, 1.8); hold(pg, 0.2)
    tap(pg, pg.locator("a:has-text('Estabelecimentos por mil habitantes')").first); pg.wait_for_timeout(2500)
    pg.locator("button:has-text('Mapa das UFs')").first.click(); pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    pg.locator("summary:has-text('Baixar')").first.click(trial=True); pg.wait_for_timeout(300)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300); hold(pg, 0.7)
    ym = pg.evaluate("(()=>{const e=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Mapa das UFs');return e.getBoundingClientRect().top+scrollY+80})()")
    scroll(pg, ym, 1.4); hold(pg, 1.3)
    scroll(pg, 0, 1.2)
    tap(pg, pg.locator("summary:has-text('Baixar')").first); pg.wait_for_timeout(400); hold(pg, 0.4)
    tap(pg, pg.locator("details[open] button:has-text('CSV da seleção')").first); hold(pg, 0.7)
    b.close()
print(n[0], "quadros")
