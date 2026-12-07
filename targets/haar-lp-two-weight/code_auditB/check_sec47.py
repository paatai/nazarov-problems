"""Hostile audit B: checks of constructor B sections 4 and 7 (evidence only).
 (1) spine pair of Remark 4.6, perturbed to positive weights v+eps, w+eps;
 (2) Lemma 4.3 ratio on random and searched weights;
 (3) Proposition 7.1: pathwise count n <= 1 + sum_a (U_a + D_a), the downcrossing bound, moments.
"""
import sys
import numpy as np
from ev import avgs, dlt, consts, cascade


def coronas(Y, n):
    """top-down Y-coronas of the root: returns per level arrays top_level, top_idx, kappa, kappa_up."""
    tl = [np.zeros(1, int)]; ti = [np.zeros(1, int)]; ka = [np.zeros(1, int)]; ku = [np.zeros(1, int)]
    for l in range(n):
        ptl, pti, pka, pku = (np.repeat(a, 2) for a in (tl[l], ti[l], ka[l], ku[l]))
        Yc = Y[l + 1]
        Yt = np.array([Y[a][b] for a, b in zip(ptl, pti)])
        upj = Yc > 2 * Yt
        dn = Yc < 0.5 * Yt
        new = upj | dn
        idx = np.arange(2 ** (l + 1))
        tl.append(np.where(new, l + 1, ptl)); ti.append(np.where(new, idx, pti))
        ka.append(pka + new); ku.append(pku + upj)
    return tl, ti, ka, ku


def spine(p, m, eps_rel=1e-3, theta=0.7):
    n = m
    v = np.zeros(2 ** n); w = np.zeros(2 ** n)
    v[0] = 1.0; w[0] = 1.0  # a = b = 1 on S = [0, 2^-m)
    eps = eps_rel * 2.0 ** -m
    c = consts(v + eps, w + eps, p)
    Y = avgs(w + eps)
    tl, ti, ka, ku = coronas(Y, n)
    rp = p / (p - 2)
    X = avgs(v + eps)
    lam_S = X[n][0] * Y[n][0]
    cup_lb = (lam_S * theta ** (-ku[n][0])) ** rp * (Y[n][0] * 2.0 ** -n) / (X[0][0])
    tops = [l for l in range(n + 1) if tl[l][0] == l]
    return c, ku[n][0], cup_lb, tops


def lemma43_ratio(w):
    Y = avgs(w); n = len(Y) - 1; dY = dlt(Y)
    tl, ti, ka, ku = coronas(Y, n)
    S = [np.zeros(2 ** l) for l in range(n + 1)]
    best = 0.0
    for l in range(n - 1, -1, -1):
        wl = Y[l] * 2.0 ** -l
        own = (dY[l] / Y[l]) ** 2 * wl
        acc = own.copy()
        for side in (0, 1):
            ch = 2 * np.arange(2 ** l) + side
            same = (tl[l + 1][ch] == tl[l]) & (ti[l + 1][ch] == ti[l])
            acc += np.where(same, S[l + 1][ch], 0.0)
        S[l] = acc
        best = max(best, float((acc / wl).max()))
    return best


def prop71_check(w, Tmults=(1, 2, 8, 64, 1e3), ts=(1, 3, 5)):
    """root Q = [0,1). Returns (pathwise violations of n <= 1+sum(U+D), violations of D <= U + 1[M0>a],
    violations of D <= U + 1[M0 >= sqrt2 a], max moment ratio vs corrected A_t)."""
    Y = avgs(w); n = len(Y) - 1
    tl, ti, ka, ku = coronas(Y, n)
    N = 2 ** n
    Pw = w / w.sum()
    paths = np.array([[Y[l][x >> (n - l)] for l in range(n + 1)] for x in range(N)])  # Y along path
    tops = np.array([[tl[l][x >> (n - l)] == l for l in range(n + 1)] for x in range(N)])
    M = 1.0 / paths
    M0 = M[0, 0]
    v_path = 0; v_dc = 0; v_dc_const = 0; worst = 0.0
    for Tm in Tmults:
        T = Tm * Y[0][0]
        jmin = int(np.floor(2 * np.log2(1 / (2 * T)))) - 1
        jmax = int(np.ceil(2 * np.log2(M.max()))) + 2
        avals = [2 ** (j / 2) for j in range(jmin, jmax + 1) if 2 ** (j / 2) >= 1 / (2 * T)]
        cnt = np.zeros(N)
        for x in range(N):
            nT = int(np.sum(tops[x] & (paths[x] <= T)))
            cnt[x] = nT
            tot = 0
            for a in avals:
                b = np.sqrt(2) * a
                U = D = 0; state = None  # 'low' after hitting <=a, 'high' after hitting >=b
                for val in M[x]:
                    if val <= a:
                        if state == 'high':
                            D += 1
                        state = 'low'
                    elif val >= b:
                        if state == 'low':
                            U += 1
                        state = 'high'
                tot += U + D
                if D > U + (1 if M0 > a else 0):
                    v_dc += 1
                if D > U + (1 if M0 >= b else 0):
                    v_dc_const += 1
            if nT > 1 + tot:
                v_path += 1
        L = np.log2(T / Y[0][0])
        for t in ts:
            g = sum((k ** t - (k - 1) ** t) * 2 ** (-k / 2) for k in range(1, 400))
            At = 4 + 2 * g ** (1 / t) * (3 + 1 / (1 - 2 ** (-1 / (2 * t))))
            lhs = (np.sum(cnt ** t * Pw)) ** (1 / t)
            worst = max(worst, lhs / (At * (1 + L)))
    return v_path, v_dc, v_dc_const, worst


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part in ("all", "spine"):
        for p in (3.0, 4.0):
            print(f"spine p={p}")
            for m in (4, 6, 8, 10, 12):
                c, kup, cup, tops = spine(p, m)
                eta = 1.0
                print(f"  m={m:2d} B1={c['B1']:.3f} B2={c['B2']:.3f} B3={c['B3']:.3f} B4={c['B4']:.3f} "
                      f"B5={c['B5']:.3f} LT={c['LT']:.3f} MT={c['MT']:.3f} kup(S)={kup} Cup_lb={cup:.3g} "
                      f"tops={tops}")
    if part in ("all", "l43"):
        rng = np.random.default_rng(1)
        best = 0.0
        for trial in range(300):
            s = rng.uniform(0.2, 3.0)
            w = cascade(10, s, rng)
            best = max(best, lemma43_ratio(w))
        print(f"Lemma 4.3 random cascades depth 10 (300): max ratio {best:.3f} (bound 32)")
        # crude search
        n = 8
        def mk(x):
            u = np.ones(1); k = 0
            for l in range(n):
                t = 0.98 * np.tanh(x[k:k + 2 ** l]); k += 2 ** l
                new = np.empty(2 ** (l + 1)); new[0::2] = u * (1 + t); new[1::2] = u * (1 - t); u = new
            return u
        x = rng.standard_normal(2 ** n - 1); fx = lemma43_ratio(mk(x)); sig = 0.5
        for it in range(3000):
            y = x + sig * rng.standard_normal(x.size); fy = lemma43_ratio(mk(y))
            if fy > fx:
                x, fx = y, fy
        print(f"Lemma 4.3 hill-climb depth 8: max ratio {fx:.3f} (bound 32)")
    if part in ("all", "p71"):
        rng = np.random.default_rng(2)
        tot = [0, 0, 0]; worst = 0.0
        for trial in range(24):
            w = cascade(8, rng.uniform(0.3, 2.5), rng)
            a, b, c2, d = prop71_check(w, Tmults=(1, 8, 1e3))
            tot[0] += a; tot[1] += b; tot[2] += c2; worst = max(worst, d)
        print(f"Prop 7.1 (24 cascades, depth 8): pathwise violations {tot[0]}, "
              f"violations of D<=U+1[M0>a]: {tot[1]}, violations of D<=U+1[M0>=sqrt2 a]: {tot[2]}, "
              f"max moment ratio (corrected A_t) {worst:.4f}")
