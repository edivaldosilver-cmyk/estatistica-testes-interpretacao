# Contribuir

Obrigado por querer melhorar o `stats-skills-pt`.

## Antes de começar

1. Abrir uma issue (usar os templates de bug/feature) a descrever a melhoria ou correção, com exemplos concretos.
2. Para alterações estatísticas, indicar a referência (com DOI, se possível) e o racional.
3. Manter a coerência com as **Regras Obrigatórias** e o **Formato de Saída** de `SKILL.md`.

## Desenvolvimento local

Requisitos: Node.js 22+, Python 3.10+ e bash (Linux/macOS) ou PowerShell 5.1+/7+ (Windows).

```bash
npx --yes markdownlint-cli2 "**/*.md"
node scripts/validate.mjs
python3 scripts/verify_examples.py

# verificação de fórmulas (offline)
python3 scripts/verify_formulas.py

# verificação contra implementações de referência (opcional localmente; obrigatória no CI)
python3 -m pip install scipy statsmodels pingouin
python3 scripts/verify_formulas.py --require-reference

# instaladores (Linux/macOS)
bash -n install.sh
TMPHOME="$(mktemp -d)"; HOME="$TMPHOME" bash install.sh all; rm -rf "$TMPHOME"
```

No Windows: `./install.ps1 all` e confirmar os ficheiros em `$HOME\.claude\skills\stats-skills-pt\`, `$HOME\.agents\skills\stats-skills-pt\`, etc.

## Regras para pull requests

- Ficheiros de texto em **UTF-8 sem BOM**; Markdown conforme `.markdownlint-cli2.jsonc`.
- Manter o `SKILL.md` conciso: detalhe técnico vai para `references/`, referenciado por caminho relativo.
- Ao alterar fórmulas, atualizar/acrescentar verificações em `scripts/verify_formulas.py` e o exemplo em `examples/` se aplicável.
- Atualizar `CHANGELOG.md` (secção `## [versão] - AAAA-MM-DD`), `metadata.version` em `SKILL.md` e `version` em `CITATION.cff` de forma sincronizada (o validador verifica).
- Ao criar/alteração de ficheiros de referência, atualizar o índice em `SKILL.md` e a estrutura no `README.md`.
- Descrever no PR o que mudou, porquê e como foi testado.
