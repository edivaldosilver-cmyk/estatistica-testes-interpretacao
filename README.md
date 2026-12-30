# stats-skills-pt

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![validate](https://github.com/edivaldosilver-cmyk/stats-skills-pt/actions/workflows/validate.yml/badge.svg)](https://github.com/edivaldosilver-cmyk/stats-skills-pt/actions/workflows/validate.yml)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-blue)](https://agentskills.io)
[![Multi-agent](https://img.shields.io/badge/Agentes-OpenCode_%7C_Claude_Code_%7C_Codex_%7C_Cursor_%7C_Gemini_CLI_%7C_Copilot-green)](https://agentskills.io/specification)

Skill **multiagente** no formato aberto [Agent Skills](https://agentskills.io/specification) (`SKILL.md` + `references/`): guia operacional de testes estatísticos em investigação quantitativa em português. Funciona em qualquer agente compatível com o formato — não depende de recursos específicos do OpenCode.

> **English summary:** Multi-agent Agent Skill (pt-PT/pt-BR) for selecting, applying and interpreting statistical tests: 27 tests in 7 families, assumptions, formulas, 95% CIs, effect sizes, power/sample-size formulas, common pitfalls, DOI references and a reproducible example. Compatible with OpenCode, Claude Code, Codex CLI, Cursor, Gemini CLI, GitHub Copilot and other Agent Skills clients. See installation instructions below (outputs in Portuguese).

**Nota:** skill descritivo (Markdown puro). A execução efetiva é feita pelo agente com Python/R/SPSS ou pelo utilizador.

## Quick start (3 linhas)

```bash
# Linux / macOS — instala no OpenCode (padrão)
bash install.sh

# Linux / macOS — instala em todos os agentes suportados
bash install.sh all
```

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy Bypass -File .\install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1 all
```

Invocação explícita: `@stats-skills-pt` no OpenCode, `/stats-skills-pt` no Claude Code, `$stats-skills-pt` no Codex CLI. Nos restantes agentes a skill é ativada automaticamente pela `description` (também aceita pedido direto por nome).

## Requisitos

- Qualquer agente compatível com [Agent Skills](https://agentskills.io/specification) (ver tabela abaixo) — OpenCode, Claude Code, Codex CLI, Gemini CLI, Cursor, GitHub Copilot, Antigravity, OpenClaw e outros
- Windows PowerShell 5.1+/7+, ou bash (Linux/macOS) para o instalador
- Sem dependências de código para instalar ou usar o skill

## Compatibilidade multiagente

| Agente | Alvo (`install.sh` / `install.ps1`) | Global (predefinição) | Projeto (`--project` / `-Project`) |
| --- | --- | --- | --- |
| OpenCode | `opencode` (padrão) | `~/.config/opencode/skills/stats-skills-pt/` | `.opencode/skills/stats-skills-pt/` |
| Claude Code | `claude` | `~/.claude/skills/stats-skills-pt/` | `.claude/skills/stats-skills-pt/` |
| Codex CLI | `codex` | `~/.codex/skills/stats-skills-pt/` | `.codex/skills/stats-skills-pt/` |
| Gemini CLI | `gemini` | `~/.gemini/skills/stats-skills-pt/` | `.gemini/skills/stats-skills-pt/` |
| Cursor | `cursor` | `~/.cursor/skills/stats-skills-pt/` | `.cursor/skills/stats-skills-pt/` |
| GitHub Copilot | `copilot` | `~/.copilot/skills/stats-skills-pt/` | `.copilot/skills/stats-skills-pt/` |
| Compartilhado (`.agents`) | `agents` | `~/.agents/skills/stats-skills-pt/` | `.agents/skills/stats-skills-pt/` |
| Todos | `all` | instala em todos os alvos acima | — |

- A pasta `.agents/skills/` é lida por Codex, Cursor, Gemini CLI, Copilot e Antigravity — uma única cópia serve esses agentes.
- O Claude Code lê `.claude/skills/`; o OpenCode lê `~/.config/opencode/skills/` (global) e `.opencode/skills/` (projeto).
- **Cursor:** algumas versões só leem skills a nível de projeto; nesse caso usar `./install.sh cursor --project` (ou `-Project` no Windows) dentro do repositório do projeto.
- O `SKILL.md` segue estritamente a especificação Agent Skills: `name` igual ao nome da pasta, `description` ≤ 1024 caracteres, campos opcionais padrão (`license`, `compatibility`, `metadata`) e restantes dados em `metadata`.
- A `description` foi escrita para os agentes decisores (discovery automático) e referências de ficheiros usam caminhos relativos à raiz da skill.
- O CI testa formato e instaladores (todos os diretórios, arquivos e backups); a descoberta/ativação automática em cada agente real depende da implementação de Agent Skills desse agente e deve ser confirmada com um pedido de teste após instalar.

## O que faz

Para cada teste, responde a: **Porquê**, **Como**, **Quando**, **Onde**, **Que conclusões** (com p, **IC95% do efeito/estimativa** e tamanho de efeito).

### Fluxograma de Decisão Rápida (Guia Visual)

```mermaid
graph TD
    A[Tipo de Variável / Pergunta] --> B{Comparar Grupos?}
    A --> C{Relação / Associação?}
    A --> D{Predição / Modelação?}
    A --> E{Fiabilidade / Consistência?}

    B -->|2 Grupos| B1{Independentes ou Emparelhados?}
    B1 -->|Independentes| B11[Paramétrico: t Student / Welch<br/>Não paramétrico: Mann-Whitney U]
    B1 -->|Emparelhados| B12[Paramétrico: t emparelhado<br/>Não paramétrico: Wilcoxon]
    
    B -->|3+ Grupos| B2[Paramétrico: ANOVA / Welch<br/>Não paramétrico: Kruskal-Wallis / Friedman]

    C -->|Categóricas| C1[Qui-quadrado / Fisher / McNemar]
    C -->|Contínuas| C2[Pearson / Spearman / Kendall tau]

    D -->|Contínua (Métrica)| D1[Regressão Linear Simples / Múltipla]
    D -->|Binária / Categórica| D2[Regressão Logística]

    E -->|Itens de Escala| E1[Alfa de Cronbach / Ómega de McDonald]
```

## Estrutura

```text
stats-skills-pt/
├── SKILL.md
├── README.md
├── LICENSE
├── CITATION.cff
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── install.ps1
├── install.sh
├── references/
│   ├── 01-comparacao-2-grupos.md
│   ├── 02-comparacao-3-grupos.md
│   ├── 03-categoricas.md
│   ├── 04-correlacao.md
│   ├── 05-regressao.md
│   ├── 06-fiabilidade.md
│   ├── 07-pressupostos.md
│   ├── 08-poder-e-erros-comuns.md
│   └── templates/relatorio.md
├── examples/
│   ├── dataset_sintetico.csv
│   └── analise_exemplo.py
├── scripts/
│   ├── validate.mjs
│   ├── verify_examples.py
│   └── verify_formulas.py
└── .github/
    ├── ISSUE_TEMPLATE/
    │   ├── bug_report.yml
    │   └── feature_request.yml
    ├── pull_request_template.md
    └── workflows/validate.yml
```

## Cobertura (27 testes + diagnósticos)

| Família | Testes |
| --- | --- |
| 2 grupos | t Student, t Welch (padrão), t emparelhado (d_z/d_av), Mann-Whitney U, Wilcoxon |
| 3+ grupos | ANOVA, ANOVA Welch, Kruskal-Wallis, RM-ANOVA (Mauchly/GG/HF), Friedman (+Wilcoxon), ANCOVA/Fatorial |
| Categóricas | Qui-quadrado (Yates 2×2, Cochran), Fisher (2×2 e r×c Monte Carlo), V de Cramér (Bergsma), McNemar |
| Correlação | Pearson, Spearman (empates), Kendall τ_b |
| Regressão | Linear simples/múltipla (VIF, Cook's D, DW), Logística (EPV, calibração), Poisson/BN (sobredispersão, zero-inflada) |
| Fiabilidade | Alfa de Cronbach (Feldt/bootstrap), Ómega de McDonald (ω e ω_h) |
| Pressupostos | Shapiro-Wilk (3≤n≤5000 + Q-Q), Levene/BF, KS-Lilliefors |
| Poder e erros comuns | Fórmulas de n/poder (médias, proporções, correlação, ANOVA, χ²), G*Power/pwr/statsmodels e checklist de erros |

Fórmulas-chave (Spearman com empates, Kendall τ_b, Mann-Whitney *r* = |*Z*|/√*N*, t Student/Welch/emparelhado, ANOVA F/η²/ω², Kruskal-Wallis H/ε², χ²/Yates, V de Cramér e Bergsma, Fisher exato, McNemar, alfa de Cronbach) são verificadas em CI pelo `scripts/verify_formulas.py` contra SciPy, statsmodels e pingouin. **Âmbito:** a verificação automática cobre as fórmulas implementadas no script; não inclui RM-ANOVA (Greenhouse-Geisser/Huynh-Feldt), ANCOVA, regressão logística/Poisson/BN, Fisher r×c por Monte Carlo nem IC de Cronbach por Feldt/bootstrap — esses tópicos são documentados nas referências e validados manualmente/por software. O template de relatório está em `references/templates/relatorio.md`.

## Norma linguística

- Padrão **pt-PT** (`metadata.norma: pt-pt`, campo descritivo de portabilidade). Preserva pt-BR se o texto de entrada for integralmente pt-BR.

## Instalação detalhada

Os dois instaladores aceitam os mesmos alvos (`opencode`, `claude`, `codex`, `gemini`, `cursor`, `copilot`, `agents`, `all`). Sem alvos, instalam apenas no OpenCode (compatível com versões anteriores). Em todos os casos: backup `.bak` com timestamp se já existir versão instalada, cópia de `SKILL.md`, `references/` e `examples/`, e verificação de ausência de BOM.

### Linux / macOS

```bash
chmod +x install.sh
./install.sh                    # OpenCode (padrão)
./install.sh claude codex       # apenas os agentes indicados
./install.sh agents             # pasta compartilhada ~/.agents/skills/
./install.sh all                # todos os agentes suportados
./install.sh claude --project   # instalação por projeto (diretório atual)
./install.sh --help
```

### Windows

```powershell
Unblock-File .\install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1                     # OpenCode (padrão)
powershell -ExecutionPolicy Bypass -File .\install.ps1 claude, codex       # apenas os agentes indicados
powershell -ExecutionPolicy Bypass -File .\install.ps1 all                 # todos os agentes
powershell -ExecutionPolicy Bypass -File .\install.ps1 claude -Project     # instalação por projeto
```

### Instalação por projeto

Usar `--project` (Linux/macOS) ou `-Project` (Windows), ou copiar `SKILL.md`, `references/` e `examples/` manualmente para `<projeto>/.opencode/skills/stats-skills-pt/` (OpenCode), `.claude/skills/stats-skills-pt/` (Claude Code) ou `.agents/skills/stats-skills-pt/` (Codex, Cursor, Gemini CLI, Copilot, Antigravity).

### Desinstalação

```bash
# Apenas OpenCode (global)
rm -rf ~/.config/opencode/skills/stats-skills-pt

# Todos os agentes (global)
for d in .config/opencode .claude .codex .gemini .cursor .copilot .agents; do
  rm -rf "$HOME/$d/skills/stats-skills-pt"
done
```

Para instalações por projeto, apagar a pasta `skills/stats-skills-pt` dentro de `.opencode`, `.claude`, `.codex`, `.gemini`, `.cursor`, `.copilot` ou `.agents` conforme o agente.

## Exemplo de saída

Exemplo ilustrativo do `SKILL.md` (valores hipotéticos, não corresponde ao dataset do repositório): n₁ = 47 (Feminino), n₂ = 53 (Masculino); Shapiro Feminino p = 0,08, Masculino p = 0,04; Levene p = 0,03 → Mann-Whitney U ≈ 1042,5; p = 0,16; r = 0,14; IC95% de r ≈ [−0,06; 0,33]. Associação, não causalidade; dados sintéticos.

Exemplo reprodutível do repositório (`examples/dataset_sintetico.csv`, n = 20/20): Mann-Whitney U = 114,0; p ≈ 0,014; r = 0,39; IC95% de r (Fisher) ≈ [0,09; 0,62]; dados sintéticos — valida apenas o pipeline (`examples/analise_exemplo.py`).

## Referências e Validação

Ver secção final de `SKILL.md` (15 referências com DOI). CI em `.github/workflows/validate.yml` valida Markdown, frontmatter (especificação Agent Skills), instalação multiagente global e por projeto (Ubuntu/Windows, incluindo `examples/`), exemplo reprodutível e fórmulas comparadas com SciPy, statsmodels e pingouin. Os assets de cada release incluem um zip do skill pronto a instalar.

## Citação

Se usar o skill em trabalho académico ou investigação, cite-o conforme `CITATION.cff`:

```text
edivaldosilver-cmyk. (2026). stats-skills-pt — Skill multiagente de testes
estatísticos (pt-PT/pt-BR) (Versão 1.3.1) [Software]. MIT.
https://github.com/edivaldosilver-cmyk/stats-skills-pt
```

## Contribuir, segurança e conduta

- [CONTRIBUTING.md](CONTRIBUTING.md) — desenvolvimento local, validações e regras para pull requests.
- [SECURITY.md](SECURITY.md) — comunicação privada de vulnerabilidades e boas práticas com dados.
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — código de conduta da comunidade.

## Licença

MIT — ver [LICENSE](LICENSE).
