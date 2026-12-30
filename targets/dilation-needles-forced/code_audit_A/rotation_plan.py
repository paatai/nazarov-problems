# Curated by Paata Ivanisvili
"""Plans WITHOUT any extremal needle that give the sharp bound in the limit.

K = unit disc, mu uniform, C = {|w|<=s}, T_e(x) = R_e(x/s) (Monge's map followed by a rotation by e).
Claim (audit): if cos e > s, the best lower bound for mu(A) that follows from the densities of A on all
initial pieces of the segments [x,T_e(x)] is
        b(e) = |delta*s + (1-delta)*exp(i e)|^2 = phi(mu(C)) - 2 delta(1-delta) s (1-cos e),
so b(e) < phi for e != 0 and b(e) -> phi as e -> 0, although no [x0,z0] of the localization is in the plan.

Test: the family is rotation invariant, so the linear program P(F) can be restricted to radial beta.
Primal: max int beta dmu, 0<=beta<=1, average of beta on [x,z] <= delta for x in C, z in [x,T_e(x)].
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def lp_value(s, delta, e, N=240, ns=14, nt=60):
    rho = np.linspace(s, 1.0, N + 1)
    mass = rho[1:] ** 2 - rho[:-1] ** 2
    rows = []
    rhs = []
    for sp in s * np.linspace(0.05, 1.0, ns):
        # |x+u(T(x)-x)|^2 = sp^2[(1-u)^2 + 2u(1-u)cos(e)/s + u^2/s^2]  (increasing in u if cos e > s)
        a2 = sp ** 2 * (1 - 2 * np.cos(e) / s + 1 / s ** 2)
        a1 = sp ** 2 * (-2 + 2 * np.cos(e) / s)
        a0 = sp ** 2
        disc = a1 ** 2 - 4 * a2 * (a0 - rho ** 2)
        u = (-a1 + np.sqrt(np.maximum(disc, 0))) / (2 * a2)      # time at which radius rho is reached
        u = np.maximum(u, 0)
        for tau in np.linspace(1.0 / nt, 1.0, nt):
            uu = np.minimum(u, tau)
            rows.append(uu[1:] - uu[:-1])
            rhs.append(delta * tau)
    res = linprog(-mass, A_ub=csr_matrix(np.array(rows)), b_ub=np.array(rhs), bounds=(0, 1))
    return -res.fun


def set_check(s, delta, e, n=400000, seed=1):
    """condition (1) for A = {|w| <= |delta s+(1-delta)e^{ie}|} on random pairs of the family."""
    rng = np.random.default_rng(seed)
    R = abs(delta * s + (1 - delta) * np.exp(1j * e))
    x = s * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    x[: n // 2] = s * np.exp(2j * np.pi * rng.random(n // 2))
    tau = rng.random(n) ** 0.3
    z = x + tau * (x / s * np.exp(1j * e) - x)
    # |x+u(z-x)|=R
    d = z - x
    A, B, Cc = abs(d) ** 2, 2 * (x * d.conjugate()).real, abs(x) ** 2 - R * R
    u = (-B + np.sqrt(B * B - 4 * A * Cc)) / (2 * A)
    return float(np.minimum(u, 1).min() - (1 - delta))


def crossing_fraction(s, e, n=200000, seed=4):
    """fraction of random pairs x,x' in C whose segments [x,T(x)], [x',T(x')] cross at inner points"""
    rng = np.random.default_rng(seed)
    x = s * np.sqrt(rng.random((2, n))) * np.exp(2j * np.pi * rng.random((2, n)))
    d = x * (np.exp(1j * e) / s - 1)
    c = lambda a, b: (a.conjugate() * b).imag
    den = c(d[0], d[1])
    t0, t1 = c(x[1] - x[0], d[1]) / den, c(x[1] - x[0], d[0]) / den
    return float(((t0 > 0) & (t0 < 1) & (t1 > 0) & (t1 < 1)).mean())


if __name__ == "__main__":
    for e in (0.0, 0.1, 0.7):
        print(f"s=0.5, angle {e}: fraction of crossing pairs of segments of the plan = {crossing_fraction(0.5, e):.4f}")
    print(f"kappa=0, s=0.5, delta=0.4, angle 0.7: b = {abs(0.4*0.5+0.6*np.exp(0.7j))**2:.4f}, mu(C)^delta = {0.25**0.4:.4f}")
    for s, delta in ((0.5, 0.4), (0.7, 0.6)):
        phi = (delta * s + 1 - delta) ** 2
        print(f"s={s}, delta={delta}: phi(mu(C)) = {phi:.6f}")
        for e in (0.0, 0.05, 0.1, 0.2, 0.4, 0.7):
            if np.cos(e) <= s:
                continue
            b = abs(delta * s + (1 - delta) * np.exp(1j * e)) ** 2
            v = 1 - lp_value(s, delta, e)
            print(f"  angle {e:4.2f}: formula b(e) = {b:.6f}, linear program 1-P(F) = {v:.6f}, phi-b = {phi-b:.6f}, "
                  f"min density - (1-delta) for the extremal set = {set_check(s, delta, e):+.1e}")
