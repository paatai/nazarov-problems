"""Numerical checks of explicit inequalities in constructor_A.md (analytic-upper-tail).

Evidence only, not proof. Run: python3 check_lemmas.py > check_lemmas_output.txt

N1  Lemma P: sums of (1+|x-y|)^(-beta) over D-separated sets versus S_beta(D),
    and the shifted form versus (4b+1)^2 + 2^beta S_beta(D).
N2  (C): int (1+|y|)^(-beta) (1+|y-x|)^(-beta) dy versus 2^(beta+1) c_beta (1+|x|)^(-beta).
N3  Lemma 0 on examples (E2), (E3): tube bounds and the Cauchy constants A_alpha, |alpha| <= 2.
N4  Example (E3): covariance K(r) = int q(x+w) q(w) dw decays like r^(-2 gamma), and the lower bound
    K(r) >= pi 2^(-gamma) (1+(r+1)^2)^(-gamma) claimed in Section 1 holds.
"""
import math

import numpy as np
from scipy import integrate, special

rng = np.random.default_rng(20261221)


def S_beta(D, beta):
    return 64.0 * D ** (-beta) / (1.0 - 2.0 ** (2.0 - beta))


def lattice_sum(points, beta, b=0.0, density=None, rmax=None):
    """sum over points != 0 of (1+(|y|-b)_+)^(-beta), plus an integral tail estimate beyond rmax."""
    r = np.hypot(points[:, 0], points[:, 1])
    r = r[r > 1e-12]
    s = np.sum((1.0 + np.maximum(r - b, 0.0)) ** (-beta))
    if density is not None and rmax is not None:
        tail, _ = integrate.quad(lambda t: density * 2 * math.pi * t * (1 + max(t - b, 0.0)) ** (-beta), rmax, np.inf)
        s += tail
    return s


def triangular_lattice(D, rmax):
    n = int(rmax / D) + 2
    i, j = np.meshgrid(np.arange(-2 * n, 2 * n + 1), np.arange(-2 * n, 2 * n + 1), indexing="ij")
    x = D * (i + 0.5 * j)
    y = D * (math.sqrt(3) / 2) * j
    pts = np.stack([x.ravel(), y.ravel()], axis=1)
    return pts[np.hypot(pts[:, 0], pts[:, 1]) <= rmax]


def random_separated(D, radius, tries=60000):
    """random sequential adsorption of a D-separated set in a disc, containing 0."""
    pts = [np.zeros(2)]
    cand = rng.uniform(-radius, radius, size=(tries, 2))
    cand = cand[np.hypot(cand[:, 0], cand[:, 1]) <= radius]
    arr = np.zeros((0, 2))
    arr = np.vstack([arr, pts[0]])
    for c in cand:
        if np.min(np.hypot(arr[:, 0] - c[0], arr[:, 1] - c[1])) >= D:
            arr = np.vstack([arr, c])
    return arr


def N1():
    print("N1  Lemma P")
    print(" beta     D  b | triangular-lattice sum | bound           | ratio")
    for beta in (2.2, 2.5, 3.0, 4.0):
        for D in (1.0, 2.0, 4.0):
            rmax = 400.0 * D
            pts = triangular_lattice(D, rmax)
            dens = 2.0 / (math.sqrt(3) * D * D)
            for b in (0.0, math.sqrt(2), 4 * math.sqrt(2)):
                s = lattice_sum(pts, beta, b=b, density=dens, rmax=rmax)
                bound = S_beta(D, beta) if b == 0.0 else (4 * b + 1) ** 2 + 2 ** beta * S_beta(D, beta)
                print(f" {beta:4.1f} {D:5.1f} {b:5.2f} | {s:22.5f} | {bound:15.5f} | {s / bound:.4f}")
    print(" random sequential adsorption (D-separated sets in a disc of radius 40, 0 included), b=0:")
    for beta in (2.2, 3.0):
        for D in (1.0, 2.0):
            worst = 0.0
            for _ in range(3):
                pts = random_separated(D, 40.0, tries=20000)
                worst = max(worst, lattice_sum(pts, beta))
            print(f"  beta={beta} D={D}: max sum {worst:.5f}  bound {S_beta(D, beta):.5f}  ratio {worst / S_beta(D, beta):.4f}")


def conv_integral(rx, beta, nrho=3000, nphi=1200, R=4000.0):
    """int over R^2 of (1+|y|)^(-beta)(1+|y-x|)^(-beta), x=(rx,0); polar grid in y plus a tail estimate."""
    rho = np.concatenate([[0.0], np.geomspace(1e-4, R, nrho)])
    phi = (np.arange(nphi) + 0.5) * 2 * math.pi / nphi
    P, F = np.meshgrid(rho, phi, indexing="ij")
    Y1, Y2 = P * np.cos(F), P * np.sin(F)
    f = (1 + P) ** (-beta) * (1 + np.hypot(Y1 - rx, Y2)) ** (-beta) * P
    inner = f.sum(axis=1) * (2 * math.pi / nphi)
    val = np.trapezoid(inner, rho)
    tail = 2 * math.pi * integrate.quad(lambda t: t * (1 + t) ** (-2 * beta) * 2 ** beta, R, np.inf)[0]
    return val + tail


def N2():
    print("\nN2  (C) convolution bound")
    print(" beta     |x| | integral       | bound 2^(b+1) c_b (1+|x|)^(-b) | ratio")
    for beta in (2.2, 3.0, 4.0):
        c_beta = 2 * math.pi / ((beta - 1) * (beta - 2))
        for rx in (0.0, 1.0, 5.0, 20.0, 100.0):
            v = conv_integral(rx, beta)
            bound = 2 ** (beta + 1) * c_beta * (1 + rx) ** (-beta)
            print(f" {beta:4.1f} {rx:7.1f} | {v:14.6e} | {bound:30.6e} | {v / bound:.4f}")


def N3():
    print("\nN3  Lemma 0 on examples")
    # (E3): q(z) = (1+z.z)^(-gamma), principal branch; claim |q(x+iy)| <= (2/(1-tau^2))^gamma (1+|x|)^(-2 gamma) on T_tau
    for gamma, tau in ((1.5, 0.5), (1.2, 0.9)):
        A = (2 / (1 - tau ** 2)) ** gamma
        beta = 2 * gamma
        worst = 0.0
        for _ in range(40):
            x = rng.normal(size=(20000, 2)) * rng.choice([0.3, 1, 5, 50])
            ang = rng.uniform(0, 2 * math.pi, 20000)
            rad = tau * np.sqrt(rng.uniform(0, 1, 20000)) * 0.999999
            y = np.stack([rad * np.cos(ang), rad * np.sin(ang)], axis=1)
            z = x + 1j * y
            q = (1 + z[:, 0] ** 2 + z[:, 1] ** 2) ** (-gamma)
            worst = max(worst, np.max(np.abs(q) * (1 + np.hypot(x[:, 0], x[:, 1])) ** beta))
        print(f" (E3) gamma={gamma} tau={tau}: sup |q(x+iy)|(1+|x|)^beta = {worst:.4f} <= A = {A:.4f}: {worst <= A}")
        # derivatives on R^2 versus A_alpha = alpha! (4/tau)^|alpha| (1+tau)^beta A
        r = np.concatenate([np.linspace(0, 5, 2001), np.geomspace(5, 1e4, 4000)])
        th = np.linspace(0, math.pi / 2, 181)
        Rr, Th = np.meshgrid(r, th, indexing="ij")
        x1, x2 = Rr * np.cos(Th), Rr * np.sin(Th)
        s = 1 + x1 ** 2 + x2 ** 2
        w = (1 + Rr) ** beta
        derivs = {
            (0, 0): s ** (-gamma),
            (1, 0): -2 * gamma * x1 * s ** (-gamma - 1),
            (2, 0): -2 * gamma * s ** (-gamma - 1) + 4 * gamma * (gamma + 1) * x1 ** 2 * s ** (-gamma - 2),
            (1, 1): 4 * gamma * (gamma + 1) * x1 * x2 * s ** (-gamma - 2),
        }
        for al, d in derivs.items():
            Aal = math.factorial(al[0]) * math.factorial(al[1]) * (4 / tau) ** sum(al) * (1 + tau) ** beta * A
            m = np.max(np.abs(d) * w)
            print(f"   alpha={al}: sup |d^alpha q|(1+|x|)^beta = {m:.4f} <= A_alpha = {Aal:.2f}: {m <= Aal}")
    # (E2): q = sech x1 sech x2, |cosh(t+iy)| >= max(|sinh t|, cos tau) >= c_tau e^{|t|}
    for tau in (0.5, 1.2, 1.5):
        t = np.linspace(0, 40, 400001)
        c_tau = np.min(np.maximum(np.abs(np.sinh(t)), math.cos(tau)) * np.exp(-t))
        worst = 0.0
        for _ in range(20):
            tt = rng.normal(size=200000) * rng.choice([0.3, 2, 10])
            yy = rng.uniform(-tau, tau, 200000)
            val = np.abs(1 / np.cosh(tt + 1j * yy)) * np.exp(np.abs(tt))
            worst = max(worst, np.max(val))
        print(f" (E2) tau={tau}: c_tau = {c_tau:.4f}; sup |sech(t+iy)| e^|t| = {worst:.4f} <= 1/c_tau = {1 / c_tau:.4f}: {worst <= 1 / c_tau + 1e-12}")


def K_E3(r, gamma):
    """K(r) = int (1+|w|^2)^(-gamma) (1+|r e1 + w|^2)^(-gamma) dw via the angular integral
    int_0^pi (a + b cos phi)^(-s) dphi = pi a^(-s) 2F1(s/2, (s+1)/2; 1; b^2/a^2)."""

    def integrand(rho):
        a = 1 + r * r + rho * rho
        b = 2 * r * rho
        ang = 2 * math.pi * a ** (-gamma) * special.hyp2f1(gamma / 2, (gamma + 1) / 2, 1, (b / a) ** 2)
        return rho * (1 + rho * rho) ** (-gamma) * ang

    pts = sorted({0.0, max(r - 1, 0.0), r, r + 1, 2 * r + 2})
    total = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        total += integrate.quad(integrand, lo, hi, limit=400)[0]
    total += integrate.quad(integrand, pts[-1], np.inf, limit=400)[0]
    return total


def N4():
    print("\nN4  (E3) covariance decay")
    for gamma in (1.2, 1.5, 2.5):
        intq = math.pi / (gamma - 1)
        print(f" gamma={gamma}: int q = pi/(gamma-1) = {intq:.4f};  r, K(r), K(r)*r^(2 gamma), lower bound, K >= bound")
        for r in (0.0, 1.0, 3.0, 10.0, 30.0, 100.0, 300.0):
            K = K_E3(r, gamma)
            lb = math.pi * 2 ** (-gamma) * (1 + (r + 1) ** 2) ** (-gamma)
            print(f"   {r:6.1f} {K:12.5e} {K * r ** (2 * gamma) if r > 0 else float('nan'):12.5f} {lb:12.5e} {K >= lb}")


if __name__ == "__main__":
    N1()
    N2()
    N3()
    N4()
