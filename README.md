# estatistica-testes-interpretacao

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenCode Skill](https://img.shields.io/badge/OpenCode-Skill-blue)](https://opencode.ai)

Skill para agentes OpenCode: guia operacional de testes estatísticos em investigação quantitativa em português.

> **Nota:** skill descritivo (Markdown). A execução efetiva é feita pelo agente com Python/R/SPSS ou pelo utilizador.

## Quick start (3 linhas)

```bash
# Linux / macOS
bash install.sh
```

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Invocação explícita no OpenCode: `@estatistica-testes-interpretacao`.

## Requisitos

- [OpenCode](https://opencode.ai)
- Windows PowerShell 5.1+/7+, ou bash (Linux/macOS)
- Sem dependências de código para instalar o skill

## O que faz

Para cada teste, responde a: **Porquê**, **Como**, **Quando**, **Onde**, **Que conclusões** (com p, **IC95% do efeito/estimativa** e tamanho de efeito).

## Estrutura

```text
estatistica-testes-interpretacao/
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
│   └── templates/relatorio.md
├── examples/
│   ├── dataset_sintetico.csv
│   └── analise_exemplo.py
├── scripts/
│   ├── validate.mjs
│   └── verify_examples.py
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

## Norma linguística

- Padrão **pt-PT** (`norma: pt-pt`, campo descritivo). Preserva pt-BR se o texto de entrada for integralmente pt-BR.

## Instalação detalhada

### Windows

```powershell
Unblock-File .\install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

O `install.ps1` cria backup `.bak` com timestamp se já existir versão instalada, copia `SKILL.md` e `references/`, grava em UTF-8 sem BOM e verifica os primeiros bytes.

### Linux / macOS

```bash
chmod +x install.sh
./install.sh
```

O `install.sh` tem paridade: backup `.bak`, cópia de `SKILL.md` e `references/`, e verificação de ausência de BOM.

### Instalação por projeto

Copiar `SKILL.md` e `references/` para `.opencode/skills/estatistica-testes-interpretacao/`.

### Desinstalação

```bash
rm -rf ~/.config/opencode/skills/estatistica-testes-interpretacao
```

## Exemplo de saída

n₁ = 47 (Feminino), n₂ = 53 (Masculino); Shapiro Feminino p = 0,08, Masculino p = 0,04; Levene p = 0,03 → Mann-Whitney U ≈ 1042,5; p = 0,16; r = 0,14; IC95% de r ≈ [−0,06; 0,33]. Associação, não causalidade; dados sintéticos.

## Referências e Validação

Ver secção final de `SKILL.md` (15 referências com DOI). CI em `.github/workflows/validate.yml` valida Markdown, frontmatter, instalação (Ubuntu/Windows) e exemplo.

## Licença

MIT — ver [LICENSE](LICENSE).
