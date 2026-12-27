# Família 7 — Pressupostos e Diagnóstico

## 7.1. Shapiro-Wilk (normalidade)

- **Porquê:** testar normalidade em amostras pequenas/moderadas.
- **Como:** W; reportar W, p.
- **Quando:** **3 ≤ n ≤ 5000** (correção da formulação anterior).
- **Cuidados:** em amostras grandes (n > 5000), o teste é excessivamente sensível; combinar **Q-Q plot**, assimetria e curtose. Em n < 3, não usar.
- **Onde:** verificação prévia de t/ANOVA/Pearson.
- **Conclusões:** p > α → não há evidência contra normalidade; p < α → normalidade rejeitada (usar não paramétrico ou Q-Q para avaliar gravidade).

## 7.2. Levene / Brown-Forsythe (homocedasticidade)

- **Porquê:** igualdade de variâncias entre grupos.
- **Como:** F de Levene (centrado na média) ou Brown-Forsythe (mediana, mais robusto).
- **Quando:** antes de t de Student/ANOVA.
- **Onde:** verificação prévia de testes paramétricos de comparação.
- **Conclusões:** p < α → usar Welch/Games-Howell.

## 7.3. Kolmogorov-Smirnov / Lilliefors

- **Porquê:** testar normalidade em amostras maiores.
- **Como:** KS padrão só quando μ e σ são conhecidos; na prática, quando estimados da amostra, usar **Kolmogorov-Smirnov com correção de Lilliefors** (`statsmodels.stats.diagnostic.lilliefors` / R `nortest::lillie.test`).
- **Quando:** alternativa em amostras grandes (n > 5000) ou quando se usa Lilliefors; até n ≈ 5000, Shapiro-Wilk é preferível como padrão.
- **Onde:** verificação de normalidade em amostras grandes.
- **Conclusões:** p < α → rejeitar normalidade.

## 7.4. Diagnósticos de regressão

- **Durbin-Watson:** autocorrelação de resíduos (valores ≈ 2 indicam independência).
- **VIF:** multicolinearidade (VIF > 5–10 problemático).
- **Cook's D:** observações influentes (D > 4/n ou 1).
