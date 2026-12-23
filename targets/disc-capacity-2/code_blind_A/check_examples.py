# Sanity checks for the extremal examples of Theorem 3(b).  Evidence only, not a proof.
#
# Example family (0 < delta < Lambda/2):  a = 1-R,
#   mu = (R/2) * (unit mass at a) + (1 - (R/2) P_a) dtheta/(2 pi) on the unit circle,  M = 0,
#   U_mu = -(R/2) G(z,a) on D,  G = Green function of D,
#   E   = {G >= 2 delta/R}    = disc of radius rho   (1-a^2)/(1-rho^2 a^2),        rho = exp(-2 delta/R),
#   A   = {G >= 2 c delta/R}  = disc of radius rho^c (1-a^2)/(1-rho^(2c) a^2).
# Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_examples.py
import math
import numpy as np


def log_Rstar(delta, Lam):
    """log of the solution R in (exp(-Lam),1] of R*(Lam+log R)=delta."""
    lo, hi = -Lam, 0.0
    for _ in range(300):
        mid = 0.5 * (lo + hi)
        val = Lam + mid
        if val <= 0 or mid + math.log(val) < math.log(delta):
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def log_radius(R, x):
    """log of the Euclidean radius of the pseudohyperbolic disc with centre 1-R and radius exp(-x)."""
    q = R * (2.0 - R)
    return -x + math.log(q) - math.log(-math.expm1(-2 * x) + math.exp(-2 * x) * q)


def solve_R(delta, Lam):
    """R in (0,1) with log_radius(R, 2 delta/R) = -Lam (needs delta < Lam/2)."""
    lo, hi = math.log(1e-300), 0.0
    for _ in range(400):
        mid = 0.5 * (lo + hi)
        R = math.exp(mid)
        if log_radius(R, 2 * delta / R) < -Lam:
            lo = mid
        else:
            hi = mid
    return math.exp(0.5 * (lo + hi))


def potential_check(rng, trials=200, n=200000):
    """compare U_mu computed by quadrature with -(R/2) G(z,a); also positivity and total mass of mu."""
    th = 2 * np.pi * (np.arange(n) + 0.5) / n
    zeta = np.exp(1j * th)
    worst = 0.0
    worst_mass = 0.0
    min_density = 1.0
    for _ in range(trials):
        R = rng.uniform(0.02, 1.0)
        a = 1 - R
        z = math.sqrt(rng.uniform(0, 0.98 ** 2)) * np.exp(2j * np.pi * rng.uniform())
        P = (1 - a * a) / np.abs(zeta - a) ** 2
        dens = 1 - 0.5 * R * P
        min_density = min(min_density, dens.min())
        worst_mass = max(worst_mass, abs(0.5 * R + dens.mean() - 1))
        U = 0.5 * R * math.log(abs(z - a)) + np.mean(dens * np.log(np.abs(z - zeta)))
        G = math.log(abs((1 - a * z) / (z - a)))
        worst = max(worst, abs(U + 0.5 * R * G))
    return worst, worst_mass, min_density


def disc_check(rng, trials=2000):
    """compare the disc formula with the pseudohyperbolic definition on boundary points."""
    worst = 0.0
    for _ in range(trials):
        a = rng.uniform(0, 0.99)
        r = rng.uniform(0.001, 0.999)
        cen = (1 - r * r) * a / (1 - r * r * a * a)
        rad = r * (1 - a * a) / (1 - r * r * a * a)
        z = cen + rad * np.exp(2j * np.pi * rng.uniform())
        worst = max(worst, abs(abs((z - a) / (1 - a * z)) - r))
    return worst


def main():
    rng = np.random.default_rng(1)
    w, m, d = potential_check(rng)
    print("potential formula: max error %.2e, total mass error %.2e, min density on T %.3f" % (w, m, d))
    print("disc formula: max error %.2e" % disc_check(rng))

    # ratios:  upper = cap A * c / ((cap E)^c Rstar^(1-c))   should be <= e^2
    #          lower = cap A     / ((cap E)^c Rstar^(1-c))   should be bounded below (Theorem 3(a))
    #          strong = the same ratio as lower, only for c delta >= Rstar;  should be <= 5
    max_upper, min_lower, max_R1, max_kappa, max_strong = -1e9, 1e9, -1e9, -1e9, -1e9
    count = 0
    for Lam in np.geomspace(1e-3, 1e5, 60):
        for frac in np.concatenate([np.geomspace(1e-6, 0.4999, 60), np.linspace(0.5, 1.0, 11)]):
            delta = frac * Lam
            lRs = log_Rstar(delta, Lam)
            for c in [1e-4, 1e-3, 1e-2, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99, 0.999]:
                if frac < 0.5:
                    if delta / 1.0 < 1e-290:
                        continue
                    R = solve_R(delta, Lam)
                    x = 2 * delta / R
                    lE = log_radius(R, x)
                    assert abs(lE + Lam) <= 1e-6 * max(1.0, Lam), (Lam, frac, lE)
                    lA = log_radius(R, c * x)
                    max_R1 = max(max_R1, math.log(R) - lRs)
                    max_kappa = max(max_kappa, lE + x - lRs)
                else:
                    lE = -Lam
                    lA = -c * Lam
                ref = c * lE + (1 - c) * lRs
                max_upper = max(max_upper, lA + math.log(c) - ref)
                min_lower = min(min_lower, lA - ref)
                if math.log(c * delta) >= lRs:
                    max_strong = max(max_strong, lA - ref)
                count += 1
    print("cases:", count)
    print("max of R_1/R_*            : %.4f   (claimed <= 2)" % math.exp(max_R1))
    print("max of kappa/R_*          : %.4f   (claimed <= e^2 = %.4f)" % (math.exp(max_kappa), math.e ** 2))
    print("max of c*capA/(capE^c R_*^(1-c)) : %.4f   (claimed <= e^2)" % math.exp(max_upper))
    print("min of   capA/(capE^c R_*^(1-c)) : %.4f   (Theorem 3(a): bounded below)" % math.exp(min_lower))
    print("max of   capA/(capE^c R_*^(1-c)) for c*delta >= R_* : %.4f   (claimed <= 5)" % math.exp(max_strong))


if __name__ == "__main__":
    main()
