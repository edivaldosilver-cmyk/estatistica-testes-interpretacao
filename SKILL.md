---
name: estatistica-testes-interpretacao
description: Guia operacional de testes estatísticos em investigação quantitativa — escolha do teste, pressupostos, fórmula, implementação em Python/R e leitura crítica de resultados (p-valor, tamanho de efeito, IC95%). Cobre comparação de médias (t, Mann-Whitney, Wilcoxon), ANOVA (one-way, Welch, repetidas, Kruskal-Wallis, Friedman), associação (qui-quadrado, Fisher, V de Cramér), correlação (Pearson, Spearman, Kendall), regressão (linear, logística, Poisson, binomial negativa), consistência interna (alfa de Cronbach, ómega de McDonald) e pressupostos (Shapiro-Wilk, Levene, Kolmogorov-Smirnov). Usar quando o utilizador perguntar que teste estatístico usar, como interpretar um resultado, reportar estatísticas ou rever uma análise de dados.
norma: pt-pt
---

# Estatística: testes e interpretação

Guia operacional para investigação quantitativa. Para **cada** teste respondem-se sempre as cinco
perguntas: **Porquê** · **Como** · **Quando** · **Onde** · **Que conclusões**.

> Este é um guia **descritivo**: o agente lê-no e aplica-o. A execução efetiva faz-se com as
> ferramentas disponíveis (Python, R, SPSS) ou pelo utilizador. Nada aqui substitui a verificação
> dos pressupostos sobre os **dados reais** do estudo.

---

## 0. Protocolo antes de escolher o teste

1. **Perguntar o que se quer afirmar** (diferência? associação? previsão? consistência?) antes de
   perguntar qual é o teste.
2. **Identificar a escala da variável dependente**: nominal, ordinal, intervalar/rácio.
3. **Identificar o desenho**: grupos independentes ou emparelhados; 2 ou 3+ níveis; medidas repetidas
   no tempo.
4. **Verificar os pressupostos** na amostra em estudo (§2). Se falharem, escolher a alternativa
   robusta ou não paramétrica indicada.
5. **Reportar sempre** estatística de teste + graus de liberdade + p + tamanho de efeito + IC95%.

### Fluxo de decisão resumido

| Desenho | Normalidade + homocedasticidade ok | Pressupostos violados |
|---|---|---|
| 2 grupos independentes, DV contínua | *t* de Student (ou Welch) | Mann-Whitney *U* |
| 2 medidas no mesmo sujeito | *t* emparelhado | Wilcoxon |
| 3+ grupos independentes | ANOVA one-way + *post-hoc* | Kruskal-Wallis + Dunn |
| 3+ medidas repetidas | ANOVA de medidas repetidas | Friedman |
| 2 variáveis categóricas | Qui-quadrado | Fisher (esperados pequenos) |
| 2 variáveis contínuas | Pearson | Spearman (ou Kendall) |
| DV contínua ~ preditor(es) | Regressão linear | transformação / modelo robusto |
| DV binária | Regressão logística | — |
| DV de contagem | Poisson | Binomial negativa (sobre-dispersão) |
| Escala de medida (itens) | Ómega de McDonald | alfa de Cronbach (indicador complementar) |

**Regra geral:** quando houver dúvida entre paramétrico e não paramétrico com *n* razoável
(≥ 30 por grupo), o **teste paramétrico é robusto** a leves violações de normalidade; a
homocedasticidade é mais crítica — daí preferir **Welch** a Student por omissão.

---

## 1. Leitura crítica dos resultados

### 1.1 O p-valor

- **É:** a probabilidade de observar um resultado igual ou mais extremo **assumindo que H0 é
  verdadeira** e dado o modelo.
- **Não é:** a probabilidade de H0 ser verdadeira; nem a probabilidade de os dados serem acidentais;
  nem a dimensão do efeito.
- **Não:** "p = 0,03 significa 97% de certeza". Não diz isso.
- **Comparação:** *p* < 0,05 é uma convenção, não um limiar ontológico. Preferir `p = 0,032` a
  "p < 0,05" sempre que a precisão o permitir. Nunca arredondar *p* para 0,000 — reportar
  `p < .001`.
- **p > 0,05 ≠ efeito nulo.** Significa *insuficiência de evidência contra H0*. Para afirmar
  ausência de efeito é preciso um teste de equivalência ou de não-inferioridade, ou um IC95% que
  exclude efeitos relevantes.

### 1.2 Tamanho de efeito (sempre reportar)

| Medida | Referência de Cohen | Onde usar |
|---|---|---|
| *d* de Cohen (2 grupos) | 0,2 pequeno · 0,5 médio · 0,8 grande | *t* de Student/Welch |
| *d* de Hedges *g* | corrigido para *n* pequeno | amostras < 20 por grupo |
| *r* = Z/√N | 0,1 · 0,3 · 0,5 | Mann-Whitney, Wilcoxon, qui-quadrado |
| η² / ω² | 0,01 · 0,06 · 0,14 | ANOVA |
| η² parcial | 0,01 · 0,06 · 0,14 | ANOVA repetidas, regressão |
| *R*² | — | regressão (variação explicada) |
| V de Cramér | 0,1 · 0,3 · 0,5 (depende da tabela) | associação categórica |
| OR | 1 / 1,5 / 2 (ou inversos) | regressão logística |
| IRR | 1 / 1,5 / 2 | Poisson / binomial negativa |
| α / ω | ≥ 0,70 aceitável · ≥ 0,80 bom | consistência interna |

Estes valores são **orientações**, não verdades. Interpretar sempre no contexto: um *d* = 0,3 pode
ser decisivo numa intervenção clínica e irrelevante noutro domínio.

### 1.3 Intervalo de confiança a 95%

- Diferenças: se o **IC95% não inclui 0**, a diferença é estatisticamente significativa ao nível
  de 5%.
- Razões (OR, IRR, *R*): se **não inclui 1**, é significativa.
- Correlações: o IC95% de *r* obtém-se pela transformação de **Fisher *z***.
- **Um IC95% estreito e longe de zero diz mais que um p.** Um IC95% largo que cruza zero diz
  "não sabemos" — não "não há efeito".
- IC95% e *p* são informativos sobre **magnitude e direção**; o p-value só sobre compatibilidade
  com H0.

### 1.4 Erros e poder

- Erro tipo I (α): rejeitar H0 quando é verdadeira — controlo nominal em 5%.
- Erro tipo II (β): não rejeitar H0 quando é falsa; poder = 1 − β.
- **Poder depende de *n***: com α = ,05 e poder = ,80, *d* = 0,5 exige ≈ 64 por grupo.
- *Post-hoc* de poder com os dados observados é informativamente inútil — usar **análise a priori**
  (G*Power, `pwr` em R).
- Múltiplas comparações: controlar (Holm, Bonferroni, Benjamini-Hochberg). Dizer "não corrigi" é
  uma decisão metodológica que tem de ser justificada.

---

## 2. Pressupostos e diagnóstico

### 2.1 Shapiro-Wilk — normalidade

- **Porquê:** testar se a amostra provém de uma distribuição normal.
- **Como:** estatística *W* ∈ (0,1], com *W* próximo de 1 indicando normalidade. `H0`: normalidade.
- **Quando:** 3 ≤ *n* ≤ 5000. É o mais poderoso para *n* pequeno e moderado.
- **Onde:** resíduos de regressão, variável dependente dentro de cada grupo.
- **Que conclusões:** `p > ,05` → não se rejeita a normalidade (**não** é prova de normalidade).
  `p < ,05` → indício de não-normalidade. Com *n* grande, o teste deteta desvios irrelevantes:
  **complementar sempre com Q-Q plot** e com a assimetria/curtose.
- ⚠️ Em ANOVA/regressão o que tem de ser normal são os **resíduos**, não a variável bruta.

```python
from scipy.stats import shapiro, probplot
stat, p = shapiro(residuos)
probplot(residuos, dist="norm", plot=plt)
```

```r
shapiro.test(residuos)
qqnorm(residuos); qqline(residuos)
```

### 2.2 Levene — homocedasticidade

- **Porquê:** testar igualdade de variâncias entre grupos.
- **Como:** estatística *F* sobre os desvios absolutos em relação à média (ou à mediana —
  variante de Brown-Forsythe, mais robusta). `H0`: σ₁² = σ₂² = … = σₖ².
- **Quando:** antes de *t* de Student ou ANOVA clássica.
- **Onde:** comparar variâncias entre grupos independentes.
- **Que conclusões:** `p < ,05` → variâncias desiguais → usar **Welch** (ou ANOVA de Welch,
  Kruskal-Wallis). `p > ,05` → não há evidência de heterogeneidade (com *n* pequeno o teste tem
  baixo poder: não é garantia).
- Alternativa clássica: teste de **Bartlett** (mais sensível a não-normalidade; evitar se os
  resíduos não são normais).

```python
from scipy.stats import levene
levene(g1, g2, g3, center="median")
```

```r
car::leveneTest(dv ~ grupo, center = median)
```

### 2.3 Kolmogorov-Smirnov — aderência a uma distribuição

- **Porquê:** comparar a distribuição observada com uma distribuição teórica especificada.
- **Como:** estatística *D* = máxima diferença cumulativa entre a empírica e a teórica.
- **Quando:** quando a distribuição teórica é especificada *a priori*; *n* grande.
- **Onde:** testes de aderência em amostras grandes; comparação entre duas amostras
  (KS two-sample).
- **Que conclusões:** menos sensível que Shapiro-Wilk a desvios localizados em *n* moderado; em
  amostras grandes deteta qualquer desvio. **Usar preferencialmente Shapiro-Wilk**, salvo quando a
  teoria impõe uma distribuição concreta.

### 2.4 Outros pressupostos que importam

| Teste | Pressupostos adicionais |
|---|---|
| ANOVA / *t* | independência das observações (desenho); sem outliers influentes |
| Medidas repetidas | esfericidade (**Mauchly**; correção Greenhouse-Geisser ou Huynh-Feldt) |
| Regressão linear | linearidade, homocedasticidade dos resíduos, normalidade dos resíduos, independência (**Durbin-Watson**), sem multicolinearidade (**VIF**) |
| Regressão logística | DV binária, independência, **linearidade no logit** para preditores contínuos, sem multicolinearidade, observações suficientes (EPV ≥ 10) |
| Qui-quadrado | esperados ≥ 5 em ≥ 80% das células e nenhum esperado < 1 |
| Pearson | ambas contínuas, relação **linear**, sem outliers influentes, normalidade bivariada |
| Poisson | média ≈ variância (sem sobre-dispersão) |

---

## 3. Comparação de médias — 2 grupos

### 3.1 *t* de Student (grupos independentes)

- **Porquê:** testar `H0: μ₁ = μ₂` entre dois grupos independentes, com DV contínua.
  Exige: independência, normalidade populacional, **homocedasticidade**.
- **Como:**
  `t = (x̄₁ − x̄₂) / (s_p · √(1/n₁ + 1/n₂))`, com
  `s_p² = ((n₁−1)s₁² + (n₂−1)s₂²)/(n₁+n₂−2)` e `gl = n₁+n₂−2`.
  Tamanho de efeito: `d = (x̄₁ − x̄₂)/s_p`.
- **Quando:** 2 grupos independentes, DV contínua, normalidade verificada, variâncias iguais
  (Levene `p > ,05`).
- **Onde:** intervenção vs. controlo; sexo/grupo etário; pré-teste entre sujeitos diferentes.
- **Que conclusões:** reportar `t(gl) = …, p = …, d = …, IC95% da diferença`.
  Se `p < ,05`, a diferença é estatisticamente significativa — mas a importância é do *d*, não do *p*.

```python
from scipy.stats import ttest_ind
t, p = ttest_ind(g1, g2, equal_var=True)
```

```r
t.test(dv ~ grupo, var.equal = TRUE)
```

### 3.2 *t* de Welch

- **Porquê:** idêntico a Student, mas **não assume igualdade de variâncias** — é a versão
  recomendada por omissão.
- **Como:** mesmo estatística *t*, com erro padrão não-poolado e **graus de liberdade de
  Welch–Satterthwaite** (não inteiros):
  `gl ≈ (s₁²/n₁ + s₂²/n₂)² / [ (s₁²/n₁)²/(n₁−1) + (s₂²/n₂)²/(n₂−1) ]`.
- **Quando:** sempre; **obrigatório** quando Levene `p < ,05`, *n* desiguais entre grupos ou
  variâncias visivelmente diferentes.
- **Onde:** como Student, sobretudo em amostras desbalanceadas.
- **Que conclusões:** igual a Student. Com *n* pequeno e variâncias desiguais, Welch mantém o
  erro tipo I correto enquanto Student o inflaciona.

```python
t, p = ttest_ind(g1, g2, equal_var=False)   # padrão em scipy
```

```r
t.test(dv ~ grupo)                          # var.equal = FALSE por omissão
```

### 3.3 *t* emparelhado

- **Porquê:** testar `H0: μ_d = 0` em **medidas pareadas** (o mesmo sujeito em duas condições).
  Exige: normalidade das **diferenças**, independência entre pares.
- **Como:** `t = d̄ / (s_d/√n)`, `gl = n − 1`, onde *d* é a diferença por par.
  Efeito: `d_z = d̄/s_d`.
- **Quando:** antes/depois no mesmo sujeito; duas condições no mesmo sujeito; pares casados.
- **Onde:** ensaios clínicos com medida pré-pós, testes repetidos, estudos de concordância
  (para concordância pura preferir **ICC** ou **Bland-Altman**, não *t*).
- **Que conclusões:** `t(n−1) = …, p = …, d_z = …, IC95% de d̄`.
  ⚠️ Não usar *t* independente sobre dados pareados: perde-se poder e viola-se a independência.

```python
from scipy.stats import ttest_rel
t, p = ttest_rel(pre, pos)
```

```r
t.test(pre, pos, paired = TRUE)
```

### 3.4 Mann-Whitney *U* (Wilcoxon rank-sum)

- **Porquê:** alternativa não paramétrica a Student para **2 grupos independentes**.
  `H0`: as distribuições são iguais (ou, sob continuidade, `P(X₁ > X₂) = 0,5`).
  Exige: independência, DV ao menos **ordinal**, distribuições de forma similar.
- **Como:** ordenar todos os valores conjuntamente; somar rangos por grupo; derivar *U* =
  `n₁n₂/2 − …`. Com empates usa-se a correção de média dos rangos (estatística *Z*).
  Efeito: `r = Z/√N` ou `ε²`.
- **Quando:** amostras pequenas, não-normalidade marcada, dados ordinais, outliers severos.
- **Onde:** comparação de escalas de Likert entre grupos, tempos de sobrevivência curtos,
  qualquer DV ordinal com 2 grupos.
- **Que conclusões:** `U = …, p = …, r = …`. Reportar **medianas e intervalos interquartis**
  por grupo. Se as formas das distribuições diferem (não só a localização), o teste não está a
  medir "diferença de médias" — interpretar como diferença de distribuições.

```python
from scipy.stats import mannwhitneyu
u, p = mannwhitneyu(g1, g2, alternative="two-sided")
```

```r
wilcox.test(dv ~ grupo)     # em R, "Wilcoxon rank sum" para independentes
```

### 3.5 Wilcoxon signed-rank

- **Porquê:** alternativa não paramétrica ao *t* emparelhado. `H0`: a distribuição das
  diferenças é simétrica em torno de zero. Exige: pares independentes, diferenças contínuas
  (ou ordinais), **simetria** da distribuição das diferenças.
- **Como:** calcular |diferenças|, ordenar, atribuir sinais, somar rangos positivos → estatística
  *W* (ou *V*); com empates usa-se correção normal.
- **Quando:** *n* pequeno, não-normalidade das diferenças, dados ordinais.
- **Onde:** pré-pós não normal, comparação de duas condições ordenadas no mesmo sujeito.
- **Que conclusões:** `W = …, p = …, r = Z/√N`. Se houver **muitos zeros** nas diferenças, considerar
  o teste de **sinal** (sign test), que é mais conservador e não exige simetria.

```python
from scipy.stats import wilcoxon
w, p = wilcoxon(pre, pos)
```

```r
wilcox.test(pre, pos, paired = TRUE)
```

---

## 4. Comparação de médias — 3+ grupos

### 4.1 ANOVA *one-way*

- **Porquê:** testar `H0: μ₁ = μ₂ = … = μₖ` para *k* ≥ 3 grupos independentes, evitando o
  inflacionamento do erro tipo I dos múltiplos *t*. Exige: independência, normalidade dos resíduos,
  homocedasticidade.
- **Como:** `F = VC_m / VC_r` onde `VC_m = Σn_i(x̄_i − x̄)²/(k−1)` e
  `VC_r = Σ(n_i−1)s_i²/(N−k)`. Reportar `F(k−1, N−k)`.
  Efeitos: `η² = SS_entre/SS_total`, `ω²` (menos enviesado), `η²_p`.
- **Quando:** 3+ grupos independentes, DV contínua, pressupostos verificados.
- **Onde:** comparação de 3+ condições, fatores com 3+ níveis, grupos etários.
- **Que conclusões:**
  - `F` significativo → **alguma** média difere; **não diz qual**.
  - Executar *post-hoc*: **Tukey HSD** (todas as comparações, equilibrado) ou
    **Games-Howell** (variâncias desiguais / *n* desiguais).
  - Reportar `F(…) = …, p = …, η² = …` + medianas/médias por grupo + IC95% das diferenças.
  - Se Levene `p < ,05` → usar ANOVA de Welch (§4.2) ou Kruskal-Wallis.

```python
from scipy.stats import f_oneway
f, p = f_oneway(g1, g2, g3)
```

```r
modelo <- aov(dv ~ grupo, data = d)
summary(modelo)
TukeyHSD(modelo)
```

### 4.2 ANOVA de Welch

- **Porquê:** ANOVA robusta à **heterocedasticidade** — mesmo princípio do *t* de Welch.
- **Como:** estatística *F* de Welch com **graus de liberdade não inteiros** (numerador e
  denominador), ponderando inversamente à variância de cada grupo.
- **Quando:** Levene `p < ,05`; grupos com *n* muito desigual; variâncias crescem com a média.
- **Onde:** como a ANOVA clássica, em contextos com dispersões heterogéneas.
- **Que conclusões:** reportar `F Welch(df₁, df₂) = …, p = …`. *Post-hoc* adequado:
  **Games-Howell** (não assume variâncias iguais nem *n* iguais).

```python
# pingouin é a implementação mais prática
import pingouin as pg
pg.welch_anova(dv="dv", between="grupo", data=df)
```

```r
oneway.test(dv ~ grupo, data = d, var.equal = FALSE)
```

### 4.3 Kruskal-Wallis

- **Porquê:** alternativa não paramétrica à ANOVA para **3+ grupos independentes**.
  `H0`: as *k* distribuições são iguais. Exige: independência, DV ordinal/contínua, amostras
  aleatórias; para interpretar como diferença de medians, formas de distribuição semelhantes.
- **Como:** ordenar todos os valores, somar rangos por grupo, estatística *H* (aproximada por
  χ² com `k−1` gl; correção por empates).
- **Quando:** não-normalidade, amostras pequenas, dados ordinais, outliers.
- **Onde:** como ANOVA, em contextos não paramétricos.
- **Que conclusões:** `H(k−1) = …, p = …`. Se significativo → *post-hoc* **Dunn** com correção
  (Holm). Reportar medianas e IQR. Não esquecer o tamanho de efeito (`ε²` ou `η²_H`).

```python
from scipy.stats import kruskal
h, p = kruskal(g1, g2, g3)
```

```r
kruskal.test(dv ~ grupo, data = d)
# post-hoc: dunnTest(dv ~ grupo, data = d, method = "holm")  # package rstatix
```

### 4.4 ANOVA de medidas repetidas

- **Porquê:** comparar **3+ condições no mesmo sujeito** (ou sujeitos emparelhados), controlando
  a variância entre sujeitos — aumenta o poder. Exige: independência **entre** sujeitos,
  normalidade dos resíduos, **esfericidade** (variâncias das diferenças iguais).
- **Como:** decomposição `SS_total = SS_entre-sujeitos + SS_dentro`; `F = VC_condições/VC_erro`.
  Testar esfericidade com **Mauchly**; se `p < ,05`, aplicar correção **Greenhouse-Geisser (GG)**
  ou **Huynh-Feldt (HF)** e reportar o ε.
- **Quando:** medidas repetidas no tempo, condições cruzadas, pré-pós em múltiplos pontos.
- **Onde:** estudos longitudinais curtos, ensaios com múltiplas visitas, experimentos intra-sujeitos.
- **Que conclusões:** reportar `F(GG-corrected df₁, df₂) = …, p = …, η²_p` e a **análise de
  contrastes** ou *post-hoc* pareado com Holm. Se a interação tempo × grupo for o foco, usar
  **ANOVA fatorial mista** (fator entre-sujeitos + fator dentro-sujeitos).

```python
import pingouin as pg
pg.rm_anova(dv="dv", within="tempo", subject="id", data=df, correction=True)
```

```r
library(afex)
aov_ez(id = "id", dv = "dv", within = "tempo", data = d)
```

### 4.5 Friedman

- **Porquê:** alternativa não paramétrica à ANOVA de medidas repetidas. `H0`: as *k* condições
  têm a mesma distribuição. Exige: blocos (sujeitos) independentes, DV ao menos ordinal.
- **Como:** ordenar dentro de cada sujeito, somar rangos por condição, estatística χ² de Friedman
  com `k−1` gl (com correção por empates).
- **Quando:** não-normalidade nas medidas repetidas, amostras pequenas, dados ordinais.
- **Onde:** avaliações repetidas ordinais, classificações por juízes, pré-pós não normal.
- **Que conclusões:** `χ²(k−1) = …, p = …`. *Post-hoc*: pares de **Wilcoxon** com Holm.
  Reportar medianas por condição e tamanho de efeito (`ε² = χ²/(n(k−1))`).

```python
from scipy.stats import friedmanchisquare
chi2, p = friedmanchisquare(t1, t2, t3)   # uma linha por sujeito
```

```r
friedman.test(as.matrix(d[, c("t1","t2","t3")]))
```

---

## 5. Associação entre variáveis categóricas

### 5.1 Qui-quadrado (independência / aderência)

- **Porquê:** testar associação entre duas variáveis **categóricas** (independência) ou
  aderência a uma distribuição esperada. `H0`: as variáveis são independentes.
  Exige: observações independentes, categorias mutuamente exclusivas,
  **esperados ≥ 5 em ≥ 80% das células e nenhum < 1**.
- **Como:** `χ² = Σ (O − E)²/E`, com `E_ij = (linha_i · coluna_j)/n`, `gl = (r−1)(c−1)`.
  Para tabelas 2×2 com *n* pequeno usar a **correção de Yates** ou, melhor, **Fisher**.
- **Quando:** ambas as variáveis categóricas (ou categóricas discretizadas), amostra aleatória,
  esperados adequados.
- **Onde:** associação entre género e preferência, tratamento e recuperação, resposta por
  categoria.
- **Que conclusões:** `χ²(gl) = …, p = …, V de Cramér = …`. Reportar as **frequências observadas e
  percentagens por linha/coluna**. ⚠️ Qui-quadrado **não mede a direção nem a força** da
  associação isoladamente — por isso reportar V de Cramér e as percentagens.
  ⚠️ Com esperados pequenos, **não reportar χ²**: usar Fisher (§5.2).

```python
from scipy.stats import chi2_contingency
chi2, p, dof, expected = chi2_contingency(tabela)
```

```r
chisq.test(tabela, correct = TRUE)   # correct = correção de Yates em 2x2
```

### 5.2 Teste exato de Fisher

- **Porquê:** testar associação **sem** recorrer à aproximação assintótica — válido com esperados
  pequenos. `H0`: independência (odds ratio = 1). Exige: independentes, tabela 2×2 (versão
  original; existem extensões r×c).
- **Como:** calcula a probabilidade de a tabela observada (ou mais extrema) sob a distribuição
  hipergeométrica, fixando os totais de linha e coluna.
- **Quando:** qualquer célula com esperado < 5; 2×2 com *n* pequeno; testes unilaterais quando há
  direção esperada.
- **Onde:** ensaios clínicos pequenos, eventos raros, tabelas 2×2 esparsas.
- **Que conclusões:** `p = …` (exato), **odds ratio com IC95%** (exato ou de Cornfield).
  Se o IC95% do OR inclui 1 → sem evidência de associação.

```python
from scipy.stats import fisher_exact
odds, p = fisher_exact(tabela, alternative="two-sided")
```

```r
fisher.test(tabela)
```

### 5.3 V de Cramér

- **Porquê:** quantificar a **força** da associação entre duas variáveis categóricas (o χ² não o
  faz).
- **Como:** `V = √( χ² / (n · min(r−1, c−1)) )`. Varia de 0 a 1; em tabelas 2×2 equivale à φ
  (`φ = √(χ²/n)`).
- **Quando:** sempre que se reporta um qui-quadrado significativo.
- **Onde:** tabelas de contingência de qualquer dimensão.
- **Que conclusões:** referências de Cohen para 2×2: 0,1 / 0,3 / 0,5. Para tabelas maiores os
  limiares efetivos são menores — interpretar com cuidado e reportar sempre o tamanho da tabela.

```python
import numpy as np
V = np.sqrt(chi2 / (n * min(r-1, c-1)))
```

```r
# effectsize::cramers_v(tabela)
```

---

## 6. Correlação

### 6.1 Pearson (*r*)

- **Porquê:** medir a **força e direção da relação linear** entre duas variáveis **contínuas**.
  `H0: ρ = 0`. Exige: linearidade, ambas contínuas, normalidade bivariada, homocedasticidade,
  ausência de **outliers influentes** (muito sensível a eles).
- **Como:** `r = cov(X,Y)/(s_X · s_Y)`. Efeito: `r²` = variação partilhada.
  IC95% via transformação de **Fisher *z***: `z = ½ln((1+r)/(1−r))`, `SE = 1/√(n−3)`.
- **Quando:** relação aparentemente linear, sem outliers, *n* razoável.
- **Onde:** idade e desempenho, dose e resposta, duas escalas contínuas.
- **Que conclusões:** `r = …, IC95% […], p = …`. Reportar sempre o **gráfico de dispersão** antes de
  qualquer *r* — uma correlação pode ser alta por causa de dois pontos extremos.
  ⚠️ **Correlação não implica causalidade** (ver confundimento, direção inversa, causalidade
  reversa).

```python
from scipy.stats import pearsonr
r, p = pearsonr(x, y)
```

```r
cor.test(x, y, method = "pearson")
```

### 6.2 Spearman (ρ)

- **Porquê:** medir a relação **monótona** (não necessariamente linear) usando **rangs**.
  `H0: ρ_s = 0`. Exige: pelo menos ordinais, independência; **não exige normalidade**.
- **Como:** correlação de Pearson aplicada aos rangos; com empates usa-se a média dos rangos
  (aproximação *t*).
- **Quando:** dados ordinais (Likert), relação monótona não linear, outliers, distribuições
  não normais.
- **Onde:** escalas de atitude, ranqueamentos, dados com valores extremos.
- **Que conclusões:** `ρ = …, p = …, IC95%`. Sempre que a relação for curvilínea mas monótona,
  Spearman descreve melhor que Pearson.

```python
from scipy.stats import spearmanr
rho, p = spearmanr(x, y)
```

```r
cor.test(x, y, method = "spearman")
```

### 6.3 Kendall (τ)

- **Porquê:** medir associação ordinal pela concordância de pares. `H0: τ = 0`.
  Exige: ordinais, independência.
- **Como:** `τ = (concordantes − discórdantes)/n(n−1)/2`, com correções para empates (τ-b, τ-c).
- **Quando:** ***n* pequeno**, **muitos empates** ou escala com poucos níveis — é mais estável e
  tem melhor comportamento assintótico que Spearman nessas situações.
- **Onde:** classificações com poucas categorias, dados muito empatados.
- **Que conclusões:** `τ = …, p = …`. Valor sistematicamente menor em magnitude que ρ para o mesmo
  dado — **não comparar τ com ρ nem com *r***.

```python
from scipy.stats import kendalltau
tau, p = kendalltau(x, y)
```

```r
cor.test(x, y, method = "kendall")
```

### 6.4 Qual usar?

| Situação | Teste |
|---|---|
| Ambas contínuas, relação linear, sem outliers | **Pearson** |
| Relação monótona mas não linear | **Spearman** |
| Dados ordinais ou poucos níveis | **Spearman** ou **Kendall** |
| *n* pequeno ou muitos empates | **Kendall** |
| Presença de outliers | **Spearman** |
| Duas categóricas | qui-quadrado / V de Cramér |
| Categórica × contínua | *t* / ANOVA (ou correlação ponto-biserial) |

---

## 7. Predição e modelação

### 7.1 Regressão linear simples

- **Porquê:** modelar `Y = β₀ + β₁X + ε` e testar `H0: β₁ = 0`, quantificando a variação de *Y*
  explicada por *X*. Exige: linearidade, independência dos resíduos (Durbin-Watson ≈ 2),
  homocedasticidade, normalidade dos resíduos, *X* sem erro de medição relevante (erros em *X*
  enviesam β₁ para zero).
- **Como:** mínimos quadrados. Reportar `B`, `β` (padronizado), `IC95%`, `t`, `p`, `R²`, `R²_aj`,
  `F(1, n−2)`, e o erro padrão da estimativa.
- **Quando:** DV contínua, relação linear, *n* suficiente (regra prática: ≥ 10–20 observações por
  preditor).
- **Onde:** previsão de desempenho por horas de estudo, dose-resposta, tendência temporal.
- **Que conclusões:** `B = …, IC95% […], β = …, R² = …`. Um `R² = ,25` significa **25% da
  variância de Y explicada** — os restantes 75% ficam por explicar. Reportar sempre o gráfico de
  resíduos vs. ajustados.

```python
import statsmodels.api as sm
m = sm.OLS(y, sm.add_constant(x)).fit()
print(m.summary())
```

```r
m <- lm(y ~ x, data = d)
summary(m); confint(m); plot(m)   # 4 diagnósticos essenciais
```

### 7.2 Regressão linear múltipla

- **Porquê:** modelar `Y = β₀ + β₁X₁ + … + βₖXₖ + ε`, avaliar a contribuição **única** de cada
  preditor controlando os outros. Exige: os mesmos da simples + **sem multicolinearidade**
  (VIF < 5 (ou < 10); tolerância > 0,2) e **sem sobreajuste**.
- **Como:** mínimos quadrados; `R²` nunca diminui ao adicionar variáveis → reportar **`R²_aj`**
  e `ΔR²` com teste *F* ao adicionar blocos. Efeitos: `η²_p` por preditor.
- **Quando:** DV contínua, vários preditores teoricamente justificados.
- **Onde:** modelos explicativos/preditivos em ciências sociais, saúde, educação.
- **Que conclusões:** `F(k, n−k−1) = …, R² = …, R²_aj = …`; por preditor
  `B = …, IC95% […], β = …, p = …, VIF = …`.
  ⚠️ Não interpretar causalmente: associação condicionada, não efeito experimental.
  ⚠️ Não selecionar preditores só por p < ,05; usar teoria + validação (ou AIC/BIC, *cross-validation*).

```python
m = sm.OLS(y, sm.add_constant(X)).fit()
# VIF
from statsmodels.stats.outliers_influence import variance_inflation_factor
```

```r
m <- lm(y ~ x1 + x2 + x3, data = d)
car::vif(m)
```

### 7.3 Regressão logística (binária)

- **Porquê:** modelar a probabilidade de um desfecho **binário** em função de preditores.
  `logit(p) = ln(p/(1−p)) = β₀ + β₁X₁ + …`. Exige: DV binária, observações independentes,
  **linearidade no logit** para preditores contínuos, sem multicolinearidade, casos suficientes
  (mínimo ~10 eventos por preditor — EPV ≥ 10).
- **Como:** máxima verbatim (verossimilhança). Reportar **OR = e^β** com IC95%, Wald *χ²* ou
  razão de verossimilhanças, pseudo-*R*² (McFadden), **AUC/ROC**, Hosmer-Lemeshow e a matriz de
  confusão.
- **Quando:** desfecho dicotomómico (sim/não, recupere/não recupere, presente/ausente).
- **Onde:** fatores de risco, previsão de evasão, diagnóstico, sobrevivência dicotómica.
- **Que conclusões:** `OR = …, IC95% [a, b], p = …`. `OR > 1` → aumenta a probabilidade;
  `OR < 1` → reduz; **IC95% inclui 1 → não significativo**.
  ⚠️ OR **não é risco relativo** nem probabilidade. Para probabilidades absolutas prever
  `p = 1/(1+e^(−η))`.
  ⚠️ Com desfecho raro (< 10%) e amostra grande, OR ≈ RR; caso contrário divergem.

```python
import statsmodels.api as sm
m = sm.Logit(y, sm.add_constant(X)).fit()
print(m.summary())          # OR = np.exp(m.params)
```

```r
m <- glm(y ~ x1 + x2, family = binomial, data = d)
exp(cbind(OR = coef(m), confint(m)))
```

### 7.4 Regressão de Poisson

- **Porquê:** modelar uma variável de **contagem** não negativa em função de preditores.
  `ln(E[Y]) = β₀ + β₁X₁ + …`. Exige: contagens independentes, **média ≈ variância**
  (equidispersão), efeito log-linear.
- **Como:** máxima verossimilhança. Reportar **IRR = e^β** com IC95%. Usar **offset**
  `ln(tempo exposto)` para modelar **taxas**.
- **Quando:** número de eventos em intervalo de tempo/espaço (acidentes, consultas, lesões).
- **Onde:** epidemiologia, contagens hospitalares, sinistralidade, frequência de comportamentos.
- **Que conclusões:** `IRR = …, IC95% […], p = …`. `IRR = 1,35` → 35% de aumento na contagem
  esperada por unidade do preditor.
  ⚠️ Se `var/mean > 1,3–1,5` há **sobre-dispersão** → o Poisson subestima os erros-padrão e
  inflaciona o p. Usar **binomial negativa** ou **quasi-Poisson**.

```python
import statsmodels.api as sm
m = sm.Poisson(y, sm.add_constant(X)).fit()
```

```r
m <- glm(n ~ x + offset(log(tempo)), family = poisson, data = d)
# diagnóstico: dispersiontest(m)  (AER)
```

### 7.5 Regressão binomial negativa

- **Porqué:** alternativa ao Poisson quando existe **sobre-dispersão** (variância > média),
  mantendo a leitura de contagens. Mesma formulação logarítmica, com parâmetro adicional de
  dispersão θ.
- **Como:** máxima verossimilhança; reportar **IRR** com IC95%. Testar se θ > 0 (se θ → ∞,
  convergiria para Poisson).
- **Quando:** contagens com muitos zeros ou variância claramente superior à média; dados de
  eventos raros e agrupados.
- **Onde:** contagens de utilização de serviços, sinistralidade, contagens de lesões.
- **Que conclusões:** como Poisson — `IRR = …, IC95% […], p = …`. Comparar com Poisson por
  AIC/BIC e pelo teste de dispersão.

```r
MASS::glm.nb(n ~ x + offset(log(tempo)), data = d)
```

---

## 8. Consistência interna de escalas

### 8.1 Alfa de Cronbach

- **Porquê:** estimar a consistência interna — quanto os itens de uma escala medem o mesmo
  construto. `H0` não se testa formalmente; avalia-se a magnitude.
  Exige: **unidimensionalidade** (verificada antes, por AFC), itens na mesma direção,
  pelo menos 3 itens (com 2 usar correlação entre itens).
- **Como:** `α = k/(k−1) · (1 − Σσᵢ²/σ_T²)`, com *k* nº de itens.
- **Quando:** após construir ou adaptar uma escala, antes de usar uma soma total.
- **Onde:** escalas de atitude, questionários de satisfação, medidas psicológicas.
- **Que conclusões:** ≥ ,70 aceitável · ≥ ,80 bom · ≥ ,90 excelente (para investigação).
  ⚠️ α **não é validade**: uma escala pode ser internamente consistente e não medir o que se
  pretende. ⚠️ α **cresce com o nº de itens** — não comparar α entre escalas de tamanhos
  diferentes. ⚠️ α assume **tau-equivalência**; com itens de variâncias desiguais é enviesado.

```python
from pingouin import cronbach_alpha
cronbach_alpha(df_itens)
```

```r
psych::alpha(df_itens)
```

### 8.2 Ómega de McDonald (ω)

- **Porquê:** medida de consistência interna **preferível ao α**, baseada na estrutura fatorial
  (AFC): separa a variância comum dos itens da específica e do erro. Não exige tau-equivalência.
- **Como:** a partir de um modelo fatorial: `ω_total = Σλᵢ² / (Σλᵢ² + Σθᵢ)`. Reportar também
  `ω_subsescala` quando houver fatores.
- **Quando:** sempre, sobretudo quando a AFC indicar fatores ou cargas desiguais.
- **Onde:** como α — escalas multi-item.
- **Que conclusões:** mesmos limiares (0,70 / 0,80 / 0,90). Reportar α **e** ω: se divergirem
  muito (ω ≫ α), há itens com cargas desiguais e α subestima a consistência.

```r
psych::omega(df_itens, nfactors = 1)
```

---

## 9. Tabela de escolha rápida

| Pergunta | DV | Desenho | Teste |
|---|---|---|---|
| Diferem as médias de 2 grupos? | contínua | independentes | *t* de **Welch** (Student se Levene ok) |
| Diferem as médias de 2 grupos? | contínua/ordinal | independentes, não normal | Mann-Whitney *U* |
| Mudou antes/depois? | contínua | pareado | *t* emparelhado |
| Mudou antes/depois? | ordinal/não normal | pareado | Wilcoxon signed-rank |
| Diferem as médias de 3+ grupos? | contínua | independentes | ANOVA one-way + Tukey |
| Diferem de 3+ grupos com variâncias desiguais? | contínua | independentes | ANOVA de Welch + Games-Howell |
| Diferem de 3+ grupos sem normalidade? | contínua/ordinal | independentes | Kruskal-Wallis + Dunn |
| Mudou em 3+ momentos? | contínua | repetidas | ANOVA de medidas repetidas (+ GG) |
| Mudou em 3+ momentos sem normalidade? | ordinal | repetidas | Friedman + Wilcoxon/Holm |
| Há associação entre duas categóricas? | categórica | — | Qui-quadrado (+ V de Cramér) |
| … com esperados pequenos? | categórica | — | Fisher |
| Relação linear entre duas contínuas? | contínua | — | Pearson |
| Relação monótona / dados ordinais? | ordinal | — | Spearman (ou Kendall) |
| Qual o efeito de X sobre Y? | contínua | — | Regressão linear |
| Qual a probabilidade de desfecho? | binária | — | Logística (OR) |
| Quantas ocorrências por tempo? | contagem | — | Poisson / binomial negativa (IRR) |
| A escala é consistente? | itens | — | ω de McDonald (+ α de Cronbach) |

---

## 10. Norma linguística

- Padrão: **pt-PT** (`norma: pt-pt` no frontmatter).
- Se o texto de entrada estiver integralmente em **pt-BR**, a variedade do original é preservada.
- **Não misturar** as duas variedades no mesmo texto.
- Grafia europeia: *análise*, *estatística*, *utilizador*, *vírgula*, *não obstante*.
- Números decimais com vírgula em português: `p = ,032` ou `p = 0,032` — **escolher um padrão
  e manter**, preferindo o do periódico alvo.
- Símbolos em itálico no texto corrido: *t*, *F*, *p*, *r*, *d*, *n*, χ², η², ω, β.
- Reportar sempre: `estatística(gl) = valor, p = valor, tamanho de efeito = valor, IC95% [a, b]`.

---

## 11. Checklist de reporte (PRISMA/amigo do revisor)

- [ ] Teste escolhido justificado pelos **dados e pelo desenho**, não pelo hábito
- [ ] Pressupostos **verificados e reportados** (Shapiro-Wilk, Levene, esfericidade, VIF…)
- [ ] Estatística de teste **com graus de liberdade**
- [ ] ***p* exato** (não "p < 0,05" quando se conhece o valor; `p < .001` apenas abaixo disso)
- [ ] **Tamanho de efeito** com interpretação contextual
- [ ] **IC95%** das estimativas principais
- [ ] **Medidas descritivas** adequadas (M ± DP se normal; mediana e IQR se não)
- [ ] Múltiplas comparações **corrigidas**
- [ ] Gráficos: dispersão antes de correlação, resíduos antes de regressão, Q-Q para normalidade
- [ ] *Software* e versão declarados (Python/R/SPSS + versão)

---

## Referências

- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2.ª ed.). Erlbaum.
- Cohen, J. (1992). A power primer. *Psychological Bulletin, 112*(1), 155–159.
- Welch, B. L. (1947). The generalization of "Student's" problem when several different population
  variances are involved. *Biometrika, 34*(1–2), 28–35.
- Kruskal, W. H., & Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis.
  *Journal of the American Statistical Association, 47*(260), 583–621.
- Spearman, C. (1904). The proof and measurement of association between two things.
  *American Journal of Psychology, 15*(1), 72–101.
- Cronbach, L. J. (1951). Coefficient alpha and the internal structure of tests.
  *Psychometrika, 16*(3), 297–334.
- McDonald, R. P. (1999). *Test theory: A unified treatment*. Erlbaum.
- McHugh, M. L. (2013). The chi-square test of independence. *Biochemia Medica, 23*(2), 143–149.
- Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied logistic regression* (3.ª ed.).
  Wiley.
- Tabachnick, B. G., & Fidell, L. S. (2019). *Using multivariate statistics* (7.ª ed.). Pearson.
- Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5.ª ed.). SAGE.
