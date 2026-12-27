# Changelog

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
