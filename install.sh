#!/usr/bin/env bash
set -euo pipefail

SRC="$(cd "$(dirname "$0")" && pwd)/SKILL.md"
REFS_SRC="$(cd "$(dirname "$0")" && pwd)/references"
DEST_DIR="$HOME/.config/opencode/skills/estatistica-testes-interpretacao"
DEST="$DEST_DIR/SKILL.md"
REFS_DEST="$DEST_DIR/references"

if [ ! -f "$SRC" ]; then
  echo "ERRO: SKILL.md não encontrado em $SRC" >&2
  exit 1
fi

mkdir -p "$DEST_DIR"
STAMP="$(date +%Y%m%d-%H%M%S)"

if [ -f "$DEST" ]; then
  cp "$DEST" "$DEST.$STAMP.bak"
  echo "Backup criado: $DEST.$STAMP.bak"
fi

cp "$SRC" "$DEST"

if [ -d "$REFS_SRC" ]; then
  if [ -d "$REFS_DEST" ]; then
    cp -a "$REFS_DEST" "$REFS_DEST.$STAMP.bak"
    rm -rf "$REFS_DEST"
  fi
  cp -a "$REFS_SRC" "$REFS_DEST"
  echo "Referências instaladas: $(find "$REFS_DEST" -type f | wc -l | tr -d ' ') ficheiros"
fi

if head -c 3 "$DEST" | od -An -tx1 | tr -d ' \n' | grep -q "efbbbf"; then
  echo "ERRO: BOM UTF-8 detetado em $DEST" >&2
  exit 1
fi

echo "Instalado: $DEST"
wc -c "$DEST"
