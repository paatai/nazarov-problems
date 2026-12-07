"""Hostile-audit checks of Theorems 1-3 of constructor_B.md (independent code).
For every dyadic R of the depth-n tree (not only the root):
  Thm 2: facts (a), (c) for the alternating multiplier L_R; the per-R inequality
         int_R (M_R v)^{p'} w <= 8^{p'} B1^{1/(p-1)} v(R) + (8/3)^{p'} int |L_R|^{p'} w;
  Lemma 2.1 for this L_R: int |L_R|^{p'} w <= (beta_p/2 B3^{1/p'} + B5^{1/p'}/4)^{p'} v(R);
  Thm 1: lower-bound construction (explicit b of the proof) and upper bound vs. an optimized lower bound of [w,v]^2;
  Thm 3: optimized [w,v]^{2r'} <= r^{r'} B1^{r'/(p-1)} (8^{p'} B1^{1/(p-1)} + (8/3)^{p'} A2bound)."""
import sys
import numpy as np
from ev import avgs, up, blocks, consts, thm3_rhs, quadA_lb, cascade


def principal_and_L(Xs, n0):
    """Xs: list of level arrays of v-averages for the subtree of R (levels 0..n0, level 0 = R).
    Returns leaf arrays XF (X of the principal interval F with leaf in E_F), L (multiplier), Mv (max fn)."""
    gen = [np.zeros(1, int)]
    XF = [Xs[0].copy()]
    for l in range(1, n0 + 1):
        par = np.arange(2 ** l) // 2
        xf = XF[l - 1][par]
        g = gen[l - 1][par]
        newp = Xs[l] > 2 * xf
        XF.append(np.where(newp, Xs[l], xf))
        gen.append(np.where(newp, g + 1, g))
    # pi(Q) for a non-principal Q is the principal ancestor; for a principal Q it is Q itself: gen[l] is gen(pi(Q))
    L = np.zeros(2 ** n0)
    for l in range(n0):  # non-leaf intervals only
        eps = (-1.0) ** gen[l]
        child = up(Xs[l + 1], n0, l + 1)
        L += up(eps, n0, l) * (child - up(Xs[l], n0, l))
    Mv = np.zeros(2 ** n0)
    for l in range(n0 + 1):
        Mv = np.maximum(Mv, up(Xs[l], n0, l))
    return XF[n0], L, Mv, Xs[n0]


def run(p, n, trials, rng, mode="random"):
    pp = p / (p - 1); r = p / 2; rp = p / (p - 2)
    worst = dict(factA=0.0, factC=np.inf, thm2=0.0, lem21=0.0, thm1low=np.inf, thm1up=0.0, thm3=0.0, mtms=0.0)
    for tr in range(trials):
        s = rng.uniform(0.3, 3.0)
        if mode == "random":
            v = cascade(n, s, rng)
            w = cascade(n, rng.uniform(0.3, 3.0), rng)
        elif mode == "anti":   # w roughly v^{-1/(p-1)} (one-weight-like, B1 nearly saturated) times noise
            v = cascade(n, s, rng)
            w = v ** (-1 / (p - 1)) * cascade(n, 0.4, rng)
        else:                  # 'spiky': strong cascades for v, anti-correlated w
            v = cascade(n, 4.0, rng)
            w = (1.0 / v) ** rng.uniform(0.2, 1.2) * cascade(n, rng.uniform(0.1, 2.0), rng)
        X, Y = avgs(v), avgs(w)
        c = consts(v, w, p)
        b = thm3_rhs(c, p)
        N = 2 ** n
        for l0 in range(n):
            for i0 in range(2 ** l0):
                n0 = n - l0
                Xs = [X[l0 + k][i0 << k:(i0 + 1) << k] for k in range(n0 + 1)]
                sl = slice(i0 << n0, (i0 + 1) << n0)
                vR, wR = v[sl], w[sl]
                XF, L, Mv, leafX = principal_and_L(Xs, n0)
                worst["factA"] = max(worst["factA"], float(np.max(Mv / (2 * XF))))
                D = leafX < XF / 4
                if D.any():
                    worst["factC"] = min(worst["factC"], float(np.min(np.abs(L[D]) / (0.75 * XF[D]))))
                vol = 2.0 ** -n
                lhs = np.sum(Mv ** pp * wR) * vol
                IL = np.sum(np.abs(L) ** pp * wR) * vol
                vRm = np.sum(vR) * vol
                rhs = 8 ** pp * c["B1"] ** (1 / (p - 1)) * vRm + (8 / 3) ** pp * IL
                worst["thm2"] = max(worst["thm2"], lhs / rhs)
                worst["lem21"] = max(worst["lem21"], IL / (b["A2bound"] * vRm))
        worst["mtms"] = max(worst["mtms"], c["MT"] / (c["B1"] ** (rp / (p - 1)) * c["MS"]))
        # Theorem 1 lower-bound construction at the root
        Mt = np.zeros(N)
        for l in range(n + 1):
            Mt = np.maximum(Mt, up(X[l] * Y[l], n, l))
        I = np.sum(Mt ** rp * w) / N
        vR = np.mean(v)
        bQ = [np.zeros(2 ** l) for l in range(n + 1)]
        kmin = int(np.floor(np.log2(X[0][0] * Y[0][0]))) - 80
        kmax = int(np.ceil(np.log2(Mt.max()))) + 1
        for k in range(kmin, kmax):
            covered = np.zeros(N, bool)
            for l in range(n + 1):
                sel = (X[l] * Y[l] > 2.0 ** k) & ~covered.reshape(2 ** l, -1).any(axis=1)
                bQ[l][sel] += 2.0 ** (k * (rp - 1))
                covered |= up(sel, n, l)
        Bf = sum(up(bQ[l], n, l) for l in range(n + 1))
        G = sum(up(bQ[l] * Y[l] ** 2, n, l) for l in range(n + 1))
        ratio = (np.mean(G ** r * v) / np.mean(Bf ** r * w)) ** (1 / r)
        need = 2 ** (-rp) * (1 - 2 ** (1 - rp)) * (I / vR) ** (1 / rp)
        worst["thm1low"] = min(worst["thm1low"], ratio / need)
        # Theorem 1 upper bound and Theorem 3, vs optimized lower bound of [w,v]^2
        q2 = max(quadA_lb(v, w, p, iters=300, seed=tr), ratio)
        worst["thm1up"] = max(worst["thm1up"], q2 / (r * c["MT"] ** (1 / rp)))
        worst["thm3"] = max(worst["thm3"], q2 ** rp / b["QA2rp_bound"])
    return worst


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
    for mode in ("random", "anti", "spiky"):
        for p in (2.5, 3.0, 4.0, 6.0):
            res = run(p, 8, 12, rng, mode)
            print(f"{mode:6s} p={p}: " + " ".join(f"{k}={v:.4g}" for k, v in res.items()), flush=True)
