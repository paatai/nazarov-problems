#!/usr/bin/env python3
"""Numerical sanity checks for paper/haar-lp-two-weight/main.tex.

All computations are exact (up to rounding) on finite dyadic trees: the weights
are constant on the dyadic cells of length 2^-L of [0,1), and only dyadic
intervals contained in [0,1) are used.  Every statement checked here is local
(it concerns one interval J and its subintervals, with the constants of the
copied list evaluated on J and its subintervals), so the finite setting tests
the constants exactly as stated in the paper.

Checked: identity (1.1); Lemma 3.1; Lemma 3.2 (splitting and duality);
Lemma 4.1; Lemma 4.3; Lemma 4.4; Theorem 5.1 (i)-(iv) for one J, with all
sign patterns; Lemma 7.1; Lemma 8.1; Lemma 8.2; Lemma 8.3; Theorem 1.3(ii);
and the constant identities used in Sections 7-9.

Single-threaded; runs in well under a minute.
"""
import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "1"

import itertools
import math
import sys

import numpy as np

RNG = np.random.default_rng(20261207)
TOL = 1e-9
RESULTS = []


def report(name, ok, detail):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")


def ratio(a, b):
    """a/b for a, b >= 0, with 0/0 = 0 (the inequality a <= b is then trivial)."""
    return 0.0 if a == 0 else a / b


def beta(t):
    return max(t, t / (t - 1.0)) - 1.0


def khintchine_A(t):
    """Optimal lower Khintchine constant (Haagerup); A_t = 1 for t >= 2."""
    if t >= 2:
        return 1.0
    return min(2.0 ** (0.5 - 1.0 / t),
               math.sqrt(2.0) * (math.gamma((t + 1.0) / 2.0) / math.sqrt(math.pi)) ** (1.0 / t))


class Dyadic:
    """Dyadic intervals of [0,1); functions are arrays of values on the 2^L cells."""

    def __init__(self, L):
        self.L = L
        self.n = 2 ** L

    def avg(self, u, l):
        return u.reshape(2 ** l, -1).mean(axis=1)

    def integral(self, u, l):
        """Integrals of u over the 2^l intervals of level l."""
        return u.reshape(2 ** l, -1).sum(axis=1) / self.n

    def expand(self, a, l):
        return np.repeat(a, self.n // 2 ** l)

    def halves(self, u, l):
        c = self.avg(u, l + 1)
        return c[0::2], c[1::2]

    def delta(self, u, l):
        m, p = self.halves(u, l)
        return m - p

    def theta(self, l):
        m = self.n // 2 ** (l + 1)
        return np.tile(np.concatenate([np.ones(m), -np.ones(m)]), 2 ** l)


def rand_weight(D, kind):
    x = (np.arange(D.n) + 0.5) / D.n
    if kind == "lognormal1":
        return np.exp(RNG.normal(0, 1.0, D.n))
    if kind == "lognormal3":
        return np.exp(RNG.normal(0, 3.0, D.n))
    if kind == "spiky":
        u = np.ones(D.n)
        u[RNG.random(D.n) < 0.05] = 10.0 ** RNG.uniform(1, 4)
        return u
    if kind == "power":
        a = RNG.uniform(-0.9, 3.0)
        return np.abs(x - RNG.uniform(0, 1)) ** a + 1e-12
    if kind == "multiscale":
        u = np.ones(D.n)
        for l in range(D.L):
            u *= D.expand(np.exp(RNG.normal(0, 0.6, 2 ** l)), l)
        return u
    raise ValueError(kind)


KINDS = ["lognormal1", "lognormal3", "spiky", "power", "multiscale"]


# ----------------------------------------------------------------------------
# Identity (1.1), Lemma 3.1 and Lemma 3.2
# ----------------------------------------------------------------------------
def check_identities():
    D = Dyadic(7)
    worst = {"haar": 0.0, "a": 0.0, "b": 0.0, "c": 0.0, "d": 0.0, "split": 0.0, "dual": 0.0}
    pointwise_ok = True
    for trial in range(25):
        v = rand_weight(D, KINDS[trial % len(KINDS)])
        w = rand_weight(D, KINDS[(trial + 2) % len(KINDS)])
        f = RNG.standard_normal(D.n)
        g = RNG.standard_normal(D.n)
        T = np.zeros(D.n)
        S = [np.zeros(D.n) for _ in range(4)]
        S2s = np.zeros(D.n)
        for l in range(D.L):
            size = 2.0 ** (-l)
            th = D.theta(l)
            sig = RNG.choice([-1.0, 1.0], 2 ** l) * (RNG.random(2 ** l) < 0.7)
            h = th / math.sqrt(size)
            coef = D.integral(f * w * h, l)
            haar_terms = D.expand(coef, l) * h
            half_formula = D.expand(0.5 * D.delta(f * w, l), l) * th
            worst["haar"] = max(worst["haar"], np.max(np.abs(haar_terms - half_formula)) / (1 + np.max(np.abs(half_formula))))
            T += D.expand(sig, l) * haar_terms

            V, W = D.avg(v, l), D.avg(w, l)
            Vm, Vp = D.halves(v, l)
            Wm, Wp = D.halves(w, l)
            rv, rw = (Vm - Vp) / V, (Wm - Wp) / W
            lam = Wm * Wp / W
            fwm, fwp = D.halves(f * w, l)
            Fm, Fp = fwm / Wm, fwp / Wp
            Dw = Fm - Fp
            FI = D.avg(f * w, l) / W
            # Lemma 3.1(a)
            lhs = D.delta(f * w, l)
            rhs = (Wm - Wp) * FI + lam * Dw
            worst["a"] = max(worst["a"], np.max(np.abs(lhs - rhs) / (1 + np.abs(lhs))))
            worst["a"] = max(worst["a"], np.max(np.abs(lam - W * (1 - 0.25 * rw ** 2)) / W))
            # Lemma 3.1(b)
            thw = th - D.expand(0.5 * rw, l)
            left = D.expand(Wp / W, l)
            right = -D.expand(Wm / W, l)
            target = np.where(th > 0, left, right)
            worst["b"] = max(worst["b"], np.max(np.abs(thw - target)))
            worst["b"] = max(worst["b"], np.max(np.abs(D.integral(thw * w, l))) / np.max(D.integral(w, l)))
            if np.max(np.abs(thw)) > 2 + TOL:
                pointwise_ok = False
            if np.any(1.0 > 2 * thw ** 2 + 0.5 * D.expand(rw ** 2, l) + TOL):
                pointwise_ok = False
            # Lemma 3.1(c)
            lhs = D.integral(f * w * thw, l)
            rhs = 0.5 * size * lam * Dw
            worst["c"] = max(worst["c"], np.max(np.abs(lhs - rhs) / (1e-300 + np.max(np.abs(rhs)) + size)))
            # Lemma 3.1(d)
            dwf = np.where(th > 0, D.expand(Fm - FI, l), D.expand(Fp - FI, l))
            worst["d"] = max(worst["d"], np.max(np.abs(dwf - 0.5 * D.expand(Dw, l) * thw)) / (1 + np.max(np.abs(dwf))))
            lhs = D.expand(lam * np.abs(Dw), l)
            rhs = 2 * np.where(th > 0, D.expand(Wm, l), D.expand(Wp, l)) * np.abs(dwf)
            worst["d"] = max(worst["d"], np.max(np.abs(lhs - rhs) / (1 + lhs)))
            # Lemma 3.2(i): the four sums
            thv = th - D.expand(0.5 * rv, l)
            S[0] += D.expand(0.5 * sig * lam * Dw, l) * thv
            S[1] += D.expand(0.5 * sig * (Wm - Wp) * FI, l) * thv
            S[2] += D.expand(0.25 * sig * rv * lam * Dw, l)
            S[3] += D.expand(0.25 * sig * rv * rw * D.avg(f * w, l), l)
            # Lemma 3.2(ii): Sigma_2^*(g)
            GI = D.avg(g * v, l) / V
            S2s += D.expand(0.5 * sig * (Vm - Vp) * GI, l) * thw
        total = S[0] + S[1] + S[2] + S[3]
        worst["split"] = max(worst["split"], np.max(np.abs(T - total)) / (1 + np.max(np.abs(T))))
        lhs = np.sum(S[2] * g * v) / D.n
        rhs = np.sum(f * w * S2s) / D.n
        worst["dual"] = max(worst["dual"], abs(lhs - rhs) / (1 + abs(lhs)))
    report("identity (1.1)", worst["haar"] < 1e-10, f"max rel. error {worst['haar']:.1e}")
    for key in "abcd":
        report(f"Lemma 3.1({key})", worst[key] < 1e-10, f"max rel. error {worst[key]:.1e}")
    report("Lemma 3.1(b) pointwise bounds", pointwise_ok, "|theta^mu| <= 2 and (3.2) on all cells")
    report("Lemma 3.2(i) four-term splitting", worst["split"] < 1e-10, f"max rel. error {worst['split']:.1e}")
    report("Lemma 3.2(ii) duality identity", worst["dual"] < 1e-10, f"max rel. error {worst['dual']:.1e}")


# ----------------------------------------------------------------------------
# Lemma 4.1 (Burkholder for disbalanced Haar sums)
# ----------------------------------------------------------------------------
def check_burkholder():
    D = Dyadic(8)
    worst = 0.0
    for trial in range(40):
        t = [1.2, 1.5, 2.0, 3.0, 6.0][trial % 5]
        mu = rand_weight(D, KINDS[trial % len(KINDS)])
        F = np.zeros(D.n)
        Q = np.zeros(D.n)
        Qchi = np.zeros(D.n)
        f = RNG.standard_normal(D.n) * np.exp(RNG.normal(0, 1, D.n))
        dsq = np.zeros(D.n)
        for l in range(D.L):
            M = D.avg(mu, l)
            Mm, Mp = D.halves(mu, l)
            r = (Mm - Mp) / M
            thm = D.theta(l) - D.expand(0.5 * r, l)
            c = RNG.standard_normal(2 ** l) * (RNG.random(2 ** l) < 0.8) * 2.0 ** (RNG.normal(0, 1, 2 ** l))
            F += D.expand(c, l) * thm
            Q += D.expand(c ** 2, l) * thm ** 2
            Qchi += D.expand(c ** 2, l)
            fm, fp = D.halves(f * mu, l)
            FI = D.avg(f * mu, l) / M
            dmu = np.where(D.theta(l) > 0, D.expand(fm / Mm - FI, l), D.expand(fp / Mp - FI, l))
            dsq += dmu ** 2
        norm = lambda u: (np.sum(np.abs(u) ** t * mu) / D.n) ** (1 / t)
        b = beta(t)
        a1 = norm(np.sqrt(Q)) / b / norm(F)
        a2 = norm(F) / (b * norm(np.sqrt(Q)))
        a3 = norm(np.sqrt(Q)) / (2 * norm(np.sqrt(Qchi)))
        a4 = norm(np.sqrt(dsq)) / (2 * b * norm(f))
        worst = max(worst, a1, a2, a3, a4)
    report("Lemma 4.1", worst <= 1 + TOL, f"max ratio lhs/rhs {worst:.3f}")


# ----------------------------------------------------------------------------
# Lemma 4.3 (quadratic embedding, t <= 2) and Lemma 4.4 (balayage)
# ----------------------------------------------------------------------------
def check_quademb_and_balayage():
    D = Dyadic(8)
    worst43 = 0.0
    worst44 = 0.0
    for trial in range(40):
        t = [1.1, 1.3, 1.6, 1.9, 2.0][trial % 5]
        sg = rand_weight(D, KINDS[trial % len(KINDS)])
        om = rand_weight(D, KINDS[(trial + 1) % len(KINDS)])
        g = np.abs(RNG.standard_normal(D.n)) * np.exp(RNG.normal(0, 1.5, D.n))
        a = [np.abs(RNG.standard_normal(2 ** l)) * (RNG.random(2 ** l) < 0.6) for l in range(D.L + 1)]
        # left side of Lemma 4.3 with the full finite tree (levels 0..L)
        inner = np.zeros(D.n)
        for l in range(D.L + 1):
            gs = D.integral(g * sg, l) / D.integral(sg, l)
            inner += D.expand(a[l] ** 2 * gs ** 2, l)
        lhs = (np.sum(inner ** (t / 2) * om) / D.n) ** (1 / t)
        # A: supremum over J of the local Carleson-type quantity
        suffix = np.zeros(D.n)
        A = 0.0
        for l in reversed(range(D.L + 1)):
            suffix = suffix + D.expand(a[l] ** 2, l)
            vals = D.integral(suffix ** (t / 2) * om, l) / D.integral(sg, l)
            A = max(A, np.max(vals))
        rhs = 2 ** (1 + 1 / t) * (t / (t - 1)) * A ** (1 / t) * (np.sum(g ** t * sg) / D.n) ** (1 / t)
        worst43 = max(worst43, lhs / rhs)

        # Lemma 4.4 with the test function of its proof: the proof shows
        # ||phi||_rho <= rho * K_f, where K_f is the ratio attained by f = phi^{1/(t-q)}.
        tt = [2.5, 3.0, 4.0, 6.0][trial % 4]
        q = [1.0, 2.0, 1.5, 2.0][trial % 4]
        rho = tt / (tt - q)
        mus = [np.abs(RNG.standard_normal(2 ** l)) * (RNG.random(2 ** l) < 0.5) * 2.0 ** (-l) for l in range(D.L + 1)]
        phi = np.zeros(D.n)
        for l in range(D.L + 1):
            phi += D.expand(mus[l] / D.integral(sg, l), l)
        f = phi ** (1 / (tt - q))
        num = sum(np.sum(mus[l] * (D.integral(f * sg, l) / D.integral(sg, l)) ** q) for l in range(D.L + 1))
        Kf = num / (np.sum(f ** tt * sg) / D.n) ** (q / tt)
        lhs44 = (np.sum(phi ** rho * sg) / D.n) ** (1 / rho)
        worst44 = max(worst44, lhs44 / (rho * Kf))
    report("Lemma 4.3", worst43 <= 1 + TOL, f"max ratio lhs/rhs {worst43:.3f}")
    report("Lemma 4.4 (with the test function of the proof)", worst44 <= 1 + TOL, f"max ratio lhs/rhs {worst44:.3f}")


# ----------------------------------------------------------------------------
# Theorem 5.1 for one interval J, all sign patterns
# ----------------------------------------------------------------------------
def testing_constants_one_J(v, w, p, D, Jlevel=1, Jindex=0, with_root=True):
    """Return (A1(J) max over sigma, A1(J) average over sigma, B1(J), B2(J), B4(J))
    for J of level Jlevel; the operators use all intervals of D(J) above the cells
    and, if with_root, the ancestors of J."""
    m = D.n // 2 ** Jlevel
    sl = slice(Jindex * m, (Jindex + 1) * m)
    chiJ = np.zeros(D.n)
    chiJ[sl] = 1.0
    u = chiJ * w
    rows = []
    for l in range(D.L):
        th = D.theta(l)
        c = 0.5 * D.delta(u, l)
        for k in range(2 ** l):
            row = np.zeros(D.n)
            mm = D.n // 2 ** l
            row[k * mm:(k + 1) * mm] = c[k] * th[k * mm:(k + 1) * mm]
            inside = (l >= Jlevel and k * mm >= sl.start and (k + 1) * mm <= sl.stop)
            ancestor = (l < Jlevel and k * mm <= sl.start and (k + 1) * mm >= sl.stop)
            if inside or (with_root and ancestor):
                rows.append(row[sl])
    C = np.array(rows)
    signs = np.array(list(itertools.product([-1.0, 1.0], repeat=len(rows))))
    vals = np.abs(signs @ C) ** p @ v[sl] / D.n
    wJ = np.sum(w[sl]) / D.n
    A1max = np.max(vals) / wJ
    A1avg = np.mean(vals) / wJ
    VJ, WJ = np.mean(v[sl]), np.mean(w[sl])
    B1 = VJ * WJ ** (p - 1)
    sq = np.zeros(m)
    b4 = np.zeros(m)
    Ds = Dyadic(D.L - Jlevel)
    vs, ws = v[sl], w[sl]
    for l in range(Ds.L):
        sq += Ds.expand(Ds.delta(ws, l) ** 2, l)
        rr = np.abs(Ds.delta(vs, l) / Ds.avg(vs, l) * Ds.delta(ws, l) / Ds.avg(ws, l))
        b4 += Ds.expand(rr * Ds.avg(ws, l), l)
    B2 = np.sum(sq ** (p / 2) * vs) / D.n / wJ
    B4 = np.sum(b4 ** p * vs) / D.n / wJ
    return A1max, A1avg, B1, B2, B4


def check_theorem_B():
    D = Dyadic(5)
    w_iii = w_B2 = w_B4 = 0.0
    for trial in range(30):
        p = [1.3, 1.5, 2.0, 3.0, 4.0, 1.8][trial % 6]
        v = rand_weight(D, KINDS[trial % len(KINDS)])
        w = rand_weight(D, KINDS[(trial + 3) % len(KINDS)])
        for (vv, ww, pp) in ((v, w, p), (w, v, p / (p - 1))):
            # (iii) with the ancestor (the root) of J = [0,1/2): bound C_B1^{1/p} + beta C_B2^{1/p} + C_B4^{1/p}/4
            A1max, A1avg, B1, B2, B4 = testing_constants_one_J(vv, ww, pp, D, 1, 0, True)
            b = beta(pp)
            w_iii = max(w_iii, ratio(A1max ** (1 / pp), B1 ** (1 / pp) + b * B2 ** (1 / pp) + 0.25 * B4 ** (1 / pp)))
            # (i): C_B2 <= (2/A_p)^p * (average over sigma), C_B4^{1/p} <= 4(A1^{1/p} + beta C_B2^{1/p})
            A1max0, A1avg0, B10, B20, B40 = testing_constants_one_J(vv, ww, pp, D, 1, 0, False)
            w_B2 = max(w_B2, ratio(B20, (2 / khintchine_A(pp)) ** pp * A1avg0))
            w_B4 = max(w_B4, ratio(B40 ** (1 / pp), 4 * (A1max0 ** (1 / pp) + b * B20 ** (1 / pp))))
    report("Theorem 5.1(iii)/(iv) (one J, with its ancestor)", w_iii <= 1 + TOL, f"max ratio {w_iii:.3f}")
    report("Theorem 5.1(i)/(ii), bound for C_B2/C_B3", w_B2 <= 1 + TOL, f"max ratio {w_B2:.3f}")
    report("Theorem 5.1(i)/(ii), bound for C_B4/C_B5", w_B4 <= 1 + TOL, f"max ratio {w_B4:.3f}")


# ----------------------------------------------------------------------------
# Lemma 7.1, Lemma 8.2, Lemma 8.3, Theorem 1.3(ii)
# ----------------------------------------------------------------------------
def local_quantities(D, v, w, p):
    pp = p / (p - 1)
    L = D.L
    V = [D.avg(v, l) for l in range(L + 1)]
    W = [D.avg(w, l) for l in range(L + 1)]
    vJ = [D.integral(v, l) for l in range(L + 1)]
    wJ = [D.integral(w, l) for l in range(L + 1)]
    sqv = [D.expand(D.delta(v, l) ** 2, l) for l in range(L)]
    rr = [np.abs(D.delta(v, l) / V[l] * D.delta(w, l) / W[l]) for l in range(L)]
    b5 = [D.expand(rr[l] * V[l], l) for l in range(L)]
    gam = [D.expand(0.25 * D.delta(w, l) ** 2 * V[l] / W[l], l) for l in range(L)]
    zero = np.zeros(D.n)
    S3, S5, SG = [zero] * (L + 1), [zero] * (L + 1), [zero] * (L + 1)
    Mv = [None] * (L + 1)
    Mv[L] = v.copy()
    for l in reversed(range(L)):
        S3[l] = S3[l + 1] + sqv[l]
        S5[l] = S5[l + 1] + b5[l]
        SG[l] = SG[l + 1] + gam[l]
        Mv[l] = np.maximum(Mv[l + 1], D.expand(V[l], l))
    out = []
    B1sub = v * w ** (p - 1)
    carl_sub = np.zeros(D.n)
    alpha_, beta_ = 1 + 2 / p, 2 - 2 / p
    for l in reversed(range(L + 1)):
        B1loc = V[l] * W[l] ** (p - 1)
        if l < L:
            B1sub = np.maximum(B1loc, np.maximum(B1sub[0::2], B1sub[1::2]))
            Phi = V[l] ** alpha_ * W[l] ** beta_
            rw = D.delta(w, l) / W[l]
            carl_sub = rw ** 2 * Phi * 2.0 ** (-l) + carl_sub[0::2] + carl_sub[1::2]
        else:
            B1sub = B1loc.copy()
            carl_sub = np.zeros(2 ** L)
        rec = dict(
            level=l,
            B1loc=B1loc,
            B1sub=B1sub.copy(),
            B3=D.integral(S3[l] ** (pp / 2) * w, l) / vJ[l],
            B5=D.integral(S5[l] ** pp * w, l) / vJ[l],
            CMS=D.integral(Mv[l] ** pp * w, l) / vJ[l],
            carl=carl_sub / vJ[l],
            LT=(D.integral(SG[l] ** (p / (p - 2)) * w, l) / vJ[l]) if p > 2 else None,
        )
        out.append(rec)
    return out


def check_maximal_and_M2():
    D = Dyadic(9)
    w71 = w82 = w83 = wM = 0.0
    for trial in range(60):
        p = [1.3, 1.7, 2.0, 2.2, 2.5, 3.0, 4.0, 7.0, 15.0][trial % 9]
        pp = p / (p - 1)
        v = rand_weight(D, KINDS[trial % len(KINDS)])
        w = rand_weight(D, KINDS[(trial * 3 + 1) % len(KINDS)])
        recs = local_quantities(D, v, w, p)
        b = beta(p)
        for r in recs:
            lam_p = r["B1loc"] ** (1 / p) + p * b * r["B3"] ** (1 / pp) + 0.25 * r["B5"] ** (1 / pp)
            w71 = max(w71, np.max(r["CMS"] / lam_p ** pp))
        if p > 2:
            s = p / (p - 2)
            c1 = (p - 1) * (p - 2) / (2 ** (2 / p) * p ** 2)
            c2 = 4 * (p + 2) * (p - 1) / p ** 2
            Kstar = 0.0
            for r in recs:
                KPhi = 4 / c1 * r["B1sub"] ** (2 / p) + c2 / c1 * r["B1sub"] ** ((p - 2) / (p * (p - 1))) * r["B5"] ** (1 / pp) * r["CMS"] ** (1 / p)
                w82 = max(w82, np.max(r["carl"] / KPhi))
                Kstar = max(Kstar, np.max(r["carl"]))
            CLT = max(np.max(r["LT"]) for r in recs)
            w83 = max(w83, CLT / (s / 4 * Kstar) ** s)
            CB1 = max(np.max(r["B1sub"]) for r in recs)
            CB3 = max(np.max(r["B3"]) for r in recs)
            CB5 = max(np.max(r["B5"]) for r in recs)
            Lam = CB1 ** (1 / p) + p * (p - 1) * CB3 ** (1 / pp) + 0.25 * CB5 ** (1 / pp)
            bound = (2 ** (2 / p) * p / (p - 2) ** 2 * (p ** 2 / (p - 1) * CB1 ** (2 / p)
                     + (p + 2) * CB1 ** ((p - 2) / (p * (p - 1))) * CB5 ** (1 / pp) * Lam ** (1 / (p - 1)))) ** s
            wM = max(wM, CLT / bound)
    report("Lemma 7.1 (all J, local constants)", w71 <= 1 + TOL, f"max ratio C_M(J)/Lambda_p(J)^p' {w71:.3f}")
    report("Lemma 8.2 (all J, local constants)", w82 <= 1 + TOL, f"max ratio {w82:.3f}")
    report("Lemma 8.3 (bootstrap)", w83 <= 1 + TOL, f"max ratio C_LT/((s/4)K)^s {w83:.3e}")
    report("Theorem 1.3(ii)", wM <= 1 + TOL, f"max ratio {wM:.3e}")


# ----------------------------------------------------------------------------
# Lemma 8.1 and constant identities
# ----------------------------------------------------------------------------
def check_two_variable():
    worst = math.inf
    xs = np.concatenate([np.linspace(-0.999999, 0.999999, 801), np.linspace(-1e-3, 1e-3, 201)])
    X, Y = np.meshgrid(xs, xs)
    for p in [2.0001, 2.05, 2.3, 2.5, 3.0, 4.0, 6.0, 10.0, 30.0, 1000.0]:
        a, b = 1 + 2 / p, 2 - 2 / p
        c1 = (p - 1) * (p - 2) / (2 ** (2 / p) * p ** 2)
        c2 = 4 * (p + 2) * (p - 1) / p ** 2
        F = 0.5 * ((1 + X) ** a * (1 + Y) ** b + (1 - X) ** a * (1 - Y) ** b) - 1
        gap = F - (c1 * Y ** 2 - c2 * np.abs(X) * np.abs(Y))
        worst = min(worst, np.min(gap))
    report("Lemma 8.1 (grid, 10 values of p)", worst >= -1e-12, f"min of F - (c1 y^2 - c2|x||y|) = {worst:.2e}")


def check_constants():
    worst = 0.0
    for p in np.concatenate([np.linspace(2.01, 50, 400), [2.0001, 1e3]]):
        s = p / (p - 2)
        pp = p / (p - 1)
        a, b = 1 + 2 / p, 2 - 2 / p
        c1 = (p - 1) * (p - 2) / (2 ** (2 / p) * p ** 2)
        c2 = 4 * (p + 2) * (p - 1) / p ** 2
        pref = 2 ** (2 / p) * p / (p - 2) ** 2
        pairs = [
            (c1, b * (b - 1) * 2 ** (b - 3)),                        # Lemma 8.1: c1
            (c2, 2 * a * b),                                         # Lemma 8.1: c2
            (s / 4 * 4 / c1, pref * p ** 2 / (p - 1)),               # proof of Thm 1.3(ii)
            (s / 4 * c2 / c1, pref * (p + 2)),                       # proof of Thm 1.3(ii)
            (2 * (s / (s - 1)), p),                                  # 2 s' = p (proof of Thm 1.3(i))
            (s * (p - 2) / (p - 1), pp),                             # proof of Thm 1.3(i)
            ((p / ((p - 1) * (p - 2))) * (p - 2) / p, 1 / (p - 1)),  # proof of Thm 1.3(i)
            (pp * (p - 2) / p, (p - 2) / (p - 1)),                   # proof of Thm 1.3(i)
            ((p - 2) / (p - 1) + 1 + 1 / (p - 1), 2),                # homogeneity count, Section 9
            (p / (2 * (p - 1)) + (p - 2) / (2 * (p - 1)), 1),        # end of proof of Thm 1.3(i)
            ((pp - 1) * p, pp),                                      # proof of Lemma 8.2
            ((p - 1) * (pp - 1), 1),                                 # Lemma 2.2(ii)
        ]
        worst = max(worst, max(abs(x - y) / (abs(x) + abs(y)) for x, y in pairs))
    report("constant identities (Sections 7-9)", worst < 1e-12, f"max error {worst:.1e}")


def main():
    check_identities()
    check_burkholder()
    check_quademb_and_balayage()
    check_theorem_B()
    check_maximal_and_M2()
    check_two_variable()
    check_constants()
    n_fail = RESULTS.count(False)
    print(f"\n{len(RESULTS)} checks, {n_fail} failed")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
