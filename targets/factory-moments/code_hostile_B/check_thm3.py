"""Theorem 3 (tilt inequality), its one-sided intermediate steps, Corollary 4 and Corollary 10 of constructor_B.md,
checked on explicit factories with closed-form stopping pieces P_p(N = m, Y = b):

  |int F dmu - F(0)| <= T(n) + (sigma^2/8) M_n,   T(n) = P_x0(N > n),  M_n = E_x0[N 1{N <= n}],
  int Psi^b_n(x_v) dmu >= Psi^b_n(x0) - (sigma^2/8) E_x0[N 1{N <= n, Y = b}]   (b = 0, 1),
  e(f; x0; sigma) <= 6 (T(n) + sigma^2 M_n / 8),
  |f(x_v) + f(x_-v) - 2 f(x0)| <= (v^2/4) E_x0 N.
"""
import numpy as np
from scipy.optimize import minimize_scalar
from tilt_common import (logistic_point, factory_p2_two_tosses, factory_p2_early_stop, factory_one_minus_1mp_sq,
                         factory_half_plus_half_p_N0, factory_half_plus_half_p_HNP, factory_p_over_1pp,
                         factory_geometric_fair, random_tree_factory, mu_symmetric, mu_two_point, mu_random_atoms,
                         mu_gauss, mu_heavy, variance)

rng = np.random.default_rng(7)
X0S = [0.02, 0.2, 0.5, 0.8, 0.97]
NS = [0, 1, 2, 3, 5, 8, 13, 21, 34, 55]


def measures():
    out = []
    for v in [0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 20.0]:
        out.append(("sym", mu_symmetric(v)))
    for v, w in [(0.05, 1.0), (0.3, 3.0), (2.0, 0.1), (10.0, 0.5)]:
        out.append(("2pt", mu_two_point(v, w)))
    for s in [0.05, 0.3, 1.0, 3.0]:
        out.append(("gauss", mu_gauss(s)))
    out.append(("heavy", mu_heavy(0.05, tail_exp=2.3)))
    for _ in range(6):
        out.append(("atoms", mu_random_atoms(rng, int(rng.integers(3, 7)), 10 ** rng.uniform(-2, 0.7))))
    return out


def check_identity(F, xs=(0.1, 0.5, 0.9)):
    err = 0.0
    for x in xs:
        x = np.array([x])
        tot1 = sum(F.q(m, 1, x) for m in F.pieces)
        tot = sum(F.q(m, 0, x) + F.q(m, 1, x) for m in F.pieces)
        err = max(err, float(abs(tot1 - F.f(x))[0]), float(abs(tot - 1)[0]))
    return err


TOL = 1e-12


def check_theorem3(F, mus):
    worst_slack = np.inf
    worst_case = None
    tight = 0.0
    worst_one_sided = np.inf
    n_cases = n_fail = 0
    for x0 in X0S:
        x0a = np.array([x0])
        f0 = float(F.f(x0a)[0])
        for n in NS:
            T = float(F.T(n, x0a)[0])
            M = float(F.M(n, x0a)[0])
            Psi0 = [float(F.Psi(n, b, x0a)[0]) for b in (0, 1)]
            W0 = [float(F.weighted(n, b, x0a)[0]) for b in (0, 1)]
            for name, (a, w) in mus:
                s2 = variance(a, w)
                xv = logistic_point(x0, a)
                lhs = abs(float(np.dot(w, F.f(xv))) - f0)
                rhs = T + s2 * M / 8
                slack = rhs - lhs
                n_cases += 1
                if not np.isfinite(slack) or slack < -TOL:
                    n_fail += 1
                if slack < worst_slack:
                    worst_slack, worst_case = slack, (x0, n, name, s2)
                if rhs > 1e-9:
                    tight = max(tight, lhs / rhs)
                for b in (0, 1):
                    one = float(np.dot(w, F.Psi(n, b, xv))) - (Psi0[b] - s2 * W0[b] / 8)
                    if not np.isfinite(one) or one < -TOL:
                        n_fail += 1
                    worst_one_sided = min(worst_one_sided, one)
    return worst_slack, worst_case, tight, worst_one_sided, n_cases, n_fail


def e_logistic(F, x0, sigma, V=80.0, npts=40001):
    """e(f;x0;sigma) = inf_a sup_v |G(v) - a v| / (1 + v^2/sigma^2): returns (value, argmin a, value at a = S(sigma)).
    The sup is over a grid on [-V sigma - 40, V sigma + 40] (G is bounded, so the ratio is small far out)."""
    Vmax = V * sigma + 40.0
    v = np.concatenate([np.linspace(-Vmax, Vmax, npts), sigma * np.linspace(-3, 3, 6001)])
    f0 = float(F.f(np.array([x0]))[0])
    G = F.f(logistic_point(x0, v)) - f0
    wgt = 1.0 / (1.0 + v ** 2 / sigma ** 2)

    def obj(a):
        return float(np.max(np.abs(G - a * v) * wgt))
    Gs = float(F.f(logistic_point(x0, np.array([sigma])))[0]) - f0
    aS = Gs / sigma
    res = minimize_scalar(obj, bracket=(aS - 1.0, aS + 1.0), tol=1e-12)
    # tail beyond the grid: |G - a v|/(1+v^2/s^2) <= (1 + |a| Vmax) sigma^2 / Vmax^2
    tailb = lambda a: (1 + abs(a) * Vmax) * sigma ** 2 / Vmax ** 2
    return min(res.fun, obj(aS)) + tailb(res.x), res.x, obj(aS) + tailb(aS)


def check_cor4(F):
    worst = 0.0
    worst_case = None
    for x0 in [0.05, 0.3, 0.5, 0.9]:
        x0a = np.array([x0])
        for sigma in [0.03, 0.1, 0.3, 1.0]:
            e_val, a_opt, e_at_S = e_logistic(F, x0, sigma)
            for n in [0, 1, 2, 4, 8, 16, 32]:
                B = float(F.T(n, x0a)[0]) + sigma ** 2 * float(F.M(n, x0a)[0]) / 8
                r = e_at_S / (6 * B) if B > 0 else (np.inf if e_at_S > 1e-12 else 0.0)
                if r > worst:
                    worst, worst_case = r, (x0, sigma, n, e_val, e_at_S, B)
    return worst, worst_case


def check_cor10(F, mean_fn):
    worst = 0.0
    for x0 in [0.02, 0.2, 0.5, 0.8, 0.97]:
        EN = mean_fn(x0)
        for v in np.concatenate([np.linspace(0.001, 1, 50), np.linspace(1, 30, 50)]):
            xs = logistic_point(x0, np.array([v, -v]))
            d2 = abs(float(F.f(xs[:1])[0] + F.f(xs[1:])[0] - 2 * F.f(np.array([x0]))[0]))
            worst = max(worst, d2 / (v * v * EN / 4))
    return worst


def mean_from_pieces(F):
    def EN(x):
        xa = np.array([x])
        return float(sum(m * (F.q(m, 0, xa) + F.q(m, 1, xa)) for m in F.pieces)[0])
    return EN


def main():
    mus = measures()
    facs = [factory_p2_two_tosses(), factory_p2_early_stop(), factory_one_minus_1mp_sq(),
            factory_half_plus_half_p_N0(), factory_half_plus_half_p_HNP(), factory_p_over_1pp(),
            factory_geometric_fair()]
    rtrees = [random_tree_factory(int(rng.integers(3, 8)), rng) for _ in range(12)]
    print("Theorem 3: |int F dmu - F(0)| <= T(n) + sigma^2 M_n / 8")
    print(f"  x0 in {X0S}; n in {NS}; {len(mus)} mean-zero measures (symmetric, two-point, Gaussian, heavy-tailed, random atoms)")
    tot_cases = tot_fail = 0
    for F in facs + rtrees:
        iderr = check_identity(F)
        ws, wc, tight, one, nc, nf = check_theorem3(F, mus)
        tot_cases += nc
        tot_fail += nf
        print(f"  [{F.name}] identity err {iderr:.1e}; failures {nf}/{nc}; min slack {ws:+.2e}"
              f" (x0,n,mu={wc[0]},{wc[1]},{wc[2]}); max lhs/rhs {tight:.4f}; min one-sided slack {one:+.2e}")
    print(f"  TOTAL: {tot_fail} failures (tolerance {TOL}) in {tot_cases} (factory, x0, n, mu) cases"
          f" (each also checks the two one-sided inequalities)")
    print()
    print("Corollary 4: e(f;x0;sigma) <= 6B with the constructor's slope a = S(sigma)  [reported: max of e_at_S/(6B)]")
    for F in facs[:3] + facs[5:7] + rtrees[:4]:
        r, wc = check_cor4(F)
        if wc is None:
            print(f"  [{F.name}] e = 0 throughout")
            continue
        print(f"  [{F.name}] max e_at_S/(6B) = {r:.4f}  (x0,sigma,n = {wc[0]},{wc[1]},{wc[2]};"
              f" e = {wc[3]:.3e}, e(a=S) = {wc[4]:.3e}, B = {wc[5]:.3e})")
    print()
    print("Corollary 10: |f(x_v)+f(x_-v)-2f(x0)| <= v^2 E_x0 N / 4  [reported: max ratio lhs/rhs over x0, v in (0,30]]")
    for F in facs[:2] + facs[5:7] + rtrees[:4]:
        EN = mean_from_pieces(F)
        print(f"  [{F.name}] max ratio = {check_cor10(F, EN):.4f}")


if __name__ == "__main__":
    main()
