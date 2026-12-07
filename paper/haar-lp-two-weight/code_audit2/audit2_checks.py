#!/usr/bin/env python3
"""Independent numerical checks for paper audit 2 (evidence only).

Weights are constant on the cells of length 2^-L of [0,1); only dyadic intervals
contained in [0,1) are used, and all constants are the local ones of the copied
list computed over this tree (the statements checked are local, so the finite
model tests them as stated).  Written from the statements of the paper,
independently of code/check_lemmas.py.

Checks:
  (1) the labels in the proof of Lemma 7.1: <w>_{I-} = <w>_I (1 + r^w_I/2) and
      P(I_- | I) = (1 + r^w_I/2)/2 under w dx (Delta_I f = <f>_{I-} - <f>_{I+});
  (2) Lemma 7.1, C_M <= Lambda_p^{p'}, for p in (1, 2] and p > 2;
  (3) Theorem 1.3(ii) in closed form, for p > 2;
  (4) Theorem 1.3(i): numerical lower bounds for the quadratic A_p constant
      [w,v]_{p,p} (L-BFGS-B over the coefficients, several starts) against
      sqrt(p) C_B1^{1/(2(p-1))} Lambda^{(p-2)/(2(p-1))}: (a) on depth-7 trees for
      structured weight pairs; (b) adversarial search over the weights on
      depth-3 trees, maximizing the ratio lower bound / bound.
Single-threaded; about one minute.
"""
import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_k] = "1"

import numpy as np
from scipy.optimize import minimize

RNG = np.random.default_rng(7122026)
RESULTS = []
TINY = 1e-300


def report(name, ok, detail):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")


class Tree:
    def __init__(self, L):
        self.L, self.N = L, 2 ** L
        rows, self.levels = [], []
        for k in range(L + 1):
            for j in range(2 ** k):
                r = np.zeros(self.N)
                r[j * (self.N >> k):(j + 1) * (self.N >> k)] = 1.0
                rows.append(r)
                self.levels.append(k)
        self.A = np.array(rows)

    def averages(self, f):
        return [f.reshape(2 ** k, -1).mean(axis=1) for k in range(self.L + 1)]

    def chain(self, vals, kmax):
        return np.array([np.repeat(vals[k], self.N >> k) for k in range(kmax + 1)])

    def constants(self, v, w, p):
        L, N = self.L, self.N
        pp = p / (p - 1)
        V, W = self.averages(v), self.averages(w)
        dV = [V[k + 1][0::2] - V[k + 1][1::2] for k in range(L)]
        dW = [W[k + 1][0::2] - W[k + 1][1::2] for k in range(L)]
        sq_v = self.chain([dV[k] ** 2 for k in range(L)], L - 1)
        pos_v = self.chain([np.abs(dV[k] * dW[k]) / W[k] for k in range(L)], L - 1)
        Vc = self.chain(V, L)
        c = {"B1": max(np.max(V[k] * W[k] ** (p - 1)) for k in range(L + 1)), "B3": 0.0, "B5": 0.0, "M": 0.0, "LT": 0.0}
        if p > 2:
            s = p / (p - 2)
            lt = self.chain([0.25 * dW[k] ** 2 * V[k] / W[k] for k in range(L)], L - 1)
        cell = 1.0 / N
        zero = np.zeros(N)
        for m in range(L + 1):
            width = N >> m
            S3 = sq_v[m:].sum(axis=0) if m < L else zero
            S5 = pos_v[m:].sum(axis=0) if m < L else zero
            MJ = Vc[m:].max(axis=0)
            SLT = (lt[m:].sum(axis=0) if m < L else zero) if p > 2 else None
            for j in range(2 ** m):
                sl = slice(j * width, (j + 1) * width)
                vJ = v[sl].sum() * cell
                c["B3"] = max(c["B3"], (S3[sl] ** (pp / 2) * w[sl]).sum() * cell / vJ)
                c["B5"] = max(c["B5"], (S5[sl] ** pp * w[sl]).sum() * cell / vJ)
                c["M"] = max(c["M"], (MJ[sl] ** pp * w[sl]).sum() * cell / vJ)
                if p > 2:
                    c["LT"] = max(c["LT"], (SLT[sl] ** s * w[sl]).sum() * cell / vJ)
        beta = max(p, pp) - 1
        c["Lambda"] = c["B1"] ** (1 / p) + p * beta * c["B3"] ** (1 / pp) + 0.25 * c["B5"] ** (1 / pp)
        return c

    def quad_lower_bound(self, v, w, p, starts=8):
        """max over b >= 0 of (int (sum_Q b_Q <w>_Q^2 1_Q)^{p/2} v / int (sum_Q b_Q 1_Q)^{p/2} w)^{1/p}."""
        A = self.A
        W = self.averages(w)
        Vv = self.averages(v)
        W2 = np.array([W[k][j] ** 2 for k in range(self.L + 1) for j in range(2 ** k)])
        single = np.array([Vv[k][j] * W[k][j] ** (p - 1) for k in range(self.L + 1) for j in range(2 ** k)])
        h = p / 2
        n = A.shape[0]

        def negobj(b):
            sv = (b * W2) @ A
            sw = b @ A
            num = max((sv ** h * v).sum(), TINY)
            den = max((sw ** h * w).sum(), TINY)
            g_num = A @ (h * np.maximum(sv, TINY) ** (h - 1) * v) * W2
            g_den = A @ (h * np.maximum(sw, TINY) ** (h - 1) * w)
            return -(np.log(num) - np.log(den)), -(g_num / num - g_den / den)

        best = float(single.max()) ** (1 / p)
        order = np.argsort(-single)
        for t in range(starts):
            if t < 3:
                b0 = 1e-2 * RNG.exponential(1.0, n)
                b0[order[t]] = 1.0
            else:
                b0 = RNG.exponential(1.0, n) ** RNG.choice([1, 3, 6])
            res = minimize(negobj, b0, jac=True, method="L-BFGS-B", bounds=[(0, None)] * n,
                           options={"maxiter": 2000, "ftol": 1e-14, "gtol": 1e-11})
            if np.isfinite(res.fun):
                best = max(best, float(np.exp(-res.fun / p)))
        return best


def bound_qA(c, p):
    return np.sqrt(p) * c["B1"] ** (1 / (2 * (p - 1))) * c["Lambda"] ** ((p - 2) / (2 * (p - 1)))


def bound_LT(c, p):
    pp = p / (p - 1)
    return (2 ** (2 / p) * p / (p - 2) ** 2 * (p ** 2 / (p - 1) * c["B1"] ** (2 / p)
            + (p + 2) * c["B1"] ** ((p - 2) / (p * (p - 1))) * c["B5"] ** (1 / pp)
            * c["Lambda"] ** (1 / (p - 1)))) ** (p / (p - 2))


def weight_pairs(T, p):
    N, L = T.N, T.L
    x = (np.arange(N) + 0.5) / N
    out = [("lognormal", np.exp(1.5 * RNG.standard_normal(N)), np.exp(1.5 * RNG.standard_normal(N)))]
    cascs = []
    for amp in (0.8, 0.9):
        cc = np.ones(N)
        for k in range(L):
            cc *= 1 + amp * np.repeat(RNG.choice([-1.0, 1.0], 2 ** (k + 1)), N >> (k + 1))
        cascs.append(cc)
    out.append(("cascade w, v = w^(-1/(p-1))", cascs[0], cascs[0] ** (-1 / (p - 1))))
    out.append(("independent cascades", cascs[0], cascs[1]))
    out.append(("power weights", x ** (0.9 * (p - 1)), x ** (-0.9)))
    cantor = np.array([1.0 if all(((i >> b) & 3) != 1 for b in range(0, L - 1, 2)) else 1e-3 for i in range(N)])
    out.append(("Cantor-type v, Lebesgue w", np.ones(N), cantor))
    out.append(("Cantor-type w, Lebesgue v", cantor, np.ones(N)))
    return out


def adversarial(T, score, rounds, iters):
    """Maximize score(w, v) over log-weights (Nelder-Mead from random starts)."""
    N = T.N

    def f(z):
        z = np.clip(z, -30, 30)
        return -score(np.exp(z[:N]), np.exp(z[N:]))

    best = 0.0
    for _ in range(rounds):
        z0 = 2.5 * RNG.standard_normal(2 * N)
        res = minimize(f, z0, method="Nelder-Mead", options={"maxfev": iters, "xatol": 1e-4, "fatol": 1e-8})
        best = max(best, -res.fun)
    return best


def main():
    T7 = Tree(7)
    w = np.exp(RNG.standard_normal(T7.N))
    W = T7.averages(w)
    err = 0.0
    for k in range(T7.L):
        r = (W[k + 1][0::2] - W[k + 1][1::2]) / W[k]
        err = max(err, np.max(np.abs(W[k + 1][0::2] - W[k] * (1 + r / 2))))
        err = max(err, np.max(np.abs(W[k + 1][0::2] / (2 * W[k]) - (1 + r / 2) / 2)))
    report("labels in Lemma 7.1 (I_- carries 1 + r/2)", err < 1e-12, f"max error {err:.1e}")

    worst_M, worst_LT, worst_q = 0.0, 0.0, 0.0
    gains = []
    for p in (1.25, 1.5, 1.8, 2.0, 2.2, 2.5, 3.0, 4.0, 6.0):
        pp = p / (p - 1)
        for name, w, v in weight_pairs(T7, p):
            c = T7.constants(v, w, p)
            worst_M = max(worst_M, c["M"] / c["Lambda"] ** pp)
            if p > 2:
                worst_LT = max(worst_LT, c["LT"] / bound_LT(c, p))
                if p in (2.2, 3.0, 6.0):
                    q = T7.quad_lower_bound(v, w, p)
                    worst_q = max(worst_q, q / bound_qA(c, p))
                    gains.append(q / c["B1"] ** (1 / p))
    report("Lemma 7.1 (9 values of p in (1,6], 6 weight pairs each, depth 7)", worst_M <= 1 + 1e-9,
           f"max C_M / Lambda_p^p' = {worst_M:.3f}")
    report("Theorem 1.3(ii) closed form (p = 2.2, 2.5, 3, 4, 6; depth 7)", worst_LT <= 1 + 1e-9,
           f"max C_LT / bound = {worst_LT:.3e}")
    report("Theorem 1.3(i), structured weights (p = 2.2, 3, 6; depth 7)", worst_q <= 1 + 1e-9,
           f"max [w,v]_lower / bound = {worst_q:.3f} (max [w,v]_lower / C_B1^(1/p) = {max(gains):.3f})")

    T3 = Tree(3)
    adv_q, adv_M = {}, {}
    for p in (2.2, 3.0, 6.0):
        adv_q[p] = adversarial(T3, lambda w, v: T3.quad_lower_bound(v, w, p, starts=4)
                               / bound_qA(T3.constants(v, w, p), p), rounds=6, iters=500)
    report("Theorem 1.3(i), adversarial weights (depth 3)", max(adv_q.values()) <= 1 + 1e-9,
           "max [w,v]_lower / bound = " + ", ".join(f"{r:.3f} (p={p})" for p, r in adv_q.items()))
    for p in (1.25, 1.5, 3.0):
        def score_M(w, v, p=p):
            c = T3.constants(v, w, p)
            return c["M"] / c["Lambda"] ** (p / (p - 1))
        adv_M[p] = adversarial(T3, score_M, rounds=6, iters=1500)
    report("Lemma 7.1, adversarial weights (depth 3)", max(adv_M.values()) <= 1 + 1e-9,
           "max C_M / Lambda_p^p' = " + ", ".join(f"{r:.3f} (p={p})" for p, r in adv_M.items()))

    n_fail = RESULTS.count(False)
    print(f"\n{len(RESULTS)} checks, {n_fail} failed")
    return 1 if n_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
