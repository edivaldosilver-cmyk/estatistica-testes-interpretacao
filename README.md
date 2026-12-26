\# estatistica-testes-interpretacao



\[!\[License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

\[!\[OpenCode Skill](https://img.shields.io/badge/OpenCode-Skill-blue)](https://opencode.ai)



Skill para agentes OpenCode que serve como guia operacional de testes estatísticos em investigação quantitativa em português.



> \*\*Nota:\*\* este skill é um \*\*guia descritivo\*\* (Markdown lido pelo agente), não uma biblioteca de código. Descreve, para cada teste, o porquê, o como, o quando, o onde e o que concluir. A execução efetiva é feita pelo agente com as ferramentas disponíveis (Python/R/SPSS) ou pelo utilizador.



\## Requisitos



\- \[OpenCode](https://opencode.ai) instalado

\- Nenhuma dependência de código — o skill é um ficheiro `SKILL.md`



\## O que faz



Para cada teste estatístico, responde a cinco perguntas:



\- \*\*Porquê\*\* — que hipóteses testa e que pressupostos exige

\- \*\*Como\*\* — estatística de teste, fórmula, implementação

\- \*\*Quando\*\* — condições de aplicação

\- \*\*Onde\*\* — contexto típico de uso

\- \*\*Que conclusões\*\* — como ler p-valor, tamanho de efeito e IC95%



\## Cobertura



| Família | Testes |

|---|---|

| Comparação de médias (2 grupos) | \*t\* de Student, \*t\* de Welch, \*t\* emparelhado, Mann-Whitney \*U\*, Wilcoxon |

| Comparação de médias (3+ grupos) | ANOVA one-way, ANOVA de Welch, Kruskal-Wallis, ANOVA de medidas repetidas, Friedman |

| Associação entre categóricas | Qui-quadrado, Fisher, \*V\* de Cramer |

| Correlação | Pearson, Spearman, Kendall |

| Predição e modelação | Regressão linear simples/múltipla, logística, Poisson/binomial negativa |

| Consistência interna | Alfa de Cronbach, ómega de McDonald |

| Pressupostos | Shapiro-Wilk, Levene, Kolmogorov-Smirnov |



\## Norma linguística



\- Padrão: \*\*pt-PT\*\* (`norma: pt-pt` no frontmatter).

\- Se o texto de entrada estiver integralmente em \*\*pt-BR\*\*, a variedade do original é preservada.

\- Não misturar as duas variedades no mesmo texto.



\## Instalação



\### Linux / macOS



```bash

mkdir -p \~/.config/opencode/skills/estatistica-testes-interpretacao

cp SKILL.md \~/.config/opencode/skills/estatistica-testes-interpretacao/SKILL.md

