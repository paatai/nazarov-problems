# Curated by Paata Ivanisvili
"""Hostile audit A, check 2: the derivative bounds (3.3) and Lemma F for R, on blocks of very different size.

For each s and for blocks k with d_k from 2 to about 80 we compute the Taylor coefficients of the three kinds
of terms R_k^0, R_k^+, R_k^- up to order Mmax on a grid of points that covers all windows and print
   C1(k,m) = ( sup_t ||d^m R_k^.|| / ( (m!)^{s'} N_k^m e^{-d_k/4} ) )^{1/(m+1)}      [claim (3.3): bounded in k and m]
   C2(k,m) = ( sup_t ||d^m R_k^.|| / ( (m!)^{s}  e^{-d_k/8} ) )^{1/(m+1)}            [claim in the proof of Lemma F]
(Frobenius norm of one rank one term = its operator norm).
Usage: python3 check_derivatives.py [Mmax]
"""
import sys, math
from flint import arb, fmpq
from block_model import Model, iszero, l2_upper

Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 24


def lg(x):
    x = arb(x)
    if not x > 0:
        return float("-inf")
    return float(x.log().mid())


def scan(s, gamma, d_targets):
    print("s=%s gamma=%s" % (s, gamma))
    glob1 = [float("-inf")] * (Mmax + 1)
    glob2 = [float("-inf")] * (Mmax + 1)
    for dt in d_targets:
        M = Model(gamma=gamma, s=s, dmin=dt, nblocks=3, order=Mmax, prec=100 + 8 * dt + 4 * Mmax)
        k = M.k0 + 1                    # a block with neighbours on both sides
        B = M.B
        alpha, sp = float(M.alpha), float(M.sp)
        Nk = {kk: float(B[kk].mu) ** (1 - alpha) for kk in B}
        pts = []
        p, b = B[k - 1], B[k]
        for i in range(1, 12):          # transition windows of eta_k and of the chi's: relative positions in (-1,1)
            u = fmpq(2 * i - 12, 12) + fmpq(1, 97)
            pts.append(p.sigma + p.theta * arb(u))
            pts.append(b.sigma + b.theta * arb(u))
        for i in range(5):              # finer grid in the W windows
            for sgn in (-1, 1):
                u = fmpq(1, 4) + fmpq(1, 4) * fmpq(2 * i + 1, 10)
                pts.append(b.sigma + sgn * b.theta * arb(u))
                pts.append(p.sigma + sgn * p.theta * arb(u))
        for i in range(-4, 5):
            pts.append(b.tau + b.T * arb(fmpq(i, 16)) + b.T * arb(fmpq(1, 1013)))
        sup = {}
        for t0 in pts:
            for (kind, krow, kcol, vec) in M.R_terms(t0):
                key = {"R0": kcol, "R+": kcol, "R-": krow}[kind]     # the index k of R_k^.
                if key not in (k - 1, k):
                    continue
                for m in range(Mmax + 1):
                    v = lg(l2_upper(vec, m)) + math.lgamma(m + 1)    # log of the norm of the m-th derivative
                    sup[(kind, key, m)] = max(sup.get((kind, key, m), float("-inf")), v)
        row1, row2 = [], []
        for m in range(Mmax + 1):
            c1 = max((v - sp * math.lgamma(m + 1) - m * math.log(Nk[key]) + B[key].d / 4.0) / (m + 1) for (kind, key, mm), v in sup.items() if mm == m)
            c2 = max((v - float(M.s) * math.lgamma(m + 1) + B[key].d / 8.0) / (m + 1) for (kind, key, mm), v in sup.items() if mm == m)
            row1.append(c1)
            row2.append(c2)
            glob1[m] = max(glob1[m], c1)
            glob2[m] = max(glob2[m], c2)
        kinds = sorted(set(kk[0] for kk in sup))
        show = [m for m in (0, 1, 2, 4, 8, 12, 16, 20, 24) if m <= Mmax]
        print("  d=%3d mu=%9.4g N=%8.4g kinds=%s" % (b.d, float(b.mu), Nk[k], kinds))
        print("      C1(m): " + " ".join("%d:%.3g" % (m, math.exp(row1[m])) for m in show))
        print("      C2(m): " + " ".join("%d:%.3g" % (m, math.exp(row2[m])) for m in show))
    print("  sup over blocks, C1: " + " ".join("%.3g" % math.exp(x) for x in glob1))
    print("  sup over blocks, C2: " + " ".join("%.3g" % math.exp(x) for x in glob2))


if __name__ == "__main__":
    scan(fmpq(2), fmpq(1, 4), [2, 5, 10, 20, 40])
    scan(fmpq(3), fmpq(1, 4), [2, 5, 10, 20])
    scan(fmpq(3, 2), fmpq(1, 4), [2, 5, 10, 20])
