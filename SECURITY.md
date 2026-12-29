# Política de Segurança

## Âmbito

O `stats-skills-pt` é composto por ficheiros Markdown, instaladores shell/PowerShell e scripts de validação Python/Node.js. Não recolhe dados nem faz chamadas de rede durante a utilização da skill.

## Versões suportadas

Apenas a versão mais recente publicada (atualmente `1.3.1`) recebe correções de segurança.

## Comunicar uma vulnerabilidade

- **Não** abrir uma issue pública com detalhes exploráveis.
- Usar os **Security Advisories** privados do GitHub: <https://github.com/edivaldosilver-cmyk/stats-skills-pt/security/advisories/new>.
- Incluir: descrição, passos de reprodução, impacto e versão afetada.

## Boas práticas para utilizadores

- Nunca incluir dados pessoais, clínicos ou identificáveis em issues, exemplos ou pedidos ao agente.
- Os dados em `examples/` são sintéticos.
- Verificar o código dos instaladores antes de os executar em ambientes sensíveis; os instaladores apenas copiam `SKILL.md`, `references/` e `examples/` para as pastas de skills e criam backups `.bak`.
