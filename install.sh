#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="stats-skills-pt"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SRC="$SCRIPT_DIR/SKILL.md"
REFS_SRC="$SCRIPT_DIR/references"
EXAMPLES_SRC="$SCRIPT_DIR/examples"
ALL_AGENTS=(opencode claude codex gemini cursor copilot agents)

usage() {
  cat <<'EOF'
Uso: ./install.sh [agente ...] [--project]

Instala o skill stats-skills-pt (SKILL.md + references/ + examples/) no
diretório global de cada agente. Sem argumentos instala apenas no OpenCode.

Agentes:
  opencode   ~/.config/opencode/skills/stats-skills-pt   (padrão)
  claude     ~/.claude/skills/stats-skills-pt
  codex      ~/.codex/skills/stats-skills-pt
  gemini     ~/.gemini/skills/stats-skills-pt
  cursor     ~/.cursor/skills/stats-skills-pt
  copilot    ~/.copilot/skills/stats-skills-pt
  agents     ~/.agents/skills/stats-skills-pt   (Codex, Cursor, Gemini CLI, Copilot e Antigravity)
  all        todos os agentes acima

Opções:
  --project  instala no diretório atual (ex.: .claude/skills/stats-skills-pt)
  -h, --help mostra esta ajuda
EOF
}

TARGETS=()
PROJECT=0
for arg in "$@"; do
  case "$arg" in
    --project) PROJECT=1 ;;
    -h|--help) usage; exit 0 ;;
    opencode|claude|codex|gemini|cursor|copilot|agents|all) TARGETS+=("$arg") ;;
    *)
      echo "ERRO: alvo desconhecido: $arg (use --help)" >&2
      exit 1
      ;;
  esac
done

if [ "${#TARGETS[@]}" -eq 0 ]; then
  TARGETS=("opencode")
fi

if [ ! -f "$SRC" ]; then
  echo "ERRO: SKILL.md não encontrado em $SRC" >&2
  exit 1
fi

if [ "$PROJECT" -eq 1 ]; then
  ROOT="$PWD"
else
  ROOT="$HOME"
fi

resolve_targets() {
  local t
  for t in "${TARGETS[@]}"; do
    if [ "$t" = "all" ]; then
      printf '%s\n' "${ALL_AGENTS[@]}"
    else
      printf '%s\n' "$t"
    fi
  done | awk '!seen[$0]++'
}

target_rel() {
  local agent="$1"
  case "$agent" in
    opencode)
      if [ "$PROJECT" -eq 1 ]; then
        printf '%s\n' ".opencode/skills"
      else
        printf '%s\n' ".config/opencode/skills"
      fi
      ;;
    claude) printf '%s\n' ".claude/skills" ;;
    codex) printf '%s\n' ".codex/skills" ;;
    gemini) printf '%s\n' ".gemini/skills" ;;
    cursor) printf '%s\n' ".cursor/skills" ;;
    copilot) printf '%s\n' ".copilot/skills" ;;
    agents) printf '%s\n' ".agents/skills" ;;
    *)
      echo "ERRO: agente inválido: $agent" >&2
      exit 1
      ;;
  esac
}

install_one() {
  local agent="$1"
  local rel dest_dir dest refs_dest examples_dest stamp n_refs n_examples

  rel="$(target_rel "$agent")"
  dest_dir="$ROOT/$rel/$SKILL_NAME"
  dest="$dest_dir/SKILL.md"
  refs_dest="$dest_dir/references"
  examples_dest="$dest_dir/examples"

  mkdir -p "$dest_dir"
  stamp="$(date +%Y%m%d-%H%M%S)"

  if [ -f "$dest" ]; then
    cp "$dest" "$dest.$stamp.bak"
    echo "Backup criado: $dest.$stamp.bak"
  fi

  cp "$SRC" "$dest"

  if [ -d "$REFS_SRC" ]; then
    if [ -d "$refs_dest" ]; then
      cp -a "$refs_dest" "$refs_dest.$stamp.bak"
      rm -rf "$refs_dest"
    fi
    cp -a "$REFS_SRC" "$refs_dest"
    n_refs="$(find "$refs_dest" -type f | wc -l | tr -d ' ')"
    echo "Referências instaladas: $n_refs ficheiros"
  fi

  if [ -d "$EXAMPLES_SRC" ]; then
    if [ -d "$examples_dest" ]; then
      cp -a "$examples_dest" "$examples_dest.$stamp.bak"
      rm -rf "$examples_dest"
    fi
    cp -a "$EXAMPLES_SRC" "$examples_dest"
    rm -rf "$examples_dest/__pycache__"
    n_examples="$(find "$examples_dest" -type f | wc -l | tr -d ' ')"
    echo "Exemplos instalados: $n_examples ficheiros"
  fi

  if head -c 3 "$dest" | od -An -tx1 | tr -d ' \n' | grep -q "efbbbf"; then
    echo "ERRO: BOM UTF-8 detetado em $dest" >&2
    exit 1
  fi

  echo "[$agent] Instalado: $dest ($(wc -c < "$dest" | tr -d ' ') bytes)"
}

while IFS= read -r agent; do
  install_one "$agent"
done < <(resolve_targets)
