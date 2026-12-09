"""Constructor C, checks for Theorem C6 (lambda-self-similar half-line measures), evidence only.

nu = sum_m lam^(m kappa) sum_b c_b delta_{lam^m t_b}, cell atoms 1 = t_0 < t_1 < lam, weights c_b.
E(t) = W(lam t) - W(t) = sum over atoms tau of nu({tau}) [k(lam t - tau) - k(t - tau)],  k(t) = sign(t)|t|^-beta, k(0) = 0.
rho = sum_b c_b t_b^(-kappa) delta_{x_b}, x_b = log t_b, on T = R / eps Z, eps = log lam.
(1) e^((beta-kappa) x_a) E(t_a) = sum_b rho_b L_per(x_a - x_b), with L_per(v) = sum_j L(v + j eps),
    L(v) = e^(-v kappa) [k(lam - e^-v) - k(1 - e^-v)]  (E computed directly from the atoms of nu).
(2) int_R L(v) e^(-i xi v) dv = (lam^(kappa + i xi - beta) - 1) H(kappa + i xi)  (direct quadrature vs closed form).
(3) Q = int_[1,lam) t^(beta - 2 kappa) E dnu = sum_ab rho_a rho_b L_per(x_a - x_b).  Theorem C6: for beta < kappa <= 1 + beta/2,
    the symmetrized L_per is a positive-definite function on T, so the ratio r(v) = (L_per(v) + L_per(-v)) / (2 L_per(0))
    satisfies |r(v)| < 1, and Q > 0 for every non-zero cell.  For kappa near 1 + beta, Q can be negative.
Run:  nice -n 10 python3 selfsim.py   (single core; writes selfsim.out)
"""
import os
import mpmath as mp
from poisson import H_closed

mp.mp.dps = 25


def k(b, t):
    if t == 0:
        return mp.mpf(0)
    return mp.sign(t) * abs(t) ** (-b)


def kdiff(b, A, B, tau):
    """k(A - tau) - k(B - tau) for A > B, free of cancellation when tau >> A."""
    if tau > A:
        x = (A - B) / (tau - B)
        return -(tau - B) ** (-b) * mp.expm1(-b * mp.log1p(-x))
    return k(b, A - tau) - k(b, B - tau)


def L_ratio(b, lam, kap, r):
    """L(v) with e^{-v} = r given exactly (so k(0) = 0 is hit exactly)."""
    return r ** kap * kdiff(b, lam, mp.mpf(1), r)


def L_per(b, lam, kap, r):
    """L_per(v), e^{-v} = r > 0: sum over j of L(v + j eps), e^{-(v + j eps)} = r lam^-j."""
    f = lambda j: L_ratio(b, lam, kap, r * lam ** (-int(j)))
    s = sum(f(j) for j in range(-3, 4))
    s += mp.nsum(lambda j: f(j), [4, mp.inf]) + mp.nsum(lambda j: f(-j), [4, mp.inf])
    return s


def E_direct(b, lam, kap, cell, a):
    """E(t_a) from the atoms of nu; the index tests implement k(0) = 0 for the self-terms."""
    ta = cell[a][0]

    def term(m):
        m = int(m)
        tot = mp.mpf(0)
        for i, (tb, cb) in enumerate(cell):
            tau = lam ** m * tb
            wgt = lam ** (m * kap) * cb
            if i == a and m in (0, 1):
                tot += wgt * (k(b, ta * (lam - 1)) if m == 0 else -k(b, -ta * (lam - 1)))
            else:
                tot += wgt * kdiff(b, lam * ta, ta, tau)
        return tot

    s = sum(term(m) for m in range(-3, 5))
    s += mp.nsum(lambda m: term(m), [5, mp.inf]) + mp.nsum(lambda m: term(-m), [4, mp.inf])
    return s


def Lhat_direct(b, lam, kap, xi):
    """Quadrature with the variable centred at each singular point (v = 0 and v = -eps), so that
    the distance to the singularity is carried with full relative precision."""
    eps = mp.log(lam)
    far = lambda v: mp.exp(-v * kap) * kdiff(b, lam, mp.mpf(1), mp.exp(-v)) * mp.expj(-xi * v)
    near0 = lambda v: mp.exp(-v * kap) * (k(b, lam - mp.exp(-v)) - k(b, -mp.expm1(-v))) * mp.expj(-xi * v)
    nearE = lambda d: (lam ** kap * mp.exp(-d * kap) * (k(b, -lam * mp.expm1(-d)) - k(b, 1 - lam * mp.exp(-d)))
                       * mp.expj(-xi * (d - eps)))
    h = eps / 2
    p = 1 / (1 - b)
    reg = lambda g: mp.quad(lambda y: g(y ** p) * p * y ** (p - 1), [0, h ** (1 / p)])
    two_sided = lambda g: reg(g) + reg(lambda w: g(-w))
    left = [-mp.inf] + mp.linspace(-300, -3 * eps / 2, 300)
    right = mp.linspace(h, 60, 120) + [mp.inf]
    return mp.quad(far, left) + two_sided(nearE) + two_sided(near0) + mp.quad(near0, right)


def main():
    out = []
    P = out.append
    P("# selfsim.py output (mp.dps=25)")
    P("## (1) change of variables: e^((beta-kappa)x_a) E(t_a)  vs  sum_b rho_b L_per(x_a - x_b)")
    for (b, lam, kap, t1, w) in [(mp.mpf('0.5'), mp.mpf(2), mp.mpf('0.9'), mp.mpf('1.37'), mp.mpf('0.6')),
                                 (mp.mpf('0.8'), mp.mpf(3), mp.mpf('1.3'), mp.mpf('2.2'), mp.mpf('2.5'))]:
        cell = [(mp.mpf(1), mp.mpf(1)), (t1, w)]
        rho = [cb * tb ** (-kap) for (tb, cb) in cell]
        for a in range(2):
            ta = cell[a][0]
            lhs = ta ** (b - kap) * E_direct(b, lam, kap, cell, a)
            rhs = sum(rho[i] * L_per(b, lam, kap, cell[i][0] / ta) for i in range(2))
            P(f"  beta={b} lam={lam} kappa={kap} t1={t1} w={w} a={a}: {mp.nstr(lhs, 15)} | {mp.nstr(rhs, 15)}")
    P("## (2) int L(v) e^(-i xi v) dv: quadrature vs (lam^(kappa+i xi-beta)-1) H(kappa+i xi)")
    for (b, lam, kap) in [(mp.mpf('0.5'), mp.mpf(2), mp.mpf('0.8')), (mp.mpf('0.8'), mp.mpf(3), mp.mpf('1.4'))]:
        eps = mp.log(lam)
        for xi in [mp.mpf(0), mp.mpf('1.3'), mp.mpf('-2.7'), 2 * mp.pi / eps]:
            z = kap + 1j * xi
            q = Lhat_direct(b, lam, kap, xi)
            c = (lam ** (z - b) - 1) * H_closed(b, z)
            P(f"  beta={b} lam={lam} kappa={kap} xi={mp.nstr(xi, 6)}: {mp.nstr(q, 14)} | {mp.nstr(c, 14)}")
    P("## (3) positive-definiteness ratio r(v) = (L_per(v)+L_per(-v))/(2 L_per(0)) on 24 points v in (0, eps/2]")
    for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        for lam in [mp.mpf('1.5'), mp.mpf(2), mp.mpf(5)]:
            row = []
            for kap in [b + (1 - b / 2) * mp.mpf(i) / 6 for i in range(1, 7)] + [1 + b * mp.mpf('0.95')]:
                L0 = L_per(b, lam, kap, mp.mpf(1))
                rmax = mp.mpf(0)
                for i in range(1, 25):
                    r = lam ** (mp.mpf(i) / 48)
                    val = (L_per(b, lam, kap, 1 / r) + L_per(b, lam, kap, r)) / (2 * L0)
                    rmax = max(rmax, abs(val))
                row.append(f"k={mp.nstr(kap, 4)}: L0={mp.nstr(L0, 6)}, max|r|={mp.nstr(rmax, 6)}")
            P(f"  beta={b} lam={lam}: " + "; ".join(row))
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "selfsim.out")
    with open(path, "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
