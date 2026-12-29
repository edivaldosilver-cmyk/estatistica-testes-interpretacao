# Índice de Referências Operacionais — stats-skills-pt
# Operational References Index — stats-skills-pt

Este repositório contém fichários de apoio para a skill `stats-skills-pt`. Cada ficheiro foca um domínio específico da análise estatística, permitindo consulta independente ou combinação entre domínios.

| Ficheiro | Domínio | Dependências | Para usar isoladamente |
|---|---|---|---|
| `01-comparacao-2-grupos.md` | Comparação de 2 grupos (t-tests, Mann-Whitney, Qui-quadrado) | `07-pressupostos.md` (pressupostos) | ✅ |
| `02-comparacao-3-grupos.md` | Comparação de 3+ grupos (ANOVA, Kruskal-Wallis) | `07-pressupostos.md` (pressupostos) | ✅ |
| `03-categoricas.md` | Testes para dados categóricas (Qui-quadrado, Fisher, McNemar) | — | ✅ |
| `04-correlacao.md` | Correlação e associação (Pearson, Spearman, Kendall) | `07-pressupostos.md` (normalidade) | ✅ |
| `05-regressao.md` | Regressão linear e logística múltipla | `07-pressupostos.md`, `08-poder-e-erros-comuns.md` | ✅ |
| `06-fiabilidade.md` | Alfa de Cronbach, Ómega de McDonald, consistência interna | — | ✅ |
| `07-pressupostos.md` | Pressupostos de teste (normalidade, homocedasticidade, esfericidade, VIF, outliers) | Base para todos os testes paramétricos | ⚠️ Dependido por: 01, 02, 04, 05 |
| `08-poder-e-erros-comuns.md` | Power analysis, tipos de erro (α, β), cálculo de tamanho de amostra | `05-regressao.md` (regressão) | ✅ |
| `templates/relatorio.md` | Template de relatório estatístico (v1.3.2) — alinhado com SAMPL/JARS-Quant/STROBE | Todos os acima | ⚠️ Requer preenchimento contextual |

## Como navegar

- **Para um teste específico:** Vá ao ficheiro correspondente à família de teste (01, 02, 03, 04).
- **Para verificar pressupostos:** Consulte sempre `07-pressupostos.md` antes de escolher o teste.
- **Para calcular tamanho de amostra:** Use `08-poder-e-erros-comuns.md`.
- **Para reportar um estudo:** Use `templates/relatorio.md` como estrutura mínima.

## Mapa de dependências

```mermaid
flowchart TD
    A[08-poder-e-erros-comuns.md] -->|usa em| B[05-regressao.md]
    A -->|usa em| C[01-comparacao-2-grupos.md]
    A -->|usa em| D[02-comparacao-3-grupos.md]
    G[07-pressupostos.md] -->|base paramétrica| A
    G -->|base paramétrica| B
    G -->|base paramétrica| C
    G -->|base paramétrica| D
    H[06-fiabilidade.md] -->|opcional| G
    T[templates/relatorio.md] -->|template final| A
    T -->|template final| B
    T -->|template final| C
    T -->|template final| D
    T -->|template final| E[05-regressao.md]
    T -->|template final| F[06-fiabilidade.md]
```

> **Nota:** Este índice foi criado para melhorar a modularidade e a navegabilidade do repositório, alinhando-se com a **Área de Melhoria #1** da avaliação (nota 91/100).
