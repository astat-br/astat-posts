# Indicador Nº 002 · aluguel comercial (FipeZAP Comercial)

Baixado em 21/12/2026 de https://downloads.fipe.org.br/indices/fipezap/fipezap-serieshistoricas.xlsx
(arquivo oficial da Fipe, abas das cidades, colunas "Imóveis comerciais").

## Arquivos
- fipezap_comercial_serie.csv: série mensal por cidade. Venda e locação comercial: número-índice, variação no mês, variação em 12 meses, preço médio (R$/m²) e rentabilidade do aluguel (% ao mês). Variações em fração (0,085 = 8,5%).
- aluguel_comercial_resumo_2026-10.csv: outubro de 2026, a última referência do comercial. Aluguel em R$/m² por mês, variação em 12 meses e em 5 anos (out/2021 a out/2026, pelo número-índice), aluguel de uma sala de 50 m² (conta Astat: preço × 50), rentabilidade ao ano e preço de venda em R$/m².

## Cobertura
10 cidades e a média ponderada nacional (Índice FipeZAP): São Paulo, Rio de Janeiro, Salvador, Florianópolis, Campinas, Niterói, Brasília, Curitiba, Belo Horizonte e Porto Alegre.
São Paulo e Rio desde 2012; Belo Horizonte desde dez/2013; Porto Alegre desde dez/2015; as outras desde jan/2018.

## Limites (vão no "Como medimos")
- Mede salas e conjuntos comerciais de até 200 m², não loja de rua nem galpão.
- São preços de anúncios de novos aluguéis na internet (ZAP), não contratos fechados nem reajustes de contratos em vigor.
- Os preços mensais são médias móveis de 3 meses.
- Só 10 cidades: para as outras capitais e municípios não há aluguel comercial nessa fonte.

## Tarifa de energia comercial (ANEEL), arquivo tarifa_energia_comercial_b3_2026-12.csv

- Fonte: ANEEL, dados abertos, tarifas homologadas das distribuidoras (baixado em 28/12/2026).
- Recorte: subgrupo B3 (baixa tensão, comercial, serviços e outras), modalidade convencional, tarifa de aplicação, vigente em 28/12/2026.
- Tarifa = TUSD + TE, em R$ por kWh.
- Distribuidora de cada capital atribuída pela área de concessão.
- Limites: sem ICMS, PIS/Cofins e bandeira tarifária. A conta que a loja paga é maior; o ICMS muda por estado.

## Salário de admissão no comércio, arquivo salario_admissao_comercio_ago-out2026.csv

- Fonte: Ministério do Trabalho e Emprego, microdados do Novo Caged (CAGEDMOV), agosto, setembro e outubro de 2026.
- Recorte: admissões (saldo = +1) na seção G da CNAE (comércio), no município da capital, jornada de 40 a 44 horas, sem trabalho intermitente e sem aprendiz, salário entre 0,3 e 150 salários mínimos (R$ 1.621).
- Mediana e média do salário contratual de admissão, em R$ correntes.
- Limites: é o salário de quem foi contratado, não o de quem já trabalha; sem encargos (INSS patronal, FGTS, 13º, férias). Os arquivos de declarações fora do prazo e de exclusões (CAGEDFOR, CAGEDEXC) não foram somados.
