"""Block-diagonal illustration of R2 (m = n = 3), evidence only (it uses the numerical value of ||H_U||).

Psi_r := diag(eps U, s_r),  s_r := V_{-r}(conj z)  (by R1, Psi_r is weird iff diag(eps V_r U, conj z) = Phi + eps V_r W is,
with Phi = diag(0,0,conj z) ~ Phi_0 up to constant permutations and W = diag(U, 0)).

Exact facts used:
 (a) block inequality  ||H_{diag(P1,P2)}|| <= (||H_P1||^p + ||H_P2||^p)^{1/p}   (superadditivity of x^{q/2} + Hoelder),
     so ||H_{Psi_r}|| <= T := (eps^p ||H_U||^p + 1)^{1/p}  for EVERY r  (||H_{s_r}|| = ||H_{conj z}|| = 1 by R1);
 (b) dual test function G = diag(a G_U, b V#_{-r} z):  <Psi_r, G> = a eps + b exactly (no cross terms),
     ||G(zeta)||_{S_1} = a + b kappa_r(zeta),  kappa_r = |phi_{-r}'|^{1/p'} = P_r(theta - pi)^{1/p'}  (Poisson kernel), so
     dist(Psi_r) >= LB(r) := max_{a,b>=0} (a eps + b) / || a + b kappa_r ||_{L^{p'}}.
Psi_r is weird as soon as LB(r) > T.  LB(r) -> (1+eps^p)^{1/p} > T as r -> 1 (Lemma 2.3).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, brentq


def poisson(t, d):
    """P_r(t) = (1-r^2)/|1 - r e^{it}|^2 with r = 1-d, in the cancellation-free form d(2-d)/(d^2 + 4(1-d) sin^2(t/2))."""
    return d * (2 - d) / (d * d + 4 * (1 - d) * np.sin(t / 2) ** 2)


def integral(F, d):
    """int_T F(P_r) dm, by quad on [0, pi] with breakpoints d*2^k."""
    pts = sorted(set([0.0] + [d * 2.0 ** k for k in range(-2, 80) if d * 2.0 ** k < np.pi] + [np.pi]))
    total = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        v, _ = quad(lambda t: F(poisson(t, d)), lo, hi, limit=400, epsabs=0.0, epsrel=1e-12)
        total += v
    return total / np.pi


def LB(d, eps, p):
    pp = p / (p - 1)
    def neg(th):
        a, b = np.cos(th), np.sin(th)
        return -(a * eps + b) / integral(lambda P: (a + b * P ** (1 / pp)) ** pp, d) ** (1 / pp)
    res = minimize_scalar(neg, bounds=(1e-6, np.pi / 2 - 1e-6), method="bounded", options={"xatol": 1e-12})
    return -res.fun


def UB0(d, eps, p):
    """||Psi_r||_p = || max(eps, |s_r|) ||_p (U unitary): an upper bound for dist(Psi_r)."""
    return integral(lambda P: np.maximum(eps ** p, P), d) ** (1 / p)


for (p, hU, label) in [(2.5, 0.97637823, "(a,b)=(0.3,0.3)"), (4.0, 0.99123728, "(a,b)=(0.2,0.2)"), (4.0, 0.98333200, "(a,b)=(0.3,0.3)")]:
    for eps in [1.0, 0.5]:
        T = (eps ** p * hU ** p + 1) ** (1 / p)
        lim = (1 + eps ** p) ** (1 / p)
        print(f"p={p}, {label}, ||H_U||={hU}, eps={eps}:  Hankel bound T={T:.6f} (all r);  lim LB = {lim:.6f}")
        for k in [0.5, 1, 1.5, 2, 3, 4, 5, 6, 7, 8, 10]:
            d = 10.0 ** (-k)
            v = LB(d, eps, p)
            print(f"     r = 1-1e-{k:<4}: LB = {v:.6f}   UB0 = ||Psi_r||_p = {UB0(d, eps, p):.6f}   {'LB > T  => WEIRD' if v > T else 'LB <= T'}")
        f = lambda k: LB(10.0 ** (-k), eps, p) - T
        kstar = brentq(f, 0.3, 10, xtol=1e-6)
        print(f"     crossing: LB(r) = T at r0 = 1 - 10^(-{kstar:.4f}) = 1 - {10.0 ** (-kstar):.3e}")
