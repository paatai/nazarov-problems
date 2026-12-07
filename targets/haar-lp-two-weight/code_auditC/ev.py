"""Independent evaluator for the hostile audit of constructor C (evidence only).

A pair (v, w) is a dyadic step pair of depth n on [0,1): constant on the 2^n leaves, extended 1-periodically,
so every dyadic J of length >= 1 behaves like [0,1) and every J inside a leaf behaves like the leaf.
All constants are suprema over the dyadic J at levels 0..n (leaves included).

Definitions (constructor_C.md section 0, constructor_B.md section 0):
  B1  = max_J X_J Y_J^{p-1}
  B2  = max_J  int_J (sum_{I<=J} |D_I w|^2 chi_I)^{p/2} v / w(J)
  B3  = max_J  int_J (sum_{I<=J} |D_I v|^2 chi_I)^{p'/2} w / v(J)
  B4  = max_J  int_J (sum_{I<=J} |p_I q_I| Y_I chi_I)^{p} v / w(J)
  B5  = max_J  int_J (sum_{I<=J} |p_I q_I| X_I chi_I)^{p'} w / v(J)
  LT  = max_J  int_J (sum_{I<=J} q_I^2 X_I Y_I chi_I)^{r'} w / v(J)        (no factor 1/4)
  MS  = max_J  int_J (M_J v)^{p'} w / v(J)
  MT  = max_J  int_J (sup_{x in Q<=J} X_Q Y_Q)^{r'} w / v(J)
  MTS = max_J  int_J (sum_{G in G(J)} lambda_G)^{r'} w / v(J)   (Y-coronas, ratio-2 two-sided stopping)
  K_a = max_J  sum_{Q in Q*(J)} eta_Q^a v(Q) / v(J)
"""
import numpy as np


def build_from_cascade(av, aw, n, X0=1.0, Y0=1.0):
    """av, aw: arrays of length 2^n - 1 (heap order by level) with entries in (-1,1).
    Child averages: left = parent*(1+a), right = parent*(1-a)."""
    Xl = np.array([X0])
    Yl = np.array([Y0])
    pos = 0
    for l in range(n):
        m = 2 ** l
        a = av[pos:pos + m]
        b = aw[pos:pos + m]
        pos += m
        Xn = np.empty(2 * m)
        Yn = np.empty(2 * m)
        Xn[0::2] = Xl * (1 + a)
        Xn[1::2] = Xl * (1 - a)
        Yn[0::2] = Yl * (1 + b)
        Yn[1::2] = Yl * (1 - b)
        Xl, Yl = Xn, Yn
    return Xl, Yl


def levels(leaf):
    n = int(round(np.log2(len(leaf))))
    L = [None] * (n + 1)
    L[n] = np.asarray(leaf, dtype=float)
    for l in range(n - 1, -1, -1):
        L[l] = 0.5 * (L[l + 1][0::2] + L[l + 1][1::2])
    return L


def _expand(a_l, l, n):
    """value of a node array at level l, broadcast to the 2^n leaves"""
    return np.repeat(a_l, 2 ** (n - l))


def evaluate(v, w, p, avals=(), want_per_J=False):
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    n = int(round(np.log2(len(v))))
    pp = p / (p - 1.0)
    rp = p / (p - 2.0) if p > 2 else None
    X, Y = levels(v), levels(w)
    h = 2.0 ** (-n)  # leaf length
    lam = [X[l] * Y[l] for l in range(n + 1)]
    eta = [X[l] * Y[l] ** (p - 1) for l in range(n + 1)]
    vJ = [X[l] * 2.0 ** (-l) for l in range(n + 1)]
    wJ = [Y[l] * 2.0 ** (-l) for l in range(n + 1)]
    dv = [X[l + 1][0::2] - X[l + 1][1::2] for l in range(n)]
    dw = [Y[l + 1][0::2] - Y[l + 1][1::2] for l in range(n)]
    pI = [dv[l] / X[l] for l in range(n)]
    qI = [dw[l] / Y[l] for l in range(n)]
    out = {}
    C = max(float(np.max(e)) for e in eta)
    out["B1"] = C

    def testing(coef, power, meas_leaf, norm):
        """max over J of int_J (sum_{I<=J, I ni x} coef_I)^power meas / norm_J;
        coef: list over levels 0..n-1 of node arrays; norm: list over levels 0..n"""
        S = np.zeros(2 ** n)
        best = 0.0
        perJ = [None] * (n + 1)
        perJ[n] = np.zeros(2 ** n)
        for l in range(n - 1, -1, -1):
            S = S + _expand(coef[l], l, n)
            vals = (S ** power * meas_leaf * h).reshape(2 ** l, -1).sum(axis=1) / norm[l]
            perJ[l] = vals
            best = max(best, float(np.max(vals)))
        return best, perJ

    out["B2"], _ = testing([d ** 2 for d in dw], p / 2, v, wJ)
    out["B3"], _ = testing([d ** 2 for d in dv], pp / 2, w, vJ)
    out["B4"], _ = testing([np.abs(pI[l] * qI[l]) * Y[l] for l in range(n)], p, v, wJ)
    out["B5"], _ = testing([np.abs(pI[l] * qI[l]) * X[l] for l in range(n)], pp, w, vJ)
    if rp is not None:
        out["LT"], LTperJ = testing([qI[l] ** 2 * lam[l] for l in range(n)], rp, w, vJ)

    # maximal functions
    def maxtest(node_vals, power, meas_leaf, norm):
        Mx = node_vals[n].copy()  # leaf values
        best = 0.0
        perJ = [None] * (n + 1)
        for l in range(n, -1, -1):
            Mx = np.maximum(Mx, _expand(node_vals[l], l, n))
            vals = (Mx ** power * meas_leaf * h).reshape(2 ** l, -1).sum(axis=1) / norm[l]
            perJ[l] = vals
            best = max(best, float(np.max(vals)))
        return best, perJ

    out["MS"], MSperJ = maxtest(X, pp, w, vJ)
    if rp is not None:
        out["MT"], MTperJ = maxtest(lam, rp, w, vJ)

    # K_a and the Lemma 1 class sums, coronas: top-down for every starting level l0
    Ka = {a: 0.0 for a in avals}
    KaperJ = {a: [None] * (n + 1) for a in avals}
    class_ratio = 0.0
    MTS = 0.0
    MTSperJ = [None] * (n + 1)
    for l0 in range(n, -1, -1):
        nJ = 2 ** l0
        # Q*(J): m(Q) = max Lambda over ancestors J' with Q < J' <= J
        sums = {a: np.zeros(nJ) for a in avals}
        cls_acc = {}  # k -> array over J of sum eta^{1/(p-1)} v(Q)
        m = None
        Ycor = Y[l0].copy()
        curmax = lam[l0].copy()
        acc = np.zeros(nJ)
        for l in range(l0 + 1, n + 1):
            par = np.arange(2 ** l) >> 1
            m = lam[l - 1][par] if m is None else np.maximum(m[par], lam[l - 1][par])
            inQ = np.ceil(np.log2(m)) < np.log2(lam[l])
            if np.any(inQ):
                Jidx = (np.arange(2 ** l) >> (l - l0))[inQ]
                e = eta[l][inQ]
                vq = vJ[l][inQ]
                for a in avals:
                    sums[a] += np.bincount(Jidx, weights=e ** a * vq, minlength=nJ)
                k = np.maximum(np.floor(np.log2(C / e)).astype(int), 0)
                for kk in np.unique(k):
                    sel = k == kk
                    cls_acc.setdefault(int(kk), np.zeros(nJ))
                    cls_acc[int(kk)] += np.bincount(Jidx[sel], weights=e[sel] ** (1 / (p - 1)) * vq[sel], minlength=nJ)
            # coronas
            Yc = Ycor[par]
            newc = (Y[l] > 2 * Yc) | (Y[l] < 0.5 * Yc)
            acc = acc[par] + np.where(newc, curmax[par], 0.0)
            curmax = np.where(newc, lam[l], np.maximum(curmax[par], lam[l]))
            Ycor = np.where(newc, Y[l], Yc)
        for a in avals:
            vals = sums[a] / vJ[l0]
            KaperJ[a][l0] = vals
            Ka[a] = max(Ka[a], float(np.max(vals)))
        IR = MSperJ[l0] * vJ[l0]  # int_J (M_J v)^{p'} w
        for kk, arr in cls_acc.items():
            class_ratio = max(class_ratio, float(np.max(arr / (2 / (1 - 2 ** (-pp)) * IR))))
        if rp is not None:
            Sig = (acc + curmax) if l0 < n else lam[n].copy()
            vals = (Sig ** rp * w * h).reshape(nJ, -1).sum(axis=1) / vJ[l0]
            MTSperJ[l0] = vals
            MTS = max(MTS, float(np.max(vals)))
    for a in avals:
        out[f"K_{a:.6g}"] = Ka[a]
    out["class_ratio"] = class_ratio
    if rp is not None:
        out["MTS"] = MTS
    if want_per_J:
        out["perJ"] = {"MS": MSperJ, "K": KaperJ, "vJ": vJ, "wJ": wJ}
        if rp is not None:
            out["perJ"].update({"LT": LTperJ, "MT": MTperJ, "MTS": MTSperJ})
    return out


def lemma1_ratio_perJ(res, p, a, C, local=False):
    """max over J of  sum_{Q*(J)} eta^a v(Q) / (k_{p,a} C^{a-1/(p-1)} int_J (M_J v)^{p'} w)"""
    pp = p / (p - 1)
    d = a - 1 / (p - 1)
    k = 2 / ((1 - 2 ** (-pp)) * (1 - 2 ** (-d)))
    P = res["perJ"]
    best = 0.0
    for l0 in range(len(P["vJ"])):
        lhs = P["K"][a][l0] * P["vJ"][l0]
        rhs = k * C ** d * P["MS"][l0] * P["vJ"][l0]
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.where(rhs > 0, lhs / rhs, 0.0)
        best = max(best, float(np.max(r)))
    return best


def prop32_ratio_perJ(res, p):
    rp = p / (p - 2)
    P = res["perJ"]
    best = 0.0
    for l0 in range(len(P["vJ"])):
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.where(P["MTS"][l0] > 0, P["LT"][l0] / ((32 * rp) ** rp * P["MTS"][l0]), 0.0)
        best = max(best, float(np.max(r)))
    return best


def A_t(t):
    k = np.arange(1, 4000)
    gam = float(np.sum((k ** t - (k - 1.0) ** t) * 2.0 ** (-k / 2)))
    return 4 + 2 * gam ** (1 / t) * (3 + 1 / (1 - 2 ** (-1 / (2 * t))))


def prop34_bound(res, p, eps):
    """right side of Prop 3.4 divided by v(R), with global constants (C_MT, C, K_a)."""
    rp = p / (p - 2)
    r = p / 2
    a = 2 * (1 - 2 * eps) / (p - 2)
    t = rp / (1 - eps)
    s = np.logspace(-300, 0, 20001)
    ell = 2 + (np.log2(1 / s) + 2) / (p - 2)
    with np.errstate(over="ignore"):
        cp = float(np.max(np.exp((2 / (p - 2)) * np.log(s) + rp * np.log(ell))))
        cpe = float(np.max(np.exp((2 * eps / (p - 2)) * np.log(s) + rp * np.log(ell))))
    ce = (1 - 2 ** (-eps * r)) ** (1 - rp)
    C = res["B1"]
    Ka = res[f"K_{a:.6g}"]
    return 3 ** (rp - 1) * (4 ** rp * res["MT"] + 2 ** rp * (2 * A_t(rp)) ** rp * cp * C ** (2 / (p - 2))
                            + 2 ** (rp + 1) * ce * cpe * A_t(t) ** rp * res["MT"] ** eps * C ** (2 * eps / (p - 2)) * Ka)
