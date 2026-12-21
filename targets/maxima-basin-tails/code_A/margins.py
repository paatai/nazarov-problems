#!/usr/bin/env python3
"""[numerical; evidence only] Grid checks of the sufficient conditions used in Section 4 of constructor_A.md
(robust star g(z) = z^N - R^N, eps = (R/2)^N/(100N), sup_{|z|<=R+1/2}|f-g| <= eps, coordinates z = R e^{v/N}).

Every quantity is computed relative to R^N; t = e^x is handled in log space where it would underflow.
For each (N, R) the script prints the worst ratio "perturbation bound / model margin" (must be < 1) and the
model margins themselves, evaluated on fine grids.  Run:  nice -n 10 python3 margins.py > margins.txt
"""
import cmath
import math

C1 = 2.15  # |h'| <= C1*eps on the sets used (Cauchy, radius >= 0.4664)
C2 = 9.21  # |h''| <= C2*eps


def star_checks(N, R, nx=3000, ny=60, nth=3000, nr=200):
    ln2 = math.log(2.0)
    lerel = -N * ln2 - math.log(100 * N)  # log(eps / R^N)
    erel = math.exp(lerel)  # may underflow to 0.0 for huge N (then it is negligible)
    xL = -N * ln2 - 1.0
    res = {}

    # (M) maximum disk |z| <= R/2: bounds of Lemma S2 (relative units)
    q = 2.0 ** (-N)
    den = 1.0 - q - erel
    res["M: bound for |w_f| (<1)"] = (N * (N - 1) * q * 4 / R**2 + C2 * erel) / den + (
        (N * q * 2 / R + C1 * erel) / den
    ) ** 2
    res["M: bound for Re(zf'/f)/|z|^2 on |z|=R/2 (<1)"] = (R / 2) * (N * q * 2 / R + C1 * erel) / den / (R * R / 4)

    # (C) channel T = [xL, -0.7] x [-1/2, 1/2]
    worst_x = 0.0
    worst_top = 0.0
    min_wy = float("inf")
    min_wx = float("inf")
    for i in range(nx + 1):
        x = xL + (-0.7 - xL) * i / nx
        z = R * math.exp(x / N)
        small = x < -700.0
        t = 0.0 if small else math.exp(x)
        Nt = 0.0 if small else math.exp(math.log(N) + x)
        for j in range(ny + 1):
            y = -0.5 + j / ny
            ev = 0j if small else cmath.exp(complex(x, y))
            em1 = abs(ev - 1.0)
            Eb = (z * C1 * erel + erel * Nt / em1) / (em1 - erel)
            Wx = -(Nt * (math.cos(y) - t)) / em1**2 - z * z  # W_{g,x}
            min_wx = min(min_wx, -Wx / (z * z))
            worst_x = max(worst_x, Eb / (-Wx))
        # top side y = 1/2 (bottom side is the mirror image); ratio |E|bound / W_{g,y}
        y = 0.5
        ev = 0j if small else cmath.exp(complex(x, y))
        em1 = abs(ev - 1.0)
        erel_over_t = math.exp(lerel - x)
        ratio = (z * C1 * erel_over_t / N + erel / em1) * em1**2 / ((em1 - erel) * math.sin(0.5))
        worst_top = max(worst_top, ratio)
        min_wy = min(min_wy, math.sin(0.5) / em1**2)  # W_{g,y}/(N t) on the top side
    res["C: min(-W_gx/|z|^2) on T (>=1)"] = min_wx
    res["C: max |E|bound/(-W_gx) on T (<1)"] = worst_x
    res["C: min W_gy/(N t) on top side (>=0.214)"] = min_wy
    res["C: max |E|bound/W_gy on top side (<1)"] = worst_top

    # (D) disc |v| <= 1
    min_arc = float("inf")
    worst_arc = 0.0
    min_em1 = float("inf")
    for k in range(nth):
        th = 2 * math.pi * k / nth
        v = cmath.exp(1j * th)
        beta = v / (1 - cmath.exp(-v))
        z = R * math.exp(v.real / N)
        em1 = abs(cmath.exp(v) - 1)
        min_em1 = min(min_em1, em1)
        Eb = (z * C1 * erel + erel * N * abs(beta)) / (em1 - erel)
        arc = N * beta.real - z * z * v.real  # <grad W_g(v), v>
        min_arc = min(min_arc, arc / N)
        worst_arc = max(worst_arc, Eb / arc)
    res["D: min <grad W_g,v>/N on |v|=1 (>0)"] = min_arc
    res["D: max |E|bound/<grad W_g,v> on |v|=1 (<1)"] = worst_arc
    res["D: min |e^v-1| on |v|=1 (>=0.232)"] = min_em1
    worst_crit = 0.0
    for a in range(nr + 1):
        rho = a / nr
        for k in range(0, nth, 10):
            v = rho * cmath.exp(2j * math.pi * k / nth)
            x = v.real
            z = R * math.exp(x / N)
            g_rel = abs(cmath.exp(v) - 1)
            gp_rel = (N / R) * math.exp(x * (N - 1) / N)
            worst_crit = max(worst_crit, z * (g_rel + erel) / (gp_rel - C1 * erel))
    res["D: max |z||f|/|f'| bound on |v|<=1 (<1)"] = worst_crit
    return res


def beta_checks(n=400):
    mr, mb = float("inf"), 0.0
    for a in range(1, n + 1):
        rho = a / n
        for k in range(4 * n):
            v = rho * cmath.exp(2j * math.pi * k / (4 * n))
            b = v / (1 - cmath.exp(-v))
            mr = min(mr, b.real)
            mb = max(mb, abs(b))
    return mr, mb


def lfact(k):
    return math.lgamma(k + 1)


def smallball_unit(N):
    """Exact right side of (N066, 4.1) for R = 1/2: eta = 4^{-N}/(100 N sqrt(N!)), sup over |z| <= 1."""
    leta = -N * math.log(4) - math.log(100 * N) - 0.5 * lfact(N)
    L0 = math.log(16 * math.pi) - 2 * leta
    K = N
    while lfact(K + 1) < L0:
        K += 1
    Lam = math.log(2 * (K + 1)) - leta
    Phi = math.log(2) + 4 * (K + 1) + 2 * (K + 1) * Lam - sum(lfact(k) for k in range(K + 1))
    return K, Phi


def smallball_big(N):
    """Right side of Lemma SB for R = sqrt(N)/3, rho1 = R + 1/2, K = 3N."""
    R = math.sqrt(N) / 3
    rho1 = R + 0.5
    leta = N * math.log(R / 2) - math.log(100 * N) - 0.5 * lfact(N)
    K = 3 * N
    # tail condition: sum_{k>K} rho1^k/sqrt(k!) <= eta/(2 sqrt(pi))
    terms = [k * math.log(rho1) - 0.5 * lfact(k) for k in range(K + 1, K + 400)]
    m = max(terms)
    ltail = m + math.log(sum(math.exp(s - m) for s in terms))
    tail_ok = ltail <= leta - math.log(2 * math.sqrt(math.pi))
    Phi = math.log(2) + 4 * (K + 1)
    for k in range(K + 1):
        ld = leta + 0.5 * lfact(k) - math.log(2 * (K + 1)) - k * math.log(rho1)
        Phi += 2 * max(0.0, -ld)
    return K, Phi, tail_ok, ltail - (leta - math.log(2 * math.sqrt(math.pi)))


if __name__ == "__main__":
    mr, mb = beta_checks()
    print("beta(v)=v/(1-e^{-v}) on |v|<=1: min Re beta = %.5f (claim >= 0.415), max |beta| = %.5f (claim <= 1.585)" % (mr, mb))
    for N in (100, 150, 200, 400, 1000, 3000):
        for R in (0.5, math.sqrt(N) / 3):
            print("\nN = %d, R = %.4f" % (N, R))
            for k, v in star_checks(N, R).items():
                print("  %-52s %.6g" % (k, v))
    print("\nSmall-ball exponents (Phi = -log of the lower bound for the probability)")
    print(" N   | R=1/2: K, (Phi - N^2 log N / 2)/N^2 [claim <= 7.5] | R=sqrt(N)/3: K, Phi/N^2 [claim <= 10], tail ok, log-slack")
    for N in (100, 150, 200, 300, 500, 1000, 2000, 5000, 10000):
        K1, P1 = smallball_unit(N)
        K2, P2, ok, sl = smallball_big(N)
        print(" %5d | %5d  %.4f | %6d  %.4f  %s  %.1f" % (N, K1, (P1 - 0.5 * N * N * math.log(N)) / N**2, K2, P2 / N**2, ok, sl))
