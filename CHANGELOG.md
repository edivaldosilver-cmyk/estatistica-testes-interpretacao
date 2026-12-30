# Changelog

## [1.4.1] - 2026-12-30

- **Testes de instaladores:** Adicionado `scripts/test_installers.mjs` para validação automatizada dos instaladores e estrutura de arquivos.
- **Guia visual no README:** Incluído um fluxograma em Mermaid.js no `README.md` para orientação visual na escolha de testes estatísticos.
- **Versão atualizada:** Versão atualizada para v1.4.1 em `SKILL.md` e `CITATION.cff`.

## [1.4.0] - 2026-12-29

- **Validador de tabelas Markdown:** `scripts/validate_tables.py` integrado ao CI (.github/workflows/validate.yml); todas as tabelas Markdown validated como corretas.
- **Índice modular:** `references/INDICE-MODULAR.md` — índice de modularidade e navegação entre fichários de domínio.
- **CODEOWNERS:** `.github/CODEOWNERS` — governança explícita de revisão de pull requests.
- **Pressupostos exemplos R/Python:** `references/07-pressupostos.md` — exemplos de implementação em R e Python para pressupostos de teste.
- **CHANGELOG criado/atualizado:** registro completo de alterações da release v1.4.0.
- **Release v1.4.0 publicada** no GitHub (commit `904bc5d`).

## [1.3.1] - 2026-12-29

- **Instaladores completos:** `install.sh` e `install.ps1` passam a copiar também `examples/` (sem `__pycache__`) para todos os alvos, com backup `.bak`; o CI verifica os exemplos nas instalações global e por projeto em Ubuntu e Windows. Corrige a referência quebrada a `examples/` na skill instalada.
- **README:** badge do workflow `validate`, resumo em inglês, âmbito explícito da verificação automática de fórmulas, nota sobre Cursor e validação manual em agentes reais, alinhamento do exemplo reprodutível com `examples/` e estrutura atualizada.
- **Documentação de apoio:** `CITATION.cff`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md` ampliado e templates de issue/PR em `.github/`.
- **Clareza:** exemplo ilustrativo do `SKILL.md` marcado como hipotético e remetido para o exemplo reprodutível; `references/08-poder-e-erros-comuns.md` passa a "Referência 8 — tópicos transversais" para não sugerir uma 8.ª família de testes.
- **Validador:** exige os novos ficheiros, verifica a cópia de `examples/` nos instaladores e sincroniza `metadata.version` (`SKILL.md`), `CHANGELOG.md` e `CITATION.cff` (versão e data).

## [1.3.0] - 2026-12-27

- **Referência 8 — poder estatístico, tamanho de amostra e erros comuns:** novo `references/08-poder-e-erros-comuns.md` com fórmulas de n/poder (2 médias, 2 proporções, correlação por Fisher z, ANOVA, χ², regressão logística/EPV), exemplos numéricos, comandos G*Power/R/Python e checklist de erros comuns; `SKILL.md` passa a apontar para este ficheiro e para `references/templates/relatorio.md` no Formato de Saída.
- **`scripts/verify_formulas.py`:** valida em modo offline (identidades e constantes) e em modo referência (`--require-reference`) contra SciPy, statsmodels e pingouin: Spearman com empates, Kendall τ_b, Mann-Whitney (U, p com empates/continuidade, r = |Z|/√N), t Student/Welch/emparelhado (d_z vs d_av), ANOVA (F, η², ω²), Kruskal-Wallis (H, ε²), qui-quadrado/Yates, V de Cramér e correção de Bergsma, Fisher exato, McNemar e alfa de Cronbach.
- **CI:** instala SciPy, statsmodels e pingouin e corre `verify_formulas.py --require-reference` em Ubuntu e Windows (além do exemplo e dos instaladores multiagente).
- **`description` do frontmatter** ampliada com os nomes dos testes (≈ 600 caracteres, dentro do limite de 1024) para melhorar o discovery automático; `metadata.version` atualizada para `"1.3.0"`.

## [1.2.0] - 2026-12-27

- **Multiagente:** `install.sh` e `install.ps1` aceitam alvos (`opencode`, `claude`, `codex`, `gemini`, `cursor`, `copilot`, `agents`, `all`) e a opção de instalação por projeto (`--project` / `-Project`). Sem argumentos continuam a instalar só no OpenCode.
- **Frontmatter conforme a especificação Agent Skills:** `license: MIT`, `compatibility`, `metadata.norma: pt-pt` e `metadata.version: "1.2.0"` (o antigo campo de topo `norma` foi movido para `metadata`).
- README com tabela de compatibilidade multiagente, exemplos de instalação/desinstalação por agente e sintaxe de invocação.
- Validador verifica campos de frontmatter permitidos, `metadata.norma`, alvos dos instaladores e menções multiagente no README.
- CI testa `install.sh all` + instalação por projeto no Linux e `install.ps1 all` + `-Project` no Windows.

## [1.1.1] - 2026-12-27

- Renomeação completa do skill e do repositório para `stats-skills-pt`: ID/nome no frontmatter do `SKILL.md`, título, pasta de instalação nos dois instaladores, README, validador e CI. A release `v1.1.0` mantém o ID antigo (`estatistica-testes-interpretacao`).

## [1.1.0] - 2026-12-27

- Correção dos 20 achados estatísticos (Spearman com empates, Kendall τ_b, Lilliefors, Shapiro 3–5000, Welch padrão, McNemar, Mauchly/GG/HF, post-hoc Friedman, Cronbach/ómega, Yates/Cochran, Fisher r×c, V corrigido, diagnósticos de regressão, sobredispersão, FWER vs FDR, d_z vs d_av).
- Modularização em `references/` e exemplo reprodutível em `examples/`.
- `install.ps1` com backup; novo `install.sh`; ambos copiam também `references/`; CI com lint, validação e instalação.
- Regra 2 atualizada ("gl quando aplicável", "IC95% do efeito/estimativa") e exemplo coerente (U ≈ 1042,5; p = 0,16; r = 0,14; IC95% ≈ [−0,06; 0,33] para n₁ = 47, n₂ = 53).
- 15 referências com DOI, tabela de pressupostos e secção de poder/erros comuns.
- Scripts Python forçam saída UTF-8 (corrige falha do CI no Windows/cp1252); actions do workflow atualizadas.

## [1.0.0] - 2026-12-26

- Versão inicial com 27 testes em 7 famílias.
