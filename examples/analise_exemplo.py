#!/usr/bin/env python3
"""Exemplo reprodutível: compara autoeficácia entre grupos (dados sintéticos).

Implementação em biblioteca padrão (sem dependências) para validar o pipeline.
Em produção, usar scipy.stats.mannwhitneyu / pingouin.
"""
import csv
import math
import os
import sys


def mean(xs):
    return sum(xs) / len(xs)


def var(xs, ddof=1):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - ddof)


def ranks_with_ties(vals):
    indexed = sorted(enumerate(vals), key=lambda x: x[1])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = avg_rank
        i = j + 1
    return ranks


def tie_term(vals):
    counts = {}
    for v in vals:
        counts[v] = counts.get(v, 0) + 1
    return sum(t ** 3 - t for t in counts.values())


def norm_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def mann_whitney_u(x, y):
    """U bilateral com correção de empates e de continuidade (aproximação normal).

    Os postos são calculados na amostra combinada (x + y) e só depois separados
    por grupo — calcular postos dentro de cada grupo daria sempre U = 0.
    """
    n1, n2 = len(x), len(y)
    ranks = ranks_with_ties(list(x) + list(y))
    rx, ry = ranks[:n1], ranks[n1:]
    u1 = sum(rx) - n1 * (n1 + 1) / 2.0
    u2 = sum(ry) - n2 * (n2 + 1) / 2.0
    u = min(u1, u2)
    n = n1 + n2
    mu = n1 * n2 / 2.0
    var_u = (n1 * n2 / 12.0) * ((n + 1) - tie_term(x + y) / (n * (n - 1)))
    sd = math.sqrt(var_u)
    diff = u - mu
    z = (diff + 0.5) / sd if diff < 0 else (diff - 0.5) / sd
    p = 2.0 * (1.0 - norm_cdf(abs(z)))
    r = abs(z) / math.sqrt(n)
    return u, z, p, r


def ci_r_fisher(r, n, zcrit=1.96):
    """IC95% aproximado para r via transformação de Fisher z."""
    if abs(r) >= 1.0 or n <= 3:
        return float("nan"), float("nan")
    zr = math.atanh(r)
    se = 1.0 / math.sqrt(n - 3)
    lo = math.tanh(zr - zcrit * se)
    hi = math.tanh(zr + zcrit * se)
    return lo, hi


def main():
    # Garante UTF-8 mesmo em consolas Windows (cp1252), onde "≈" e acentos falham.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    path = os.path.join(os.path.dirname(__file__), "dataset_sintetico.csv")
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    a = [float(r["autoeficacia"]) for r in rows if r["grupo"] == "A"]
    b = [float(r["autoeficacia"]) for r in rows if r["grupo"] == "B"]
    u, z, p, r = mann_whitney_u(a, b)
    n1, n2 = len(a), len(b)
    lo, hi = ci_r_fisher(r, n1 + n2)
    print("DATASET SINTÉTICO — apenas validação de pipeline")
    print(f"n1={n1}, n2={n2}, U={u:.1f}, Z={z:.2f}, p={p:.3f}")
    print(f"r={r:.2f} (IC95% de r ≈ [{lo:.2f}; {hi:.2f}])")
    print(
        f"Média A={mean(a):.2f} (DP={math.sqrt(var(a)):.2f}), "
        f"Média B={mean(b):.2f} (DP={math.sqrt(var(b)):.2f})"
    )
    print("Nota: aproximação normal com correção de empates/continuidade; "
          "em produção usar scipy.stats.mannwhitneyu/pingouin.")


if __name__ == "__main__":
    main()
