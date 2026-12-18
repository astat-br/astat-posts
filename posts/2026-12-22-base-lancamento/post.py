"""Post de ter 22/12, 19h: lançamento da Base de dados Astat. Páginas 1, 3, 4 e 5 (a 2 é o vídeo)."""
NV, YL, RD, BL, PT, GR, INK, OR, CE, WN = "#14245E", "#F9B21B", "#C0272D", "#1C3AA9", "#005F73", "#0B4D35", "#141414", "#F2551D", "#A9D3F0", "#6E1A24"
LOGO = lambda c: f'<span class="lg" style="color:{c}"><svg width="54" height="32" viewBox="316 348 346 204"><path d="M333.66,535.41l92.92-92.92c3.23-3.23,8.48-3.23,11.71,0l64.62,64.62c3.23,3.23,8.48,3.23,11.71,0l97.41-97.41" fill="none" stroke="{c}" stroke-width="31" stroke-linejoin="round"/><rect x="626.43" y="366.8" width="32.49" height="32.49" fill="{c}"/></svg>ASTAT</span>'
hd = lambda n, c=INK, pb=YL, pc=INK: f'<div class="hd">{LOGO(c)}<span class="pp" style="background:{pb};color:{pc}">BASE DE DADOS · {n} / 5</span></div>'
TEMAS = [("Contas públicas", 13, RD), ("Economia e PIB", 12, BL), ("Empresas e trabalho", 9, OR), ("População", 8, NV), ("Comércio e serviços", 6, YL), ("Estudos Astat", 4, WN), ("Assistência social", 3, CE), ("Educação", None, "#9AA1B2")]
# estabelecimentos por mil habitantes, 2024 (dados.astat.com.br, indicador estab_mil)
UF = [("São Paulo",85.5),("Santa Catarina",81.2),("Paraná",75.2),("Distrito Federal",72.6),("Rio Grande do Sul",69.5),("Mato Grosso",63.5),("Goiás",57.0),("Mato Grosso do Sul",54.4),("Minas Gerais",53.6),("Espírito Santo",53.1),("Tocantins",48.9),("Rio de Janeiro",46.8),("Rondônia",43.1),("Rio Grande do Norte",36.7),("Bahia",35.2),("Piauí",34.3),("Ceará",33.6),("Amapá",32.8),("Paraíba",32.8),("Sergipe",30.7),("Pernambuco",30.6),("Acre",29.9),("Roraima",28.7),("Alagoas",28.1),("Amazonas",27.7),("Maranhão",26.7),("Pará",24.9)]
br = lambda x, d=1: f"{x:.{d}f}".replace(".", ",")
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
.sub{{font-size:30px;line-height:1.35;margin-top:26px;max-width:900px}}
.tm{{display:flex;align-items:center;gap:22px;height:86px;border-top:2px solid #E3E6EE;font-size:38px;font-weight:700;letter-spacing:-.02em}}
.tm i{{width:22px;height:22px;border-radius:50%;flex:none}} .tm b{{margin-left:auto;font:700 40px SM}}
.st{{display:flex;align-items:center;gap:10px;height:46px;font-size:21px;white-space:nowrap}} .st .po{{font:700 18px SM;width:46px;color:#5E6372}} .st .nm{{flex:1;font-weight:600}}
.st .sb{{width:110px;height:14px}} .st .sb i{{display:block;height:14px;background:{BL};border-radius:3px}} .st .pc{{font:700 19px SM;width:64px;text-align:right}}
"""
P = []
P.append(f"""<div class="p" id="p1" style="background:{YL};color:{NV}">{hd(1, NV, NV, YL)}
<div class="ct" style="top:170px"><span class="tg" style="background:{NV}">LANÇAMENTO · 22/12</span>
<div style="font-weight:900;font-size:430px;letter-spacing:-.07em;line-height:.85;margin-top:40px;margin-left:-12px">55</div>
<h1 style="font-size:92px;margin-top:10px">indicadores abertos, do Brasil ao seu município.</h1>
<p class="sub" style="color:{INK}">A Base de dados Astat está no ar: 27 estados e 5.570 municípios, com fonte, série histórica e download livre.</p></div>
<div class="ft" style="color:{NV}"><span>dados.astat.com.br</span><span style="font-weight:700">LINK NA BIO →</span></div></div>""")
temas = "".join(f'<div class="tm"><i style="background:{c}"></i>{n}<b>{"em breve" if q is None else q}</b></div>' for n, q, c in TEMAS)
P.append(f"""<div class="p" id="p3">{hd(3)}
<div class="ct"><span class="tg">O QUE TEM DENTRO</span>
<h1>Do tamanho da população às contas da prefeitura.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:430px;font-size:22px">{temas}</div>
<p class="sub" style="position:absolute;left:64px;top:1150px;font-size:26px;color:#33384A">Indicadores por tema. Os marcados como conta Astat são cálculos nossos, com o método aberto.</p>
<div class="ft"><span>Fonte: dados.astat.com.br, dezembro de 2026.</span><span>Elaboração: Astat</span></div></div>""")
cols = [UF[:14], UF[14:]]
def col(c, off):
    return "".join(f'<div class="st"><span class="po">{off+k+1}º</span><span class="nm">{n}</span><span class="sb"><i style="width:{110*v/85.5:.0f}px"></i></span><span class="pc">{br(v)}</span></div>' for k, (n, v) in enumerate(c))
P.append(f"""<div class="p" id="p4">{hd(4)}
<div class="ct"><span class="tg">ESTABELECIMENTOS POR MIL MORADORES · 2024</span>
<h1 style="font-size:52px">Ache o seu estado. Um exemplo do que a Base calcula: quantos negócios há para cada mil moradores.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:440px;display:grid;grid-template-columns:1fr 1fr;gap:44px"><div>{col(cols[0],0)}</div><div>{col(cols[1],14)}</div></div>
<div class="ft"><span>Conta Astat: unidades locais (CEMPRE) ÷ população estimada (IBGE).</span><span>Elaboração: Astat</span></div></div>""")
P.append(f"""<div class="p" id="p5" style="background:{NV};color:#fff">{hd(5, '#fff', YL, INK)}
<div class="ct"><span class="tg" style="background:#fff;color:{NV}">COMO MEDIMOS</span>
<div style="font-size:31px;line-height:1.45;margin-top:40px;max-width:930px">
<p><b>Fonte em cada número:</b> cada indicador traz o órgão e a tabela de origem, como a tabela do IBGE no SIDRA.</p>
<p style="margin-top:24px"><b>Contas Astat:</b> quando o número é um cálculo nosso, ele leva o selo e a conta aparece na página.</p>
<p style="margin-top:24px"><b>Uso livre:</b> licença CC BY 4.0. Pode usar, inclusive em trabalho pago, citando “Astat, Base de dados Astat”.</p>
<p style="margin-top:24px"><b>Próximos:</b> empresas abertas e fechadas, da Receita Federal, em janeiro de 2027. Educação vem em seguida.</p></div></div>
<div class="ft" style="color:#C9D0E6"><span>O mundo, contado em números.</span><span>dados.astat.com.br</span></div></div>""")
open("/home/claude/base/post.html", "w").write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(P)}</body></html>')
print("ok")
