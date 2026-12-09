"""Rigorous bound for sup_theta |D(theta)|, D = l_K - l_{R_{pi/2}K}, on [0, pi/4] (hence everywhere, by the symmetries
D(-t) = D(t), D(t + pi/2) = -D(t), which follow from rho being a cosine polynomial with even frequencies).

Cover [0, pi/4] by X_j = [theta_j - h, theta_j + h], theta_j = (2j+1) h, h = 2^-hexp, j = 0..J-1, 2Jh > pi/4.
On X_j (Taylor with Lagrange remainder, real variable only):
   D(theta_j + t) = sum_{n<N} D_n(theta_j) t^n + D_N(xi) t^N,   xi in X_j,
   |D_N(xi)| <= sum over the four terms of sup_{X_j} |r_N|   (r-coefficients enclosed over the whole ball, no cancellation used).
The polynomial part is bounded on S sub-balls of [-h, h] by ball Horner evaluation.
Usage: python3 certify.py COEFF_FILE hexp N prec jlo jhi OUT [S]
"""
import sys, time
from flint import arb, ctx
from blcert import load_coeffs, Body


def horner(cs, t):
    acc = arb(0)
    for c in reversed(cs):
        acc = acc * t + c
    return acc


def main():
    path, hexp, N, prec, jlo, jhi, out = sys.argv[1:8]
    S = int(sys.argv[8]) if len(sys.argv) > 8 else 4
    hexp, N, prec, jlo, jhi = int(hexp), int(N), int(prec), int(jlo), int(jhi)
    ctx.prec = prec
    B = Body(load_coeffs(path))
    h = arb(2) ** (-hexp)
    J = int((arb.pi() / 4 / (2 * h)).upper().floor().unique_fmpz()) + 1
    assert bool(2 * J * h > arb.pi() / 4)
    jhi = min(jhi, J)
    hp = arb.pi() / 2
    f = open(out, "w")
    f.write("# certify.py file=%s h=2^-%d N=%d prec=%d S=%d J=%d range=[%d,%d)\n" % (path, hexp, N, prec, S, J, jlo, jhi))
    f.write("# columns: j theta_j |D(theta_j)|_lower  poly_bound  remainder_bound  total_bound\n")
    worst = arb(0)
    worst_j = -1
    best_low = arb(0)
    best_low_j = -1
    worst_rem = arb(0)
    t0 = time.time()
    sub = [arb(-h + (2 * i + 1) * h / S, h / S) for i in range(S)]
    for j in range(jlo, jhi):
        th = (2 * j + 1) * h
        D, parts, xs = B.D_series(th, N)
        X = arb(th, h)
        args = [X, -X, X + hp, -X - hp]
        UN = arb(0)
        for i, psi in enumerate(args):
            cb, _ = B.r_series(psi, N + 1, guess=xs[i])
            UN += abs(cb[N]).upper()
        rem = arb((UN * h ** N).upper())
        pb = arb(0)
        for tb in sub:
            v = abs(horner(D, tb)).upper()
            if bool(v > pb):
                pb = arb(v)
        tot = arb((pb + rem).upper())
        low = abs(D[0]).lower()
        if bool(tot > worst):
            worst, worst_j = tot, j
        if bool(low > best_low):
            best_low, best_low_j = arb(low), j
        if bool(rem > worst_rem):
            worst_rem = rem
        if j % 25 == 0 or j == jhi - 1:
            f.write("%d %s %s %s %s %s\n" % (j, th.mid().str(12), arb(low).str(6), pb.str(6), rem.str(4), tot.str(6)))
            f.flush()
    f.write("# SUMMARY range=[%d,%d): sup bound on union of X_j = %s (at j=%d); max_j |D(theta_j)| >= %s (at j=%d, theta=%s); "
            "max remainder = %s; time %.1fs\n" % (jlo, jhi, worst.str(8), worst_j, best_low.str(8), best_low_j,
                                                  ((2 * best_low_j + 1) * h).mid().str(15), worst_rem.str(4), time.time() - t0))
    f.close()


if __name__ == "__main__":
    main()
