"""Checks for constructor_B.md section 4.3 (all at R = root, finite depth n):
  (1) the pair v = a 1_S, w = b 1_S, S = [0, 2^-m): (b_p), LT bounded in m, while the penalized constant
      C^up_{MT,theta} of Prop. 4.4 grows like theta^{-r' floor(m/2)} and C_{MT Sigma} stays bounded;
  (2) Prop. 4.7: int (LT sum)^{r'} w <= (32 r')^{r'} int Sigma^{r'} w, Sigma = sum over Y-coronas of the
      corona-local maximal function of Lambda = <v><w>;
  (3) Lemma 4.8: E_w[log2(Y_next/Y_G)] >= g1 * P_w(transition) for every corona G, g1 = 1 - 1/(2 ln 2);
  (4) Lemma 4.9: k_s * sum_G (Y_K/Y_G)^s w(children of G) <= w(K) at K = root."""
import numpy as np
from conds import averages, jumps, all_consts

rng = np.random.default_rng(5)
G1 = 1 - 1 / (2 * np.log(2))


def ks(s):
    return min(1 - s / 2 - 2 ** -s, 1 + s - 2 ** s)


def corona_data(X, Y, theta=0.7):
    """Per level l: YG (Y of the corona top), new (is a corona top), kup (number of up-coronas above),
    Sigma pieces: acc (sum of lambda_G over finished coronas on the path), run (running max in current)."""
    n = len(Y) - 1
    YG = [Y[0].copy()]; new = [np.ones(1, bool)]; kup = [np.zeros(1)]
    Lam = [X[l] * Y[l] for l in range(n + 1)]
    acc = [np.zeros(1)]; run = [Lam[0].copy()]
    for l in range(1, n + 1):
        par = np.arange(2 ** l) // 2
        yg = YG[l - 1][par]
        up = Y[l] > 2 * yg; dn = Y[l] < 0.5 * yg; nw = up | dn
        YG.append(np.where(nw, Y[l], yg)); new.append(nw)
        kup.append(kup[l - 1][par] + up)
        acc.append(np.where(nw, acc[l - 1][par] + run[l - 1][par], acc[l - 1][par]))
        run.append(np.where(nw, Lam[l], np.maximum(run[l - 1][par], Lam[l])))
    return YG, new, kup, acc, run


def root_quantities(v, w, p, theta=0.7):
    X, Y = averages(v), averages(w)
    n = len(X) - 1; N = 2 ** n; rp = p / (p - 2)
    YG, new, kup, acc, run = corona_data(X, Y, theta)
    Sigma = acc[n] + run[n]
    pen = np.zeros(N)
    for l in range(n + 1):
        pen = np.maximum(pen, np.repeat(X[l] * Y[l] * theta ** (-kup[l]), 2 ** (n - l)))
    dY = jumps(Y)
    Lsum = np.zeros(N)
    for l in range(n):
        Lsum += np.repeat(dY[l] ** 2 * X[l] / np.maximum(Y[l], 1e-300), 2 ** (n - l))
    vR = np.mean(v)
    return dict(MTup=np.mean(pen ** rp * w) / vR, MTS=np.mean(Sigma ** rp * w) / vR,
                LTroot=np.mean(Lsum ** rp * w) / vR, kmax=int(kup[n].max()))


def drift_checks(w, s=0.5):
    """Lemma 4.8 for every corona, Lemma 4.9 at K = root (corona tree from the root)."""
    Y = averages(w); n = len(Y) - 1; N = 2 ** n
    YG, new, _, _, _ = corona_data(Y, Y)
    # for each leaf: list of corona tops along its path (level, index); next-step data per corona
    worst48 = np.inf; lhs49 = 0.0
    # identify each corona by (level, index) of its top; for leaf x the path of tops
    tops_per_leaf = []
    for l in range(n + 1):
        idx = np.arange(N) >> (n - l)
        tops_per_leaf.append(np.where(new[l][idx], l, -1))
    # E_w over G of xi = log2(Y_next / Y_G); next = child corona top or leaf value (remainder)
    for l in range(n + 1):
        for i in np.nonzero(new[l])[0]:
            lo, hi = i << (n - l), (i + 1) << (n - l)
            leaves = np.arange(lo, hi)
            yg = Y[l][i]
            if yg <= 0:
                continue
            ynext = w[leaves].astype(float).copy(); trans = np.zeros(len(leaves), bool)
            for ll in range(l + 1, n + 1):
                idx = leaves >> (n - ll)
                hit = new[ll][idx] & ~trans
                ynext[hit] = Y[ll][idx[hit]]; trans |= hit
            wt = w[leaves] / N
            if wt.sum() <= 0:
                continue
            pos = wt > 0
            xi = np.log2(ynext[pos] / yg)
            Ew = np.sum(wt[pos] * xi) / wt.sum()
            P = np.sum(wt[pos] * trans[pos]) / wt.sum()
            if P > 0:
                worst48 = min(worst48, Ew / P)
            lhs49 += (Y[0][0] / yg) ** s * np.sum(wt[trans])
    return worst48 / G1, ks(s) * lhs49 / np.mean(w)


if __name__ == "__main__":
    p, th = 3.0, 0.7
    rp = p / (p - 2)
    print("(1) spine pair v = a 1_S, w = b 1_S (a = b = 1, eps = 1e-9 off S), p = 3, theta = 0.7")
    for m in (4, 6, 8, 10, 12, 14):
        n = m + 2; N = 2 ** n
        v = np.full(N, 1e-9); w = np.full(N, 1e-9)
        S = slice(0, N >> m); v[S] = 1.0; w[S] = 1.0
        c = all_consts(v, w, p)
        r = root_quantities(v, w, p, th)
        print(f"  m={m:2d}: B1={c['B1']:.3f} B2={c['B2']:.3f} B3={c['B3']:.3f} B4={c['B4']:.3f} "
              f"B5={c['B5']:.3f} LT={c['LT']:.3f} MT={c['MT']:.3f} | MT_Sigma(root)={r['MTS']:.3f} "
              f"C^up_MT,theta(root)={r['MTup']:.3e} (kappa_up={r['kmax']})")
    print("(2)-(4) random cascades")
    worst47 = 0.0; w48 = np.inf; w49 = 0.0
    for trial in range(40):
        n = 10
        def cascade(sc):
            u = np.ones(1)
            for l in range(n):
                t = 0.98 * np.tanh(sc * rng.standard_normal(2 ** l))
                nu = np.empty(2 ** (l + 1)); nu[0::2] = u * (1 + t); nu[1::2] = u * (1 - t); u = nu
            return u
        v = cascade(rng.uniform(0.5, 3)); w = cascade(rng.uniform(0.5, 3))
        for pp_ in (2.5, 3.0, 4.0):
            r = root_quantities(v, w, pp_)
            rpp = pp_ / (pp_ - 2)
            worst47 = max(worst47, r["LTroot"] / ((32 * rpp) ** rpp * r["MTS"]))
        if trial < 12:
            a, b = drift_checks(w)
            w48 = min(w48, a); w49 = max(w49, b)
    print(f"  Prop 4.7 ratio LHS/RHS (<= 1): {worst47:.2e}")
    print(f"  Lemma 4.8 min over coronas of E_w[xi]/(g1 P) (>= 1): {w48:.3f}")
    print(f"  Lemma 4.9 k_s * sum / w(K) at s = 1/2 (<= 1): {w49:.3f}")
