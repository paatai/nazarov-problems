"""Lemma 2.4 by an independent route, and the elementary inequalities of Steps 4 and 6 and Remark 4.4 on grids.

1. Harmonic measure of D_U^+ at w0 = i from the Green function obtained by reflection,
       G(w) = Re Lambda(w),  Lambda(w) = log(U^2 - conj(w0) w) - log(w - w0) - log(U^2 - w0 w) + log(w - conj(w0)),
   (disc Green function minus its reflection in the real axis); the density is the inner normal derivative / (2 pi).
   Compared with k_U and a_U of main.tex (which are derived there from a different conformal map).
2. Lemma 2.4 (i), (ii) on grids, U in [2, 1e6].
3. Steps 4a, 4b, 4c, 6 and the two lower bounds for m_R in Remark 4.4, for q from 1.01 to 20
   (Theorem M covers every p in (1, inf), i.e. every q = p' in (1, inf)).
"""
import numpy as np
from scipy import integrate

PI = np.pi


def kU(u, U):
    return (U * U - 1) * (U * U - u * u) / (PI * (1 + u * u) * (U ** 4 + u * u))


def aU(t, U):
    Y = 0.5 * (U - 1 / U)
    return Y * np.sin(t) / (PI * (np.cos(t) ** 2 + Y * Y))


def dLambda(w, U, w0=1j):
    c = np.conj(w0)
    return -c / (U * U - c * w) - 1 / (w - w0) + w0 / (U * U - w0 * w) + 1 / (w - c)


def part1():
    print("1. harmonic measure from the reflected Green function vs the closed forms")
    worst = 0.0
    for U in [1.5, 2.0, 7.5, 50.0, 1e3]:
        u = np.linspace(-U * 0.999, U * 0.999, 2001)
        u = u[np.abs(u) > 1e-9]
        k_green = -np.imag(dLambda(u + 0j, U)) / (2 * PI)          # inner normal on the diameter is +i
        t = np.linspace(1e-4, PI - 1e-4, 2001)
        w = U * np.exp(1j * t)
        a_green = -U * np.real(dLambda(w, U) * np.exp(1j * t)) / (2 * PI)   # inner normal on the arc is -e^{it}
        e1 = np.max(np.abs(k_green - kU(u, U)) / np.maximum(kU(u, U), 1e-300))
        e2 = np.max(np.abs(a_green - aU(t, U)) / aU(t, U))
        tot = integrate.quad(lambda x: kU(x, U), -U, U, limit=400)[0] + integrate.quad(lambda x: aU(x, U), 0, PI)[0]
        worst = max(worst, e1, e2)
        print(f"   U={U:7.1f}: max rel. diff diameter {e1:.1e}, arc {e2:.1e}; total mass {tot:.12f}")
    print(f"   worst {worst:.1e}")


def part2():
    print("2. Lemma 2.4 (i), (ii)")
    bad = 0
    for U in np.geomspace(2, 1e6, 60):
        u = np.linspace(-U, U, 20001)
        k = kU(u, U)
        bad += np.sum(k < -1e-15) + np.sum(k > 1 / (PI * (1 + u * u)) + 1e-15) \
            + np.sum(k < (1 / (1 + u * u) - U ** -2) / PI - 1e-15)
        t = np.linspace(1e-6, PI - 1e-6, 20001)
        bad += np.sum(aU(t, U) > 8 * np.sin(t) / (3 * PI * U) * (1 + 1e-12))
    print(f"   violations: {bad}")


def mR(r, q, R):
    return (q / PI) * np.maximum(0, r ** (q - 1) * (1 / (1 + r ** (2 * q)) - R ** (-2 * q)))


def part3():
    print("3. Steps 4a, 4b, 4c, 6 and Remark 4.4, q in [1.01, 20]")
    qs = [1.01, 1.1, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0, 20.0]
    v4a = v4b = v4c = v6dom = v6mono = v6bern = v6int = v6low = vrem1 = vrem2 = 0
    for q in qs:
        g = PI / q
        u = np.geomspace(1, 1e8, 4000)
        for eps in [1e-6, 0.3, 1.0]:
            v4a += np.sum((u ** (1 / q) * np.sin(g) + eps) ** q > u * np.sin(g) ** q + q * 2 ** (q - 1) * u ** (1 - 1 / q) * (1 + 1e-12))
        tau = np.linspace(0, PI, 5001)
        v4b += np.sum(np.sin((PI - tau) / q) < (PI - tau) / PI * np.sin(g) - 1e-15)
        r = np.geomspace(1e-6, 1e6, 6000)
        v4c += np.sum(r ** (q - 1) / (1 + r ** (2 * q)) > 1 + 1e-15)
        for U in [1e2, 1e4, 1e8]:
            R = U ** (1 / q)
            rr = np.linspace(1e-6, R, 20001)
            rhs = kU(rr ** q, U) * q * rr ** (q - 1)     # k_U(U) = 0 exactly; round-off there is ~1e-20
            v6dom += np.sum(mR(rr, q, R) > rhs * (1 + 1e-10) + 1e-12 * np.max(rhs))
            r1 = np.linspace(1, R, 20001)
            m1 = mR(r1, q, R)
            v6mono += np.sum(np.diff(m1) > 1e-15 * np.max(m1))
            r2 = np.linspace(2, max(R, 2.0), 20001)
            lhs = r2 ** (q - 1) * (r2 - 1) ** q / (1 + r2 ** (2 * q))
            v6bern += np.sum(lhs < (1 / r2) * (1 - q / r2 - r2 ** (-2 * q)) - 1e-15)
            tot = integrate.quad(lambda x: mR(x, q, R), 1, max(R, 1.0), limit=2000)[0]
            v6int += tot > 1 / PI + 1e-12
            for t0 in [0.1, 1.0, 3.0]:
                r_2 = max(2, 1 + t0)
                if R <= r_2:
                    continue
                val = integrate.quad(lambda s: mR(np.exp(s), q, R) * (np.exp(s) - 1) ** q * np.exp(s),
                                     np.log(1 + t0), np.log(R), limit=4000)[0]
                low = (q / PI) * (np.log(R) - np.log(r_2) - q / 2 - 1 - 1 / (2 * q))
                v6low += val < low
            r3 = np.geomspace(1, R, 20001)
            vrem1 += np.sum(mR(r3, q, R) < (q / PI) * r3 ** (-q - 1) * (1 - r3 ** (-2 * q) - (r3 / R) ** (2 * q)) - 1e-15)
            r4 = np.geomspace(1, 2 ** (-1 / q) * R, 20001)
            vrem2 += np.sum(mR(r4, q, R) < (q / (4 * PI)) * r4 ** (-q - 1) * (1 - 1e-12))
    print(f"   4a (mean value bound): {v4a}; 4b (concavity): {v4b}; 4c (r^(q-1)/(1+r^(2q)) <= 1): {v4c}")
    print(f"   6: domination {v6dom}, monotonicity on [1,R] {v6mono}, Bernoulli chain {v6bern}, int m_R <= 1/pi {v6int}, "
          f"final lower bound {v6low}")
    print(f"   Remark 4.4: first lower bound {vrem1}, second lower bound {vrem2}   (all counts must be 0)")


if __name__ == "__main__":
    part1()
    part2()
    part3()
