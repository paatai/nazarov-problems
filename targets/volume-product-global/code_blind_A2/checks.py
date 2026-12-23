# Curated by Paata Ivanisvili
"""Numerical checks for blind_reconstruction_A2.md. No proof depends on them.

A  Lemma 4: coefficients e_j of the kernel; identity lam_k^2 r_k^2 = om_n sum_j e_j c_jk; monotonicity
B  Lemma 5: pointwise inequality 1-exp(-D) <= |grad psi|^2 - <grad psi, grad D> and the volume bound,
   for bodies of revolution L in R^n
C  Section 5: K a body of revolution with smooth support function; G is DEFINED by
   dS_K = const*G^(n+1) (this is all that Section 5 uses, besides convexity of 1/G and D(K)>=0).
   Checks of (5.1), (5.2), the two volume bounds of Step 2, (5.3), (5.4) and Lemma 7.
   Lemma 8: size of ||Delta G_K||^2 for the section function G_K of K, compared with m.
D  Lemma 2: sign of F(H)-F(0) for the cube, ||H||_HS = 1 (Monte Carlo, illustration)
E  Lemma 6: size of the degree-4 part of r for the cube (Monte Carlo, illustration)
"""
import math

import numpy as np
from scipy.special import eval_gegenbauer, gammaln, roots_jacobi

rng = np.random.default_rng(20261222)


def lam(n, k):
    return k * (k + n - 2)


def rk(n, k):
    v = 1.0
    for i in range(k // 2):
        v *= (2 * i + 1) / (n - 1 + 2 * i)
    return (-1)**(k // 2) * v


def P(n, k, t):
    a = (n - 2) / 2
    return eval_gegenbauer(k, a, t) / eval_gegenbauer(k, a, 1.0)


def part_A():
    for n in (14, 20, 40, 100):
        nu = n - 4
        t, w = roots_jacobi(400, (n - 3) / 2, (n - 3) / 2)
        w = w / w.sum()
        om = (n - 2) / 2 * math.exp(2 * gammaln((n - 1) / 2) - 2 * gammaln(n / 2))
        J = 390
        aj = np.ones(J)
        for j in range(1, J):
            aj[j] = aj[j - 1] * (2 * j - 1) / (2 * j)
        j = np.arange(J)
        e = aj * (4 * j**2 * nu**2 - (8 * j**2 + 12 * j + 2) * nu + 1)
        assert np.all(e[1:] >= 0) and np.all(e[1:] <= 4 * j[1:]**2 * n**2)
        ker = np.zeros_like(t)
        for jj in range(J - 1, -1, -1):
            ker = ker * t**2 + e[jj]
        # closed form of Delta^2 (1-t^2)^(-1/2)
        s = 1 - t**2
        F1 = nu * t**2 * s**-1.5 - s**-0.5                      # = -Delta Phi
        dF1 = nu * (2 * t * s**-1.5 + 3 * t**3 * s**-2.5) - t * s**-1.5
        ddF1 = nu * (2 * s**-1.5 + 15 * t**2 * s**-2.5 + 15 * t**4 * s**-3.5) - s**-1.5 - 3 * t**2 * s**-2.5
        K2 = -(s * ddF1 - (n - 1) * t * dF1)
        mid = np.abs(t) < 0.8
        assert np.max(np.abs(ker - K2)[mid] / (1 + np.abs(K2[mid]))) < 1e-9
        out = []
        for k in (0, 2, 4, 6, 8, 10):
            lhs = lam(n, k)**2 * rk(n, k)**2
            rhs = om * np.sum(w * K2 * P(n, k, t))
            out.append("k=%d: %.6g / %.6g" % (k, lhs, rhs))
        m = [lam(n, k) * abs(rk(n, k)) for k in range(4, 60, 2)]
        assert all(x >= y for x, y in zip(m, m[1:]))
        c = np.array([[np.sum(w * t**(2 * jj) * P(n, k, t)) for k in range(0, 13, 2)] for jj in range(8)])
        assert c.min() > -1e-14
        print("A  n=%3d om_n=%.5f  lam^2 r^2 / kernel: %s;  n*lam4|r4|=%.3f" % (n, om, "; ".join(out), n * m[0]))


class Rev:
    """functions of the angle th in [0,pi] to the axis; mean with weight sin^(n-2)"""

    def __init__(self, n, M=4001):
        self.n = n
        self.th = np.linspace(0, np.pi, M)
        w = np.sin(self.th)**(n - 2)
        w[0] = w[-1] = 0
        self.w = w / w.sum()

    def E(self, f):
        return float(np.sum(self.w * f))

    def d(self, f):
        return np.gradient(f, self.th, edge_order=2)

    def support(self, rho):
        """h(th) = max rho(phi) cos(phi-th), with parabolic refinement"""
        th = self.th
        h = np.empty_like(th)
        for i0 in range(0, len(th), 500):
            A = rho[None, :] * np.cos(th[None, :] - th[i0:i0 + 500, None])
            j = A.argmax(axis=1)
            jj = np.clip(j, 1, len(th) - 2)
            r = np.arange(len(j))
            y0, y1, y2 = A[r, jj - 1], A[r, jj], A[r, jj + 1]
            den = y0 - 2 * y1 + y2
            sh = np.where(np.abs(den) > 0, 0.5 * (y0 - y2) / np.where(den == 0, 1, den), 0)
            val = y1 - 0.25 * (y0 - y2) * sh
            h[i0:i0 + 500] = np.where((j == jj) & (np.abs(sh) <= 1), val, A[r, j])
        return h


def part_B():
    for n, eps in ((10, (0.02, 0.01)), (30, (0.01, 0.004)), (60, (0.004, 0.001))):
        S = Rev(n)
        t = np.cos(S.th)
        G = 1 + eps[0] * P(n, 4, t) * 3 + eps[1] * P(n, 6, t) * 3
        N = 1 / G
        assert np.min(S.d(S.d(N)) + N) > 0
        h = S.support(G)
        D = np.log(h / G)
        psi = -np.log(G)
        lhs = 1 - np.exp(-D)
        rhs = S.d(psi)**2 - S.d(psi) * S.d(D)
        gap = (rhs - lhs)[5:-5]
        vp = S.E(G**n) * S.E(h**(-n))
        print("B  n=%d: min(rhs-lhs)=%.2e, max lhs=%.2e; E lhs=%.4e <= E rhs=%.4e; |L||L*|/kappa^2=%.6f >= exp(-nE D)=%.6f"
              % (n, gap.min(), lhs.max(), S.E(lhs), S.E(rhs), vp, math.exp(-n * S.E(D))))
        assert gap.min() > -1e-6 and vp >= math.exp(-n * S.E(D)) - 1e-9


def radial_from_support(S, h):
    """rho(th) = min_phi h(phi)/cos(phi-th) over |phi-th|<pi/2"""
    return 1 / S.support(1 / h)


def part_C():
    for n, c4, c6 in ((12, 0.004, 0.0), (12, -0.004, 0.001), (30, 0.002, 0.0), (30, -0.003, 0.001), (60, 0.001, 0.0003)):
        S = Rev(n)
        t = np.cos(S.th)
        a4, a6 = P(n, 4, t), P(n, 6, t)
        a4 = a4 / math.sqrt(S.E(a4**2)) / n
        a6 = a6 / math.sqrt(S.E(a6**2)) / n
        lim = 0.15 / max(1e-9, np.max(np.abs(c4 * 100 * a4) + np.abs(c6 * 100 * a6)) * n)
        h = 1 + lim * n * (c4 * 100 * a4 + c6 * 100 * a6) / n
        h1 = S.d(h)
        R1 = S.d(h1) + h
        with np.errstate(divide="ignore", invalid="ignore"):
            R2 = h + h1 * np.cos(S.th) / np.sin(S.th)
        R2[0], R2[-1] = R1[0], R1[-1]
        assert R1.min() > 0 and R2.min() > 0
        f = R1 * R2**(n - 2)
        rho = radial_from_support(S, h)
        r0 = S.E(rho**n)**(1 / n)                            # |K| = kappa_n
        rho, h = rho / r0, h / r0
        G = f**(1 / (n + 1))
        G /= S.E(G)
        N = 1 / G
        conv = np.min(S.d(S.d(N)) + N)
        hL = S.support(G)
        D = np.log(hL / G)
        x = n * np.log(G)
        m = n * S.E(D) + S.E(x**2)
        vK = S.E(rho**n) * S.E(h**(-n))
        vL = S.E(G**n) * S.E(hL**(-n))
        q = G**n / S.E(G**n)
        tau = (S.E(h**(-n)) / S.E(G**n))**(1 / n)
        chi = np.log(tau * h * G)
        delta = n * math.log(S.E(q * np.exp(chi)))
        rM = 1 / (tau * hL)
        b, a = rM**n, rho**n
        volM = S.E(b)
        ok = abs(volM - vL / vK * S.E(a)) < 1e-6 and volM <= math.exp(-delta) + 1e-7 and volM >= math.exp(-m) - 1e-7
        worst = -9.0
        for s in np.linspace(0, 1, 11):
            tt = math.exp(-s / n)
            y = n * S.E(q * np.maximum(tt - np.exp(chi), 0))
            worst = max(worst, S.E(np.maximum(math.exp(-s) * b - a, 0)) - (math.exp(y) - 1))
            tt = math.exp(s / n)
            z = n * S.E(q * np.maximum(np.exp(chi) - tt, 0))
            worst = max(worst, S.E(np.maximum(a - math.exp(s) * b, 0)) - math.exp(s) * (math.exp(z) - volM))
        v = np.log(b / a)
        l53 = S.E(b * np.minimum(v**2, 1) * (v > 0)) + S.E(b * v**2 * ((v <= 0) & (v >= -1))) + S.E(a * (v < -1))
        b0 = tau**(-n)
        y = x + n * D
        l54 = S.E(np.exp(-y) - 1 + y)
        fs = np.minimum(a / b0, math.e**3) - 1
        fL = np.maximum(a / b0 - math.e**3, 0)
        print("C  n=%2d convexity of 1/G: %.3f, m=%.3e, |K||K*|/k^2=%.6f >= |L||L*|/k^2=%.6f, delta=%.2e, relations ok: %s, "
              "max violation of the volume bounds %.1e, (5.3)/m=%.3f, (5.4)/m=%.3f, b0-1=%.1e, E fs^2/m=%.3f, E fL/m=%.3f"
              % (n, conv, m, vK, vL, delta, ok, worst, l53 / m, l54 / m, b0 - 1, S.E(fs**2) / m, S.E(fL) / m))
        assert ok and worst < 1e-6 and l54 <= m + 1e-9 and vK >= vL - 1e-9
        # contraction step (Lemma 8): G1 = section function of K, compared with m computed from G
        r = rho**(n - 1) / S.E(rho**(n - 1))
        dG1 = dG = 0.0
        for k in range(4, 13, 2):
            pk = P(n, k, t)
            nk = S.E(pk**2)
            dG1 += (lam(n, k) * rk(n, k))**2 * S.E(r * pk)**2 / nk
            dG += lam(n, k)**2 * S.E(G * pk)**2 / nk
        print("   n^2*||Delta G_K||^2/m = %.3f;  m/(n*||Delta G||^2) = %.4f;  ||Delta G_K||^2/||Delta G||^2 = %.2e"
              % (n**2 * dG1 / m, m / (n * dG), dG1 / dG))


def part_D():
    for n in (50, 200):
        Z = rng.uniform(-math.sqrt(3), math.sqrt(3), size=(200000, n))
        h = rng.normal(size=n)
        h -= h.mean()
        h /= np.linalg.norm(h)
        A = (Z**2) @ np.exp(2 * h)
        B = (Z**2).sum(axis=1)
        d = np.sqrt(n / A) - np.sqrt(n / B)
        print("D  cube, n=%d, ||H||=1: n*(F(H)-F(0))*sqrt(n) = %.3f +- %.3f (first order: between -C and -1/2)"
              % (n, n * d.mean(), n * d.std() / math.sqrt(len(d))))


def part_E():
    """cube: int r Y for the unit harmonic Y ~ sum u_i^4 - 3/(n+2); Lemma 6 claims <= C sqrt(n) log n"""
    for n in (20, 80, 320):
        U = rng.normal(size=(100000, n))
        U /= np.linalg.norm(U, axis=1)[:, None]
        nrm = np.std((U**4).sum(axis=1))
        Z = rng.uniform(-1, 1, size=(100000, n))
        q = np.linalg.norm(Z, axis=1)
        y = ((Z**4).sum(axis=1) / q**4 - 3 / (n + 2)) / nrm
        print("E  cube, n=%d: |int r Y_4|/sqrt(n) = %.3f" % (n, abs(np.mean(y / q) / np.mean(1 / q)) / math.sqrt(n)))


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
