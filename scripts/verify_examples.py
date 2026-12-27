#!/usr/bin/env python3
"""Executa o exemplo reprodutível e verifica o relato mínimo e a sanidade dos valores."""
import os
import re
import subprocess
import sys

# UTF-8 obrigatório no Windows (cp1252 não codifica "≈" nem acentos compostos).
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
res = subprocess.run(
    [sys.executable, "examples/analise_exemplo.py"],
    capture_output=True,
    text=True,
    encoding="utf-8",
    env=env,
    check=True,
)
print(res.stdout, end="")

for token in ("DATASET SINTÉTICO", "U=", "p=", "IC95% de r"):
    if token not in res.stdout:
        print(f"ERRO: saída do exemplo sem '{token}'", file=sys.stderr)
        sys.exit(1)

m = re.search(
    r"n1=(\d+), n2=(\d+), U=([\d.]+), Z=([-\d.]+), p=([\d.]+)",
    res.stdout,
)
if not m:
    print("ERRO: linha de resultados em formato inesperado", file=sys.stderr)
    sys.exit(1)

n1, n2 = int(m.group(1)), int(m.group(2))
u, p = float(m.group(3)), float(m.group(5))

if (n1, n2) != (20, 20):
    print(f"ERRO: n1/n2 inesperados: {n1}/{n2}", file=sys.stderr)
    sys.exit(1)
if not (0 < u < n1 * n2):
    print(f"ERRO: U fora do intervalo válido: {u}", file=sys.stderr)
    sys.exit(1)
if abs(u - 114.0) > 1e-6:
    print(f"ERRO: U esperado 114.0, obtido {u}", file=sys.stderr)
    sys.exit(1)
if not (0.01 <= p <= 0.02):
    print(f"ERRO: p fora do intervalo esperado (~0,014): {p}", file=sys.stderr)
    sys.exit(1)

print("Exemplo verificado com sucesso.")
