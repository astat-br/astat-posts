"""Post de seg 21/12: Caged, dezembro fecha vagas. Gera post.html com 6 páginas."""
from dados import UF, MES, DEZ, SET
NV, YL, RD, BL, PT, GR, INK = "#14245E", "#F9B21B", "#C0272D", "#1C3AA9", "#005F73", "#0B4D35", "#141414"
def br(x, d=0):
    s = f"{abs(x):,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if x < 0 else "") + s
LOGO = lambda c: f'<span class="lg" style="color:{c}"><svg width="54" height="32" viewBox="316 348 346 204"><path d="M333.66,535.41l92.92-92.92c3.23-3.23,8.48-3.23,11.71,0l64.62,64.62c3.23,3.23,8.48,3.23,11.71,0l97.41-97.41" fill="none" stroke="{c}" stroke-width="31" stroke-linejoin="round"/><rect x="626.43" y="366.8" width="32.49" height="32.49" fill="{c}"/></svg>ASTAT</span>'
def hd(n, c=INK, pill_bg=YL, pill_c=INK):
    return f'<div class="hd">{LOGO(c)}<span class="pp" style="background:{pill_bg};color:{pill_c}">EMPREGO · {n} / 6</span></div>'
FT = '<div class="ft"><span>Fonte: MTE, Novo Caged, com ajustes (via Banco Central).</span><span>Elaboração: Astat</span></div>'

# página 2: barras mensais de 2025
def mensal():
    W, H, l, r, t, b = 920, 560, 0, 0, 40, 60
    vmax, vmin = 450000, -650000
    Y = lambda v: t + (H - t - b) * (vmax - v) / (vmax - vmin)
    bw = W / 12; o = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    for i, v in enumerate(MES):
        x = i * bw + 8; c = RD if v < 0 else "#D9D6CF"
        y0, y1 = sorted((Y(0), Y(v)))
        o.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw-16:.1f}" height="{y1-y0:.1f}" rx="6" fill="{c}"/>')
        m = "JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()[i]
        o.append(f'<text x="{x+(bw-16)/2:.1f}" y="{H-14}" text-anchor="middle" class="ax">{m}</text>')
    o.append(f'<line x1="0" y1="{Y(0):.1f}" x2="{W}" y2="{Y(0):.1f}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<text x="{11*bw-6:.1f}" y="{Y(MES[11])-6:.1f}" text-anchor="end" style="font:800 34px SG;fill:{RD}">−637 mil</text>')
    o.append(f'<text x="{1*bw+bw/2:.1f}" y="{Y(MES[1])-12:.1f}" text-anchor="middle" style="font:800 28px SG;fill:{INK}">+441 mil</text>')
    o.append("</svg>"); return "".join(o)

# página 3: dezembro de cada ano
def anos():
    rows = []
    vmax = 650000
    for a, v in DEZ.items():
        w = 640 * abs(v) / vmax; c = RD if a == 2025 else NV
        rows.append(f'<div class="yr"><span class="a">{a}</span><div class="bar" style="width:{w:.0f}px;background:{c}"></div><span class="v" style="color:{c}">{br(v/1000)} mil</span></div>')
    return "".join(rows)

# página 4: setores
def setores():
    rows = []
    for s, v in SET.items():
        w = 560 * abs(v) / 300000; c = YL if s == "Comércio" else NV
        rows.append(f'<div class="yr"><span class="a" style="width:260px">{s}</span><div class="bar" style="width:{w:.0f}px;background:{c}"></div><span class="v">{br(v/1000)} mil</span></div>')
    return "".join(rows)

# página 5: estados
def estados():
    it = sorted(UF.items(), key=lambda kv: kv[1][1])
    cols = [it[:14], it[14:]]
    out = []
    for col in cols:
        rr = []
        for k, (n, (s, p)) in enumerate(col):
            pos = it.index((n, (s, p))) + 1
            w = 100 * abs(p) / 1.91
            rr.append(f'<div class="st"><span class="po">{pos}º</span><span class="nm">{n}</span><span class="sb"><i style="width:{w:.0f}px"></i></span><span class="pc">{br(p,2)}%</span></div>')
        out.append(f'<div>{"".join(rr)}</div>')
    return "".join(out)

css = f"""
@font-face{{font-family:SG;src:url(file:///root/.fonts/SchibstedGrotesk.ttf);font-weight:400 900}}
@font-face{{font-family:SM;src:url(file:///root/.fonts/SpaceMono-Bold.ttf);font-weight:700}}
@font-face{{font-family:SM;src:url(file:///root/.fonts/SpaceMono-Regular.ttf);font-weight:400}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#333}}
.p{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:SG;color:{INK};background:#fff;margin-bottom:20px}}
.hd{{position:absolute;left:64px;right:64px;top:56px;display:flex;justify-content:space-between;align-items:center}}
.lg{{display:flex;align-items:center;gap:16px;font:700 24px SM;letter-spacing:.18em}}
.pp{{font:700 20px SM;letter-spacing:.18em;padding:10px 20px;border-radius:30px}}
.tg{{display:inline-block;font:700 19px SM;letter-spacing:.14em;background:{INK};color:#fff;padding:10px 18px;border-radius:30px}}
.ft{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font:400 18px SM;color:#5E6372}}
.ct{{position:absolute;left:64px;right:64px;top:132px}}
h1{{font-weight:800;letter-spacing:-.045em;line-height:.98;font-size:60px;margin-top:22px}}
.sub{{font-size:30px;line-height:1.35;color:#33384A;margin-top:26px;max-width:900px}}
.ax{{font:700 17px SM;fill:{INK}}}
.yr{{display:flex;align-items:center;gap:22px;height:96px}} .yr .a{{font:700 30px SM;width:110px}} .yr .bar{{height:58px;border-radius:6px}} .yr .v{{font-weight:800;font-size:40px;letter-spacing:-.03em}}
.st{{display:flex;align-items:center;gap:10px;height:46px;font-size:21px;white-space:nowrap}} .st .po{{font:700 18px SM;width:46px;color:#5E6372}} .st .nm{{flex:1;font-weight:600}}
.st .sb{{width:100px;height:14px}} .st .sb i{{display:block;height:14px;background:{RD};margin-left:auto;border-radius:3px}} .st .pc{{font:700 19px SM;width:82px;text-align:right}}
.k{{font:700 20px SM;letter-spacing:.06em;text-transform:uppercase}}
"""
P = []
# 1 capa: parece, mas não é
P.append(f"""<div class="p" id="p1">{hd(1)}
<div class="ct" style="top:190px">
 <span class="tg">BRASIL · DEZEMBRO DE 2025</span>
 <div style="font-weight:600;font-size:74px;letter-spacing:-.04em;line-height:1;margin-top:34px">Dezembro fecha vagas.</div>
 <div style="font-weight:800;font-size:112px;letter-spacing:-.05em;line-height:.96;margin-top:10px;color:{NV}">Em 2025, foram 637 mil.</div>
 <p class="sub">O único mês do ano com mais demissões do que contratações.</p>
</div>
<div style="position:absolute;left:80px;top:720px;transform:scale(.92);transform-origin:left top">{mensal()}</div>
<div class="ft"><span>Fonte: MTE, Novo Caged, com ajustes.</span><span style="font-weight:700;color:{INK}">SALVA PARA PLANEJAR JANEIRO →</span></div></div>""")
# 2 o ano em barras
P.append(f"""<div class="p" id="p2">{hd(2)}
<div class="ct"><span class="tg">BRASIL · 2025 · SALDO DE VAGAS</span>
<h1>De janeiro a novembro, o país abriu 1,90 milhão de vagas. Dezembro levou 637 mil de volta.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:520px">
 <div class="yr" style="height:150px"><span class="a" style="width:250px;font-size:26px">JAN A NOV</span><div class="bar" style="width:560px;background:{NV};height:80px"></div></div>
 <div style="font-weight:800;font-size:52px;letter-spacing:-.03em;margin:-10px 0 20px 272px;color:{NV}">+1,90 milhão</div>
 <div class="yr" style="height:150px"><span class="a" style="width:250px;font-size:26px">DEZEMBRO</span><div class="bar" style="width:{560*637/1904:.0f}px;background:{RD};height:80px"></div></div>
 <div style="font-weight:800;font-size:52px;letter-spacing:-.03em;margin:-10px 0 0 272px;color:{RD}">−637 mil</div>
</div>
<p class="sub" style="position:absolute;left:64px;top:1100px">É uma em cada três vagas abertas de janeiro a novembro. Saldo é contratações menos demissões.</p>
{FT}</div>""")
# 3 todo ano
P.append(f"""<div class="p" id="p3">{hd(3)}
<div class="ct"><span class="tg">DEZEMBRO DE CADA ANO · SALDO DE VAGAS</span>
<h1>Dezembro fechou vagas em todos os anos desde 2021. Em 2025, o fechamento foi o maior.</h1></div>
<div style="position:absolute;left:64px;top:540px">{anos()}</div>
<p class="sub" style="position:absolute;left:64px;top:1080px">Números revisados, já com as declarações que as empresas entregaram depois do prazo.</p>
<div class="ft"><span>Fonte: MTE, Novo Caged, com ajustes (via Banco Central).</span><span>Elaboração: Astat</span></div></div>""")
# 4 setores
P.append(f"""<div class="p" id="p4">{hd(4)}
<div class="ct"><span class="tg">DEZEMBRO DE 2025 · POR SETOR · 1ª DIVULGAÇÃO</span>
<h1>Os cinco setores fecharam vagas. O comércio fechou menos que serviços, indústria e construção.</h1></div>
<div style="position:absolute;left:64px;top:560px">{setores()}</div>
<p class="sub" style="position:absolute;left:64px;top:1080px">O fim de ano encerra contratos temporários. É quando muito dono decide quem fica em janeiro.</p>
<div class="ft"><span>Fonte: MTE, Novo Caged, sumário de dezembro de 2025.</span><span>Elaboração: Astat</span></div></div>""")
# 5 ache o seu estado
P.append(f"""<div class="p" id="p5">{hd(5)}
<div class="ct"><span class="tg">DEZ/2025 · % DAS VAGAS COM CARTEIRA · 1ª DIVULGAÇÃO</span>
<h1 style="font-size:52px">Ache o seu estado. Todos os 27 fecharam vagas, do mais ao menos.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:400px;display:grid;grid-template-columns:1fr 1fr;gap:44px">{estados()}</div>
<div class="ft"><span>Saldo de dezembro ÷ vagas com carteira em novembro.</span><span>Fonte: MTE, sumário dez/2025</span></div></div>""")
# 6 como medimos
P.append(f"""<div class="p" id="p6">{hd(6)}
<div class="ct"><span class="tg" style="background:{NV}">COMO MEDIMOS</span>
<div style="font-size:31px;line-height:1.45;margin-top:40px;max-width:930px">
<p><b>Saldo</b> é o número de contratações com carteira menos o de demissões no mês, do Novo Caged, do Ministério do Trabalho e Emprego.</p>
<p style="margin-top:24px"><b>Brasil, por mês e por ano:</b> série com ajustes, já com as declarações entregues depois do prazo, publicada pelo Banco Central (série 28763). O saldo é a diferença do total de vagas de um mês para o outro.</p>
<p style="margin-top:24px"><b>Setores e estados:</b> primeira divulgação, no sumário de dezembro de 2025. Por estado, saldo de dezembro dividido pelas vagas com carteira em novembro.</p>
<p style="margin-top:24px"><b>O que o dado não mostra:</b> o Caged conta só emprego com carteira. Informais e servidores ficam de fora.</p></div></div>
<div class="ft"><span>O mundo, contado em números.</span><span>astat.com.br</span></div></div>""")
open("/home/claude/caged/post.html", "w").write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(P)}</body></html>')
print("ok")
