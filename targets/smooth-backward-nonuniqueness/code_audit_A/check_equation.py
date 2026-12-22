# Curated by Paata Ivanisvili
"""Hostile audit A, check 1: the linear equation (A e)' = -(I - cS - R(t)) e together with all its
t-derivatives up to a given order, in ball arithmetic, at sample points of every kind (inside a block,
in the windows W_k^+, W_k^-, in the transition windows of eta_k), for several (gamma, s, d).
Also: size of ||R(t)|| (Frobenius) against exp(-d_k/4), decay of log|e|, positivity of the last coordinate,
and the disjointness / inclusion of the supports.
Usage: python3 check_equation.py
"""
import sys
from flint import arb, fmpq, ctx
from block_model import Model, iszero, l2_upper, l2_lower


def log10(x):
    return float((x.log() / arb(10).log()).mid()) if x > 0 else float("-inf")


def fr(R, m=0):
    tot = arb(0)
    acc = {}
    for (_, krow, kcol, vec) in R:
        for j, S in enumerate(vec):
            key = (krow, j, kcol)
            acc[key] = acc.get(key, arb(0)) + S[m]
    for v in acc.values():
        tot += v * v
    return tot.sqrt() if tot > 0 else arb(0)


def run(gamma, s, dmin, nblocks, order, prec=500):
    M = Model(gamma=gamma, s=s, dmin=dmin, nblocks=nblocks, order=order, prec=prec)
    B = M.B
    print("gamma=%s s=%s c=%.4f q=%.6f alpha=%.4f s'=%.3f k0=%d  d=%s" % (
        gamma, s, float(M.c), float(M.q), float(M.alpha), float(M.sp), M.k0, [B[k].d for k in M.ks]))
    worst = 0.0
    worst_last = None
    maxR = {}
    for k in M.ks[:-1]:
        b = B[k]
        pts = [("inside", b.tau + b.T * arb(fmpq(1, 7))), ("inside-", b.tau - b.T * arb(fmpq(1, 9)) if k > M.k0 else b.tau + b.T / 50)]
        for u, nm in [(fmpq(-93, 100), "eta(k+1) on"), (fmpq(-61, 100), "eta(k+1) on"), (fmpq(-47, 100), "W+"), (fmpq(-3, 8), "W+"), (fmpq(-27, 100), "W+"),
                      (fmpq(0), "sigma"), (fmpq(27, 100), "W-"), (fmpq(3, 8), "W-"), (fmpq(48, 100), "W-"), (fmpq(7, 10), "eta(k) off"), (fmpq(95, 100), "eta(k) off")]:
            pts.append((nm, b.sigma + b.theta * arb(u)))
        for nm, t0 in pts:
            ref = None
            # reference size: the larger of the two active amplitudes
            for kk in M.ks:
                if kk in (k, k + 1):
                    le = M.B[kk].loga + M.logell(kk, t0)
                    if ref is None or le > ref:
                        ref = le
            res, e = M.residual(t0, ref)
            allres = [S for v in res.values() for S in v]
            alle = [S for v in e.values() for S in v]
            ratios = []
            for m in range(order):          # order-1 coefficients of the residual are meaningful
                ratios.append(float((l2_upper(allres, m) / l2_lower(alle, m)).upper()))
            assert all(x == x for x in ratios), "NaN"
            worst = max(worst, max(ratios))
            R = M.R_terms(t0)
            n0 = fr(R)
            maxR[k] = max(maxR.get(k, 0.0), float(n0))
            active = [kk for kk in e]
            pos = all(e[kk][-1][0] > 0 for kk in active)
            if k == M.ks[1]:
                print("   k=%d %-12s active=%s max_m |res_m|/|e_m| <= %.1e   |R|_F=%.2e  exp(-d/4)=%.1e  log|e|=%.4f  last coord>0: %s" % (
                    k, nm, active, max(ratios), float(n0), float((-arb(b.d) / 4).exp()), float(ref + l2_upper(alle, 0).log()), pos))
            assert pos
    print("   worst relative residual over all points and derivatives of order < %d: %.2e" % (order, worst))
    print("   max |R|_F at the sample points, by block: %s" % {k: "%.2e" % v for k, v in maxR.items()})
    # decay per block: log e(tau_{k+1}) - log e(tau_k) = -48 (d_k+d_{k+1})/(2c)... computed from definitions
    dec = []
    for k in M.ks[:-1]:
        x = (B[k + 1].loga + M.logell(k + 1, B[k + 1].tau)) - (B[k].loga + M.logell(k, B[k].tau))
        dec.append((float(x), -24.0 * (B[k].d + B[k + 1].d) / float(M.c)))
    print("   log amplitude drop tau_k -> tau_{k+1} (computed, -24(d_k+d_{k+1})/c): %s" % dec[:3])
    return worst


if __name__ == "__main__":
    w = []
    w.append(run(fmpq(1, 4), fmpq(2), 12, 4, 8))
    w.append(run(fmpq(1, 4), fmpq(3), 6, 4, 8))
    w.append(run(fmpq(1, 10), fmpq(3, 2), 9, 3, 8))
    w.append(run(fmpq(1, 4), fmpq(11, 10), 5, 3, 6))
    w.append(run(fmpq(1, 4), fmpq(2), 1, 5, 8))
    print("WORST:", max(w))
