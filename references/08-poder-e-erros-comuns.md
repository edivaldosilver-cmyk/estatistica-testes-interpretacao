# Referência 8 — Poder Estatístico, Tamanho de Amostra e Erros Comuns
# Reference 8 — Statistical Power, Sample Size and Common Errors

> Tópicos transversais às 7 famílias de testes (não é um 8.º grupo de testes).

## 8.1. Poder estatístico e tamanho de amostra

- **Porquê:** um teste sem poder (1 − β) adequado tem baixa probabilidade de detetar um efeito real e um *p* > α não permite concluir ausência de efeito; o cálculo prévio justifica o *n* e previne interpretações abusivas de resultados não significativos.
- **Como:**
  - Fixar antes da recolha: teste e hipótese (bicaudal/unilateral), α (0,05 por padrão), poder mínimo (1 − β ≥ 0,80), tamanho de efeito esperado e respetiva fonte (literatura, meta-análise ou estudo-piloto), rácio de alocação e taxa de perdas/omissos prevista.
  - **2 médias independentes** (aproximação normal): n por grupo = 2(z₁₋α/₂ + z₁₋β)² / d². Exemplo: d = 0,50, α = 0,05, poder 0,80 → 2(1,960 + 0,842)²/0,25 ≈ 62,8 → 63 por grupo (com t exato, G*Power/`pwr` ≈ 64 por grupo). Com 15% de perdas: n a recrutar por grupo = ⌈63/0,85⌉ = 75.
  - **2 proporções** (aproximação normal): n por grupo = [z₁₋α/₂√(2p̄(1 − p̄)) + z₁₋β√(p₁(1 − p₁) + p₂(1 − p₂))]² / (p₁ − p₂)², com p̄ = (p₁ + p₂)/2.
  - **Correlação** (transformação de Fisher): n = 3 + [(z₁₋α/₂ + z₁₋β) / atanh(r)]². Exemplo: r = 0,30, α = 0,05, poder 0,80 → atanh(0,30) = 0,3095 → n ≈ 3 + (2,8016/0,3095)² ≈ 85.
  - **ANOVA:** f = √(η²/(1 − η²)); referências de Cohen: f = 0,10 (pequeno), 0,25 (médio), 0,40 (grande). Usar `pwr::pwr.anova.test(k, n, f, sig.level, power)` ou G*Power (ANOVA fixed effects).
  - **Categóricas:** w = √(χ²/(n·min(r − 1, c − 1))) (em 2×2, w = |φ| = V de Cramér); `pwr::pwr.chisq.test(w, df, N, sig.level)` ou G*Power (χ² tests).
  - **Regressão logística:** mínimo de 10 eventos por variável preditora (EPV ≥ 10); reportar número de eventos e de preditores. Para modelos de sobrevivência ou contagens, usar ferramentas específicas (ex.: `powerSurvEpi`, G*Power).
  - **Ferramentas:** G*Power; R `pwr` (`pwr.t.test`, `pwr.2p.test`, `pwr.r.test`, `pwr.anova.test`, `pwr.chisq.test`); Python `statsmodels.stats.power` (`TTestIndPower`, `NormalIndPower`, `FTestAnovaPower`, `GofChisquarePower`) e `pingouin` (`power_ttest`, `power_corr`).

    ```python
    from statsmodels.stats.power import TTestIndPower
    n = TTestIndPower().solve_power(effect_size=0.5, alpha=0.05, power=0.80, ratio=1, alternative="two-sided")
    ```

    ```r
    pwr::pwr.t.test(d = 0.5, sig.level = 0.05, power = 0.80, type = "two.sample")
    ```

  - **Reportar sempre:** teste e hipótese (bicaudal/unilateral), α, poder, tamanho de efeito esperado e fonte, n por grupo, n total, perdas previstas, n a recrutar e software/versão.
- **Quando:** no planeamento de qualquer estudo inferencial (observacional ou experimental), em protocolos, em pedidos de financiamento/comité de ética e ao avaliar a adequação de um estudo publicado.
- **Onde:** cálculo amostral para ensaios, estudos transversais, inquéritos, estudos de validação de escalas e revisões de literatura.
- **Conclusões:** o estudo é ou não adequadamente dimensionado para o efeito de interesse; se o poder for insuficiente, o resultado não significativo é inconclusivo, não evidência de ausência de efeito.

## 8.2. Erros comuns a evitar

- **Porquê:** a maioria dos erros de interpretação estatística resulta de ignorar pressupostos, reportar apenas o *p* ou escolher o teste após ver os dados; uma checklist explícita reduz esse risco.
- **Como:**
  - **p-hacking / HARKing:** escolher o teste depois de ver o *p*, testar múltiplos desfechos/subgrupos sem correção, parar a recolha quando *p* < 0,05 ou escrever hipóteses após os resultados. Pré-registar o plano e reportar todos os testes.
  - **Shapiro-Wilk como veredicto absoluto:** em n > 5000 o teste é excessivamente sensível; combinar com Q-Q plot, assimetria e curtose. Em n < 3 não usar.
  - **Reportar *p* sem efeito nem IC:** a regra 2 exige estatística, gl (quando aplicável), *p*, IC95% do efeito/estimativa e tamanho de efeito.
  - **Falar de "tendência para a significância"** quando *p* ≥ α ou equiparar "significativo" a "importante": distinguir significância estatística de relevância prática.
  - **"Não significativo = sem efeito":** com poder baixo, *p* > α é apenas ausência de evidência suficiente contra H0.
  - **Confundir correlação com causalidade** em estudos transversais; declarar "associação, não causalidade".
  - **Múltiplas comparações:** omitir correção de Holm/Bonferroni (FWER) ou de Benjamini-Hochberg (FDR), ou aplicar post-hoc sem ajuste; declarar o método.
  - **Empates em Spearman/Kendall:** usar a fórmula abreviada ρ = 1 − 6Σd²/(n(n² − 1)) com empates produz valores errados; calcular Pearson sobre os postos e usar τ_b.
  - **Dados ordinais com Pearson/Student** ou variâncias desiguais com Student em vez de Welch.
  - **Ignorar pressupostos:** contagens esperadas pequenas (usar Fisher/Monte Carlo), sobredispersão em contagens (binomial negativa), esfericidade violada (GG/HF), multicolinearidade (VIF), observações influentes (Cook's D) e omissos não reportados.
  - **Alfa de Cronbach como prova de unidimensionalidade** (exige análise fatorial/CFA) e ómega de McDonald como equivalente ao alfa (não é: não assume tau-equivalência); reportar IC do α (Feldt/bootstrap).
  - **Formatação:** não reportar *p* = 0,000 (usar *p* < 0,001); não omitir gl quando aplicáveis; usar vírgula decimal em pt-PT/pt-BR e o mesmo número de casas decimais em todo o relatório.
  - **Dados sintéticos:** apresentar conclusões substantivas a partir de dados marcados como sintéticos (servem apenas para validar o pipeline).
  - **Números inventados:** se o cálculo não foi executado, apresentar a fórmula/software e declarar explicitamente que não foi calculado.
- **Conclusões:** antes de entregar, rever a checklist (`references/templates/relatorio.md`) e garantir que cada afirmação estatística tem teste, pressupostos, tamanho de efeito, IC95% e interpretação limitada ao desenho do estudo.
