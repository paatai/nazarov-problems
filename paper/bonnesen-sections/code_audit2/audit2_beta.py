"""Paper audit 2 (N110): independent checks for Section 6 (Theorem C, Lemmas 6.3-6.5, Remark 6.6(2)).

1. B(w^k, w^l)(u) = beta_{k,l} w(u)^{k+l} for the null vector w = <e1 + i e2, x>, by direct quadrature on C_u.
2. beta_L = beta_{L,L} in exact rational arithmetic (times pi): sign for odd and even L, beta_3, beta_5, beta_7,
   and the asymptotics beta_L ~ 2 sqrt(pi) L^{3/2}.
3. pi_{2L} V_phi = beta_L pi_{2L}(phi_L^2) and no components of V_phi above degree 2L, for random spherical
   polynomials phi that are odd, even, or of mixed parity (Remark 6.6(2)), by projection with the
   reproducing kernel (2n+1)/(4 pi) P_n(<x,y>) on an exact product quadrature of S^2.
4. pi_{2L}(Y^2) != 0 for random Y in H_L (Lemma 6.5): ratio ||pi_{2L}(Y^2)|| / ||Y^2||.
"""
from fractions import Fraction
from math import comb, pi, sqrt
import numpy as np
from numpy.polynomial import legendre as npleg

rng = np.random.default_rng(7)


def P0(n):
    """P_n(0) exactly."""
    if n % 2:
        return Fraction(0)
    m = n // 2
    return Fraction((-1)**m * comb(2 * m, m), 4**m)


def beta(k, l):
    """beta_{k,l} / pi as an exact fraction."""
    return 2 * k * l * (P0(k + l - 2) - P0(k - 1) * P0(l - 1))


def circle(u, N):
    u = u / np.linalg.norm(u)
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - u * (a @ u); e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    th = 2 * np.pi * np.arange(N) / N
    return np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2


def part1():
    print("1. B(w^k,w^l)(u) / (beta_{k,l} w(u)^{k+l}) - 1, max over 5 random u, k,l = 1..9")
    nvec = np.array([1.0, 1j, 0.0])
    worst = 0.0
    for _ in range(5):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        C = circle(u, 64)
        wx = C @ nvec; wu = u @ nvec
        for k in range(1, 10):
            for l in range(1, 10):
                dk = k * wx**(k - 1) * wu          # d_u of the 0-homogeneous extension of w^k on C_u
                dl = l * wx**(l - 1) * wu
                mk, ml = dk.mean(), dl.mean()
                B = 2 * np.pi * np.mean((dk - mk) * (dl - ml))
                b = float(beta(k, l)) * np.pi
                if b == 0:
                    worst = max(worst, abs(B) / abs(wu)**(k + l))
                else:
                    worst = max(worst, abs(B / (b * wu**(k + l)) - 1))
    print(f"   max relative error = {worst:.2e}")
    print("   sample values beta_{k,l}/pi:", {f"({k},{l})": str(beta(k, l)) for (k, l) in [(3, 3), (3, 5), (5, 5), (5, 7), (2, 4), (1, 3), (2, 2)]})


def part2():
    print("2. beta_L/pi exactly; sign; asymptotics")
    for L in range(1, 12):
        b = beta(L, L)
        print(f"   L={L:2d} beta_L/pi = {str(b):>14s}  sign={'+' if b > 0 else ('0' if b == 0 else '-')}  "
              f"beta_L/(2 sqrt(pi) L^1.5) = {float(b) * pi / (2 * sqrt(pi) * L**1.5):.4f}")
    bad = [L for L in range(3, 402, 2) if beta(L, L) <= 0] + [L for L in range(2, 402, 2) if beta(L, L) == 0]
    print(f"   odd L in [3,401] with beta_L <= 0, or even L in [2,400] with beta_L = 0: {bad}")
    print(f"   L=401: beta_L/(2 sqrt(pi) L^1.5) = {float(beta(401, 401)) * pi / (2 * sqrt(pi) * 401**1.5):.4f}")
    print(f"   beta_3 = 9pi/4: {beta(3, 3) == Fraction(9, 4)}; beta_5 = 425pi/64: {beta(5, 5) == Fraction(425, 64)}; "
          f"beta_7 = 6419pi/512: {beta(7, 7) == Fraction(6419, 512)}")


class Sphere:
    def __init__(self, deg):
        n = deg // 2 + 2
        t, wt = npleg.leggauss(n)
        m = deg + 2
        ph = 2 * np.pi * np.arange(m) / m
        T, PH = np.meshgrid(t, ph, indexing='ij')
        s = np.sqrt(1 - T**2)
        self.X = np.stack([s * np.cos(PH), s * np.sin(PH), T], -1).reshape(-1, 3)
        self.w = (np.outer(wt, np.full(m, 2 * np.pi / m))).reshape(-1)

    def proj(self, F, n):
        """values of pi_n F at the nodes."""
        G = self.X @ self.X.T
        Pn = npleg.legval(np.clip(G, -1, 1), np.eye(n + 1)[n])
        return (2 * n + 1) / (4 * np.pi) * Pn @ (self.w * F)

    def norm(self, F):
        return np.sqrt(np.sum(self.w * F**2))


def random_harmonic(k, nterms=None):
    """random element of H_k as (value, d_u) callables; built from zonal harmonics P_k(<a,x>)."""
    nterms = nterms or 2 * k + 1
    A = rng.normal(size=(nterms, 3)); A /= np.linalg.norm(A, axis=1, keepdims=True)
    c = rng.normal(size=nterms)
    Pk = np.eye(k + 1)[k]
    dPk = npleg.legder(Pk)

    def val(X):
        return npleg.legval(X @ A.T, Pk) @ c

    def du(X, u):  # derivative of the 0-homogeneous extension in direction u, at points X orthogonal to u
        return (npleg.legval(X @ A.T, dPk) * (A @ u)[None, :]) @ c
    return val, du


def V_of(parts, u, Nc=96):
    C = circle(u, Nc)
    d = sum(p[1](C, u) for p in parts)
    return 2 * np.pi * np.mean((d - d.mean())**2)


def part3():
    print("3. pi_{2L}V_phi = beta_L pi_{2L}(phi_L^2), no components above 2L (relative L^2 errors)")
    cases = {"odd  phi in H1+H3+H5": [1, 3, 5], "even phi in H0+H2+H4": [0, 2, 4],
             "mixed phi in H1+H2+H3": [1, 2, 3], "phi in H2": [2], "mixed phi in H2+H5+H6": [2, 5, 6]}
    for name, degs in cases.items():
        L = max(degs)
        parts = [random_harmonic(k) if k > 0 else (lambda X: np.ones(len(X)), lambda X, u: np.zeros(len(X))) for k in degs]
        S = Sphere(4 * L + 4)
        V = np.array([V_of(parts, u) for u in S.X])
        phiL2 = parts[-1][0](S.X)**2
        lhs = S.proj(V, 2 * L)
        rhs = float(beta(L, L)) * np.pi * S.proj(phiL2, 2 * L)
        above = max(S.norm(S.proj(V, n)) for n in range(2 * L + 1, 2 * L + 5)) / S.norm(V)
        print(f"   {name:24s} L={L}: |lhs-rhs|/|rhs| = {S.norm(lhs - rhs) / S.norm(rhs):.2e}; "
              f"max_(2L<n<=2L+4) |pi_n V|/|V| = {above:.2e}; |pi_2L V|/|V| = {S.norm(lhs) / S.norm(V):.3f}")


def part4():
    print("4. ||pi_{2L}(Y^2)|| / ||Y^2|| for random Y in H_L (Lemma 6.5), 5 samples each")
    for L in range(1, 11):
        S = Sphere(4 * L + 2)
        r = []
        for _ in range(5):
            Y = random_harmonic(L)[0](S.X)
            r.append(S.norm(S.proj(Y**2, 2 * L)) / S.norm(Y**2))
        print(f"   L={L:2d}: min ratio = {min(r):.4f}, max ratio = {max(r):.4f}")


if __name__ == "__main__":
    part1(); part2(); part3(); part4()
