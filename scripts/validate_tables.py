#!/usr/bin/env python3
"""Valida formatação de tabelas Markdown nos ficheiros do repositório."""

import re
import sys
from pathlib import Path

def check_markdown_tables(files):
    """Verifica se as tabelas Markdown têm formato correto."""
    errors = []
    
    table_pattern = re.compile(
        r"^\|.+\|$",      # Linha de cabeçalho
        re.MULTILINE
    )
    
    separator_pattern = re.compile(
        r"^\|[-:| ]+\|$", # Linha de separador (ex: | --- | :--- |)
        re.MULTILINE
    )
    
    for filepath in files:
        content = filepath.read_text(encoding="utf-8")
        lines = content.splitlines()
        
        in_table = False
        table_start = 0
        
        for i, line in enumerate(lines, 1):
            # Detetar início de tabela (linha começando e terminando com |)
            if line.startswith("|") and line.endswith("|") and i > 1:
                if not in_table:
                    in_table = True
                    table_start = i
                # Verificar linha de separador (apenas na segunda linha da tabela)
                if i == table_start + 1:
                    if not separator_pattern.match(line):
                        errors.append(
                            f"{filepath.name}: linha {i} - "
                            "Linha de separador de tabela inválida. "
                            "Use pelo menos 3 traços (---) por coluna."
                        )
            else:
                if in_table and line.strip() == "":
                    # Fim da tabela quando encontramos uma linha em branco após a separadora
                    in_table = False
        
        # Verificar consistência de colunas
        for i, line in enumerate(lines, 1):
            if line.startswith("|") and line.endswith("|") and not line.strip("|").startswith(":"):
                # Contar colunas
                cols = [c.strip() for c in line.strip("|").split("|")]
                if len(cols) < 2:
                    errors.append(
                        f"{filepath.name}: linha {i} - "
                        "Tabela com menos de 2 colunas pode estar mal formatada."
                    )
    
    return errors

def main():
    repo_root = Path(__file__).parent.parent.parent
    md_files = list(repo_root.rglob("*.md"))
    
    errors = check_markdown_tables(md_files)
    
    if errors:
        print("✗ Erros de formatação de tabela encontrados:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print("✓ Todas as tabelas Markdown estão corretamente formatadas.")
        sys.exit(0)

if __name__ == "__main__":
    main()
