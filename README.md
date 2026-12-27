# estatistica-testes-interpretacao

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenCode Skill](https://img.shields.io/badge/OpenCode-Skill-blue)](https://opencode.ai)

Skill para agentes OpenCode que serve como **guia operacional de testes estatísticos** em investigação quantitativa, em português.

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

Além dos testes, o guia inclui:

- **Protocolo de escolha** — fluxo de decisão antes de correr qualquer teste
- **Leitura crítica** — o que o p-valor (não) significa, tamanho de efeito, IC95%, poder
- **Pressupostos e diagnóstico** — Shapiro-Wilk, Levene, Kolmogorov-Smirnov, VIF, Durbin-Watson, esfericidade
- **Checklist de reporte** — 10 pontos para passar antes de entregar a análise

## Cobertura

| Família | Testes |
|---|---|
| Comparação de médias (2 grupos) | *t* de Student, *t* de Welch, *t* emparelhado, Mann-Whitney *U*, Wilcoxon |
| Comparação de médias (3+ grupos) | ANOVA one-way, ANOVA de Welch, Kruskal-Wallis, ANOVA de medidas repetidas, Friedman |
| Associação entre categóricas | Qui-quadrado, Fisher, *V* de Cramér |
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

Ou manualmente:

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

### Verificar

```bash
ls ~/.config/opencode/skills/estatistica-testes-interpretacao/SKILL.md
```

Depois de instalar, **reinicia o OpenCode** para a skill ficar disponível.

## Estrutura do repositório

| Ficheiro | Descrição |
|---|---|
| `SKILL.md` | O guia — núcleo do projecto |
| `README.md` | Este ficheiro |
| `install.ps1` | Instalação automática em Windows |
| `LICENSE` | MIT |

## Uso

Pergunta ao agente, por exemplo:

- *"Tenho 3 grupos e uma DV contínua, não normal. Que teste uso?"*
- *"t(38) = 2,41, p = .02, como interpreto?"*
- *"Alfa de Cronbach de 0,63 — o que faço?"*
- *"Escreve a secção de resultados deste teste em português europeu."*

## Licença

MIT — ver [LICENSE](LICENSE).
