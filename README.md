# estatistica-testes-interpretacao

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenCode Skill](https://img.shields.io/badge/OpenCode-Skill-blue)](https://opencode.ai)

Skill para agentes OpenCode que serve como guia operacional de testes estatísticos em investigação quantitativa em português.

> **Nota:** este skill é um **guia descritivo** (Markdown lido pelo agente), não uma biblioteca de código. Descreve, para cada teste, o porquê, o como, o quando, o onde e o que concluir. A execução efetiva é feita pelo agente com as ferramentas disponíveis (Python/R/SPSS) ou pelo utilizador.

## Requisitos

- [OpenCode](https://opencode.ai) instalado
- Nenhuma dependência de código — o skill é um ficheiro `SKILL.md`

## O que faz

Para cada teste estatístico, responde a cinco perguntas:

- **Porquê** — que hipóteses testa e que pressupostos exige
- **Como** — estatística de teste, fórmula, implementação
- **Quando** — condições de aplicação
- **Onde** — contexto típico de uso
- **Que conclusões** — como ler p-valor, tamanho de efeito e IC95%

## Cobertura

| Família | Testes |
|---|---|
| Comparação de médias (2 grupos) | *t* de Student, *t* de Welch, *t* emparelhado, Mann-Whitney *U*, Wilcoxon |
| Comparação de médias (3+ grupos) | ANOVA one-way, ANOVA de Welch, Kruskal-Wallis, ANOVA de medidas repetidas, Friedman |
| Associação entre categóricas | Qui-quadrado, Fisher, *V* de Cramer |
| Correlação | Pearson, Spearman, Kendall |
| Predição e modelação | Regressão linear simples/múltipla, logística, Poisson/binomial negativa |
| Consistência interna | Alfa de Cronbach, ómega de McDonald |
| Pressupostos | Shapiro-Wilk, Levene, Kolmogorov-Smirnov |

## Norma linguística

- Padrão: **pt-PT** (`norma: pt-pt` no frontmatter).
- Se o texto de entrada estiver integralmente em **pt-BR**, a variedade do original é preservada.
- Não misturar as duas variedades no mesmo texto.

## Instalação

### Windows (PowerShell)

```powershell
.\install.ps1
```

O script cria a pasta de destino, copia o `SKILL.md` em UTF-8 sem BOM e faz backup da versão anterior, se existir. Alternativa manual:

```powershell
$dest = "$env:USERPROFILE\.config\opencode\skills\estatistica-testes-interpretacao"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item .\SKILL.md "$dest\SKILL.md" -Force
```

### Linux / macOS

```bash
mkdir -p ~/.config/opencode/skills/estatistica-testes-interpretacao
cp SKILL.md ~/.config/opencode/skills/estatistica-testes-interpretacao/SKILL.md
```

Depois de instalar em qualquer plataforma, **reinicia o OpenCode** para a skill ficar disponível.

## Uso

Depois de instalado, o skill é ativado automaticamente quando o utilizador pedir para escolher, aplicar ou interpretar testes estatísticos, ou quando entregar dados/tabelas para análise inferencial.

Exemplos de pedidos:

"Que teste uso para comparar a autoeficácia entre géneros?"

"Interpreta esta tabela de resultados."

"Os pressupostos permitem ANOVA? Se não, qual a alternativa?"

"Reporta o teste com estatística, gl, p, IC95% e tamanho de efeito."

## Regras principais

Pressupostos primeiro — nunca recomendar teste sem verificar normalidade, homocedasticidade, independência, contagens esperadas.

P-valor não é tudo — reportar sempre estatística, gl, p, IC95% e tamanho de efeito.

Significância ≠ importância — tamanho de efeito obrigatório.

Não-significativo ≠ ausência de efeito — p > 0,05 significa "sem evidência suficiente contra H0".

Correlação ≠ causalidade — em estudos transversais, declarar "associação, não causalidade".

Múltiplas comparações — corrigir p (Bonferroni, Holm, Benjamini-Hochberg).

Tamanho de efeito obrigatório — *d* de Cohen, η²/ω², V de Cramer, *r*/ρ, OR/RR, *g*.

Dados sintéticos — análise só valida o pipeline, sem conclusões substantivas.

## Estrutura

```
estatistica-testes-interpretacao/
├── SKILL.md          # ficheiro operacional (lido pelo agente)
├── README.md         # este ficheiro (para humanos)
├── LICENSE           # MIT
├── .gitignore
└── install.ps1       # instalador Windows (UTF-8 sem BOM)
```

## Exemplo de saída

Pergunta: "Há diferença na autoeficácia entre géneros?"

Resposta do skill (exemplo ilustrativo com dados sintéticos):

Pressupostos: Shapiro-Wilk por grupo → Feminino *p* = 0,08 (OK); Masculino *p* = 0,04 (rejeitado). Levene → *p* = 0,03 (variâncias desiguais).

Decisão: normalidade rejeitada num grupo + variâncias desiguais → Mann-Whitney U (não paramétrico).

Resultado: U = 1085,5; *p* = 0,16; *r* = 0,14 (pequeno).

Interpretação: não há evidência de diferença estatisticamente significativa na distribuição da autoeficácia entre géneros (*p* > 0,05). O tamanho de efeito é pequeno (*r* = 0,14). Trata-se de uma associação, não de uma relação causal.

## Notas de implementação

Python: scipy.stats (testes), statsmodels (regressão), pingouin (efeitos e pós-testes).

R: t.test(), wilcox.test(), chisq.test(), fisher.test(), aov(), kruskal.test(), cor.test(), lm(), glm(), psych::alpha().

SPSS: menus Analyze → Compare Means / Descriptives / Regression; verificar pressupostos em Explore.

Reporte sempre: estatística, gl, *p*, IC95%, tamanho de efeito. Nunca apenas *p*.

## Contribuir

Abrir uma issue com a sugestão ou correção.

Enviar pull request com alterações ao SKILL.md ou README.md.

Manter a coerência com as regras obrigatórias do SKILL.md.

## Versão

1.0.0 — versão inicial: 7 famílias de testes, árvore de decisão, regras obrigatórias, exemplo de aplicação.

## Licença

MIT — ver LICENSE.
