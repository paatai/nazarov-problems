"""Exact rational checks of Lemma 2.1, Lemma 3.1, Theorem 3.2 and Corollary 3.3 on random trees, and of Remark 3.4.

Run: python3 check_theorem1.py > check_theorem1.txt
Everything is exact (fractions.Fraction); square roots are handled by squaring (fc_lib.sqrt_le).
"""
import random
from fractions import Fraction as Fr

from fc_lib import brute, build, from_cascade, local_sups, sqrt_le, subtree

KEYS = ("c11", "c12", "c13", "t1", "t2", "c12s", "c13s", "t1s", "t2s")
EXTREME = [Fr(0), Fr(1, 2), Fr(3, 4), Fr(7, 8), Fr(15, 16), Fr(31, 32), Fr(63, 64), Fr(1, 3), Fr(1, 9)]


def B(a, b, K):
    return a * b * b - b * K / 2 + K * K / (4 * a)


def check_tree(v, w, do_brute, full_sum):
    nodes, N = build(v, w)
    stats = dict(brute=0, identity=0, ineq=0)
    if do_brute:
        br = brute(v, w)
        for J, vals in br.items():
            for key in KEYS:
                assert vals[key] == nodes[J][key], ("brute force mismatch", J, key)
        stats["brute"] = 1
    loc = local_sups(nodes, N, ("s", "t1", "t2", "t1s", "t2s"))
    worst = Fr(0)
    for (k, i), nd in nodes.items():
        a, b, s, K = nd["a"], nd["b"], nd["s"], nd["K"]
        # Lemma 2.1(b): M_J = |J|^-1 sum_{I subset J} w(I) ell_I and N_J = |J|^-1 sum v(I) ell_I
        if full_sum or k == 0:
            SM = SN = Fr(0)
            for (k2, i2) in subtree(N, k, i):
                q = Fr(1, 2 ** (k2 - k))
                SM += q * nodes[(k2, i2)]["b"] * nodes[(k2, i2)]["ell"]
                SN += q * nodes[(k2, i2)]["a"] * nodes[(k2, i2)]["ell"]
            assert SM == nd["M"] and SN == nd["N"], "Lemma 2.1(b)"
            stats["identity"] += 2
        # Lemma 2.1(c)
        assert K * K <= a * nd["M"] and K * K <= b * nd["N"], "Lemma 2.1(c)"
        stats["ineq"] += 2
        # Lemma 3.1: exact identity and rho >= 0
        if k < N:
            L, R = nodes[(k + 1, 2 * i)], nodes[(k + 1, 2 * i + 1)]
            x, y = nd["x"], nd["y"]
            m, md = (L["K"] + R["K"]) / 2, (L["K"] - R["K"]) / 2
            axy = abs(x * y)
            lhs = (B(L["a"], L["b"], L["K"]) + B(R["a"], R["b"], R["K"])) / 2 - B(a, b, K)
            rho = ((y * s * (1 - x * x) - (md - m * x)) ** 2 / (4 * s * (1 - x * x))
                   + Fr(5, 4) * x * x * y * y * s + 2 * s * (x * y + axy) + m * (axy - x * y) / 2)
            rhs = Fr(3, 16) * (2 * b * y) ** 2 * a - Fr(5, 16) * b * nd["ell"] + b * rho
            assert lhs == rhs, "Lemma 3.1 identity"
            assert rho >= 0, "rho >= 0"
            stats["identity"] += 1
            stats["ineq"] += 1
        # Theorem 3.2, local form, and its mirror
        lc = loc[(k, i)]
        Q, T1, T2, T1s, T2s = lc["s"], lc["t1"], lc["t2"], lc["t1s"], lc["t2s"]
        bound1 = Fr(16, 3) * Q + 3 * T1 - 4 * s
        bound2 = Fr(16, 3) * Q + 3 * T2 - 4 * s
        assert nd["c12"] <= bound1 and nd["c13"] <= bound2, "Theorem 3.2 (local)"
        stats["ineq"] += 2
        if bound1 + 4 * s > 0:
            worst = max(worst, nd["c12"] / (bound1 + 4 * s))
        # Corollary 3.3 (strict reading): t1 <= (sqrt T1s + 4 sqrt Q)^2 and the resulting (1.2) bound
        assert sqrt_le(nd["t1"] - T1s - 16 * Q, 8, Q * T1s), "Corollary 3.3, first bound"
        assert sqrt_le(nd["t2"] - T2s - 16 * Q, 8, Q * T2s), "Corollary 3.3, first bound (mirror)"
        assert sqrt_le(nd["c12"] - Fr(160, 3) * Q - 3 * T1s, 24, Q * T1s), "Corollary 3.3"
        assert sqrt_le(nd["c13"] - Fr(160, 3) * Q - 3 * T2s, 24, Q * T2s), "Corollary 3.3 (mirror)"
        assert nd["c12"] <= nd["c12s"] + 4 * Q and nd["c13"] <= nd["c13s"] + 4 * Q, "strict vs non-strict (1.2)"
        stats["ineq"] += 6
    root = loc[(0, 0)]
    C12 = max(nd["c12"] for nd in nodes.values())
    ratio = C12 / (Fr(16, 3) * root["s"] + 3 * root["t1"])
    return stats, ratio, worst


def rand_pos(rng, kind):
    if kind == "uniform":
        return Fr(rng.randint(1, 20), rng.randint(1, 20))
    if kind == "heavy":
        return Fr(2) ** rng.randint(-8, 8) * Fr(rng.randint(1, 3))
    raise ValueError(kind)


def family(rng, name, N):
    n = 2 ** N
    if name in ("uniform", "heavy"):
        return [rand_pos(rng, name) for _ in range(n)], [rand_pos(rng, name) for _ in range(n)]
    if name == "one-weight":
        w = [rand_pos(rng, "heavy") for _ in range(n)]
        return [Fr(rng.randint(1, 2)) / t for t in w], w
    if name == "spikes":
        v = [Fr(1)] * n
        w = [Fr(1)] * n
        for _ in range(rng.randint(1, 3)):
            v[rng.randrange(n)] = Fr(2) ** rng.randint(1, 3 * N)
            w[rng.randrange(n)] = Fr(2) ** rng.randint(1, 3 * N)
        return v, w
    if name == "cascade":
        corr = rng.choice([-1, 0, 1])

        def xy(k, i):
            x = rng.choice(EXTREME) * rng.choice([-1, 1])
            y = rng.choice(EXTREME) * rng.choice([-1, 1])
            if corr != 0 and rng.random() < 0.7:
                y = corr * x
            return x, y
        return from_cascade(N, xy)
    if name == "spine-random":
        def xy(k, i):
            if i == 0:
                return Fr(rng.choice([-1, 0, 1])) * rng.choice(EXTREME), 1 - Fr(1, 2 ** rng.randint(1, 12))
            return Fr(0), Fr(0)
        return from_cascade(N, xy)
    raise ValueError(name)


def spine_family(N, c, delta):
    """Remark 3.4: y = 1 - delta on the left spine, v = 1 except x = -c at the last spine node."""
    def xy(k, i):
        if i == 0:
            return (-c if k == N - 1 else Fr(0)), 1 - delta
        return Fr(0), Fr(0)
    return from_cascade(N, xy)


def remark34_window(n, m, c, eps):
    """The pair of Remark 3.4 on the window [0, 2^m), rescaled to [0, 1) (Remark 2.3(iv)); depth n + m.

    Cell 0 is J_n = [0, 2^-n), cell 1 is J_{n-1} minus J_n, and node (m + k, 0) is J_k = [0, 2^-k), -m <= k <= n.
    """
    N = n + m
    v = [Fr(1)] * 2 ** N
    w = [eps] * 2 ** N
    v[0], w[0] = 1 - c, eps + 2 ** n
    v[1] = 1 + c
    return v, w, N


def interval_name(m, k, i):
    """Original coordinates of node (k, i) of a window [0, 2^m)."""
    lo, hi = Fr(i * 2 ** m, 2 ** k), Fr((i + 1) * 2 ** m, 2 ** k)
    return f"[{lo},{hi})"


def main():
    rng = random.Random(20261206)
    plan = [(3, 300, True), (4, 200, True), (5, 50, True), (6, 120, False), (7, 50, False), (8, 16, False),
            (9, 5, False)]
    names = ["uniform", "heavy", "one-weight", "spikes", "cascade", "spine-random"]
    total = dict(trees=0, brute=0, identity=0, ineq=0)
    best = {}
    print("Random trees (exact arithmetic).  Columns: family, depth, trees, largest C12/((16/3)Q+3T),"
          " largest local ratio R12(J)/((16/3)Q_J+3T_J)")
    for (N, count, do_brute) in plan:
        for name in names:
            mr = mw = Fr(0)
            for _ in range(count):
                v, w = family(rng, name, N)
                st, ratio, worst = check_tree(v, w, do_brute, full_sum=(N <= 6))
                total["trees"] += 1
                for key in ("brute", "identity", "ineq"):
                    total[key] += st[key]
                mr, mw = max(mr, ratio), max(mw, worst)
            best[name] = max(best.get(name, Fr(0)), mr)
            print(f"  {name:13s} N={N}  trees={count:3d}  ratio={float(mr):.5f}  local={float(mw):.5f}"
                  + ("  (brute force = recursion at every node)" if do_brute else ""))
    print(f"\ntrees: {total['trees']}, of which compared with the brute-force evaluation: {total['brute']}")
    print(f"exact identities checked: {total['identity']}, exact inequalities checked: {total['ineq']}; no failure")
    print("largest ratio C12/((16/3)Q+3T) per family:",
          ", ".join(f"{k} {float(v):.5f}" for k, v in best.items()))

    print("\nRemark 3.4, extremal spine family on [0, 1) (c = 1/9, y = 1 - 2^-40 on the left spine);"
          " sup over dyadic J in [0, 1):")
    for N in (4, 6, 8, 10):
        v, w = spine_family(N, Fr(1, 9), Fr(1, 2 ** 40))
        st, ratio, worst = check_tree(v, w, do_brute=(N <= 4), full_sum=(N <= 6))
        nodes, _ = build(v, w)
        arg = max(nodes, key=lambda J: nodes[J]["c12"])
        print(f"  N={N:2d}: C12/((16/3)Q+3T) = {float(ratio):.6f}, attained at {interval_name(0, *arg)}"
              f"   (limit 27/34 = {27 / 34:.6f}; (27/34)(1-2^-N) = {27 / 34 * (1 - 2 ** -N):.6f})")

    eps = Fr(1, 2 ** 30)
    print("\nRemark 3.4 itself, on windows [0, 2^m), eps = 2^-30.  Checked exactly: P/b at J_k = [0, 2^-k) equals"
          " 4(2^n - 2^k)/(1 + 2^-k eps)\n  for -m <= k <= n, Q = (1-c)(2^n + eps), T = 8c^2 2^n/(1 + 2^(1-n) eps)."
          "  Sup over dyadic J in [0, 2^m):")
    for c, plan in ((Fr(1, 9), ((2, 0), (2, 6), (2, 12), (6, 0), (6, 3), (6, 6), (6, 8))),
                    (Fr(0), ((2, 0), (2, 12), (6, 0), (6, 8)))):
        for (n, m) in plan:
            v, w, N = remark34_window(n, m, c, eps)
            nodes, _ = build(v, w)
            for k in range(-m, n + 1):
                assert nodes[(m + k, 0)]["c12"] == 4 * (2 ** n - Fr(2) ** k) / (1 + Fr(2) ** (-k) * eps), (n, m, k)
            loc = local_sups(nodes, N, ("s", "t1"))
            Q, T = loc[(0, 0)]["s"], loc[(0, 0)]["t1"]
            assert Q == (1 - c) * (2 ** n + eps), "Remark 3.4, Q"
            assert T == 8 * c * c * 2 ** n / (1 + Fr(2) ** (1 - n) * eps), "Remark 3.4, T"
            arg = max(nodes, key=lambda J: nodes[J]["c12"])
            C12 = nodes[arg]["c12"]
            if c:
                print(f"  c=1/9 n={n:2d} m={m:2d}: C12/((16/3)Q+3T) = {float(C12 / (Fr(16, 3) * Q + 3 * T)):.6f},"
                      f" attained at {interval_name(m, *arg)}   ((27/34)(1-2^-(n+m)) = {27 / 34 * (1 - 2.0 ** -(n + m)):.6f})")
            else:
                print(f"  c=0   n={n:2d} m={m:2d}: T = 0, C12/Q = {float(C12 / Q):.6f},"
                      f" attained at {interval_name(m, *arg)}   (4(1-2^-(n+m)) = {4 * (1 - 2.0 ** -(n + m)):.6f})")
    print("\nRemark 3.4, c = 0 (T = 0): C12/Q")
    for N in (4, 8, 12):
        v, w = spine_family(N, Fr(0), Fr(1, 2 ** 40))
        nodes, _ = build(v, w)
        loc = local_sups(nodes, N, ("s", "t1"))
        C12 = max(nd["c12"] for nd in nodes.values())
        assert loc[(0, 0)]["t1"] == 0
        print(f"  N={N:2d}: T = 0, C12/Q = {float(C12 / loc[(0, 0)]['s']):.6f}   (4(1-2^-N) = {4 * (1 - 2 ** -N):.6f})")


if __name__ == "__main__":
    main()
