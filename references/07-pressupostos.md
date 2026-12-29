# Família 7 — Pressupostos e Diagnóstico
# Family 7 — Test Assumptions and Diagnostics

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

### 7.5. Exemplos de implementação em R e Python

#### 7.5.1. Shapiro-Wilk
**R:**
```r
# Shapiro-Wilk test
shapiro_result <- shapiro.test(dataset$variavel)
shapiro_result$statistic  # W
shapiro_result$p.value    # p

# Interpretar: p > 0,05 → não rejeitar H0 (normalidade)
```

**Python (statsmodels):**
```python
from statsmodels.stats.shapiro import shapiro_test
import pandas as pd

result = shapiro_test(pd.Series(dataset['variavel']))
print(f"W = {result.statistic:.4f}, p = {result.pvalue:.4f}")
# Interpretar: p > 0.05 → não rejeitar H0 (normalidade)
```

#### 7.5.2. Levene / Brown-Forsythe
**R:**
```r
# Levene's test
library(car)
levene_result <- leveneTest(variavel ~ grupo, data = dataset)
levene_result$`F value`   # F
levene_result$`p value`   # p

# Brown-Forsythe (mais robusto)
levene_brown <- leveneTest(variavel ~ grupo, data = dataset, center = median)
```

**Python (statsmodels):**
```python
from statsmodels.stats.levene import levene
import scipy.stats as stats

# Levene's test
levene_result = levene(dataset['variavel'].group1, dataset['variavel'].group2)
print(f"F = {levene_result.statistic:.4f}, p = {levene_result.pvalue:.4f}")

# Brown-Forsythe (center='median')
levene_bf = levene(dataset['variavel'].group1, dataset['variavel'].group2, center='median')
```

#### 7.5.3. Esfericidade (Mauchly)
**R:**
```r
# Mauchly's test no pacote ez
library(ez)
mauchly_result <- ezANOVA(
  data = dataset,
  dv = variavel,
  wid = participantes,
  within = fator,
  return_a = True
)
mauchly_result$Mauchly$p
```

**Python (pingouin):**
```python
import pingouin as pg

# Testar esfericidade
aov = pg.mixed_anova(dv='variavel', within='fator', subject='participantes', data=dataset)
print(aov[['Mauchly', 'epsilon_GG', 'epsilon_HF', 'p-Mauchly']])
```

#### 7.5.4. VIF (multicolinearidade)
**R:**
```r
# VIF no pacote car
library(car)
modelo <- lm(variavel ~ pred1 + pred2 + pred3, data = dataset)
vif(modelo)  # Retorna VIF para cada preditor
```

**Python (statsmodels):**
```python
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
import pandas as pd

# Suponha que X seja o DataFrame de preditores
X = dataset[['pred1', 'pred2', 'pred3']]
X = sm.add_constant(X)

vif_data = pd.DataFrame()
vif_data["feature"] = X.columns
vif_data["VIF"] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]
print(vif_data)
```
