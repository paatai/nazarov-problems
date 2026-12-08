# Hostile audit, N077: numerical tests (evidence only) of the Gaussian-interpolation decoupling inequality, Lemma 5.
# (i)  Two points (two one-point "blocks"), exact by 2D quadrature: (|V_p|^2,|V_q|^2) has the Kibble bivariate exponential law
#      with correlation rho^2, rho=|K|.  Inequality (constructor's form, ordered pairs):
#      |log E[g_p g_q] - log E g_p - log E g_q| <= lambda^2 |w_p w_q| rho / (2 eps^2),   g = (|V|^2+eps^2)^{lambda w/2}.
#      The interpolation argument gives the sharper (|Re K|+|Im K|) lambda^2|w_p w_q|/(4 eps^2); it holds for ANY real weights,
#      so weights far outside |lambda| M <= 1/16 are used as a stress test.
# (ii) Two discretized blocks on the true GEF covariance, Monte Carlo with common random numbers.
# Single-threaded; run: OMP_NUM_THREADS=1 python3 lemma5_check.py
import math
import numpy as np
from scipy.special import ive

rng = np.random.default_rng(77)


def two_point(rho, eps, al, be, h=0.02, lo=-34.0, hi=4.3):
    u = np.arange(lo, hi, h)
    x = np.exp(u)
    X, Y = np.meshgrid(x, x, indexing="ij")
    s = 1.0 - rho * rho
    arg = 2 * rho * np.sqrt(X * Y) / s
    # density in (log x, log y) coordinates, I0 scaled for stability
    dens = np.exp(-(X + Y) / s + arg) * ive(0, arg) / s * X * Y
    gx = (x + eps * eps) ** al
    w = h * h
    E12 = w * np.einsum("i,ij,j->", gx ** 1, dens, (x + eps * eps) ** be)
    mass = w * dens.sum()
    m1 = h * np.sum(gx * np.exp(-x) * x)
    m2 = h * np.sum((x + eps * eps) ** be * np.exp(-x) * x)
    return math.log(E12 / mass) - math.log(m1) - math.log(m2), mass


def part_i():
    print("== (i) two-point exact test of Lemma 5")
    worst_c, worst_s = 0.0, 0.0
    for rho in [0.05, 0.3, 0.6, 0.9, 0.99]:
        for eps in [2.0, 1.0, 0.5, 0.3, 0.1, 0.01]:
            for (lp, lq) in [(1 / 16, 1 / 16), (1 / 16, -1 / 16), (1.0, 1.0), (1.0, -1.0), (4.0, 4.0), (-4.0, -4.0), (4.0, -1.0), (-1.8, -1.8)]:
                gap, mass = two_point(rho, eps, lp / 2, lq / 2)
                rhs_c = abs(lp * lq) * rho / (2 * eps * eps)
                rhs_s = abs(lp * lq) * rho / (4 * eps * eps)
                worst_c = max(worst_c, abs(gap) / rhs_c)
                worst_s = max(worst_s, abs(gap) / rhs_s)
                if eps in (2.0, 0.5, 0.01) and (lp, lq) in [(1 / 16, 1 / 16), (4.0, 4.0), (-1.8, -1.8)]:
                    print("  rho=%.2f eps=%.2f lw=(%+.3f,%+.3f) gap=%+.4e  RHS_constructor=%.4e  gap/RHS=%.4f  (mass=%.10f)"
                          % (rho, eps, lp, lq, gap, rhs_c, abs(gap) / rhs_c, mass))
    print("  max |gap|/RHS_constructor = %.4f, max |gap|/RHS_sharp = %.4f  (both must be <= 1)" % (worst_c, worst_s))


def gef_kernel(z, w):
    return np.exp(z[:, None] * np.conj(w)[None, :] - 0.5 * np.abs(z)[:, None] ** 2 - 0.5 * np.abs(w)[None, :] ** 2)


def part_ii(nsamp=400000, batch=50000):
    print("== (ii) two GEF blocks, Monte Carlo (common random numbers), lambda*M = 1/16")
    side, n = 2.0, 4
    c = (np.arange(n) + 0.5) * side / n
    for gap in [0.25, 0.75, 1.5]:
        b1 = (c[:, None] + 1j * c[None, :]).ravel()
        b2 = b1 + side + gap
        z = np.concatenate([b1, b2])
        a = (side / n) ** 2 * np.ones(z.size)
        K = gef_kernel(z, z)
        A = np.linalg.cholesky(K + 1e-12 * np.eye(z.size))
        lam = 1 / 16
        for eps in [0.5, 0.1]:
            s12 = s1 = s2 = 0.0
            S1 = []
            S2 = []
            for _ in range(nsamp // batch):
                xi = (rng.standard_normal((z.size, batch)) + 1j * rng.standard_normal((z.size, batch))) / math.sqrt(2)
                V = A @ xi
                psi = 0.5 * np.log(np.abs(V) ** 2 + eps * eps) + 0.5772156649015329 / 2
                T1 = (a[:16, None] * psi[:16]).sum(0)
                T2 = (a[16:, None] * psi[16:]).sum(0)
                S1.append(T1)
                S2.append(T2)
            T1 = np.concatenate(S1)
            T2 = np.concatenate(S2)
            m = lambda v: np.log(np.mean(np.exp(lam * (v - v.mean())))) + lam * v.mean()
            gapest = m(T1 + T2) - m(T1) - m(T2)
            # jackknife-type error over 8 groups
            g = np.array([m(t1 + t2) - m(t1) - m(t2) for t1, t2 in zip(np.array_split(T1, 8), np.array_split(T2, 8))])
            se = g.std(ddof=1) / math.sqrt(8)
            cov2 = lam * lam * np.cov(T1, T2)[0, 1]
            absK = np.abs(K[:16, 16:])
            rhs = lam * lam / (4 * eps * eps) * 2 * np.sum(np.outer(a[:16], a[16:]) * absK)
            print("  gap=%.2f eps=%.1f : LHS=%+.3e (se %.1e)  lambda^2 Cov(T1,T2)=%+.3e  RHS_Lemma5=%.3e  LHS/RHS=%.3f"
                  % (gap, eps, gapest, se, cov2, rhs, gapest / rhs))


if __name__ == "__main__":
    part_i()
    part_ii()
