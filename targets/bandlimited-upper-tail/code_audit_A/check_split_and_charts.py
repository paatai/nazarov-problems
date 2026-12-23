"""Hostile audit A, evidence only.  Sanity checks for Lemmas 3.5, K_S and S_S.

(A) chart geometry of kappa_0(zeta) = (e_0+zeta)(1+zeta.zeta)^(-1/2): |Im kappa| <= 2|eta|, and the Jacobian
    J of kappa_0^* (dvol db) against J_g(xi)^2 = (1+|xi|^2)^{-(m+1)} (finite differences), m = 2, 3.
(B) the normalized smooth kernel a_T^2 K_T[phi](d) and its first derivative/T on S^2 and S^3:
    sup over T d >= r of |k|, for r up to pi T (antipode included), against the sharp band kernel.
(C) remainder variance a_T^2 int (1-chi_rho)^2 q_T^2 for rho = 2,...,64.
(D) shell variance sigma_S^2 at finite T against the asymptotic bound 4 m omega/(1-alpha^m).

Run: nice -n 10 python3 -B check_split_and_charts.py > check_split_and_charts.out
"""
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import numpy as np

rng = np.random.default_rng(20261221)


def kappa0(z):
    m = len(z)
    v = np.concatenate([[1.0 + 0j], z])
    return v / np.sqrt(1 + np.sum(z * z) + 0j)


def theta(z):
    a, b = z.real, z.imag
    return a / np.linalg.norm(a), b


def frame(x):
    """orthonormal basis of x^perp, locally smooth near a fixed x (Gram-Schmidt on coordinate vectors)."""
    m = len(x) - 1
    E = []
    for i in range(1, m + 1):
        v = np.zeros(m + 1)
        v[i] = 1
        v = v - x * (x @ v)
        for e in E:
            v = v - e * (e @ v)
        E.append(v / np.linalg.norm(v))
    return np.array(E).T


def coords(w, m):
    """w in R^{2m} -> (gnomonic coordinate of x, fibre coordinate of b)."""
    z = kappa0(w[:m] + 1j * w[m:])
    x, b = theta(z)
    return np.concatenate([x[1:] / x[0], frame(x).T @ b]), x


def part_A():
    print("(A) charts: worst ratios over 4000 random points, |xi|<=1/4, |eta|<=1/16")
    for m in (2, 3):
        im, jmin, jmax, base = 0, 9, 0, 0
        for _ in range(4000):
            xi = rng.normal(size=m)
            xi *= 0.25 * rng.random() ** (1 / m) / np.linalg.norm(xi)
            eta = rng.normal(size=m)
            eta *= rng.random() / 16 / np.linalg.norm(eta)
            z = kappa0(xi + 1j * eta)
            im = max(im, np.linalg.norm(z.imag) / np.linalg.norm(eta))
            w = np.concatenate([xi, eta])
            h = 1e-5
            D = np.zeros((2 * m, 2 * m))
            for i in range(2 * m):
                e = np.zeros(2 * m)
                e[i] = h
                D[:, i] = (coords(w + e, m)[0] - coords(w - e, m)[0]) / (2 * h)
            c, x = coords(w, m)
            J = abs(np.linalg.det(D)) * (1 + c[:m] @ c[:m]) ** (-(m + 1) / 2)
            Jg2 = (1 + xi @ xi) ** (-(m + 1))
            jmin, jmax = min(jmin, J), max(jmax, J)
            base = max(base, abs(J / Jg2 - 1))
        print(f"  m={m}: |Im kappa|/|eta| <= {im:.4f};  J in [{jmin:.4f}, {jmax:.4f}];  max |J/J_g^2-1| = {base:.4f}")


def step(t):
    a = np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0)
    b = np.where(t < 1, np.exp(-1 / np.maximum(1 - t, 1e-300)), 0.0)
    return a / (a + b)


def phi(t, alpha, om):
    return step((t - alpha - om) / om) * step((1 - om - t) / om)


def zonal(m, coef, th):
    """sum_l coef_l G_l(cos th) and its th-derivative by the three-term recurrence (coef for l=0..L)."""
    lam = (m - 1) / 2
    x = np.cos(th)
    # normalized G_l: (l+2lam) G_{l+1} = 2(l+lam) x G_l - l G_{l-1}
    g0, g1 = np.ones_like(x), x.copy()
    s = coef[0] * g0 + (coef[1] * g1 if len(coef) > 1 else 0)
    for l in range(1, len(coef) - 1):
        g0, g1 = g1, (2 * (l + lam) * x * g1 - l * g0) / (l + 2 * lam)
        s = s + coef[l + 1] * g1
    return s


def dims(m, L):
    f = lambda a: math.comb(a, m) if a >= m else 0
    return np.array([f(l + m) - f(l + m - 2) for l in range(L + 1)], float)


def band(m, T, alpha):
    L = int(T) + 2
    l = np.arange(L + 1)
    lamb = l * (l + m - 1.0)
    inb = (lamb >= alpha ** 2 * T ** 2) & (lamb <= T ** 2)
    return l, np.sqrt(lamb + 1), inb, dims(m, L)


def part_B(alpha=0.3):
    print(f"(B) smooth kernel a_T^2 K_T[phi]/a_T^2T^m ~ k(d); alpha={alpha}, omega=(1-alpha)/8. Columns: T; sup_(Td>=r)|k| for r=20,60,150; |k(pi)|; "
          "sup|k'|/T near the antipode; sharp kernel |k(pi)| T^((m-1)... raw)")
    for m in (2, 3):
        for T in (60, 120, 240, 480):
            om = (1 - alpha) / 8
            l, tau, inb, d = band(m, T, alpha)
            D = d[inb].sum()
            w = phi(tau / T, alpha, om) * d / D
            assert np.all((phi(tau / T, alpha, om) == 0) | inb)
            th = np.linspace(0, math.pi, 20001)
            k = zonal(m, w, th)
            ksh = zonal(m, inb * d / D, th)
            dk = np.gradient(k, th) / T
            r = [np.abs(k[th * T >= q]).max() if T * math.pi > q else float('nan') for q in (20, 60, 150)]
            near = th > math.pi - 10 / T
            print(f"  m={m} T={T:4d}: {r[0]:.2e} {r[1]:.2e} {r[2]:.2e} | {abs(k[-1]):.2e} | {np.abs(dk[near]).max():.2e} | sharp {abs(ksh[-1]):.2e}")


def chi1(s):
    return 1 - step((s - 1) / 3)


def part_C(alpha=0.3):
    print("(C) Var G_rho = a_T^2 int (1-chi_rho)^2 q_T^2 (normalized field), rho = 2,4,8,16,32,64")
    for m in (2, 3):
        for T in (120, 480):
            om = (1 - alpha) / 8
            l, tau, inb, d = band(m, T, alpha)
            D = d[inb].sum()
            area = 2 * math.pi ** ((m + 1) / 2) / math.gamma((m + 1) / 2)
            am1 = 2 * math.pi ** (m / 2) / math.gamma(m / 2)
            th = np.linspace(0, math.pi, 40001)
            q = zonal(m, phi(tau / T, alpha, om) * d / area, th)
            aT2 = area / D
            out = []
            tot = aT2 * np.trapezoid(q ** 2 * am1 * np.sin(th) ** (m - 1), th)
            exact = np.sum(phi(tau / T, alpha, om) ** 2 * d) / D
            for rho in (2, 4, 8, 16, 32, 64):
                c = chi1((2 * np.sin(th / 2) * T / rho) ** 2)
                out.append(aT2 * np.trapezoid(((1 - c) * q) ** 2 * am1 * np.sin(th) ** (m - 1), th))
            print(f"  m={m} T={T}: Var F_b {tot:.5f} (spectral sum {exact:.5f}); " + " ".join(f"{v:.1e}" for v in out))


def part_D():
    print("(D) shell variance sigma_S^2 at finite T, omega=(1-alpha)/16, against 4 m omega/(1-alpha^m)")
    for m in (2, 3):
        for alpha in (0.0, 0.5):
            om = (1 - alpha) / 16
            row = []
            for T in (20.0, 50.3, 200.0, 1000.7):
                l, tau, inb, d = band(m, T, alpha)
                row.append(np.sum(d[inb] * (1 - phi(tau[inb] / T, alpha, om) ** 2)) / d[inb].sum())
            print(f"  m={m} alpha={alpha}: " + " ".join(f"{v:.4f}" for v in row) + f"   asymptotic bound {4 * m * om / (1 - alpha ** m):.4f}")


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()
