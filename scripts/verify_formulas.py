#!/usr/bin/env python3
"""Verifica as fórmulas estatísticas documentadas no skill.

Modo offline (padrão): valida identidades matemáticas e constantes calculáveis
à mão, sem dependências externas.
Modo referência (--require-reference): compara também com SciPy e statsmodels
(e pingouin, se instalado) nos mesmos conjuntos de dados; falha se SciPy ou
statsmodels não estiverem disponíveis.

Âmbito: Spearman (empates), Kendall tau_b, Mann-Whitney (U, p, r), t Student/
Welch/emparelhado (d_z/d_av), ANOVA (F, eta^2, omega^2), Kruskal-Wallis (H,
epsilon^2), qui-quadrado/Yates, V de Cramer (Bergsma), Fisher exato, McNemar
e alfa de Cronbach. Não cobre RM-ANOVA (Greenhouse-Geisser/Huynh-Feldt),
ANCOVA/fatorial, regressao logistica/Poisson/BN, Fisher r x c por Monte Carlo,
IC de Cronbach (Feldt/bootstrap) nem testes post-hoc.
"""
import argparse
import math
import statistics
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CHECKS = 0
FAILURES = []


def check(name, got, want, tol=1e-6):
    global CHECKS
    CHECKS += 1
    if isinstance(want, (int, float)):
        ok = abs(got - want) <= tol * max(1.0, abs(want))
    else:
        ok = got == want
    if not ok:
        FAILURES.append(f"{name}: obtido {got!r}, esperado {want!r}")


def check_seq(name, got, want, tol=1e-12):
    global CHECKS
    CHECKS += 1
    ok = len(got) == len(want) and all(abs(a - b) <= tol for a, b in zip(got, want))
    if not ok:
        FAILURES.append(f"{name}: obtido {got!r}, esperado {want!r}")


# ---------------------------------------------------------------- utilidades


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


def pearson(x, y):
    mx, my = mean(x), mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return num / den if den else 0.0


def spearman_ties(x, y):
    """Spearman = Pearson sobre os postos (válido com empates)."""
    return pearson(ranks_with_ties(x), ranks_with_ties(y))


def _value_counts(vals):
    counts = {}
    for v in vals:
        counts[v] = counts.get(v, 0) + 1
    return list(counts.values())


def tie_pairs(vals):
    return sum(t * (t - 1) // 2 for t in _value_counts(vals))


def tie_term3(vals):
    return sum(t ** 3 - t for t in _value_counts(vals))


def kendall_tau_b(x, y):
    n = len(x)
    concordant = discordant = 0
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[i] - x[j]
            dy = y[i] - y[j]
            if dx * dy > 0:
                concordant += 1
            elif dx * dy < 0:
                discordant += 1
    n0 = n * (n - 1) // 2
    n1, n2 = tie_pairs(x), tie_pairs(y)
    den = math.sqrt((n0 - n1) * (n0 - n2))
    return (concordant - discordant) / den if den else 0.0


def norm_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _betacf(a, b, x):
    maxit, eps, fpmin = 200, 3e-14, 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, maxit + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def betai(a, b, x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log1p(-x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_two_sided_p(t, df):
    return betai(df / 2.0, 0.5, df / (df + t * t))


def f_sf(f_stat, df1, df2):
    return betai(df2 / 2.0, df1 / 2.0, df2 / (df2 + df1 * f_stat))


def gammaincc(a, x):
    if x <= 0.0:
        return 1.0
    if x < a + 1.0:
        ap, summ, delt = a, 1.0 / a, 1.0 / a
        for _ in range(1000):
            ap += 1.0
            delt *= x / ap
            summ += delt
            if abs(delt) < abs(summ) * 1e-15:
                break
        p = summ * math.exp(-x + a * math.log(x) - math.lgamma(a))
        return 1.0 - p
    fpmin = 1e-300
    b = x + 1.0 - a
    c = 1.0 / fpmin
    d = 1.0 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < fpmin:
            d = fpmin
        c = b + an / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi2_sf(x, df):
    return gammaincc(df / 2.0, x / 2.0)


def mann_whitney_u(x, y):
    n1, n2 = len(x), len(y)
    n = n1 + n2
    ranks = ranks_with_ties(list(x) + list(y))
    u1 = sum(ranks[:n1]) - n1 * (n1 + 1) / 2.0
    u = min(u1, n1 * n2 - u1)
    mu = n1 * n2 / 2.0
    var_u = (n1 * n2 / 12.0) * ((n + 1) - tie_term3(list(x) + list(y)) / (n * (n - 1)))
    sd = math.sqrt(var_u)
    diff = u - mu
    z = (diff + 0.5) / sd if diff < 0 else (diff - 0.5) / sd
    p = 2.0 * (1.0 - norm_cdf(abs(z)))
    r = abs(z) / math.sqrt(n)
    return {"u": u, "u1": u1, "z": z, "p": p, "r": r}


def ttest_ind(x, y, equal_var=True):
    n1, n2 = len(x), len(y)
    m1, m2 = mean(x), mean(y)
    v1, v2 = var(x), var(y)
    if equal_var:
        df = n1 + n2 - 2
        sp2 = ((n1 - 1) * v1 + (n2 - 1) * v2) / df
        se = math.sqrt(sp2 * (1.0 / n1 + 1.0 / n2))
    else:
        se = math.sqrt(v1 / n1 + v2 / n2)
        df = (v1 / n1 + v2 / n2) ** 2 / (
            (v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1)
        )
    t = (m1 - m2) / se
    return {"t": t, "df": df, "p": t_two_sided_p(t, df)}


def ttest_rel(pre, post):
    diffs = [b - a for a, b in zip(pre, post)]
    n = len(diffs)
    md = mean(diffs)
    sd = math.sqrt(var(diffs))
    t = md / (sd / math.sqrt(n))
    pooled = math.sqrt(
        ((n - 1) * var(pre) + (n - 1) * var(post)) / (2 * n - 2)
    )
    return {
        "t": t,
        "df": n - 1,
        "p": t_two_sided_p(t, n - 1),
        "d_z": md / sd,
        "d_av": md / pooled,
    }


def anova_oneway(groups):
    k = len(groups)
    n = sum(len(g) for g in groups)
    grand = sum(sum(g) for g in groups) / n
    ss_b = sum(len(g) * (mean(g) - grand) ** 2 for g in groups)
    ss_w = sum(sum((v - mean(g)) ** 2 for v in g) for g in groups)
    df1, df2 = k - 1, n - k
    ms_b, ms_w = ss_b / df1, ss_w / df2
    f_stat = ms_b / ms_w
    return {
        "f": f_stat,
        "df1": df1,
        "df2": df2,
        "p": f_sf(f_stat, df1, df2),
        "eta2": ss_b / (ss_b + ss_w),
        "omega2": (ss_b - df1 * ms_w) / (ss_b + ss_w + ms_w),
    }


def kruskal_wallis(groups):
    all_vals = [v for g in groups for v in g]
    n = len(all_vals)
    ranks = ranks_with_ties(all_vals)
    h = 0.0
    idx = 0
    for g in groups:
        rg = ranks[idx:idx + len(g)]
        idx += len(g)
        h += sum(rg) ** 2 / len(g)
    h = 12.0 / (n * (n + 1)) * h - 3.0 * (n + 1)
    correction = 1.0 - tie_term3(all_vals) / (n ** 3 - n)
    h_corr = h / correction
    return {
        "h_raw": h,
        "h": h_corr,
        "df": len(groups) - 1,
        "p": chi2_sf(h_corr, len(groups) - 1),
        "eps2": h_corr / (n - 1),
    }


def chi2_contingency(table, yates=False):
    rows, cols = len(table), len(table[0])
    n = sum(sum(row) for row in table)
    row_sums = [sum(row) for row in table]
    col_sums = [sum(table[i][j] for i in range(rows)) for j in range(cols)]
    chi2 = 0.0
    min_e = float("inf")
    for i in range(rows):
        for j in range(cols):
            e = row_sums[i] * col_sums[j] / n
            min_e = min(min_e, e)
            diff = abs(table[i][j] - e)
            if yates and rows == 2 and cols == 2:
                diff = max(0.0, diff - 0.5)
            chi2 += diff * diff / e
    df = (rows - 1) * (cols - 1)
    v = math.sqrt(chi2 / (n * min(rows - 1, cols - 1)))
    return {"chi2": chi2, "df": df, "p": chi2_sf(chi2, df), "v": v, "n": n, "min_e": min_e}


def cramers_v_bergsma(table):
    rows, cols = len(table), len(table[0])
    n = sum(sum(row) for row in table)
    chi2 = chi2_contingency(table)["chi2"]
    phi2_tilde = max(0.0, chi2 / n - (rows - 1) * (cols - 1) / (n - 1))
    r_tilde = rows - (rows - 1) ** 2 / (n - 1)
    c_tilde = cols - (cols - 1) ** 2 / (n - 1)
    return math.sqrt(phi2_tilde / min(r_tilde - 1, c_tilde - 1))


def fisher_exact_2x2(table):
    (a, b), (c, d) = table
    r1, r2, c1 = a + b, c + d, a + c
    n = r1 + r2
    den = math.comb(n, c1)
    lo, hi = max(0, c1 - r2), min(r1, c1)
    probs = {
        x: math.comb(r1, x) * math.comb(r2, c1 - x) / den for x in range(lo, hi + 1)
    }
    p_obs = probs[a]
    p = sum(v for v in probs.values() if v <= p_obs * (1 + 1e-9))
    odds_ratio = a * d / (b * c) if b * c else float("inf")
    return min(1.0, p), odds_ratio


def mcnemar_pairs(b, c):
    n = b + c
    chi2 = (abs(b - c) - 1) ** 2 / n if n else 0.0
    k = min(b, c)
    p = min(1.0, 2.0 * sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n))
    return chi2, p


def cronbach_alpha(items):
    """items: lista de itens (cada item = lista de respostas por sujeito)."""
    k = len(items)
    n = len(items[0])
    total = [sum(items[j][i] for j in range(k)) for i in range(n)]
    return (k / (k - 1)) * (1.0 - sum(var(it) for it in items) / var(total))


# ------------------------------------------------------------- testes offline

X_TIES = [1, 2, 2, 3]
Y_TIES = [3, 4, 3, 5]
MW_X = [1, 2, 2, 3, 4, 4, 5, 6]
MW_Y = [2, 3, 3, 4, 5, 6, 6, 7, 8, 9]
TABLE_3X3 = [[12, 5, 9], [7, 14, 6], [3, 8, 10]]
TABLE_2X2 = [[10, 20], [30, 15]]
TABLE_BERG = [[40, 10], [10, 40]]
PRE = [10, 12, 14, 16]
POST = [12, 15, 16, 19]
A_GRP = [1, 2, 3]
B_GRP = [4, 5, 6]
C_GRP = [7, 8, 9]
PRE6 = [10, 12, 14, 16, 15, 13]
POST6 = [12, 15, 16, 19, 17, 16]


def offline_checks():
    # Postos com empates
    check_seq("ranks_with_ties", ranks_with_ties([10, 20, 20, 30]), [1.0, 2.5, 2.5, 4.0])

    # Spearman com empates = Pearson sobre postos (5/6); fórmula abreviada daria 0,85
    check("spearman_ties", spearman_ties(X_TIES, Y_TIES), 5 / 6)
    check("spearman_formula_abreviada_erraria", 1 - 6 * 1.5 / (4 * 15), 0.85)

    # Kendall tau-b sem empates: C=5, D=1, n0=6 -> 4/6
    check("kendall_tau_b", kendall_tau_b([1, 2, 3, 4], [1, 2, 4, 3]), 2 / 3)

    # Mann-Whitney sem empates: U=0, mu=4.5, sd=sqrt(5.25), correção de continuidade
    mw = mann_whitney_u([1, 2, 3], [4, 5, 6])
    check("mann_whitney_u", mw["u"], 0.0)
    check("mann_whitney_z", mw["z"], -4.0 / math.sqrt(5.25))
    check("mann_whitney_p", mw["p"], 2.0 * (1.0 - norm_cdf(4.0 / math.sqrt(5.25))))
    check("mann_whitney_r", mw["r"], abs(-4.0 / math.sqrt(5.25)) / math.sqrt(6))

    # t Student e Welch
    stu = ttest_ind([1, 2, 3, 4, 5], [2, 4, 6, 8, 10], equal_var=True)
    wel = ttest_ind([1, 2, 3, 4, 5], [2, 4, 6, 8, 10], equal_var=False)
    check("student_t", stu["t"], -3.0 / math.sqrt(2.5))
    check("student_df", stu["df"], 8)
    check("welch_t", wel["t"], -3.0 / math.sqrt(2.5))
    check("welch_df", wel["df"], 100 / 17)

    # t emparelhado: d_z vs d_av
    rel = ttest_rel(PRE, POST)
    check("paired_t", rel["t"], 8.660254037844387)
    check("paired_df", rel["df"], 3)
    check("paired_dz", rel["d_z"], 4.330127018922193)
    check("paired_dav", rel["d_av"], 0.9128709291752769)

    # ANOVA: F=27, η²=0,9, ω²=52/61
    aov = anova_oneway([A_GRP, B_GRP, C_GRP])
    check("anova_F", aov["f"], 27.0)
    check("anova_df1", aov["df1"], 2)
    check("anova_df2", aov["df2"], 6)
    check("anova_eta2", aov["eta2"], 0.9)
    check("anova_omega2", aov["omega2"], 52 / 61)

    # Kruskal-Wallis sem empates: H=7,2; ε² = H/(n-1) = 0,9
    kw = kruskal_wallis([A_GRP, B_GRP, C_GRP])
    check("kruskal_H", kw["h"], 7.2)
    check("kruskal_eps2", kw["eps2"], 0.9)
    check("kruskal_p", kw["p"], chi2_sf(7.2, 2))

    # V de Cramér: em 2×2 coincide com |φ|; Yates reduz o χ²
    c2 = chi2_contingency(TABLE_2X2)
    (a, b), (c, d) = TABLE_2X2
    phi = abs(a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
    check("cramers_v_2x2_igual_phi", c2["v"], phi)
    yates = chi2_contingency([[10, 20], [30, 15]], yates=True)
    check("yates_reduz_chi2", yates["chi2"] < c2["chi2"], True)

    # V corrigido de Bergsma: tabela [[40,10],[10,40]] -> sqrt(433)/35; tensão nula -> 0
    check("cramers_v_bergsma", cramers_v_bergsma(TABLE_BERG), math.sqrt(433) / 35)
    check("cramers_v_bergsma_nulo", cramers_v_bergsma([[10, 20], [30, 40]]), 0.0)

    # Fisher exato 2×2 (mesa do chá: [[3,1],[1,3]] -> p = 34/70)
    p_f, or_f = fisher_exact_2x2([[3, 1], [1, 3]])
    check("fisher_p", p_f, 34 / 70)
    check("fisher_or", or_f, 9.0)

    # McNemar: b=10, c=2 -> χ² corrigido = 49/12; p exato = 158/4096
    chi2_mc, p_mc = mcnemar_pairs(10, 2)
    check("mcnemar_chi2", chi2_mc, 49 / 12)
    check("mcnemar_p_exato", p_mc, 158 / 4096)

    # Alfa de Cronbach: 3 itens, 2 sujeitos -> 0,96
    alpha = cronbach_alpha([[1, 3], [2, 4], [1, 2]])
    check("cronbach_alpha", alpha, 0.96)


def reference_checks():
    import scipy
    from scipy import stats as st

    print(f"Referência: SciPy {scipy.__version__}")

    # Spearman com empates
    check("SciPy spearmanr (empates)", st.spearmanr(X_TIES, Y_TIES).statistic, spearman_ties(X_TIES, Y_TIES), 1e-10)

    # Kendall tau-b com empates
    check("SciPy kendalltau tau-b (empates)", st.kendalltau(X_TIES, Y_TIES, variant="b").statistic, kendall_tau_b(X_TIES, Y_TIES), 1e-10)

    # Mann-Whitney U: U, p (com empates + continuidade) e r = |Z|/√N
    mw = mann_whitney_u(MW_X, MW_Y)
    ref = st.mannwhitneyu(MW_X, MW_Y, alternative="two-sided", method="asymptotic", use_continuity=True)
    n = len(MW_X) + len(MW_Y)
    check("SciPy mannwhitneyu U", min(ref.statistic, len(MW_X) * len(MW_Y) - ref.statistic), mw["u"], 1e-10)
    check("SciPy mannwhitneyu p", ref.pvalue, mw["p"], 1e-10)
    z_ref = statistics.NormalDist().inv_cdf(1.0 - ref.pvalue / 2.0)
    check("r = |Z|/sqrt(N) vs SciPy", mw["r"], z_ref / math.sqrt(n), 1e-7)
    check("SciPy r formula", mw["r"], abs(mw["z"]) / math.sqrt(n), 1e-12)

    # t emparelhado
    rel = ttest_rel(PRE6, POST6)
    ref = st.ttest_rel(POST6, PRE6)
    check("SciPy ttest_rel t", ref.statistic, rel["t"], 1e-10)
    check("SciPy ttest_rel p", ref.pvalue, rel["p"], 1e-9)

    # t Student / Welch
    x, y = [1, 2, 3, 4, 5, 7], [2, 4, 6, 8, 10, 9]
    for eq, name in ((True, "Student"), (False, "Welch")):
        ours = ttest_ind(x, y, equal_var=eq)
        ref = st.ttest_ind(x, y, equal_var=eq)
        check(f"SciPy ttest_ind {name} t", ref.statistic, ours["t"], 1e-10)
        check(f"SciPy ttest_ind {name} p", ref.pvalue, ours["p"], 1e-9)
        check(f"SciPy ttest_ind {name} df", ref.df, ours["df"], 1e-10)

    # ANOVA
    groups = [[5, 7, 6, 8], [9, 11, 10, 12], [14, 13, 16, 15, 17]]
    ours = anova_oneway(groups)
    ref = st.f_oneway(*groups)
    check("SciPy f_oneway F", ref.statistic, ours["f"], 1e-10)
    check("SciPy f_oneway p", ref.pvalue, ours["p"], 1e-9)

    # Kruskal-Wallis (sem empates para coincidir com a definição do SciPy)
    groups = [[1, 2, 3, 10], [4, 5, 6, 11], [7, 8, 9, 12]]
    ours = kruskal_wallis(groups)
    ref = st.kruskal(*groups)
    check("SciPy kruskal H", ref.statistic, ours["h"], 1e-10)
    check("SciPy kruskal p", ref.pvalue, ours["p"], 1e-9)
    check("ε² = H/(n-1)", ours["eps2"], ref.statistic / (sum(len(g) for g in groups) - 1), 1e-12)

    # Qui-quadrado, Yates e V de Cramér
    ours = chi2_contingency(TABLE_3X3)
    ref = st.chi2_contingency(TABLE_3X3, correction=False)
    check("SciPy chi2_contingency chi2", ref.statistic, ours["chi2"], 1e-10)
    check("SciPy chi2_contingency p", ref.pvalue, ours["p"], 1e-9)
    from scipy.stats.contingency import association
    check("SciPy association Cramér V", association(TABLE_3X3, method="cramer"), ours["v"], 1e-10)
    ours_y = chi2_contingency([[10, 20], [30, 15]], yates=True)
    ref_y = st.chi2_contingency([[10, 20], [30, 15]], correction=True)
    check("SciPy chi2_contingency Yates", ref_y.statistic, ours_y["chi2"], 1e-10)

    # Fisher exato 2×2
    p_f, or_f = fisher_exact_2x2([[3, 1], [1, 3]])
    ref = st.fisher_exact([[3, 1], [1, 3]])
    check("SciPy fisher_exact p", ref.pvalue, p_f, 1e-10)
    check("SciPy fisher_exact OR", ref.statistic, or_f, 1e-10)

    # Pearson r e IC95% de Fisher
    px = [1.2, 2.1, 2.9, 4.2, 5.1, 6.0, 6.8, 8.1]
    py = [2.3, 1.9, 3.8, 4.1, 6.2, 5.7, 8.0, 8.9]
    r = pearson(px, py)
    ref = st.pearsonr(px, py)
    check("SciPy pearsonr r", ref.statistic, r, 1e-10)
    ci = ref.confidence_interval(confidence_level=0.95)
    zr = math.atanh(r)
    se = 1.0 / math.sqrt(len(px) - 3)
    check("IC95% Fisher inferior", ci.low, math.tanh(zr - 1.96 * se), 2e-3)
    check("IC95% Fisher superior", ci.high, math.tanh(zr + 1.96 * se), 2e-3)

    # statsmodels: McNemar
    try:
        import statsmodels
        from statsmodels.stats.contingency_tables import mcnemar

        print(f"Referência: statsmodels {statsmodels.__version__}")
        chi2_mc, p_mc = mcnemar_pairs(10, 2)
        table = [[30, 10], [2, 40]]
        check("statsmodels McNemar exato p", mcnemar(table, exact=True, correction=False).pvalue, p_mc, 1e-10)
        check("statsmodels McNemar χ² corrigido", mcnemar(table, exact=False, correction=True).statistic, chi2_mc, 1e-10)
    except ImportError:
        FAILURES.append("statsmodels não instalado (necessário para --require-reference)")

    # pingouin (opcional): alfa de Cronbach
    try:
        import pandas as pd
        import pingouin as pg

        print(f"Referência: pingouin {pg.__version__}")
        rows = [[1, 2, 1], [3, 4, 2], [2, 3, 2], [4, 5, 4], [3, 3, 2]]
        items = [[row[j] for row in rows] for j in range(3)]
        frame = pd.DataFrame(rows, columns=["i1", "i2", "i3"])
        check("pingouin cronbach_alpha", pg.cronbach_alpha(data=frame)[0], cronbach_alpha(items), 1e-10)
    except ImportError:
        print("Aviso: pingouin não instalado; verificação do alfa de Cronbach limitada ao modo offline.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--require-reference",
        action="store_true",
        help="exige SciPy/statsmodels e compara as fórmulas com essas implementações",
    )
    args = parser.parse_args()

    offline_checks()

    if args.require_reference:
        try:
            reference_checks()
        except ImportError as exc:
            FAILURES.append(f"dependência de referência ausente: {exc}")

    if FAILURES:
        print("Falhas na verificação de fórmulas:", file=sys.stderr)
        for f in FAILURES:
            print(" - " + f, file=sys.stderr)
        sys.exit(1)

    print(f"Fórmulas verificadas com sucesso ({CHECKS} verificações).")


if __name__ == "__main__":
    main()
