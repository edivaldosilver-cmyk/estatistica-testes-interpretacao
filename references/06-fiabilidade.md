# Família 6 — Consistência Interna e Fiabilidade
# Family 6 — Internal Consistency and Reliability

## 6.1. Alfa de Cronbach

- **Porquê:** estimar consistência interna / fiabilidade de um conjunto de itens.
- **Como:** α = (k/(k−1))·(1 − Σσ²i/σ²t); reportar α com **IC95% (Feldt ou bootstrap)**.
- **Correções conceptuais importantes:**
  - α **não testa unidimensionalidade**; assume **tau-equivalência** e é **limite inferior** da fiabilidade.
  - α > 0,95 pode indicar **redundância** de itens.
  - Para unidimensionalidade, usar análise fatorial/CFA; para fiabilidade sem tau-equivalência, usar **ómega de McDonald**.
- **Quando:** itens contínuos/Likert, após inversão de itens reversos.
- **Onde:** validação de escalas; verificação de compósitos.
- **Conclusões:** α ≥ 0,70 aceitável; ≥ 0,80 bom; ≥ 0,90 excelente; < 0,70 questionável.

## 6.2. Ómega de McDonald

- **Porquê:** fiabilidade baseada em cargas fatoriais, sem assumir tau-equivalência.
- **Como:** ω = (Σλi)² / ((Σλi)² + Σθii). Em escalas multidimensionais, distinguir **ω total** e **ω hierárquico (ω_h)** por fator.
- **Quando:** itens com cargas fatoriais desiguais; escalas multidimensionais.
- **Onde:** complemento ao alfa; validação psicométrica.
- **Conclusões:** mesmos limiares do alfa; frequentemente mais preciso (Hayes & Coutts, 2020).
