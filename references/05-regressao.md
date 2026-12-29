# Família 5 — Predição e Modelação
# Family 5 — Prediction and Modeling

## 5.1. Regressão linear simples

- **Porquê:** modelar relação entre 1 preditor contínuo e 1 desfecho contínuo.
- **Como:** Y = β0 + β1X + ε; reportar β (e IC95%), R², F, p.
- **Diagnósticos:** resíduos vs ajustados, Q-Q, **Cook's D**, **Durbin-Watson** (se ordem temporal).
- **Quando:** desfecho contínuo; relação linear; resíduos normais; homocedasticidade; independência.
- **Onde:** predizer score a partir de horas de estudo.
- **Conclusões:** predição/associação; não causalidade sem desenho experimental.

## 5.2. Regressão linear múltipla

- **Porquê:** múltiplos preditores e controlo de confundidores.
- **Como:** Y = β0 + ΣβkXk + ε; reportar β, IC95%, R² ajustado, F.
- **Diagnósticos:** **VIF** (multicolinearidade), **Cook's D**, resíduos, Durbin-Watson, leverage.
- **Quando:** desfecho contínuo; múltiplos preditores; pressupostos de regressão.
- **Onde:** controlar género, idade e escola ao estimar o efeito de uma variável.
- **Conclusões:** β significativo → preditor associado independentemente dos restantes.

## 5.3. Regressão logística

- **Porquê:** desfecho binário/categórico; estimar OR.
- **Como:** logit(P) = β0 + ΣβkXk; reportar β, OR com IC95%, χ² do modelo, pseudo-R², AUC.
- **Pressupostos/diagnósticos:** linearidade do logit (Box-Tidwell), **eventos por variável (EPV ≥ 10)**, verificar **separação completa/quase-completa**, multicolinearidade (VIF), e **calibração** (Hosmer-Lemeshow, Brier, curvas de calibração) além do AUC.
- **Onde:** predizer retenção/abandono; presença/ausência de doença; aprovação/reprovação.
- **Conclusões:** OR > 1/< 1; OR significativo → associação; AUC = discriminação.

## 5.4. Regressão de Poisson / binomial negativa

- **Porquê:** desfechos de contagem.
- **Como:** log(λ) = β0 + ΣβkXk; reportar β, RR/razão de taxas com IC95%.
- **Pressuposto:** testar **sobredispersão** (Pearson χ²/gl > 1–1,5 ou teste de **Cameron-Trivedi**); se presente, usar **binomial negativa**; considerar modelos **zero-inflados** se excesso de zeros.
- **Quando:** desfecho de contagem; sobredispersão → binomial negativa.
- **Onde:** nº de faltas; nº de incidentes; nº de publicações.
- **Conclusões:** RR > 1 → taxa mais elevada.
