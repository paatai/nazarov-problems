"""Inequality (8.1) of constructor_A2.md, D(K) - D(IK) <= n log(C2/C1), for smooth bodies of revolution in R^n.
K is given by eta = log h_K = sum c_k P_k(cos beta).  Case (i): C1 <= h A <= C2.  Case (ii): C1 A^{n+1} <= f_K <= C2 A^{n+1}, f_K = r1 r2^{n-2}.
Also the two single steps of (ii): (8.2) (Hoelder) and Minkowski's inequality.  Own code of the audit."""
import numpy as np
from numpy.polynomial import polynomial as Po, chebyshev as Ch
from scipy.special import roots_jacobi, gammaln
from zonal import legendre_n


def run(n, c, N=120):
    P = legendre_n(n, 12)
    q = np.zeros(1)
    for k, v in c.items():
        q = Po.polyadd(q, v * P[k])
    q1, q2 = Po.polyder(q), Po.polyder(q, 2)
    et = lambda t: Po.polyval(np.cos(t), q)
    et1 = lambda t: -np.sin(t) * Po.polyval(np.cos(t), q1)
    et2 = lambda t: np.sin(t) ** 2 * Po.polyval(np.cos(t), q2) - np.cos(t) * Po.polyval(np.cos(t), q1)
    z, w = roots_jacobi(N, (n - 3) / 2, (n - 3) / 2); w = w[z > 0] / w[z > 0].sum(); z = z[z > 0]; t = np.arccos(z)
    s, ws = roots_jacobi(N, (n - 4) / 2, (n - 4) / 2); ws = ws[s > 0] / ws[s > 0].sum(); s = s[s > 0]
    h = np.exp(et(t)); h1 = h * et1(t); h2 = h * (et2(t) + et1(t) ** 2)
    r1 = h + h2; r2 = h + h1 * np.cos(t) / np.sin(t)
    if min(r1.min(), r2.min()) < 0.02:
        return None
    fK = r1 * r2 ** (n - 2)

    def phi(th):
        """log rho_K(th).  The boundary point with normal angle b has the angle b + arctan(eta'(b)), increasing in b: bisection."""
        lo = th - np.pi / 2 + 1e-12; hi = th + np.pi / 2 - 1e-12
        for _ in range(60):
            m = (lo + hi) / 2; up = m + np.arctan(et1(m)) < th
            lo = np.where(up, m, lo); hi = np.where(up, hi, m)
        return et(lo) - np.log(np.cos(lo - th))
    kn = np.exp((n / 2) * np.log(np.pi) - gammaln(n / 2 + 1)); kn1 = np.exp(((n - 1) / 2) * np.log(np.pi) - gammaln((n - 1) / 2 + 1))
    A_of = lambda al: kn1 * (np.exp((n - 1) * phi(np.arccos(np.clip(np.sin(al)[:, None] * s, -1, 1)).ravel()).reshape(len(al), -1)) @ ws)
    # Chebyshev interpolation of log A in cos(2 alpha)
    M = 60; x = np.cos(np.pi * (np.arange(M) + .5) / M); al = np.arccos(x) / 2
    ca = Ch.chebfit(x, np.log(A_of(al)), M - 1)
    a = lambda u: Ch.chebval(np.cos(2 * u), ca)
    ca1 = Ch.chebder(ca); a1 = lambda u: -2 * np.sin(2 * u) * Ch.chebval(np.cos(2 * u), ca1)
    A = np.exp(a(t))
    # support function of IK at the angles t: grid + golden refinement
    g = np.linspace(0, np.pi, 1501); ag = np.exp(a(g))
    al0 = g[np.argmax(ag[None] * np.cos(g[None] - t[:, None]), axis=1)]
    lo, hi = al0 - 0.003, al0 + 0.003
    for _ in range(60):                             # golden section: the maximum is unique on this scale
        m1 = lo + .382 * (hi - lo); m2 = lo + .618 * (hi - lo)
        up = np.exp(a(m1)) * np.cos(m1 - t) < np.exp(a(m2)) * np.cos(m2 - t)
        lo = np.where(up, m1, lo); hi = np.where(up, hi, m2)
    hL = np.exp(a(lo)) * np.cos(lo - t)
    V = lambda r: kn * (w @ r ** n)
    K, Kp, L, Lp = V(np.exp(phi(t))), V(1 / h), V(A), V(1 / hL)
    lhs = np.log(L * Lp / (K * Kp))
    chk = n * kn * (w @ (h * fK)) / n / K           # |K| = (1/n) int h dS_K : test of the program
    ci = h * A; cii = fK / A ** (n + 1); C1, C2 = cii.min(), cii.max()
    return dict(D=np.log(kn ** 2 / (K * Kp)), lhs=lhs, i=n * np.log(ci.max() / ci.min()), ii=n * np.log(C2 / C1),
                hoelder=np.log(K ** n * Kp / (C1 ** n * L ** (n + 1))), mink=np.log(C2 ** n * L ** n / (K ** (n - 1) * Lp)), chk=chk)


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    for n in (3, 4, 5, 6):
        R = []
        while len(R) < 60:
            c = {2: .3 * rng.normal(), 4: .08 * rng.normal(), 6: .02 * rng.normal(), 8: .006 * rng.normal()}
            r = run(n, c)
            if r:
                R.append(r)
        f = lambda k: np.array([r[k] for r in R])
        print(f"n={n}: 60 bodies, D(K) in [{f('D').min():.1e},{f('D').max():.2f}], |test-1|<={np.abs(f('chk')-1).max():.1e}; min of D(K)-D(IK): {f('lhs').min():.2e};"
              f" min of n log(C2/C1) - (D(K)-D(IK)): (i) {(f('i')-f('lhs')).min():.2e}, (ii) {(f('ii')-f('lhs')).min():.2e}; slack of (8.2) >= {f('hoelder').min():.2e}, of Minkowski >= {f('mink').min():.2e};"
              f" smallest quotient bound/(D(K)-D(IK)): (i) {(f('i')/f('lhs')).min():.2f} (ii) {(f('ii')/f('lhs')).min():.2f}")
