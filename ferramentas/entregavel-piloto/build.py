"""Monta o entregável do piloto (index.html) a partir de dados.json."""
import json, math, datetime as dt
D = json.load(open("./dados.json"))
NV, YL, RD, WN, PT, BL, OR, CE, GR = "#14245E","#F9B21B","#C0272D","#6E1A24","#005F73","#1C3AA9","#F2551D","#A9D3F0","#0B4D35"
MES = ["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"]

def br(x, d=0):
    s = f"{abs(x):,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if x < 0 else "") + s
def rs(x, d=0): return ("−" if x < 0 else "") + "R$ " + br(abs(x), d)
def data(s):
    if not s: return None
    d = dt.date.fromisoformat(s); return f"{d.day:02d}/{d.month:02d}"
def esc(s): return s.replace("&","&amp;").replace("<","&lt;")

L = D["lucro"]; T = D["teste"]; P = D["proj"]; tot = D["total12"]
neg = [d for d in L if d["sobra_un"] < 1]
perda_neg = -sum(d["sobra"] for d in neg if d["sobra"] < 0)

# venda perdida da garrafa se o estoque não for reposto (jan–mar)
g = P["Garrafa térmica 1 L"]; g_un = next(d for d in L if d["produto"].startswith("Garrafa"))["sobra_un"]
fim = dt.date.fromisoformat(g["fim"]); perd = 0.0
for p in g["pts"]:
    y, m = map(int, p["mes"].split("-")); nd = (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.date(y, m, 1)).days
    for k in range(nd):
        if dt.date(y, m, k + 1) > fim: perd += p["centro"] / nd
perda_garrafa = perd * g_un

# ---------- gráfico 1: régua de R$ 100 por produto ----------
def regua():
    W, rowh, left, right = 1000, 34, 250, 120
    H = rowh * len(L) + 40
    bw = W - left - right
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="De cada R$ 100 vendidos, quanto vai para tarifa, frete, custo e quanto sobra, por produto">']
    for i, v in enumerate([0, 25, 50, 75, 100]):
        x = left + bw * v / 100
        o.append(f'<line x1="{x}" y1="22" x2="{x}" y2="{H-6}" stroke="#E3E6EE"/><text x="{x}" y="14" class="ax" text-anchor="middle">R$ {v}</text>')
    for i, d in enumerate(L):
        y = 28 + i * rowh; r = d["regua"]; p = d["preco"]; x = left
        o.append(f'<text x="{left-12}" y="{y+17}" class="lb" text-anchor="end">{esc(d["produto"])}</text>')
        for k, c in (("tarifa", CE), ("frete", PT), ("custo", NV)):
            w = bw * r[k] / p
            if w > 0: o.append(f'<rect x="{x:.1f}" y="{y+4}" width="{w:.1f}" height="20" fill="{c}"/>'); x += w
        s = r["sobra"]; w = bw * abs(s) / p
        if s >= 0:
            o.append(f'<rect x="{x:.1f}" y="{y+4}" width="{w:.1f}" height="20" fill="{GR}"/>')
        else:
            o.append(f'<rect x="{left+bw:.1f}" y="{y+4}" width="{w:.1f}" height="20" fill="{RD}"/>')
        col = GR if s >= 1 else RD
        o.append(f'<text x="{W-right+34}" y="{y+18}" class="vl" fill="{col}">{rs(100*s/p,0)}</text>')
    o.append("</svg>")
    return "".join(o)

# ---------- gráfico 2: histórico + projeção da garrafa ----------
def projecao():
    W, H, l, r, t, b = 1000, 340, 56, 24, 20, 44
    hist = g["hist"]; pts = g["pts"]; n = len(hist) + len(pts)
    ymax = max(max(hist), max(p["alto"] for p in pts)) * 1.12
    X = lambda i: l + (W - l - r) * i / (n - 1)
    Y = lambda v: t + (H - t - b) * (1 - v / ymax)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Vendas mensais da garrafa térmica em 2025 e 2026 e projeção de janeiro a março de 2027 com faixa">']
    step = 50 if ymax > 150 else 25
    for v in range(0, int(ymax) + 1, step):
        o.append(f'<line x1="{l}" y1="{Y(v):.1f}" x2="{W-r}" y2="{Y(v):.1f}" stroke="#E3E6EE"/><text x="{l-8}" y="{Y(v)+4:.1f}" class="ax" text-anchor="end">{v}</text>')
    labs = D["meses"] + [p["mes"] for p in pts]
    for i, m in enumerate(labs):
        y_, mm = m.split("-")
        if mm in ("01", "07"):
            o.append(f'<text x="{X(i):.1f}" y="{H-22}" class="ax" text-anchor="middle">{MES[int(mm)-1]}/{y_[2:]}</text>')
    x0 = X(len(hist) - 1)
    o.append(f'<rect x="{x0:.1f}" y="{t}" width="{W-r-x0:.1f}" height="{H-t-b}" fill="#F4F6FA"/>')
    o.append(f'<text x="{x0+8:.1f}" y="{H-b-8}" class="ax">projeção</text>')
    band = [(len(hist) - 1, hist[-1], hist[-1])] + [(len(hist) + k, p["baixo"], p["alto"]) for k, p in enumerate(pts)]
    poly = " ".join(f"{X(i):.1f},{Y(hi):.1f}" for i, lo, hi in band) + " " + " ".join(f"{X(i):.1f},{Y(lo):.1f}" for i, lo, hi in reversed(band))
    o.append(f'<polygon points="{poly}" fill="{YL}" fill-opacity=".35"/>')
    o.append('<polyline fill="none" stroke="%s" stroke-width="3" points="%s"/>' % (NV, " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(hist))))
    o.append('<polyline fill="none" stroke="%s" stroke-width="3" stroke-dasharray="6 5" points="%s"/>' % (NV, " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in [(len(hist)-1, hist[-1])] + [(len(hist)+k, p["centro"]) for k, p in enumerate(pts)])))
    for i, v in enumerate(hist):
        if D["meses"][i].endswith("-11"):
            o.append(f'<text x="{X(i):.1f}" y="{Y(v)-10:.1f}" class="nt" text-anchor="middle">Black Friday</text>')
    o.append("</svg>")
    return "".join(o)

# ---------- gráfico 3: pedidos por dia no teste ----------
def teste():
    W, H, l, r, t, b = 1000, 300, 48, 20, 34, 40
    dd = T["diario"]; n = len(dd); ymax = max(x["q"] for x in dd) * 1.15
    bw = (W - l - r) / n
    Y = lambda v: t + (H - t - b) * (1 - v / ymax)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Pedidos por dia dos 5 produtos testados, semanas com e sem frete grátis">']
    for s in range(5):
        x = l + bw * 7 * s; on = s in (0, 2, 4)
        o.append(f'<rect x="{x:.1f}" y="{t}" width="{bw*7:.1f}" height="{H-t-b}" fill="{"#FEF3DA" if on else "#FFFFFF"}"/>')
        o.append(f'<text x="{x+bw*3.5:.1f}" y="{t-12}" class="ax" text-anchor="middle">semana {s+1} · {"com frete grátis" if on else "sem"}</text>')
    for v in range(0, int(ymax) + 1, 5):
        o.append(f'<line x1="{l}" y1="{Y(v):.1f}" x2="{W-r}" y2="{Y(v):.1f}" stroke="#E3E6EE"/><text x="{l-8}" y="{Y(v)+4:.1f}" class="ax" text-anchor="end">{v}</text>')
    for i, x in enumerate(dd):
        c = OR if x["trat"] else NV
        o.append(f'<rect x="{l+bw*i+2:.1f}" y="{Y(x["q"]):.1f}" width="{bw-4:.1f}" height="{Y(0)-Y(x["q"]):.1f}" fill="{c}"/>')
    for k, lab in ((0, "01/02"), (14, "15/02"), (28, "01/03"), (34, "07/03")):
        o.append(f'<text x="{l+bw*k+bw/2:.1f}" y="{H-18}" class="ax" text-anchor="middle">{lab}</text>')
    o.append("</svg>")
    return "".join(o)

def intervalo(lo, hi, cen, lo_lim, hi_lim, cor, fmt):
    """Barra de ponto com faixa."""
    W, H = 420, 56
    X = lambda v: 16 + (W - 32) * (v - lo_lim) / (hi_lim - lo_lim)
    z = X(0)
    return (f'<svg viewBox="0 0 {W} {H}" class="ci" aria-hidden="true">'
            f'<line x1="{z:.1f}" y1="6" x2="{z:.1f}" y2="40" stroke="#9AA1B2" stroke-dasharray="3 3"/>'
            f'<text x="{z:.1f}" y="54" class="ax" text-anchor="middle">0</text>'
            f'<line x1="{X(lo):.1f}" y1="23" x2="{X(hi):.1f}" y2="23" stroke="{cor}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{X(cen):.1f}" cy="23" r="9" fill="{cor}" stroke="#fff" stroke-width="3"/>'
            f'<text x="{X(lo):.1f}" y="54" class="ax" text-anchor="middle">{fmt(lo)}</text>'
            f'<text x="{X(hi):.1f}" y="54" class="ax" text-anchor="middle">{fmt(hi)}</text></svg>')

pc = T["pct"]; ci = T["luc_ci"]
ci_ped = intervalo(pc["baixo"], pc["alto"], pc["efeito"], -10, 50, OR, lambda v: f"+{br(v)}%")
ci_luc = intervalo(ci["baixo"]*30, ci["alto"]*30, ci["dif_dia"]*30, -4000, 1000, RD, lambda v: rs(v))

# tabela de projeção
rows = []
for d in L:
    p = P[d["produto"]]; pts = p["pts"]
    if p["fim"]:
        fimtx = f'<b class="neg">{data(p["fim"])}</b> <span class="mut">({("entre " + data(p["fim_cedo"]) + " e " + data(p["fim_tarde"])) if p["fim_tarde"] else ("pode ser já em " + data(p["fim_cedo"]) + " ou depois de 31/03")})</span>'
    elif p["fim_cedo"]:
        fimtx = f'depois de 31/03 <span class="mut">(pode acabar a partir de {data(p["fim_cedo"])})</span>'
    else:
        fimtx = '<span class="mut">depois de 31/03</span>'
    cells = "".join(f'<td class="n">{br(x["centro"])} <span class="mut">{br(x["baixo"])}–{br(x["alto"])}</span></td>' for x in pts)
    rows.append(f'<tr><td>{esc(d["produto"])}</td>{cells}<td class="n">{p["estoque"]}</td><td>{fimtx}</td></tr>')
tab_proj = "".join(rows)

rows = []
for d in L:
    cls = "neg" if d["sobra"] < 0 else ""
    rows.append(f'<tr><td>{esc(d["produto"])}</td><td class="n">{rs(d["preco"],2)}</td><td class="n">{br(d["qtd"])}</td>'
                f'<td class="n">{rs(d["receita"])}</td><td class="n {cls}">{rs(d["sobra_un"],2)}</td><td class="n {cls}"><b>{rs(d["sobra"])}</b></td></tr>')
tab_lucro = "".join(rows)

logo = lambda c: (f'<svg viewBox="316 348 346 204" aria-hidden="true"><path d="M333.66,535.41l92.92-92.92c3.23-3.23,8.48-3.23,11.71,0l64.62,64.62c3.23,3.23,8.48,3.23,11.71,0l97.41-97.41" stroke="{c}" stroke-width="31" stroke-linejoin="round" stroke-linecap="round" fill="none"/><rect x="626.43" y="366.8" width="32.49" height="32.49" fill="{c}"/></svg>')

por100 = 100 * tot["sobra"] / tot["receita"]
html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Piloto Astat · Loja Exemplo</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{--nv:{NV};--yl:{YL};--rd:{RD};--gr:{GR};--ink:#141414;--mut:#5E6372;--line:#E3E6EE;--soft:#F4F6FA}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:#fff;color:var(--ink);font:16px/1.55 "Schibsted Grotesk",system-ui,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 max(4vw,16px)}}
.k{{font:700 12px "Space Mono",monospace;letter-spacing:.08em;color:var(--mut);text-transform:uppercase}}
h1{{font-size:clamp(30px,4.6vw,50px);line-height:1.04;letter-spacing:-.04em;margin:10px 0 14px;text-wrap:balance}}
h2{{font-size:clamp(24px,3vw,34px);line-height:1.1;letter-spacing:-.03em;margin:6px 0 10px;text-wrap:balance}}
h3{{font-size:19px;margin:0 0 6px;letter-spacing:-.01em}}
p{{margin:0 0 12px;max-width:72ch}}
.top{{background:var(--nv);color:#fff;padding:40px 0 44px}}
.top .k{{color:#C9D0E6}}
.brand{{display:flex;align-items:center;gap:10px;margin-bottom:28px}}.brand svg{{width:42px;height:25px}}
.brand b{{font:700 14px "Space Mono",monospace;letter-spacing:.18em}}
.tag{{display:inline-block;font:700 11px "Space Mono",monospace;letter-spacing:.06em;background:{YL};color:var(--nv);padding:5px 10px;margin-left:10px;vertical-align:2px}}
.lead{{font-size:18px;color:#DCE1F0;max-width:66ch}}
.kp{{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:30px}}
.kp div{{border-top:2px solid #3A4C8A;padding-top:10px}}
.kp b{{display:block;font-size:clamp(24px,3vw,34px);letter-spacing:-.03em;line-height:1.1}}
.kp span{{font-size:14px;color:#C9D0E6}}
section{{padding:52px 0;border-bottom:1px solid var(--line)}}
.num{{font:700 13px "Space Mono",monospace;color:{BL}}}
.acts{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:20px}}
.act{{border:1px solid var(--line);padding:20px 20px 18px;border-top:6px solid var(--nv)}}
.act .v{{font-size:30px;font-weight:800;letter-spacing:-.03em;line-height:1.1;margin:6px 0 8px}}
.act p{{font-size:15px;color:#33384A;margin:0}}
.act.r{{border-top-color:{RD}}} .act.y{{border-top-color:{YL}}} .act.g{{border-top-color:{GR}}}
.leg{{display:flex;gap:18px;flex-wrap:wrap;font-size:14px;color:var(--mut);margin:14px 0 6px}}
.leg i{{display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px}}
svg{{display:block;width:100%;height:auto}}
svg .ax{{font:12px "Space Mono",monospace;fill:#6B7183}}
svg .lb{{font:500 14px "Schibsted Grotesk",sans-serif;fill:#141414}}
svg .vl{{font:700 14px "Space Mono",monospace}}
svg .nt{{font:600 12px "Schibsted Grotesk",sans-serif;fill:{NV}}}
table{{width:100%;border-collapse:collapse;font-size:14px;margin-top:18px}}
th{{text-align:left;font:700 11px "Space Mono",monospace;letter-spacing:.05em;color:var(--mut);text-transform:uppercase;border-bottom:2px solid var(--ink);padding:8px 8px}}
td{{border-bottom:1px solid var(--line);padding:8px 8px;vertical-align:top}}
td.n,th.n{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
.mut{{color:var(--mut);font-size:12px}} .neg{{color:{RD}}}
.res{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:22px}}
.res > div{{background:var(--soft);padding:20px}}
.res .big{{font-size:38px;font-weight:800;letter-spacing:-.03em;line-height:1}}
.ci{{max-width:420px;margin-top:10px}}
.box{{background:var(--nv);color:#fff;padding:22px 24px;margin-top:24px}}
.box p{{margin:0;max-width:none}}
.how li{{margin-bottom:8px;max-width:78ch}}
.foot{{padding:28px 0 48px;font-size:13px;color:var(--mut)}}
@media(max-width:820px){{.kp,.acts,.res{{grid-template-columns:1fr 1fr}}}}
@media(max-width:560px){{.kp,.acts,.res{{grid-template-columns:1fr}} .hide-s{{display:none}}}}
@media print{{section{{break-inside:avoid-page}} .top{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}}}
</style></head><body>

<header class="top"><div class="wrap">
 <div class="brand">{logo("#fff")}<b>ASTAT</b></div>
 <div class="k">Piloto Astat · Projeção e teste · Loja Exemplo<span class="tag">DADOS FICTÍCIOS</span></div>
 <h1>O frete grátis vendeu {br(pc["efeito"])}% mais e deixou a loja com menos lucro</h1>
 <p class="lead">Resultado das 7 semanas do piloto: quanto sobra de cada produto, quanto cada um deve vender de janeiro a março de 2027 e o que o teste de frete grátis mostrou.</p>
 <div class="kp">
  <div><b>{br(tot["pedidos"])}</b><span>pedidos em 2026</span></div>
  <div><b>{rs(tot["receita"]/1000)} mil</b><span>vendidos em 2026</span></div>
  <div><b>{rs(por100)}</b><span>sobram de cada R$ 100 vendidos</span></div>
  <div><b>{len(neg)} produtos</b><span>vendem sem sobra ou no prejuízo</span></div>
 </div>
</div></header>

<main class="wrap">
<section>
 <div class="num">01 · O QUE FAZER</div>
 <h2>Três decisões, com o valor de cada uma</h2>
 <div class="acts">
  <div class="act r"><h3>Não adotar o frete grátis nos 5 produtos abaixo de R$ 79</h3><div class="v neg">{rs(T["lucro_mes_dif"])}/mês</div>
   <p>É o lucro que a loja perderia por mês com o frete grátis. As vendas sobem, mas os R$ {br(T["frete"],2).replace(",00","")} de frete por pedido levam mais do que o ganho.</p></div>
  <div class="act y"><h3>Repor a garrafa térmica até 20/01</h3><div class="v">{rs(perda_garrafa)}</div>
   <p>É o lucro em risco até 31/03 se o estoque de {g["estoque"]} unidades acabar sem reposição. A projeção indica o fim em {data(g["fim"])}, podendo ser entre {data(g["fim_cedo"])} e {data(g["fim_tarde"])}.</p></div>
  <div class="act g"><h3>Testar preço maior em lixeira, escorredor e cesto</h3><div class="v">{rs(perda_neg)}/ano</div>
   <p>É o que lixeira e escorredor deram de prejuízo em 2026. O cesto empatou. Antes de tirar os três do anúncio, vale testar um preço maior por 4 semanas.</p></div>
 </div>
</section>

<section>
 <div class="num">02 · QUANTO SOBRA</div>
 <h2>De cada R$ 100 vendidos, a tábua de bambu deixa R$ 39 e a lixeira tira R$ 4</h2>
 <p>A conta que o painel do marketplace não mostra: o preço menos a tarifa, o frete pago pela loja, o custo do produto e a embalagem. Produtos de 2026, do que mais sobrou para o que menos sobrou.</p>
 <div class="leg"><span><i style="background:{CE}"></i>tarifa do marketplace</span><span><i style="background:{PT}"></i>frete pago pela loja</span><span><i style="background:{NV}"></i>custo e embalagem</span><span><i style="background:{GR}"></i>sobra</span><span><i style="background:{RD}"></i>prejuízo</span></div>
 {regua()}
 <table><thead><tr><th>Produto</th><th class="n">Preço</th><th class="n">Pedidos</th><th class="n hide-s">Vendido</th><th class="n">Sobra por pedido</th><th class="n">Sobra em 2026</th></tr></thead>
 <tbody>{tab_lucro}</tbody></table>
</section>

<section>
 <div class="num">03 · PROJEÇÃO</div>
 <h2>A garrafa térmica fica sem estoque por volta de {data(g["fim"])}</h2>
 <p>Vendas por mês em 2025 e 2026 e a projeção de janeiro a março de 2027. A faixa amarela mostra onde a venda deve cair em 8 de cada 10 cenários.</p>
 {projecao()}
 <table><thead><tr><th>Produto</th><th class="n">Jan/27</th><th class="n">Fev/27</th><th class="n">Mar/27</th><th class="n">Estoque</th><th>Estoque acaba em</th></tr></thead>
 <tbody>{tab_proj}</tbody></table>
 <p class="mut" style="margin-top:10px">Pedidos projetados por mês e, em cinza, a faixa de 8 em 10 cenários.</p>
</section>

<section>
 <div class="num">04 · O TESTE</div>
 <h2>Frete grátis: {br(pc["efeito"])}% mais pedidos e {rs(-ci["dif_dia"])} a menos de lucro por dia</h2>
 <p>De 01/02 a 07/03, os 5 produtos abaixo de R$ 79 ({", ".join(T["produtos"]).lower()}) tiveram frete grátis nas semanas 1, 3 e 5 e frete pago pelo comprador nas semanas 2 e 4. Alternar as semanas separa o efeito do frete do efeito do mês e do dia da semana.</p>
 <div class="leg"><span><i style="background:{OR}"></i>dia com frete grátis</span><span><i style="background:{NV}"></i>dia sem frete grátis</span></div>
 {teste()}
 <div class="res">
  <div><div class="k">Pedidos por dia</div><div class="big">+{br(pc["efeito"])}%</div>
   <p style="margin-top:8px">De {br(T["ped_dia_off"],1)} para {br(T["ped_dia_on"],1)} pedidos por dia. A faixa provável vai de +{br(pc["baixo"])}% a +{br(pc["alto"])}%.</p>{ci_ped}</div>
  <div><div class="k">Lucro por mês</div><div class="big neg">{rs(T["lucro_mes_dif"])}</div>
   <p style="margin-top:8px">De {rs(T["lucro_dia_off"])} para {rs(T["lucro_dia_on"])} de lucro por dia nos 5 produtos. A faixa provável vai de {rs(ci["baixo"]*30)} a {rs(ci["alto"]*30)} por mês.</p>{ci_luc}</div>
 </div>
 <div class="box"><p><b>Leitura:</b> as duas faixas ficam inteiras de um lado do zero. O frete grátis aumentou os pedidos e diminuiu o lucro, e isso não foi sorte de algumas semanas boas ou ruins.</p></div>
</section>

<section class="how">
 <div class="num">05 · COMO MEDIMOS</div>
 <h2>Como medimos</h2>
 <ul>
  <li><b>Dados:</b> relatório de vendas do marketplace de jan/2025 a dez/2026, relatório de estoque de 31/12/2026 e custo de cada produto informado pela loja. Tarifa de {br(100*D["tarifa"])}% mais R$ {br(D["fixa"])} por venda abaixo de R$ 79, e R$ {br(D["emb"])} de embalagem por pedido.</li>
  <li><b>Sobra:</b> preço menos tarifa, frete pago pela loja, custo e embalagem, pedido a pedido. Devoluções e anúncios pagos ficam de fora.</li>
  <li><b>Projeção:</b> o peso de cada mês vem das vendas da loja inteira, que têm mais pedidos e oscilam menos. A tendência de cada produto vem dos últimos 12 meses sem o efeito do mês. A faixa usa o erro dessa conta em 2026 e cresce a cada mês à frente.</li>
  <li><b>Fim do estoque:</b> o dia em que a venda projetada acumulada passa do estoque. A data mais cedo usa o topo da faixa, e a mais tarde, o piso.</li>
  <li><b>Teste:</b> 35 dias, semanas alternadas com e sem frete grátis. A comparação desconta o dia da semana e a tendência do período. As faixas são de 90%: feitas desse jeito, 9 de cada 10 faixas contêm o efeito real.</li>
 </ul>
</section>
</main>
<div class="wrap"><div class="foot">Astat · O mundo, contado em números. · Exemplo do entregável do piloto, com loja e dados fictícios.</div></div>
</body></html>"""
open("./index.html", "w").write(html)
print("ok", len(html), "perda_garrafa", round(perda_garrafa), "perda_neg", round(perda_neg))
