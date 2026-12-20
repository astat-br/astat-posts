"""Navegação no computador, com cursor: desce a página, clica no indicador, desce até o mapa e baixa o CSV."""
import os, math
from playwright.sync_api import sync_playwright
OUT = "/home/claude/base/fr3"; os.makedirs(OUT, exist_ok=True)
n = [0]; cur = [640.0, 400.0]
CUR = """(([x,y,down])=>{let c=document.getElementById('__cur');if(!c){c=document.createElement('div');c.id='__cur';
c.style.cssText='position:fixed;z-index:2147483647;pointer-events:none;width:34px;height:34px;left:0;top:0';
c.innerHTML='<svg width="34" height="34" viewBox="0 0 24 24"><path d="M3 2l7 19 2.6-7.4L20 11z" fill="#141414" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>';document.body.appendChild(c);
const r=document.createElement('div');r.id='__rip';r.style.cssText='position:fixed;z-index:2147483646;pointer-events:none;border-radius:50%;background:rgba(249,178,27,.45);border:3px solid #F9B21B;width:0;height:0';document.body.appendChild(r);}
c.style.transform=`translate(${x-4}px,${y-3}px) scale(${down?0.85:1})`;})"""
RIP = """(([x,y,r,a])=>{const d=document.getElementById('__rip');d.style.left=(x-r)+'px';d.style.top=(y-r)+'px';d.style.width=d.style.height=(2*r)+'px';d.style.opacity=a;})"""
def shot(pg, k=1):
    for _ in range(k):
        pg.screenshot(path=f"{OUT}/{n[0]:05d}.jpg", type="jpeg", quality=88); n[0] += 1
def setc(pg, down=False): pg.evaluate(CUR, [cur[0], cur[1], down])
def hold(pg, s): setc(pg); shot(pg, round(s * 30))
def move(pg, x, y, s):
    x0, y0 = cur; N = max(1, round(s * 30))
    for i in range(1, N + 1):
        t = i / N; e = t * t * (3 - 2 * t); cur[0] = x0 + (x - x0) * e; cur[1] = y0 + (y - y0) * e; setc(pg); shot(pg)
def wheel(pg, dy, s):
    y0 = pg.evaluate("window.scrollY"); N = round(s * 30)
    for i in range(1, N + 1):
        t = i / N; e = t * t * (3 - 2 * t); pg.evaluate(f"window.scrollTo(0,{y0 + dy * e})"); setc(pg); shot(pg)
def click(pg, loc):
    bb = loc.bounding_box(); x, y = bb["x"] + min(bb["width"] / 2, 120), bb["y"] + bb["height"] / 2
    move(pg, x, y, 0.5)
    for i in range(8):
        pg.evaluate(RIP, [x, y, 6 + i * 3, 1 - i / 9]); setc(pg, i < 4); shot(pg)
    pg.evaluate(RIP, [x, y, 0, 0]); loc.click()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1280, "height": 800}, device_scale_factor=1.5)
    pg.goto("https://dados.astat.com.br/", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(2500)
    hold(pg, 0.6)
    link = pg.locator("a:has-text('Estabelecimentos por mil habitantes')").first
    ty = pg.evaluate("(()=>{const e=[...document.querySelectorAll('a')].find(a=>a.innerText.includes('Estabelecimentos por mil habitantes'));return e.getBoundingClientRect().top+scrollY-420})()")
    move(pg, 700, 520, 0.4); wheel(pg, ty, 1.6); hold(pg, 0.2)
    click(pg, link); pg.wait_for_timeout(2500)
    pg.evaluate("window.scrollTo(0,0)")
    pg.locator("button:has-text('Mapa das UFs')").first.click(); pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0,0)"); hold(pg, 0.7)
    yb = pg.evaluate("(()=>{const e=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Mapa das UFs');return e.getBoundingClientRect().top+scrollY-60})()")
    move(pg, 760, 560, 0.3); wheel(pg, yb, 1.3); hold(pg, 1.2)
    wheel(pg, -yb, 0.8)
    click(pg, pg.locator("summary:has-text('Baixar')").first); pg.wait_for_timeout(400); hold(pg, 0.4)
    click(pg, pg.locator("details[open] button:has-text('CSV da seleção')").first); hold(pg, 0.8)
    b.close()
print(n[0], "quadros")
