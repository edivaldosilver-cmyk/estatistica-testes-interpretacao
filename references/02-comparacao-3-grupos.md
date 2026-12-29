# Família 2 — Comparação de Médias (3+ Grupos)
# Family 2 — Comparison of Means (3+ Groups)

## 2.1. ANOVA one-way

- **Porquê:** testar se médias de 3+ grupos independentes diferem (H0: μ1 = ... = μk).
- **Como:** F = MS_entre / MS_dentro; gl = (k−1, N−k); reportar F, gl, p, η² e **ω²** (preferir ω² por ser menos enviesado que η²). Pós-testes: Tukey HSD (homocedástico) ou Games-Howell (heterocedástico).
- **Quando:** VD contínua, 3+ grupos independentes, normalidade por grupo, homocedasticidade.
- **Onde:** comparação de 3+ escolas, níveis de ensino ou condições experimentais.
- **Conclusões:** F significativo → pelo menos um grupo difere; η²/ω² = 0,01/0,06/0,14 (pequeno/médio/grande).

## 2.2. ANOVA de Welch + Games-Howell

- **Porquê:** ANOVA robusta sob variâncias desiguais.
- **Como:** F de Welch com gl aproximados; pós-testes Games-Howell; reportar IC95% das diferenças.
- **Quando:** normalidade OK, Levene significativo.
- **Onde:** grupos com variabilidade heterogénea.
- **Conclusões:** F significativo → pelo menos um grupo difere.

## 2.3. Kruskal-Wallis

- **Porquê:** comparar distribuições de 3+ grupos independentes sem normalidade.
- **Como:** H (ou χ²), gl = k−1; reportar H, gl, p, ε²; pós-testes Dunn com correção (Holm/Bonferroni).
- **Quando:** ordinal ou contínua não normal; amostras pequenas.
- **Onde:** Likert por 3+ categorias; dados com outliers.
- **Conclusões:** H significativo → pelo menos um grupo difere; ε² = 0,01/0,06/0,14.

## 2.4. ANOVA de medidas repetidas

- **Porquê:** comparar 3+ medições no mesmo sujeito.
- **Como:** F com teste de esfericidade de **Mauchly**. Se esfericidade violada: correção **Greenhouse-Geisser (GG)**; se ε < 0,75 usar GG; se ε ≥ 0,75 usar **Huynh-Feldt (HF)**. Reportar F, gl corrigidos, p, η²p e pós-testes ajustados.
- **Quando:** emparelhadas, 3+ momentos, normalidade das diferenças e esfericidade.
- **Onde:** pré/meio/pós; follow-up a 3, 6 e 12 meses.
- **Conclusões:** F significativo → pelo menos um momento difere.

## 2.5. Friedman

- **Porquê:** alternativa não paramétrica à ANOVA de medidas repetidas.
- **Como:** χ²F, gl = k−1; reportar χ²F, gl, p e **W de Kendall** (limiares 0,1 pequeno / 0,3 médio / 0,5 grande). Pós-testes: Wilcoxon pareado com correção (Holm/Bonferroni).
- **Quando:** ordinal ou contínua não normal; 3+ medições emparelhadas.
- **Onde:** Likert em 3+ momentos; rankings por 3+ avaliadores.
- **Conclusões:** χ²F significativo → distribuições diferem entre momentos.

## 2.6. Extensões (ANCOVA / Fatorial)

- **ANCOVA:** controlar covariáveis contínuas; verificar homogeneidade das inclinações de regressão e linearidade.
- **ANOVA fatorial:** testar efeitos principais e interação; em interação significativa, interpretar efeitos simples e reportar η²p/ω²p.
