---
name: stats-skills-pt
description: Guia completo de testes estatísticos para investigação quantitativa em português (pt-PT/pt-BR): escolher, aplicar e interpretar testes (t de Student, Welch, Mann-Whitney, Wilcoxon, ANOVA, Kruskal-Wallis, Friedman, qui-quadrado, Fisher, McNemar, Pearson, Spearman, Kendall, regressão linear, logística e Poisson, alfa de Cronbach, ómega de McDonald), com pressupostos, fórmulas, IC95%, tamanho de efeito, poder estatístico e referências com DOI. Usar quando o utilizador pedir para escolher, aplicar ou interpretar testes estatísticos, ou ao entregar dados/tabelas para análise inferencial.
license: MIT
compatibility: Funciona em qualquer agente compatível com Agent Skills (OpenCode, Claude Code, Codex CLI, Cursor, Gemini CLI, GitHub Copilot); só Markdown, sem código nem rede.
metadata:
  norma: pt-pt
  version: "1.4.0"
---

# stats-skills-pt

## Objetivo

Guia operacional para seleção, execução e interpretação de testes estatísticos em investigação académica. Cada teste responde a: **porquê** (hipóteses e pressupostos), **como** (estatística, fórmula, software), **quando** (condições), **onde** (contexto) e **que conclusões** (p, IC95% do efeito/estimativa e tamanho de efeito).

## Norma linguística

- Padrão: **pt-PT** (`metadata.norma: pt-pt`, campo descritivo de portabilidade; ignorado em runtime pelos agentes compatíveis com Agent Skills).
- Se o texto de entrada estiver integralmente em **pt-BR**, preservar a variedade do original.
- Não misturar variedades no mesmo texto.

## Regras Obrigatórias

1. **Pressupostos primeiro.** Verificar mensuração, independência, normalidade, homocedasticidade e contagens esperadas. Se falhar, indicar o teste alternativo e o motivo.
2. **Relato completo.** Reportar sempre: estatística do teste, **gl (quando aplicável)**, valor-*p*, **IC95% do efeito/estimativa** (especificando *de quê*) e tamanho de efeito. Um *p* sem efeito/IC é incompleto.
3. **Significância ≠ importância.** Julgar relevância pelo tamanho de efeito e IC95%, não apenas por *p*.
4. **Não-significativo ≠ ausência de efeito.** *p* > α significa ausência de evidência suficiente contra H0.
5. **Correlação ≠ causalidade.** Em estudos transversais, declarar "associação, não causalidade".
6. **Múltiplas comparações.** Distinguir **FWER** (Bonferroni, Holm) de **FDR** (Benjamini-Hochberg) e declarar o método. Sempre reportar o software, versão e pacotes utilizados (reprodutibilidade).
7. **Tamanho de efeito obrigatório.** *d* de Cohen (t), η²/ω² (ANOVA; preferir ω² por ser menos enviesado), *V* de Cramer, *r*/ρ, *OR*/*RR*, *r* = Z/√N (Mann-Whitney). Exige-se sempre o reporte de IC95%.
8. **Dados sintéticos.** Se marcado como sintético, a análise valida apenas o pipeline e não gera conclusões substantivas.
9. **Sem invenção de números.** Se não for possível calcular com os dados fornecidos, apresentar fórmula/software e declarar explicitamente que não foi executado; solicitar *n*, desenho e omissos antes de escolher o teste.
10. **Welch por padrão.** Em comparação de 2 médias independentes, usar *t* de Welch como padrão quando não houver certeza de homocedasticidade (Delacre et al., 2017).
11. **Dados Omissos.** Reportar explicitamente o método de tratamento (ex: exclusão por lista, imputação múltipla) conforme normas JARS-Quant/STROBE.

## Árvore de Decisão

```text
Nível de mensuração?
├── Nominal / Categórica
│   ├── 2 independentes → Qui-quadrado (Yates em 2×2) / Fisher
│   ├── 2 emparelhadas → McNemar
│   └── Categórica + contínua → t / Welch / ANOVA / Mann-Whitney / Kruskal-Wallis
├── Ordinal
│   ├── 2 independentes → Mann-Whitney U
│   ├── 3+ independentes → Kruskal-Wallis
│   ├── 2 emparelhadas → Wilcoxon signed-rank
│   ├── 3+ emparelhadas → Friedman
│   └── Associação → Spearman / Kendall τ_b
└── Contínua
    ├── 2 independentes → Welch (padrão) / Student (se homocedástico) / Mann-Whitney
    ├── 2 emparelhadas → t emparelhado (d_z vs d_av) / Wilcoxon
    ├── 3+ independentes → ANOVA (Welch se heterocedástico) / Kruskal-Wallis
    ├── 3+ emparelhadas → ANOVA medidas repetidas (Mauchly/GG/HF) / Friedman
    ├── Associação → Pearson / Spearman
    └── Predição → Regressão linear múltipla / logística / Poisson-BN
```

## Tabela de Pressupostos (síntese)

| Pressuposto | Como testar | Se falhar | Alternativa |
| --- | --- | --- | --- |
| Normalidade (3 ≤ n ≤ 5000) | Shapiro-Wilk + Q-Q plot | Não normal ou n grande com assimetria | Mann-Whitney / Kruskal-Wallis / Wilcoxon / Friedman; em n grande avaliar Q-Q e assimetria |
| Normalidade (n > 5000) | Q-Q plot / assimetria / curtose / Lilliefors | Assimetria forte | Não paramétrico ou bootstrap |
| Homocedasticidade | Levene / Brown-Forsythe | Variâncias desiguais | *t* de Welch; ANOVA de Welch + Games-Howell |
| Esfericidade (medidas repetidas) | Mauchly | Violada (ε < 0,75) | GG; se ε ≥ 0,75 usar Huynh-Feldt |
| Independência | Desenho / Durbin-Watson | Autocorrelação | Modelos mistos / GLS / HAC |
| Contagens esperadas (χ²) | Cochran (nenhum E < 1; ≤20% com E < 5) | Células pequenas | Fisher exato (2×2) ou Fisher/Monte Carlo (r×c) |
| Multicolinearidade | VIF | VIF > 5–10 | Remover/combiner preditores ou regularização |
| Outliers/influência | Cook's D, resíduos | Pontos influentes | Análise de sensibilidade / modelos robustos |

## Formato de Saída

1. **Identificação:** teste + família.
2. **Pressupostos verificados:** resultados (ex.: Shapiro *p* = 0,08; Levene *p* = 0,03).
3. **Decisão:** teste escolhido + justificação.
4. **Resultado:** estatística, **gl (quando aplicável)**, *p*, **IC95% do efeito/estimativa (indicar de quê)** e tamanho de efeito.
5. **Interpretação:** linguagem natural; associação vs causalidade; limitações.
6. **Alternativa:** teste alternativo se pressupostos falharem.

Usar `references/templates/relatorio.md` como estrutura mínima do relatório.

## Exemplo de Aplicação

**Pergunta:** "Há diferença na autoeficácia entre géneros?" (valores ilustrativos, sintéticos)

- Dados: n₁ (Feminino) = 47; n₂ (Masculino) = 53.
- **Pressupostos:** Shapiro-Wilk: Feminino *p* = 0,08 (OK); Masculino *p* = 0,04 (rejeitado). Levene *p* = 0,03 (variâncias desiguais).
- **Decisão:** Mann-Whitney *U* (não paramétrico).
- **Resultado:** *U* ≈ 1042,5; *p* = 0,16; *r* = 0,14 (pequeno); IC95% de *r* ≈ [−0,06; 0,33].
- **Interpretação:** sem evidência de diferença significativa; efeito pequeno; associação, não causalidade.
- **Nota:** exemplo ilustrativo (valores hipotéticos, não corresponde ao dataset do repositório). O exemplo reprodutível em `examples/` usa n = 20/20: *U* = 114,0; *p* ≈ 0,014; *r* = 0,39; IC95% ≈ [0,09; 0,62].

## Poder Estatístico e Tamanho de Amostra

- Ferramentas: G*Power, R `pwr`, Python `statsmodels.stats.power` e `pingouin`.
- Reportar: α, poder (1 − β ≥ 0,80), teste bicaudal/unilateral, tamanho de efeito esperado (literatura/piloto), *n* por grupo e total, perdas previstas e cálculo realizado.
- 2 médias independentes: *n* por grupo ≈ 2(z₁₋α/₂ + z₁₋β)²/*d*²; correlação: transformação de Fisher *z*; proporções e ANOVA: fórmulas em `references/08-poder-e-erros-comuns.md`.
- Detalhe (fórmulas, exemplos numéricos e comandos R/Python): `references/08-poder-e-erros-comuns.md`.

## Erros Comuns a Evitar

- Escolher o teste depois de ver o *p* (*p-hacking*) ou parar quando *p* < 0,05.
- Usar Shapiro-Wilk como veredicto absoluto em *n* grande (avaliar Q-Q, assimetria e curtose).
- Confundir fiabilidade (α/ω) com unidimensionalidade (exige análise fatorial/CFA).
- Trocar "significativo" por "importante" sem tamanho de efeito/IC.
- Ignorar empates em Spearman/Kendall e sobredispersão em contagens.
- Checklist completa: `references/08-poder-e-erros-comuns.md`.

## Referências (DOI)

1. Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.).
2. Lakens, D. (2013). Calculating and reporting effect sizes. *Frontiers in Psychology*, 4, 863. <https://doi.org/10.3389/fpsyg.2013.00863>
3. Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate. *JRSS-B*, 57(1), 289–300. <https://doi.org/10.1111/j.2517-6161.1995.tb02031.x>
4. Lilliefors, H. W. (1967). On the Kolmogorov-Smirnov test for normality with mean and variance unknown. *JASA*, 62(318), 399–402. <https://doi.org/10.1080/01621459.1967.10482916>
5. Shapiro, S. S., & Wilk, M. B. (1965). An analysis of variance test for normality. *Biometrika*, 52(3/4), 591–611. <https://doi.org/10.1093/biomet/52.3-4.591>
6. McDonald, R. P. (1999). *Test Theory: A Unified Treatment*. Lawrence Erlbaum.
7. Hayes, A. F., & Coutts, J. J. (2020). Use omega rather than Cronbach's alpha for estimating reliability. *Communication Methods and Measures*, 14(1), 1–24. <https://doi.org/10.1080/19312458.2020.1718629>
8. Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test. *IRSP*, 30(1), 92–104. <https://doi.org/10.5334/irsp.82>
9. Bergsma, W. (2013). A bias-correction for Cramér's V and Tschuprow's T. *Journal of the Korean Statistical Society*, 42(3), 323–328. <https://doi.org/10.1016/j.jkss.2012.10.002>
10. Cameron, A. C., & Trivedi, P. K. (1990). Regression-based tests for overdispersion in the Poisson model. *Journal of Econometrics*, 46(3), 347–364. <https://doi.org/10.1016/0304-4076(90)90014-K>
11. Mauchly, J. W. (1940). Significance test for sphericity of a normal n-variate distribution. *Annals of Mathematical Statistics*, 11(2), 204–209. <https://doi.org/10.1214/aoms/1177731915>
12. Greenhouse, S. W., & Geisser, S. (1959). On methods in the analysis of profile data. *Psychometrika*, 24(2), 95–112. <https://doi.org/10.1007/BF02289823>
13. Huynh, H., & Feldt, L. S. (1976). Estimation of the Box correction for degrees of freedom from sample data in randomized block and split-plot designs. *JES*, 1(1), 69–82. <https://doi.org/10.3102/10769986001001069>
14. Cochran, W. G. (1954). Some methods for strengthening the common χ² tests. *Biometrics*, 10(4), 417–451. <https://doi.org/10.2307/3001616>
15. Feldt, L. S., Woodruff, D. J., & Salih, F. A. (1987). Statistical inference for coefficient alpha. *Applied Psychological Measurement*, 11(1), 93–103. <https://doi.org/10.1177/014662168701100107>

## Índice de Referências Operacionais

- `references/01-comparacao-2-grupos.md`
- `references/02-comparacao-3-grupos.md`
- `references/03-categoricas.md`
- `references/04-correlacao.md`
- `references/05-regressao.md`
- `references/06-fiabilidade.md`
- `references/07-pressupostos.md`
- `references/08-poder-e-erros-comuns.md`
- `references/INDICE-MODULAR.md`
- `references/templates/relatorio.md`
- `examples/analise_exemplo.py` e `examples/dataset_sintetico.csv`
