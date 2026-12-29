# Família 4 — Correlação
# Family 4 — Correlation

## 4.1. Pearson r

- **Porquê:** associação linear entre 2 variáveis contínuas (H0: ρ = 0).
- **Como:** r = Σ(x−x̄)(y−ȳ) / √(Σ(x−x̄)² Σ(y−ȳ)²); reportar r, p, IC95% (Fisher z ou bootstrap) e r².
- **Quando:** contínuas, relação linear (scatterplot), normalidade bivariada.
- **Onde:** idade vs score; horas de estudo vs nota; rendimento vs desempenho.
- **Conclusões:** r = 0,1/0,3/0,5; r² = variância explicada; associação, não causalidade.

## 4.2. Spearman ρ

- **Porquê:** associação monotónica em ordinais ou contínuas não normais.
- **Como:** a fórmula abreviada ρ = 1 − 6Σd²/(n(n²−1)) **só é válida sem empates**. Com empates (típico em Likert), calcular **Pearson sobre os postos (ranks)** — comportamento padrão de R/SciPy.
- **Quando:** ordinal; contínua com assimetria/outliers; relação não linear mas monotónica.
- **Onde:** Likert vs Likert; rankings; dados com outliers.
- **Conclusões:** mesma magnitude de referência do Pearson.

## 4.3. Kendall τ

- **Porquê:** alternativa robusta a Spearman para amostras pequenas e muitos empates.
- **Como:** usar **τ_b** (tau-b) para empates:
  τ_b = (C − D) / √((n0 − n1)(n0 − n2)),
  onde n0 = n(n−1)/2 e n1, n2 corrigem empates em X e Y.
- **Quando:** amostras pequenas; muitos valores empatados; ordinal.
- **Onde:** rankings com empates; amostras reduzidas.
- **Conclusões:** magnitude ligeiramente inferior ao Spearman; mais conservador.
