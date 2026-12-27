# stats-skills-pt

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-blue)](https://agentskills.io)
[![Multi-agent](https://img.shields.io/badge/Agentes-OpenCode_%7C_Claude_Code_%7C_Codex_%7C_Cursor_%7C_Gemini_CLI_%7C_Copilot-green)](https://agentskills.io/specification)

Skill **multiagente** no formato aberto [Agent Skills](https://agentskills.io/specification) (`SKILL.md` + `references/`): guia operacional de testes estatísticos em investigação quantitativa em português. Funciona em qualquer agente compatível com o formato — não depende de recursos específicos do OpenCode.

> **Nota:** skill descritivo (Markdown puro). A execução efetiva é feita pelo agente com Python/R/SPSS ou pelo utilizador.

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
- O `SKILL.md` segue estritamente a especificação Agent Skills: `name` igual ao nome da pasta, `description` ≤ 1024 caracteres, campos opcionais padrão (`license`, `compatibility`, `metadata`) e restantes dados em `metadata`.
- A `description` foi escrita para os agentes decisores (discovery automático) e referências de ficheiros usam caminhos relativos à raiz da skill.

## O que faz

Para cada teste, responde a: **Porquê**, **Como**, **Quando**, **Onde**, **Que conclusões** (com p, **IC95% do efeito/estimativa** e tamanho de efeito).

## Estrutura

```text
stats-skills-pt/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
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
└── .github/workflows/validate.yml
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

Fórmulas-chave (Spearman com empates, Kendall τ_b, Mann-Whitney *r* = |*Z*|/√*N*, ε², V de Cramér corrigido por Bergsma, McNemar, alfa de Cronbach) são verificadas em CI pelo `scripts/verify_formulas.py` contra SciPy, statsmodels e pingouin. O template de relatório está em `references/templates/relatorio.md`.

## Norma linguística

- Padrão **pt-PT** (`metadata.norma: pt-pt`, campo descritivo de portabilidade). Preserva pt-BR se o texto de entrada for integralmente pt-BR.

## Instalação detalhada

Os dois instaladores aceitam os mesmos alvos (`opencode`, `claude`, `codex`, `gemini`, `cursor`, `copilot`, `agents`, `all`). Sem alvos, instalam apenas no OpenCode (compatível com versões anteriores). Em todos os casos: backup `.bak` com timestamp se já existir versão instalada, cópia de `SKILL.md` e `references/`, e verificação de ausência de BOM.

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

Usar `--project` (Linux/macOS) ou `-Project` (Windows), ou copiar `SKILL.md` e `references/` manualmente para `<projeto>/.opencode/skills/stats-skills-pt/` (OpenCode), `.claude/skills/stats-skills-pt/` (Claude Code) ou `.agents/skills/stats-skills-pt/` (Codex, Cursor, Gemini CLI, Copilot, Antigravity).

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

n₁ = 47 (Feminino), n₂ = 53 (Masculino); Shapiro Feminino p = 0,08, Masculino p = 0,04; Levene p = 0,03 → Mann-Whitney U ≈ 1042,5; p = 0,16; r = 0,14; IC95% de r ≈ [−0,06; 0,33]. Associação, não causalidade; dados sintéticos.

## Referências e Validação

Ver secção final de `SKILL.md` (15 referências com DOI). CI em `.github/workflows/validate.yml` valida Markdown, frontmatter (especificação Agent Skills), instalação multiagente global e por projeto (Ubuntu/Windows), exemplo reprodutível e fórmulas comparadas com SciPy, statsmodels e pingouin.

## Licença

MIT — ver [LICENSE](LICENSE).
