"""Grava a navegação em dados.astat.com.br quadro a quadro (celular 390x780 @2x)."""
import os, math
from playwright.sync_api import sync_playwright
OUT = "/home/claude/base/fr"; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
n = [0]
TAP = """(([x,y,r,a])=>{let d=document.getElementById('__tap');if(!d){d=document.createElement('div');d.id='__tap';
d.style.cssText='position:fixed;z-index:99999;border-radius:50%;pointer-events:none;background:rgba(249,178,27,.45);border:3px solid #F9B21B';document.body.appendChild(d);}
d.style.left=(x-r)+'px';d.style.top=(y-r)+'px';d.style.width=d.style.height=(2*r)+'px';d.style.opacity=a;})"""
def shot(pg, k=1):
    for _ in range(k):
        pg.screenshot(path=f"{OUT}/{n[0]:05d}.jpg", type="jpeg", quality=88); n[0] += 1
def hold(pg, s): shot(pg, round(s * 30))
def scroll(pg, y1, s):
    y0 = pg.evaluate("window.scrollY"); N = round(s * 30)
    for i in range(1, N + 1):
        t = i / N; e = t * t * (3 - 2 * t)
        pg.evaluate(f"window.scrollTo(0,{y0 + (y1 - y0) * e})"); shot(pg)
def tap(pg, sel):
    el = pg.locator(sel).first; el.scroll_into_view_if_needed(); bb = el.bounding_box()
    x, y = bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2
    for i in range(12):
        r = 10 + i * 2.5; a = 1 - i / 14
        pg.evaluate(TAP, [x, y, r, a]); shot(pg)
    el.click(); pg.evaluate(TAP, [x, y, 0, 0])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 390, "height": 780}, device_scale_factor=2)
    pg.goto("https://dados.astat.com.br/", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(2500)
    hold(pg, 1.6)
    scroll(pg, 900, 2.6); hold(pg, 0.5)
    scroll(pg, 0, 1.2)
    tap(pg, "button:has-text('Empresas e trabalho')"); pg.wait_for_timeout(600); hold(pg, 0.6)
    scroll(pg, 330, 1.0); hold(pg, 0.3)
    tap(pg, "a:has-text('Estabelecimentos por mil habitantes')"); pg.wait_for_timeout(3000)
    pg.evaluate("window.scrollTo(0,0)"); hold(pg, 1.4)
    yt = pg.evaluate("(()=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length==0&&x.textContent.trim()=='Escolher territórios ↓');return e?e.getBoundingClientRect().top+scrollY-40:1500})()")
    scroll(pg, yt, 2.4); hold(pg, 1.4)
    pg.evaluate("window.scrollTo(0,0)")
    yb = pg.evaluate("(()=>{const e=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Mapa das UFs');return e.getBoundingClientRect().top+scrollY-120})()")
    scroll(pg, yb, 0.8)
    tap(pg, "button:has-text('Mapa das UFs')"); pg.wait_for_timeout(1500); hold(pg, 0.4)
    scroll(pg, yb + 420, 1.2); hold(pg, 1.6)
    scroll(pg, 0, 1.0)
    tap(pg, "summary:has-text('Baixar')"); pg.wait_for_timeout(500); hold(pg, 1.8)
    b.close()
print(n[0], "quadros")
