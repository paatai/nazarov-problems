# Curated by Paata Ivanisvili
"""Independent tests for Part II (compositions): Theorem 8 (second part), Lemma 6, Lemma 7,
inequality (8.1), Theorem 10 (a) (admissibility) and Theorem 10 (b) (linear bound), and the
auditor's version of Theorem 10 (b) with a regular weight."""
import numpy as np
from math import e, log, exp, lgamma, floor, ceil, comb, factorial
import mpmath as mp

rng = np.random.default_rng(3)
mp.mp.dps = 40


def series_comp_pow(psi, j, J):
    """coefficients up to z^J of (psi(z))^j, psi = [0, k, ...]"""
    r = [mp.mpf(1)] + [mp.mpf(0)] * J
    for _ in range(j):
        r = [sum(r[i] * psi[k - i] for i in range(k + 1)) for k in range(J + 1)]
    return r


def thm8():
    # phi(x) = (e^x-1)/(e-1), kappa = e/(e-1) at x0 = 1
    kap = mp.e / (mp.e - 1)
    ok = True
    worst = 9e9
    for trial in range(60):
        J = int(rng.integers(1, 11))
        A = np.sort(rng.exponential(1.0, J + 6)) * 10.0 ** rng.uniform(-1, 1.5)
        M = np.concatenate([[1.0], np.cumprod(A)])
        B = A[J - 1]
        # f = M_J B^-J sin^J(B u/J) : sup norms of derivatives bounded by the Fourier sum
        for i in range(J + 6):
            s = sum(comb(J, k) / 2 ** J * abs((J - 2 * k) * B / J) ** i for k in range(J + 1)) if i else 1.0
            if M[J] * B ** (-J) * s > M[i] * (1 + 1e-9):
                ok = False
        psi = [mp.mpf(0)] + [kap / mp.factorial(k) for k in range(1, J + 1)]
        # sin(B psi/J)^J: leading coefficient
        c = series_comp_pow([mp.mpf(0)] + [mp.mpf(B) / J * p for p in psi[1:]], J, J)[J]
        val = M[J] * B ** (-J) * float(c) * factorial(J)
        worst = min(worst, val / (float(kap / mp.e) ** J * M[J]))
    print("Theorem 8, 2nd part: class membership", ok, "; min of derivative / ((kappa/e)^j M_j) = %.4f (>= 1)" % worst)


def lemma6():
    # phi as above, x0 = 1; psi(z) = kappa (e^z - 1), P_l(B) = [z^l] exp(i B psi(z))
    kap = e / (e - 1)
    t0 = 0.5
    Cphi = kap * (exp(t0) - 1 - t0) / t0 ** 2
    from numpy.polynomial import polynomial as P
    # Stirling numbers -> Touchard polynomials T_l(x) = sum S(l,k) x^k, l! P_l(B) = T_l(i B kappa)
    maxl = 60
    S = [[mp.mpf(0)] * (maxl + 1) for _ in range(maxl + 1)]
    S[0][0] = mp.mpf(1)
    for l in range(1, maxl + 1):
        for k in range(1, l + 1):
            S[l][k] = k * S[l - 1][k] + S[l - 1][k - 1]
    worst1 = -9e9
    mp.mp.dps = 80
    for l in (5, 10, 20, 40, 60):
        z = mp.polyroots([S[l][k] for k in range(l, 0, -1)], maxsteps=500, extraprec=400)  # nonzero roots, x = i B kappa
        zeta = [abs(r) / kap for r in z]
        for K in (1 / (kap * t0), 2.0, 4.0):
            lhs = sum(float(mp.log(a / (K * l))) for a in zeta if a > K * l)
            rhs = Cphi * l / (kap ** 2 * K) + 0.5 * log(l) + 1
            worst1 = max(worst1, lhs - rhs)
        if l in (20, 60):
            out = []
            for C1 in (1.0, 3.0, 10.0, 30.0):
                B = C1 * l
                best = -mp.inf
                for eps in np.linspace(0, 0.25, 26):
                    b = B * (1 - eps)
                    v = abs(sum(S[l][k] * mp.mpc(0, b * kap) ** k for k in range(1, l + 1))) / mp.mpf(B) ** l
                    best = max(best, v)
                out.append("A(j)=%gj: %.3f" % (C1, float(best ** (mp.mpf(1) / l))))
            print("  Lemma 6, j=%d: (M'_j/M_j)^(1/j) >= " % l, ", ".join(out), " (kappa = %.3f, kappa/e = %.3f)" % (kap, kap / e))
    print("Lemma 6, Step 1: max(lhs - rhs) = %.3f (<= 0)" % worst1, flush=True)


def lemma7():
    worst = -9e9
    for trial in range(3000):
        J = 60
        A = np.maximum.accumulate(np.exp(np.cumsum(rng.normal(0.05, 0.4, J)))) * 10.0 ** rng.uniform(-1, 1)
        B = np.maximum.accumulate(A * np.exp(rng.normal(0, 0.8, J))) * rng.choice([0.5, 1.0, 2.0])
        q = rng.uniform(0.3, 3)
        lm, lmp = np.cumsum(np.log(A)), np.cumsum(np.log(B))
        D = max(0.0, (np.arange(1, J + 1) * log(q) + lm - lmp).max())
        cA, cB = np.concatenate([[0], np.cumsum(1 / A)]), np.concatenate([[0], np.cumsum(1 / B)])
        for L in range(1, J - 1, 3):
            rem = exp(min(D / L, 500)) * L / (e * q * exp(lm[L - 1] / L))
            d = (cB[L + 1:] - cB[L]) - (cA[L + 1:] - cA[L]) / q - rem
            worst = max(worst, (d / (rem + 1e-300)).max())
    print("Lemma 7: max of (lhs - rhs)/remainder over random weights = %.4f (<= 0)" % worst, flush=True)


def thm10a_admissible(R=3, s=1.0, m=1.2, blocks=2):
    sp = s / 2
    C2 = int(ceil(2 * m + 4))
    Nprev, al = 0, 1
    A = []
    Ap = []
    pars = []
    for i in range(1, blocks + 1):
        L = max((C2 + 4) * al + Nprev, 2 * i * al, int(ceil(2 * al * exp((R - 1) * m / 2) / (R - 1))))
        while ((R - 1) * L) % 2:
            L += 1
        N = R * L
        Ai = (R - 1) * L // 2
        A += [al] * (L - Nprev) + [Ai] * (N - L)
        Ap += [C2 * al / sp] * (C2 * al - Nprev) + [j / sp for j in range(C2 * al + 1, N + 1)]
        pars.append((al, L, N, Ai))
        Nprev, al = N, N ** 3
    A, Ap = np.array(A, float), np.array(Ap)
    J = len(A)
    j = np.arange(1, J + 1)
    assert (np.diff(A) >= 0).all() and (np.diff(Ap) >= 0).all()
    lt = np.concatenate([[0.0], np.cumsum(np.log(A) + log(m) - np.log(j))])  # log (M_l/l!) m^l
    # log partial sums
    ls = np.logaddexp.accumulate(lt)
    lfac = np.concatenate([[0.0], np.cumsum(np.log(j))])
    up = lfac - np.arange(J + 1) * log(s) + ls          # (8.1)
    lMp = np.concatenate([[0.0], np.cumsum(np.log(Ap))])
    d = (up - lMp)
    print("Theorem 10(a), admissibility, R=%d, s=%g, m=%g, blocks (alpha, L, N, A_i) = %s" % (R, s, m, pars))
    print("   max over j <= %d of log( bound (8.1) / M'_j ) = %.3f (<= 0)" % (J, d[1:].max()))
    k = 2 * pars[0][2]
    print("   (M_k/k!)^(1/k) at k = 2N_1: %.1f, N_1^(1/2)/2 = %.1f" % (exp((np.cumsum(np.log(A))[k - 1] - lfac[k]) / k), pars[0][2] ** 0.5 / 2), flush=True)


def bang(cum, L, thr=e):
    """largest N with cum[N]-cum[L] < thr"""
    return int(np.searchsorted(cum, cum[L] + thr, side="left") - 1)


def thm10b(g=None, rs=(30, 300, 3000)):
    """g = None: jump as in the file; g > 1: regular weight with constant g (auditor's version)"""
    s0, m = 2.0, 2.6
    C = 1 / m
    y = C * e
    k2, u = 1.31, 0.01
    ymod = y if g is None else y - 1 / (g - 1)
    lam_lo = exp(-ymod)
    G = 1 + u * log(u) / (1 - u)
    lam_hi = 1 - e * k2 * C / exp(G)
    print("Theorem 10(b)%s: need lambda in (%.3f, %.3f)" % ("" if g is None else ", regular weight, g = %g" % g, lam_lo, lam_hi))
    k1 = 2000
    for r in rs:
        K1 = k1 * r
        k22 = K1 * 40
        J = k22
        j = np.arange(1, J + 1, dtype=float)
        A = C * j
        mid = (j > k1) & (j <= K1)
        if g is None:
            A[mid] = C * K1
        else:
            A[mid] = np.minimum(C * k1 * (j[mid] / k1) ** g, C * K1)
        Ap = k2 * A
        I = (j > u * k1) & (j <= k1)
        Ap[I] = exp(np.log(k2 * C * j[I]).mean())
        assert (np.diff(A) >= -1e-9).all() and (np.diff(Ap) >= -1e-9).all()
        dM = np.cumsum(np.log(Ap) - np.log(k2 * A))
        cA, cB = np.concatenate([[0], np.cumsum(1 / A)]), np.concatenate([[0], np.cumsum(1 / Ap)])
        cB0 = np.concatenate([[0], np.cumsum(1 / (k2 * A))])
        Ls = np.unique(np.concatenate([np.arange(0, 60), np.geomspace(60, K1, 4000).astype(int), np.arange(int(0.2 * k1), k1 + 1)]))
        rat, rat0 = 0, 0
        for L in Ls:
            na, nb, n0 = bang(cA, L), bang(cB, L), bang(cB0, L)
            rat = max(rat, nb / (na + 1))
            rat0 = max(rat0, n0 / (na + 1))
        print("   K/k = %5d: min log(M'_j/(kappa_2^j M_j)) = %.2e;  max N_A'/(N_A+1) = %.2f;  for A' = kappa_2 A: %.1f" % (r, dM.min(), rat, rat0), flush=True)


if __name__ == "__main__":
    thm8()
    lemma6()
    lemma7()
    thm10a_admissible()
    thm10a_admissible(R=2, s=0.5, m=0.6)
    thm10b(rs=(30, 300))
    thm10b(g=6.0, rs=(30, 300))
    thm10b(g=4.2, rs=(30, 300))
