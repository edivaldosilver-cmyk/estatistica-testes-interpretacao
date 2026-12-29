# Família 1 — Comparação de Médias (2 Grupos)
# Family 1 — Comparison of Means (2 Groups)

## 1.1. Teste t de Student (independente)

- **Porquê:** comparar médias de 2 grupos independentes (H0: μ1 = μ2).
- **Como:** t = (x̄1 − x̄2) / √(s²p(1/n1 + 1/n2)), gl = n1 + n2 − 2. Reportar t, gl, p, IC95% da diferença de médias e d de Cohen.
- **Quando:** VD contínua, independência, normalidade por grupo (Shapiro), homocedasticidade (Levene não significativo).
- **Onde:** experimental vs controlo, género vs score.
- **Conclusões:** p < α → diferença significativa; d = 0,2/0,5/0,8 (pequeno/médio/grande); IC95% da diferença de médias.

## 1.2. Teste t de Welch (padrão recomendado)

- **Porquê:** controla erro tipo I quando variâncias são desiguais (Delacre et al., 2017).
- **Como:** t = (x̄1 − x̄2) / √(s1²/n1 + s2²/n2), gl aproximado Welch-Satterthwaite.
- **Quando:** normalidade OK e Levene significativo; recomendado por padrão em 2 grupos independentes sem certeza de homocedasticidade.
- **Onde:** populações com variabilidade heterogénea.
- **Conclusões:** mesma lógica do t de Student; reportar gl aproximado e IC95% da diferença.

## 1.3. Teste t emparelhado

- **Porquê:** comparar 2 medições no mesmo sujeito (H0: μ_dif = 0).
- **Como:** t = d̄ / (s_d / √n), gl = n − 1.
- **Tamanho de efeito:** distinguir **d_z** (DP das diferenças pareadas: d̄ / s_d) de **d_av** (DP combinado/pooled das duas medições).
- **Quando:** observações emparelhadas; normalidade das diferenças.
- **Onde:** pré/pós-teste, medidas repetidas.
- **Conclusões:** p < α → mudança significativa; reportar IC95% da diferença média pareada.

## 1.4. Mann-Whitney U

- **Porquê:** comparar distribuições de 2 grupos independentes sem normalidade.
- **Como:** U = min(U1, U2); reportar U, p, r = Z/√N e IC95% (ou diferença de medianas / Hodges-Lehmann).
- **Quando:** ordinal ou contínua não normal, amostras pequenas, outliers.
- **Onde:** escalas Likert/ordinais; dados com assimetria; amostras pequenas.
- **Conclusões:** p < α → distribuições diferem; r = 0,1/0,3/0,5 (pequeno/médio/grande).

## 1.5. Wilcoxon signed-rank

- **Porquê:** comparar 2 medições emparelhadas sem normalidade.
- **Como:** W ou T; reportar W, p, r = Z/√N.
- **Quando:** emparelhadas, ordinal ou contínua não normal, amostras pequenas.
- **Onde:** pré/pós com escala ordinal; medidas repetidas com outliers.
- **Conclusões:** p < α → mudança significativa na distribuição das diferenças.
