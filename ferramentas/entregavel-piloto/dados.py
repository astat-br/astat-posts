"""Loja exemplo (dados fictícios): vendas, lucro, projeção e teste.
Gera dados.json para o entregável do piloto."""
import json, numpy as np, pandas as pd

rng = np.random.default_rng(20261217)

TARIFA = 0.16          # tarifa do marketplace (fictícia)
FIXA = 6.00            # taxa fixa por venda abaixo de R$ 79
LIMITE_FIXA = 79.0
EMB = 3.00             # embalagem e etiqueta por pedido

# nome, preço, custo, frete pago pelo vendedor (0 = comprador paga), base/mês, tendência/mês, estoque
P = [
 ("Garrafa térmica 1 L",          89.90, 31, 21, 118, 0.020, 160),
 ("Kit potes herméticos 10 peças",119.90, 46, 24,  84, 0.012, 260),
 ("Escorredor de louça inox",     149.90, 89, 36,  41, 0.004, 120),
 ("Tábua de bambu",                59.90, 18,  0, 104, 0.006, 420),
 ("Jogo de facas 6 peças",         99.90, 41, 22,  66, 0.010, 210),
 ("Panela de pressão 4,5 L",      189.90, 98, 35,  38, 0.008,  95),
 ("Organizador de gaveta",         39.90, 12,  0,  92, 0.010, 380),
 ("Porta-temperos giratório",      74.90, 29,  0,  58, 0.015, 190),
 ("Lixeira inox 5 L",             129.90, 79, 32,  34, 0.002, 110),
 ("Kit 5 panos de prato",          29.90,  9,  0,  71, 0.005, 300),
 ("Suporte de panelas",            49.90, 17,  0,  47, 0.009, 170),
 ("Cesto de roupa",                89.90, 34, 38,  29, 0.003,  85),
]
cols = ["produto","preco","custo","frete","base","tend","estoque"]
df = pd.DataFrame(P, columns=cols)

meses = pd.period_range("2025-01", "2026-12", freq="M")
SAZ = {1:.85, 2:.88, 3:.95, 4:.97, 5:1.12, 6:.96, 7:.98, 8:1.0, 9:.97, 10:1.04, 11:1.62, 12:1.38}

def tarifa(preco):
    return preco*TARIFA + (FIXA if preco < LIMITE_FIXA else 0)

def sobra(r, frete=None):
    f = r.frete if frete is None else frete
    return r.preco - tarifa(r.preco) - f - r.custo - EMB

# vendas mensais
V = {}
for _, r in df.iterrows():
    y = []
    for i, m in enumerate(meses):
        mu = r.base * (1+r.tend)**i * SAZ[m.month]
        y.append(int(rng.poisson(mu * rng.lognormal(0, 0.06))))
    V[r.produto] = y
vend = pd.DataFrame(V, index=meses)

# 1. Lucro nos últimos 12 meses (2026)
u12 = vend.loc["2026-01":"2026-12"].sum()
lucro = []
for _, r in df.iterrows():
    q = int(u12[r.produto]); t = tarifa(r.preco)
    lucro.append(dict(produto=r.produto, preco=r.preco, qtd=q,
        receita=round(q*r.preco,2), tarifa=round(q*t,2), frete=round(q*r.frete,2),
        custo=round(q*(r.custo+EMB),2), sobra_un=round(sobra(r),2), sobra=round(q*sobra(r),2),
        por100=round(100*sobra(r)/r.preco,1),
        regua=dict(tarifa=round(t,2), frete=r.frete, custo=r.custo+EMB, sobra=round(sobra(r),2))))
lucro.sort(key=lambda d: -d["sobra"])

# 2. Projeção jan–mar/2027: índice sazonal da loja toda + tendência de cada produto
tot = vend.sum(axis=1)
idx = tot.groupby(tot.index.month).mean(); idx = idx/idx.mean()
proj = {}
fut = pd.period_range("2027-01", "2027-03", freq="M")
for _, r in df.iterrows():
    s = vend[r.produto].astype(float)
    des = s.values / idx.loc[s.index.month].values
    t = np.arange(len(des))
    b, a = np.polyfit(t[-12:], des[-12:], 1)
    res = des[-12:] - (a + b*t[-12:])
    sd = res.std(ddof=2)
    pts = []
    for h, m in enumerate(fut, start=1):
        c = (a + b*(len(des)-1+h)) * idx.loc[m.month]
        w = 1.2816 * sd * np.sqrt(1 + h/12) * idx.loc[m.month]   # faixa de 80%
        pts.append(dict(mes=str(m), centro=round(c,1), baixo=round(max(c-w,0),1), alto=round(c+w,1)))
    # fim do estoque: dia em que a venda acumulada passa do estoque
    def fim(col):
        acc = 0.0; d0 = pd.Timestamp("2027-01-01")
        for p in pts:
            m = pd.Period(p["mes"]); dias = m.days_in_month; dia = p[col]/dias
            for k in range(dias):
                acc += dia
                if acc >= r.estoque:
                    return (m.start_time + pd.Timedelta(days=k)).strftime("%Y-%m-%d")
        return None
    proj[r.produto] = dict(hist=[int(x) for x in s.values], pts=pts, estoque=int(r.estoque),
                           fim=fim("centro"), fim_cedo=fim("alto"), fim_tarde=fim("baixo"))

# 3. Teste: frete grátis nos 5 produtos abaixo de R$ 79, semanas alternadas
grupo = df[df.preco < LIMITE_FIXA].copy()
FRETE_TESTE = 8.5
dias = pd.date_range("2027-02-01", "2027-03-07")     # 5 semanas, seg a dom
sem = ((dias - dias[0]).days // 7) + 1
trat = np.isin(sem, [1, 3, 5]).astype(int)
dow = np.array([1.05,1.0,.98,.97,1.0,1.08,.92])
EFEITO = 0.24
base_dia = {r.produto: (r.base*(1+r.tend)**25*SAZ[2]/28) for _, r in grupo.iterrows()}
linhas = []
for i, d in enumerate(dias):
    for p, b in base_dia.items():
        mu = b * dow[d.dayofweek] * (1+EFEITO*trat[i]) * (1+0.004*i)
        linhas.append(dict(dia=d, sem=int(sem[i]), trat=int(trat[i]), produto=p, q=int(rng.poisson(mu))))
T = pd.DataFrame(linhas)
dia_tot = T.groupby(["dia","sem","trat"], as_index=False).q.sum()
dia_tot["dow"] = dia_tot.dia.dt.dayofweek
dia_tot["t"] = np.arange(len(dia_tot))
import statsmodels.formula.api as smf
mod = smf.poisson("q ~ trat + C(dow) + t", data=dia_tot).fit(disp=0, cov_type="HC1")
eff = mod.params["trat"]; lo, hi = mod.conf_int(alpha=0.10).loc["trat"]
pct = dict(efeito=round(100*(np.exp(eff)-1),1), baixo=round(100*(np.exp(lo)-1),1), alto=round(100*(np.exp(hi)-1),1))

# lucro por dia com e sem frete grátis (mix do grupo)
sob = {r.produto: sobra(r) for _, r in grupo.iterrows()}
sob_fg = {r.produto: sobra(r, FRETE_TESTE) for _, r in grupo.iterrows()}
T["lucro"] = [q*(sob_fg[p] if tr else sob[p]) for q, p, tr in zip(T.q, T.produto, T.trat)]
lday = T.groupby(["dia","trat"], as_index=False).agg(q=("q","sum"), lucro=("lucro","sum"))
ped_on, ped_off = lday[lday.trat==1].q.mean(), lday[lday.trat==0].q.mean()
luc_on, luc_off = lday[lday.trat==1].lucro.mean(), lday[lday.trat==0].lucro.mean()
lday["dow"]=lday.dia.dt.dayofweek; lday["t"]=np.arange(len(lday))
ml = smf.ols("lucro ~ trat + C(dow) + t", data=lday).fit(cov_type="HC1")
llo, lhi = ml.conf_int(alpha=0.10).loc["trat"]
luc_ci = dict(dif_dia=round(float(ml.params["trat"]),2), baixo=round(float(llo),2), alto=round(float(lhi),2))
semanas = [dict(sem=int(s), trat=int(g.trat.iloc[0]), pedidos=int(g.q.sum()), lucro=round(float(g.lucro.sum()),2))
           for s, g in T.groupby("sem")]
teste = dict(produtos=list(grupo.produto), frete=FRETE_TESTE, pct=pct,
             ped_dia_on=round(ped_on,1), ped_dia_off=round(ped_off,1),
             lucro_dia_on=round(luc_on,2), lucro_dia_off=round(luc_off,2),
             lucro_mes_dif=round((luc_on-luc_off)*30,2), luc_ci=luc_ci, semanas=semanas,
             diario=[dict(dia=str(d.date()), trat=int(tr), q=int(q)) for d, tr, q in zip(dia_tot.dia, dia_tot.trat, dia_tot.q)])

out = dict(loja="Loja Exemplo", periodo="jan a dez de 2026", meses=[str(m) for m in meses],
           tarifa=TARIFA, fixa=FIXA, emb=EMB, lucro=lucro, proj=proj, teste=teste,
           total12=dict(receita=round(sum(d["receita"] for d in lucro),2), sobra=round(sum(d["sobra"] for d in lucro),2),
                        pedidos=int(sum(d["qtd"] for d in lucro))),
           saz=[round(float(idx.loc[m]),3) for m in range(1,13)])
json.dump(out, open("./dados.json","w"), ensure_ascii=False, indent=1)
print(json.dumps(dict(total=out["total12"], teste=dict(pct=pct, ped=(teste["ped_dia_off"],teste["ped_dia_on"]),
      lucro=(teste["lucro_dia_off"],teste["lucro_dia_on"]), mes=teste["lucro_mes_dif"], ci=luc_ci)), ensure_ascii=False))
for d in lucro: print(f'{d["produto"]:32s} q={d["qtd"]:5d} un={d["sobra_un"]:7.2f} tot={d["sobra"]:10.2f} por100={d["por100"]}')
for p,v in proj.items(): print(f'{p:32s} est={v["estoque"]:4d} fim={v["fim"]} [{v["fim_cedo"]},{v["fim_tarde"]}] jan={v["pts"][0]}')
