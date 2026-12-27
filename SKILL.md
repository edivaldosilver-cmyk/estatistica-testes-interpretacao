---
name: estatistica-testes-interpretacao
description: Guia completo de testes estatísticos para investigação quantitativa em português. Especifica, para cada teste, o porquê (pressupostos e hipóteses), o como (estatística, fórmula, software), o quando (condições de aplicação), o onde (contexto de uso) e o que concluir (interpretação de p-valor, tamanho de efeito e IC). Usar quando o utilizador pedir para escolher, aplicar ou interpretar testes estatísticos, ou quando entregar dados/tabelas para análise inferencial.
norma: pt-pt
---

# Objetivo
Servir como referência operacional para seleção, execução e interpretação de testes estatísticos em investigação académica. Para cada teste, o skill responde a cinco perguntas: **porquê** (que hipóteses testa e que pressupostos exige), **como** (estatística de teste, fórmula, implementação), **quando** (condições de aplicação), **onde** (contexto típico de uso) e **que conclusões** (como ler p-valor, tamanho de efeito e intervalo de confiança).

# Regras Obrigatórias
1. **Pressupostos primeiro.** Nunca recomendar um teste sem antes verificar os pressupostos: nível de mensuração, independência, normalidade, homocedasticidade, contagens esperadas. Se um pressuposto falhar, indicar o teste alternativo e o motivo.
2. **P-valor não é tudo.** Reportar sempre: estatística do teste, graus de liberdade, p-valor, IC95% e tamanho de efeito. Um p < 0,05 sem tamanho de efeito é uma conclusão incompleta.
3. **Significância ≠ importância.** "Significativo" (estatístico) não é sinónimo de "importante" (prático/clínico). O tamanho de efeito e o IC95% são obrigatórios para julgar relevância.
4. **Não confundir não-significativo com ausência de efeito.** p > 0,05 significa "sem evidência suficiente contra H0", não "H0 é verdadeira".
5. **Correlação ≠ causalidade.** Em estudos transversais, declarar explicitamente "associação, não causalidade". Regressão pode modelar predição, mas causalidade exige desenho adequado.
6. **Múltiplas comparações.** Se forem feitos vários testes, corrigir o p-valor (Bonferroni, Holm, Benjamini-Hochberg) e declarar o método.
7. **Tamanho de efeito obrigatório.** Para cada teste, reportar a medida de efeito correspondente: *d* de Cohen (t), η²/ω² (ANOVA), *V* de Cramer (qui-quadrado), *r*/ρ (correlação), *OR*/*RR* (logística), *d* de Cohen/*g* (Mann-Whitney).
8. **Dados sintéticos.** Se o dataset estiver marcado como sintético, a análise valida apenas o pipeline e não produz conclusões substantivas.

# Árvore de Decisão (seleção rápida)


Nível de mensuração?
├── Nominal / Categórica
│ ├── 2 variáveis categóricas → Qui-quadrado / Fisher
│ └── 1 variável categórica + 1 contínua → t / ANOVA / Mann-Whitney / Kruskal-Wallis
├── Ordinal
│ ├── 2 grupos → Mann-Whitney U
│ ├── 3+ grupos → Kruskal-Wallis
│ └── Associação → Spearman / Kendall
└── Contínua (intervalar/razão)
├── 2 grupos independentes → t de Student / Welch
├── 2 grupos emparelhados → t emparelhado / Wilcoxon
├── 3+ grupos independentes → ANOVA / Kruskal-Wallis
├── 3+ grupos emparelhados → ANOVA repetidas medidas / Friedman
├── Associação → Pearson / Spearman
└── Predição → Regressão linear / logística



# Família 1: Comparação de Médias (2 grupos)

## 1.1. Teste *t* de Student (independente)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Testar se as médias de dois grupos independentes diferem. H0: μ₁ = μ₂. H1: μ₁ ≠ μ₂ (bilateral). |
| **Como** | *t* = (x̄₁ − x̄₂) / √(s²ₚ(1/n₁ + 1/n₂)), gl = n₁ + n₂ − 2. Reportar *t*, gl, *p*, IC95%, *d* de Cohen. |
| **Quando** | Variável dependente contínua; 2 grupos independentes; normalidade em cada grupo (Shapiro-Wilk); homocedasticidade (Levene). |
| **Onde** | Comparar grupo experimental vs. controlo; género vs. score; escola A vs. escola B. |
| **Conclusões** | *p* < α → rejeitar H0: diferença estatisticamente significativa. *d* = 0,2 (pequeno), 0,5 (médio), 0,8 (grande). Se *p* > α → não rejeitar H0; não provar igualdade. |

## 1.2. Teste *t* de Welch
| Dimensão | Especificação |
|---|---|
| **Porquê** | Alternativa ao *t* de Student quando as variâncias são desiguais. Controla melhor o erro tipo I. |
| **Como** | *t* = (x̄₁ − x̄₂) / √(s₁²/n₁ + s₂²/n₂); gl aproximado (fórmula de Welch-Satterthwaite). |
| **Quando** | Normalidade OK, mas Levene significativo (*p* < 0,05) → variâncias desiguais. |
| **Onde** | Amostras de populações com variabilidade diferente; dados experimentais com tratamento heterogéneo. |
| **Conclusões** | Mesma lógica do *t* de Student; reportar gl aproximado. |

## 1.3. Teste *t* emparelhado
| Dimensão | Especificação |
|---|---|
| **Porquê** | Comparar médias de duas medições no mesmo sujeito (antes/depois). H0: μ_dif = 0. |
| **Como** | *t* = d̄ / (s_d / √n), gl = n − 1, onde d = diferença pareada. |
| **Quando** | Observações emparelhadas; variável contínua; normalidade das diferenças. |
| **Onde** | Pré-teste/pós-teste; avaliação antes/depois de formação; medidas repetidas no mesmo indivíduo. |
| **Conclusões** | *p* < α → mudança significativa. *d* de Cohen para diferenças pareadas. |

## 1.4. Mann-Whitney *U* (alternativa não paramétrica)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Comparar distribuições de 2 grupos independentes sem assumir normalidade. Equivalente não paramétrico do *t* independente. |
| **Como** | *U* = min(U₁, U₂); reportar *U*, *p*, *r* = Z/√N (tamanho de efeito). |
| **Quando** | Variável ordinal OU contínua com normalidade rejeitada; amostras pequenas; outliers. |
| **Onde** | Escalas Likert/ordinais; dados com assimetria; amostras pequenas. |
| **Conclusões** | *p* < α → distribuições diferem. *r* = 0,1 (pequeno), 0,3 (médio), 0,5 (grande). |

## 1.5. Wilcoxon signed-rank (alternativa não paramétrica emparelhada)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Comparar duas medições emparelhadas sem normalidade. Equivalente não paramétrico do *t* emparelhado. |
| **Como** | *W* ou *T*; reportar *W*, *p*, *r* = Z/√N. |
| **Quando** | Observações emparelhadas; ordinal ou contínua não normal; amostras pequenas. |
| **Onde** | Pré/pós com escala ordinal; medidas repetidas com outliers. |
| **Conclusões** | *p* < α → mudança significativa na distribuição das diferenças. |

# Família 2: Comparação de Médias (3+ grupos)

## 2.1. ANOVA one-way
| Dimensão | Especificação |
|---|---|
| **Porquê** | Testar se as médias de 3+ grupos independentes diferem. H0: μ₁ = μ₂ = ... = μₖ. |
| **Como** | *F* = MS_entre / MS_dentro; gl = (k−1, N−k). Reportar *F*, gl, *p*, η², ω². Pós-testes: Tukey HSD (se homocedasticidade) ou Games-Howell (se não). |
| **Quando** | Variável dependente contínua; 3+ grupos independentes; normalidade por grupo; homocedasticidade (Levene). |
| **Onde** | Comparar 3+ escolas; 3+ níveis de ensino; 3+ condições experimentais. |
| **Conclusões** | *F* significativo → pelo menos um grupo difere; pós-testes identificam quais. η² = 0,01 (pequeno), 0,06 (médio), 0,14 (grande). |

## 2.2. ANOVA de Welch
| Dimensão | Especificação |
|---|---|
| **Porquê** | ANOVA robusta quando as variâncias são desiguais. |
| **Como** | *F* de Welch com gl aproximados; pós-testes Games-Howell. |
| **Quando** | Normalidade OK; Levene significativo. |
| **Onde** | Grupos com variabilidade heterogénea. |
| **Conclusões** | Mesma lógica da ANOVA; reportar gl aproximados. |

## 2.3. Kruskal-Wallis
| Dimensão | Especificação |
|---|---|
| **Porquê** | Comparar distribuições de 3+ grupos independentes sem normalidade. Equivalente não paramétrico da ANOVA. |
| **Como** | *H* (ou *χ²*); gl = k−1. Reportar *H*, gl, *p*, ε². Pós-testes: Dunn com correção de Bonferroni. |
| **Quando** | Ordinal ou contínua não normal; 3+ grupos independentes; amostras pequenas. |
| **Onde** | Likert por 3+ categorias; dados com outliers; amostras pequenas. |
| **Conclusões** | *H* significativo → pelo menos um grupo difere; Dunn identifica quais. ε² = 0,01 (pequeno), 0,06 (médio), 0,14 (grande). |

## 2.4. ANOVA de medidas repetidas
| Dimensão | Especificação |
|---|---|
| **Porquê** | Comparar médias de 3+ medições no mesmo sujeito. |
| **Como** | *F* com correção de Greenhouse-Geisser (se esfericidade violada). Reportar *F*, gl, *p*, η²ₚ. |
| **Quando** | Observações emparelhadas; 3+ pontos temporais; normalidade das diferenças. |
| **Onde** | Pré/meio/pós; follow-up a 3, 6, 12 meses. |
| **Conclusões** | *F* significativo → pelo menos um momento difere; pós-testes com correção. |

## 2.5. Friedman
| Dimensão | Especificação |
|---|---|
| **Porquê** | Alternativa não paramétrica à ANOVA de medidas repetidas. |
| **Como** | *χ²_F*; gl = k−1. Reportar *χ²_F*, gl, *p*, *W* de Kendall. |
| **Quando** | Ordinal ou contínua não normal; 3+ medições emparelhadas. |
| **Onde** | Likert em 3+ momentos; rankings por 3+ avaliadores. |
| **Conclusões** | *χ²_F* significativo → distribuições diferem entre momentos. |

# Família 3: Associação entre Categóricas

## 3.1. Qui-quadrado de independência
| Dimensão | Especificação |
|---|---|
| **Porquê** | Testar associação entre 2 variáveis categóricas. H0: independência. |
| **Como** | *χ²* = Σ(O−E)²/E; gl = (r−1)(c−1). Reportar *χ²*, gl, *p*, *V* de Cramer. |
| **Quando** | Tabela de contingência; ≥80% das células com E ≥ 5; n ≥ 20–30. |
| **Onde** | Género × modelo dual; perfil × escola; resposta × grupo. |
| **Conclusões** | *p* < α → associação estatisticamente significativa. *V* = 0,1 (pequeno), 0,3 (médio), 0,5 (grande). |

## 3.2. Teste exato de Fisher
| Dimensão | Especificação |
|---|---|
| **Porquê** | Alternativa ao qui-quadrado para tabelas 2×2 com amostras pequenas ou células com E < 5. |
| **Como** | *p* exato (hipergeométrico); reportar *p*, *OR* (com IC95%). |
| **Quando** | Tabela 2×2; n pequeno; células com contagem esperada < 5. |
| **Onde** | Estudos com amostras reduzidas; eventos raros. |
| **Conclusões** | *p* < α → associação significativa. *OR* > 1 (risco aumentado), < 1 (risco reduzido). |

## 3.3. *V* de Cramer
| Dimensão | Especificação |
|---|---|
| **Porquê** | Medir a **força** da associação após qui-quadrado significativo. |
| **Como** | *V* = √(χ² / (n × min(r−1, c−1))). |
| **Quando** | Qui-quadrado significativo; tabelas > 2×2 (para 2×2, usar φ). |
| **Onde** | Complemento obrigatório ao qui-quadrado. |
| **Conclusões** | 0,1 (pequeno), 0,3 (médio), 0,5 (grande). |

# Família 4: Correlação

## 4.1. Pearson *r*
| Dimensão | Especificação |
|---|---|
| **Porquê** | Medir associação linear entre 2 variáveis contínuas. H0: ρ = 0. |
| **Como** | *r* = Σ(x−x̄)(y−ȳ) / √(Σ(x−x̄)² Σ(y−ȳ)²); reportar *r*, *p*, IC95%. |
| **Quando** | Variáveis contínuas (intervalar/razão); relação linear (verificar com scatterplot); normalidade bivariada. |
| **Onde** | Idade vs. score; horas de estudo vs. nota; rendimento vs. desempenho. |
| **Conclusões** | *r* = 0,1 (pequeno), 0,3 (médio), 0,5 (grande). *r*² = variância explicada. **Associação, não causalidade**. |

## 4.2. Spearman ρ (rho)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Medir associação monotónica entre variáveis ordinais ou contínuas não normais. |
| **Como** | ρ = 1 − (6Σd²)/(n(n²−1)); reportar ρ, *p*, IC95%. |
| **Quando** | Ordinal; contínua com assimetria/outliers; relação não linear mas monotónica. |
| **Onde** | Likert vs. Likert; rankings; dados com outliers. |
| **Conclusões** | Mesma interpretação de magnitude do Pearson. |

## 4.3. Kendall τ (tau)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Alternativa ao Spearman mais robusta para amostras pequenas e muitos empates. |
| **Como** | τ = (concordantes − discordantes) / total de pares; reportar τ, *p*. |
| **Quando** | Amostras pequenas; muitos valores empatados; ordinal. |
| **Onde** | Rankings com empates; amostras reduzidas. |
| **Conclusões** | Magnitude ligeiramente inferior ao Spearman; mais conservador. |

# Família 5: Predição e Modelação

## 5.1. Regressão linear simples
| Dimensão | Especificação |
|---|---|
| **Porquê** | Modelar relação entre 1 preditor contínuo e 1 desfecho contínuo; predição. |
| **Como** | Y = β₀ + β₁X + ε; estimar β, IC95%, R², *F*, *p*. |
| **Quando** | Desfecho contínuo; relação linear; resíduos normais; homocedasticidade; independência. |
| **Onde** | Predizer score a partir de horas de estudo; estimar efeito de uma intervenção. |
| **Conclusões** | β significativo → preditor associado ao desfecho. R² = proporção de variância explicada. **Predição, não causalidade** sem desenho experimental. |

## 5.2. Regressão linear múltipla
| Dimensão | Especificação |
|---|---|
| **Porquê** | Modelar relação entre múltiplos preditores e 1 desfecho contínuo; controlar confundidores. |
| **Como** | Y = β₀ + β₁X₁ + ... + βₖXₖ + ε; reportar β, IC95%, R² ajustado, VIF (multicolinearidade). |
| **Quando** | Desfecho contínuo; múltiplos preditores; pressupostos de regressão. |
| **Onde** | Controlar género, idade, escola ao estimar efeito de uma variável. |
| **Conclusões** | β significativo → preditor associado independentemente dos restantes. R² ajustado penaliza complexidade. |

## 5.3. Regressão logística
| Dimensão | Especificação |
|---|---|
| **Porquê** | Modelar relação entre preditores e desfecho binário/categórico; estimar *OR*. |
| **Como** | logit(P) = β₀ + β₁X₁ + ...; reportar β, *OR* (com IC95%), pseudo-R², χ² do modelo, AUC. |
| **Quando** | Desfecho binário (sim/não) ou categórico; preditores contínuos ou categóricos. |
| **Onde** | Predizer retenção/abandono; presença/ausência de doença; aprovação/reprovação. |
| **Conclusões** | *OR* > 1 → maior odds; < 1 → menor odds. *OR* significativo → preditor associado. AUC = capacidade discriminativa. |

## 5.4. Regressão de Poisson / binomial negativa
| Dimensão | Especificação |
|---|---|
| **Porquê** | Modelar desfechos de contagem (nº de eventos). |
| **Como** | log(λ) = β₀ + β₁X₁ + ...; reportar β, *RR* (razão de taxas), IC95%. |
| **Quando** | Desfecho de contagem; sobredispersão → binomial negativa. |
| **Onde** | Nº de faltas; nº de incidentes; nº de publicações. |
| **Conclusões** | *RR* > 1 → taxa mais elevada; < 1 → taxa mais baixa. |

# Família 6: Consistência Interna e Fiabilidade

## 6.1. Alfa de Cronbach
| Dimensão | Especificação |
|---|---|
| **Porquê** | Medir consistência interna de um conjunto de itens que medem o mesmo construto. |
| **Como** | α = (k/(k−1)) × (1 − Σσ²ᵢ/σ²ₜ); reportar α com IC95%. |
| **Quando** | Itens Likert/contínuos; unidimensionais; após inversão de itens reversos. |
| **Onde** | Validação de escalas; verificação de compósitos. |
| **Conclusões** | α ≥ 0,70 (aceitável), ≥ 0,80 (bom), ≥ 0,90 (excelente); < 0,70 (questionável). |

## 6.2. Ómega de McDonald
| Dimensão | Especificação |
|---|---|
| **Porquê** | Alternativa ao alfa menos sensível ao número de itens; baseado em análise fatorial. |
| **Como** | ω = (Σλᵢ)² / ((Σλᵢ)² + Σθᵢᵢ); reportar ω. |
| **Quando** | Itens com cargas fatoriais desiguais; escalas multidimensionais. |
| **Onde** | Complemento ao alfa; validação psicométrica. |
| **Conclusões** | Mesmos limiares do alfa; frequentemente mais preciso. |

# Família 7: Pressupostos e Diagnóstico

## 7.1. Shapiro-Wilk (normalidade)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Testar se uma amostra provém de população normal. H0: normalidade. |
| **Como** | *W*; reportar *W*, *p*. |
| **Quando** | n < 50–5000; antes de testes paramétricos. |
| **Onde** | Verificação prévia de *t*/ANOVA/Pearson. |
| **Conclusões** | *p* > α → não rejeitar normalidade (pode usar paramétrico). *p* < α → normalidade rejeitada (usar não paramétrico). |

## 7.2. Levene (homocedasticidade)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Testar igualdade de variâncias entre grupos. H0: σ²₁ = σ²₂ = ... |
| **Como** | *F* de Levene (ou Brown-Forsythe); reportar *F*, *p*. |
| **Quando** | Antes de *t* de Student ou ANOVA. |
| **Onde** | Verificação prévia de testes paramétricos de comparação. |
| **Conclusões** | *p* > α → variâncias iguais (usar *t*/ANOVA clássico). *p* < α → variâncias desiguais (usar Welch/Games-Howell). |

## 7.3. Kolmogorov-Smirnov (normalidade)
| Dimensão | Especificação |
|---|---|
| **Porquê** | Alternativa ao Shapiro-Wilk para n maiores. |
| **Como** | *D*; reportar *D*, *p*. |
| **Quando** | n > 50–100. |
| **Onde** | Verificação de normalidade em amostras grandes. |
| **Conclusões** | Mesma lógica do Shapiro-Wilk. |

# Formato de Saída
Para cada teste solicitado, entregar:
1. **Identificação:** nome do teste + família.
2. **Pressupostos verificados:** lista com resultados (ex.: Shapiro *p* = 0,12; Levene *p* = 0,03).
3. **Decisão:** teste escolhido + justificação (porquê).
4. **Resultado:** estatística, gl, *p*, IC95%, tamanho de efeito.
5. **Interpretação:** o que significa em linguagem natural; associação vs. causalidade; limitações.
6. **Alternativa:** se pressupostos falharam, qual seria o teste alternativo.

# Exemplo de Aplicação
**Pergunta:** "Há diferença na autoeficácia entre géneros?"

**Resposta do skill:**
> **Pressupostos:** Shapiro-Wilk por grupo → Feminino *p* = 0,08 (OK); Masculino *p* = 0,04 (rejeitado). Levene → *p* = 0,03 (variâncias desiguais).
>
> **Decisão:** normalidade rejeitada num grupo + variâncias desiguais → **Mann-Whitney *U*** (não paramétrico).
>
> **Resultado:** *U* = 1085,5; *p* = 0,16; *r* = 0,14 (pequeno).
>
> **Interpretação:** não há evidência de diferença estatisticamente significativa na distribuição da autoeficácia entre géneros (*p* > 0,05). O tamanho de efeito é pequeno (*r* = 0,14). Trata-se de uma associação, não de uma relação causal. Limitação: normalidade rejeitada num grupo; amostra sintética (se aplicável).

# Notas de Implementação
- **Python:** `scipy.stats` (testes), `statsmodels` (regressão), `pingouin` (efeitos e pós-testes).
- **R:** `t.test()`, `wilcox.test()`, `chisq.test()`, `fisher.test()`, `aov()`, `kruskal.test()`, `cor.test()`, `lm()`, `glm()`, `psych::alpha()`.
- **SPSS:** menus Analyze → Compare Means / Descriptives / Regression; verificar pressupostos em Explore.
- **Reporte sempre:** estatística, gl, *p*, IC95%, tamanho de efeito. Nunca apenas *p*.