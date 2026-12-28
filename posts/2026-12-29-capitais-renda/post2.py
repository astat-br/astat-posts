"""Post de ter 29/12: Onde mora o seu cliente? 10 maiores capitais, renda típica (Censo 2022)."""
import json
C = [c for c in json.load(open("/home/claude/bairro/caps.json")) if c["nome"] not in ("Porto Alegre", "Belém")]
assert len(C) == 10
for c in C:
    c["base"] = c["dom_set"] - c["sem"]
    c["n5"] = c["base"] * c["mais5"] / 100
NV, OR, PT, INK, MUT, SOFT, GR = "#14245E", "#F2551D", "#005F73", "#141414", "#5E6372", "#ECEFF5", "#C9CFDD"
def br(x, d=0):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
LOGO = lambda c: f'<span class="lg" style="color:{c}"><svg width="54" height="32" viewBox="316 348 346 204"><path d="M333.66,535.41l92.92-92.92c3.23-3.23,8.48-3.23,11.71,0l64.62,64.62c3.23,3.23,8.48,3.23,11.71,0l97.41-97.41" fill="none" stroke="{c}" stroke-width="31" stroke-linejoin="round"/><rect x="626.43" y="366.8" width="32.49" height="32.49" fill="{c}"/></svg>ASTAT</span>'
N = 6
def hd(n): return f'<div class="hd">{LOGO(INK)}<span class="pp">CIDADES · {n} / {N}</span></div>'
FT = '<div class="ft"><span>Fonte: IBGE, Censo 2022. Valores de 2022.</span><span>Elaboração: Astat</span></div>'
nb = lambda s: s.replace("R$ ", "R$&nbsp;")

# posição com empate
def posicoes(lst, key):
    out, last, pos = [], None, 0
    for i, c in enumerate(lst, 1):
        v = key(c)
        if v != last: pos, last = i, v
        out.append((pos, c))
    return out

rk = posicoes(sorted(C, key=lambda c: -c["med"]), lambda c: c["med"])
def ranking():
    o = []
    for pos, c in rk:
        w = 470 * c["med"] / 3000
        col = OR if pos == 1 else NV
        o.append(f'<div class="rk"><span class="po">{pos}º</span><span class="nm">{c["nome"]}</span>'
                 f'<span class="bar"><i style="width:{w:.0f}px;background:{col}"></i></span><span class="v">R$&nbsp;{br(c["med"])}</span></div>')
    return "".join(o)

a5 = sorted(C, key=lambda c: -c["mais5"])
def alta_pct():
    o = []
    for c in a5:
        w = 470 * c["mais5"] / 23
        col = OR if c["nome"] == "Brasília" else PT
        o.append(f'<div class="rk"><span class="nm" style="width:270px">{c["nome"]}</span>'
                 f'<span class="bar"><i style="width:{w:.0f}px;background:{col}"></i></span><span class="v">{br(c["mais5"])} em 100</span></div>')
    return "".join(o)

n5 = sorted(C, key=lambda c: -c["n5"])
def alta_num():
    o = []
    for c in n5:
        w = 470 * c["n5"] / n5[0]["n5"]
        col = OR if c["nome"] == "São Paulo" else PT
        o.append(f'<div class="rk"><span class="nm" style="width:270px">{c["nome"]}</span>'
                 f'<span class="bar"><i style="width:{w:.0f}px;background:{col}"></i></span><span class="v">{br(c["n5"]/1000)}&nbsp;mil</span></div>')
    return "".join(o)

def tabela():
    o = []
    for pos, c in rk:
        segs = [(c["ate2"], "#C9CFDD"), (c["d25"], "#7F93C9"), (c["mais5"], NV)]
        bar = "".join(f'<i style="width:{p:.1f}%;background:{col}"></i>' for p, col in segs)
        o.append(f'<div class="tb"><span class="nm">{c["nome"]}</span><span class="v">R$&nbsp;{br(c["med"])}</span>'
                 f'<span class="sb">{bar}</span><span class="n">{br(c["ate2"])}</span><span class="n">{br(c["d25"])}</span><span class="n">{br(c["mais5"])}</span></div>')
    return "".join(o)

css = f"""
@font-face{{font-family:SG;src:url(file:///root/.fonts/SchibstedGrotesk.ttf);font-weight:400 900}}
@font-face{{font-family:SM;src:url(file:///root/.fonts/SpaceMono-Bold.ttf);font-weight:700}}
@font-face{{font-family:SM;src:url(file:///root/.fonts/SpaceMono-Regular.ttf);font-weight:400}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#333}}
.p{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:SG;color:{INK};background:#fff;margin-bottom:20px}}
.hd{{position:absolute;left:64px;right:64px;top:56px;display:flex;justify-content:space-between;align-items:center}}
.lg{{display:flex;align-items:center;gap:16px;font:700 24px SM;letter-spacing:.18em}}
.pp{{font:700 20px SM;letter-spacing:.18em;padding:10px 20px;border-radius:30px;background:{OR};color:#fff}}
.tg{{display:inline-block;font:700 19px SM;letter-spacing:.14em;background:{INK};color:#fff;padding:10px 18px;border-radius:30px}}
.ft{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font:400 18px SM;color:{MUT}}}
.ct{{position:absolute;left:64px;right:64px;top:132px}}
h1{{font-weight:800;letter-spacing:-.04em;line-height:1.02;font-size:60px;margin-top:22px}}
.sub{{font-size:28px;line-height:1.38;color:#33384A;max-width:930px}}
.rk{{display:flex;align-items:center;height:68px;border-bottom:2px solid {SOFT};gap:14px}}
.rk .po{{font:700 22px SM;width:56px;flex:none;color:{MUT}}} .rk .nm{{font-size:29px;font-weight:600;width:250px;flex:none;white-space:nowrap}}
.rk .bar{{flex:1;min-width:0}} .rk .bar i{{display:block;height:34px;border-radius:4px}} .rk .v{{font-weight:800;font-size:30px;letter-spacing:-.02em;white-space:nowrap;text-align:right;min-width:150px}}
.tb{{display:grid;grid-template-columns:240px 140px 1fr 70px 70px 70px;align-items:center;height:70px;border-bottom:2px solid {SOFT};gap:12px}}
.tb .nm{{font-size:25px;font-weight:600;white-space:nowrap}} .tb .v{{font-weight:800;font-size:24px}}
.tb .sb{{display:flex;height:28px;border-radius:4px;overflow:hidden}} .tb .sb i{{display:block;height:100%}}
.tb .n{{font:700 19px SM;text-align:right}}
.k{{font:700 17px SM;letter-spacing:.06em;color:{MUT}}}
.lgd{{display:flex;gap:26px;font:700 18px SM;color:#33384A}} .lgd i{{display:inline-block;width:20px;height:20px;border-radius:3px;vertical-align:-3px;margin-right:8px}}
"""
bsb = next(c for c in C if c["nome"] == "Brasília"); sp = next(c for c in C if c["nome"] == "São Paulo")
rj = next(c for c in C if c["nome"] == "Rio de Janeiro")
assert sp["n5"] > bsb["n5"] + rj["n5"]
P = []
P.append(f"""<div class="p" id="p1">{hd(1)}
<div class="ct" style="top:200px"><span class="tg">10 MAIORES CAPITAIS · CENSO 2022</span>
<div style="font-weight:800;font-size:250px;letter-spacing:-.06em;line-height:.9;color:{OR};margin-top:60px">R$ 3.000</div>
<div style="font-weight:800;font-size:68px;letter-spacing:-.04em;line-height:1.02;margin-top:46px;max-width:940px">Brasília e Curitiba têm a maior renda típica entre as 10 maiores capitais.</div>
<p class="sub" style="margin-top:32px">Renda típica: metade de quem sustenta a casa ganha menos que isso, metade ganha mais.</p></div>
<div class="ft"><span>Fonte: IBGE, Censo 2022. Valores de 2022.</span><span style="font-weight:700;color:{INK}">ONDE MORA O SEU CLIENTE? →</span></div></div>""")
P.append(f"""<div class="p" id="p2">{hd(2)}
<div class="ct"><span class="tg">RENDA TÍPICA DE QUEM SUSTENTA A CASA · 2022</span>
<h1>Nas 10 maiores capitais, a renda típica vai de R$&nbsp;1.224 a R$&nbsp;3.000.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:440px">{ranking()}</div>
<p class="sub" style="position:absolute;left:64px;top:1150px;font-size:24px">Capitais com o mesmo valor dividem a posição. Salário mínimo em 2022: R$&nbsp;1.212.</p>
{FT}</div>""")
P.append(f"""<div class="p" id="p3">{hd(3)}
<div class="ct"><span class="tg">CASAS EM VIZINHANÇAS DE RENDA ALTA</span>
<h1>Em Brasília, 23 de cada 100 casas ficam em vizinhanças de renda alta. É a 1ª.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:440px">{alta_pct()}</div>
<p class="sub" style="position:absolute;left:64px;top:1150px;font-size:24px">Renda alta: vizinhança onde a renda típica passa de 5 salários mínimos (R$&nbsp;6.060 em 2022).</p>
{FT}</div>""")
P.append(f"""<div class="p" id="p4">{hd(4)}
<div class="ct"><span class="tg">NÚMERO DE CASAS EM VIZINHANÇAS DE RENDA ALTA</span>
<h1>Em número de casas, São Paulo é a 1ª: {br(sp['n5']/1000)} mil. Mais que Rio e Brasília somados.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:440px">{alta_num()}</div>
<p class="sub" style="position:absolute;left:64px;top:1150px;font-size:24px">Para quem vende, a parte mostra o perfil da cidade. O número de casas mostra o tamanho do mercado.</p>
{FT}</div>""")
P.append(f"""<div class="p" id="p5">{hd(5)}
<div class="ct"><span class="tg">CASAS POR TIPO DE VIZINHANÇA · EM %</span>
<h1 style="font-size:52px">Ache a sua capital.</h1>
<div class="lgd" style="margin-top:26px"><span><i style="background:#C9CFDD"></i>ATÉ 2 SM</span><span><i style="background:#7F93C9"></i>2 A 5 SM</span><span><i style="background:{NV}"></i>MAIS DE 5 SM</span></div></div>
<div style="position:absolute;left:64px;right:64px;top:400px">
<div class="k" style="display:grid;grid-template-columns:240px 140px 1fr 70px 70px 70px;gap:12px;margin-bottom:8px"><span>CAPITAL</span><span>RENDA TÍPICA</span><span></span><span style="text-align:right">ATÉ 2</span><span style="text-align:right">2 A 5</span><span style="text-align:right">+ DE 5</span></div>
{tabela()}</div>
<p class="sub" style="position:absolute;left:64px;top:1150px;font-size:24px">SM: salário mínimo de 2022 (R$&nbsp;1.212). Vizinhança classificada pela renda típica de quem mora nela.</p>
<div class="ft"><span>Fonte: IBGE, Censo 2022.</span><span>Elaboração: Astat</span></div></div>""")
P.append(f"""<div class="p" id="p6">{hd(6)}
<div class="ct"><span class="tg" style="background:{NV}">COMO MEDIMOS</span>
<div style="font-size:28px;line-height:1.43;margin-top:38px;max-width:940px">
<p><b>O dado.</b> Censo 2022, do IBGE: renda de quem o morador aponta como responsável pela casa. Contamos só quem tem renda.</p>
<p style="margin-top:20px"><b>Renda típica.</b> É a mediana: metade ganha menos que esse valor, metade ganha mais. Vem pronta do IBGE para cada cidade e cada vizinhança.</p>
<p style="margin-top:20px"><b>Vizinhança.</b> É o setor censitário, o pedaço de bairro que um recenseador visita. Nessas capitais, tem em média 180 casas. Classificamos cada um pela renda típica e somamos as casas.</p>
<p style="margin-top:20px"><b>As 10 maiores capitais</b> pela população do Censo 2022.</p>
<p style="margin-top:20px"><b>Limites.</b> Renda de julho de 2022, sem correção pela inflação. É a renda de uma pessoa, não da família. Muitos valores são redondos porque as pessoas declaram a renda arredondada.</p></div></div>
<div class="ft"><span>O mundo, contado em números.</span><span>astat.com.br</span></div></div>""")
open("/home/claude/bairro/post2.html", "w").write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(P)}</body></html>')
print("ok")
