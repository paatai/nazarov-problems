# Curated by Paata Ivanisvili
"""Hostile audit A, check 7 (optional file constructor_A2.md, Theorem 7, Steps 1-4).

A is a diagonal matrix with 2 d_k simple eigenvalues in the window W_k = (q^{-k-1}, q^{-k}], k = k0..k0+3, and one
more eigenvalue window below for phi_0.  phi_{k,j} = cos(w) e_{2j-1} + sin(w) e_{2j} are NOT eigenvectors, so the
correction rho (x) psi is needed.  T_k = const*k^{-2}-like (much longer than necessary, as in the text).
Checked in ball arithmetic, with all derivatives up to the order used:
   (Ae)' = -(I - P(t)) e,  P = [I - D (I - cS - R)] Pi_1 + rho (x) psi,  <e,psi> = 1,
   the nonlinear equation for x_1 = y phi_0 + delta e and x_2 = y phi_0 (inside the region where Theta(u)=u),
   and the size of the correction P_2 for eps_k = exp(-3 mu_k).
"""
import random, math
from flint import arb, arb_series, ctx, fmpq
from block_model import Model, iszero, l2_upper, l2_lower

random.seed(7)
order = 8
k0 = 90
M = Model(gamma=fmpq(1, 4), s=fmpq(3), k0=k0, nblocks=4, order=order, prec=900,
          custom=lambda k: (3, arb(64 * 3) * 10 * arb(8) / (arb(1) + arb(1) / 64) ** k0 * (arb(k0) / k) ** fmpq(1, 2)))
B, q, c = M.B, M.q, M.c
# spectrum and vectors
A, vec, alpha, rem = {}, {}, {}, {}
for k in M.ks:
    lo, hi = q ** (-k - 1), q ** (-k)
    eps = (-3 * B[k].mu).exp()
    for j in range(1, B[k].d + 1):
        a1 = lo + (hi - lo) * arb(fmpq(random.randint(50, 900), 1000))
        a2 = a1 + eps * arb(fmpq(random.randint(300, 999), 1000))
        w = arb(fmpq(random.randint(1, 1500), 1000))
        A[(k, j, 1)], A[(k, j, 2)] = a1, a2
        vec[(k, j)] = {1: w.cos(), 2: w.sin()}
        alpha[(k, j)] = a1
        rem[(k, j)] = {i: (A[(k, j, i)] - a1) * vec[(k, j)][i] for i in (1, 2)}
# phi_0
k00 = k0 - 7
a1, a2 = q ** (-k00 - 1) * arb("1.002"), q ** (-k00 - 1) * arb("1.012")
vec0 = {1: arb("0.6"), 2: arb("0.8")}
a0 = a1 * vec0[1] ** 2 + a2 * vec0[2] ** 2
r0 = {1: a1 * vec0[1] - a0 * vec0[1], 2: a2 * vec0[2] - a0 * vec0[2]}
print("a0=%.6f |r0|/a0=%.2e <= c/8=%.2e" % (float(a0), float((r0[1] ** 2 + r0[2] ** 2).sqrt() / a0), float(c / 8)))


def pi_k(k, t):
    if k == k0:
        return arb_series([1])
    b = B[k - 1]
    return M.h((t - b.sigma + b.theta / 8) / (b.theta / 4))


worst, worstP2, worstNL = 0.0, 0.0, 0.0
for k in M.ks[:-1]:
    b = B[k]
    pts = [b.tau + b.T * arb(fmpq(i, 40)) for i in (-9, -3, 1, 7, 12)] if k > k0 else [b.T * arb(fmpq(i, 40)) for i in (1, 7, 12)]
    pts += [b.sigma + b.theta * arb(fmpq(i, 100)) for i in (-90, -61, -47, -38, -27, -12, -6, 1, 5, 11, 26, 37, 48, 70)]
    for t0 in pts:
        t = M.T(t0)
        ref = max((float(B[kk].loga + M.logell(kk, t0)), kk) for kk in (k, k + 1))
        ref = B[ref[1]].loga + M.logell(ref[1], t0)
        e = M.e(t0, ref)
        # R e
        Re = {kk: [arb_series([0])] * B[kk].d for kk in M.ks}
        for (_, kr, kc, v) in M.R_terms(t0):
            if kc in e:
                Re[kr] = [x + y * e[kc][-1] for x, y in zip(Re[kr], v)]
        # psi
        psi = {}
        for kk in M.ks:
            pk = pi_k(kk, t) - (pi_k(kk + 1, t) if kk + 1 in M.ks else arb_series([0]))
            if not iszero(pk):
                psi[kk] = pk * (-(B[kk].loga + M.logell(kk, t) - ref)).exp()
        one = arb_series([0])
        for kk, v in psi.items():
            if kk in e:
                one = one + v * e[kk][-1]
        assert abs(one[0] - 1) < arb(10) ** (-80) and all(abs(one[m]) < arb(10) ** (-60) for m in range(1, order)), (k, one)
        # rho = sum b' r ;  coordinates (k,j,i)
        rho, lhs, rhs, ecoord = {}, {}, {}, {}
        for kk, comp in e.items():
            for j in range(1, B[kk].d + 1):
                db = comp[j - 1].derivative()
                for i in (1, 2):
                    rho[(kk, j, i)] = db * rem[(kk, j)][i]
                    lhs[(kk, j, i)] = db * A[(kk, j, i)] * vec[(kk, j)][i]
                    ecoord[(kk, j, i)] = comp[j - 1] * vec[(kk, j)][i]
        # P e = e - D(e - cSe - Re) + rho <e,psi>
        res = []
        for key in lhs:
            kk, j, i = key
            comp = e[kk]
            inner = comp[j - 1] - (c * comp[j - 2] if j > 1 else arb_series([0])) - Re[kk][j - 1]
            Pe = ecoord[key] - alpha[(kk, j)] * B[kk].mu * inner * vec[(kk, j)][i] + rho[key] * one
            res.append(lhs[key] + ecoord[key] - Pe)
        for kk in M.ks:              # R e must not leak into inactive blocks
            if kk not in e:
                assert all(iszero(x) for x in Re[kk])
        for m in range(order - 1):
            worst = max(worst, float((l2_upper(res, m) / l2_lower(list(ecoord.values()), m)).upper()))
        p2 = float((l2_upper(list(rho.values()), 0) * l2_upper(list(psi.values()), 0)).upper())
        worstP2 = max(worstP2, p2)
        # nonlinear equation, component along phi_0 and r0: (A x_2)' = y'(a0 phi_0 + r_0) = -x_2 - (y/a0) r_0
        y = (-t / a0).exp()
        for i, ai in ((1, a1), (2, a2)):
            z = (y * vec0[i] * ai).derivative() + y * vec0[i] + y / a0 * r0[i]
            for m in range(order - 1):
                worstNL = max(worstNL, float((abs(z[m]) / abs(y[m]) if m < order else arb(0)).upper()))
print("worst relative residual of (Ae)' = -(I-P)e, derivatives of order < %d: %.1e" % (order - 1, worst))
print("sup ||P_2|| at the sample points (eps_k = exp(-3 mu_k), mu_k ~ %.2f): %.2e" % (float(B[k0].mu), worstP2))
print("worst relative residual of the phi_0 part of the nonlinear equation: %.1e" % worstNL)
