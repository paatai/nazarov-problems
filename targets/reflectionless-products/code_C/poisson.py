"""Constructor C, Poisson-summation checks (evidence only).

(A) spheres:  Psi_lam(1) = (2/eps) sum_{n>=1} Re M(1 - 2 pi i n/eps),  eps = log lam,
    M = Mellin transform of the sphere field (closed form in mellin.py).
(B) dimension one (paper, Theorem L / Lemma geometric):  nu_{lam,kappa} = sum_q q^kappa delta_q, q in lam^Z,
    D(kappa) = W(lam) - W(1) = sum_q q^kappa [k(lam-q) - k(1-q)],  k(t) = sign(t)|t|^-beta, k(0)=0.
    Claim: D(kappa) = ((lam^(kappa-beta) - 1)/eps) [H(kappa) + 2 sum_{n>=1} Re H(kappa - 2 pi i n/eps)],
    H(z) = int_0^inf u^(z-1) k(1-u) du = c_beta Gamma(z)Gamma(beta-z)/(Gamma(beta/2-z)Gamma(1+z-beta/2)),
    c_beta = 2 cos(pi beta/2) Gamma(1-beta);  and Re H > 0 on the strip beta < Re z <= 1+beta/2 (z not real
    on the right edge), so D > 0 on (beta, 1+beta/2].
Series over n are summed as sum_{n<N} f(n) + int_N^inf f + f(N)/2 - f'(N)/12 (Euler-Maclaurin), f smooth in n.
Run:  nice -n 10 python3 poisson.py   (single core; writes poisson.out)
"""
import os
import mpmath as mp
from spheres import Sph
from mellin import Mclosed2

mp.mp.dps = 20


def em_sum(f, N=200):
    s = mp.fsum(f(mp.mpf(n)) for n in range(1, N))
    s += mp.quad(f, [N, 2 * N, 10 * N, mp.inf]) + f(mp.mpf(N)) / 2 - mp.diff(f, mp.mpf(N)) / 12
    return s


def H_beta(b, z):
    return mp.beta(z, 1 - b) - mp.beta(b - z, 1 - b)


def H_closed(b, z):
    return (2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) * mp.gamma(z) * mp.gamma(b - z)
            * mp.rgamma(b / 2 - z) * mp.rgamma(1 + z - b / 2))


def k(b, t):
    if t == 0:
        return mp.mpf(0)
    return mp.sign(t) * abs(t) ** (-b)


def D_direct(b, lam, kap):
    lam, kap = mp.mpf(lam), mp.mpf(kap)
    t1 = (lam - 1) ** (-b) * (1 + lam ** kap)
    t2 = mp.nsum(lambda j: lam ** (-j * kap) * ((1 - lam ** (-j)) ** (-b) - (lam - lam ** (-j)) ** (-b)), [1, mp.inf])
    t3 = mp.nsum(lambda m: lam ** (m * kap) * ((lam ** m - lam) ** (-b) - (lam ** m - 1) ** (-b)), [2, mp.inf])
    return t1 - t2 - t3


def D_poisson(b, lam, kap):
    lam, kap = mp.mpf(lam), mp.mpf(kap)
    eps = mp.log(lam)
    f = lambda n: mp.re(H_closed(b, kap - 2j * mp.pi * n / eps))
    return (lam ** (kap - b) - 1) / eps * (H_closed(b, kap) + 2 * em_sum(f))


def main():
    out = []
    P = out.append
    P("# poisson.py output (mp.dps=20)")
    P("## (A) spheres: Psi_lam(1) direct vs Poisson")
    for (d, s) in [(2, 1.5), (2, 1.8), (3, 2.5), (3, 2.9), (4, 3.5)]:
        S = Sph(d, mp.mpf(s))
        row = []
        for lam in [mp.mpf('1.5'), mp.mpf(2), mp.mpf(10)]:
            eps = mp.log(lam)
            f = lambda n: mp.re(Mclosed2(S, 1 - 2j * mp.pi * n / eps))
            ps = 2 / eps * em_sum(f)
            row.append(f"lam={mp.nstr(lam,3)}: {mp.nstr(S.Psi(lam, 1, 60),12)} vs {mp.nstr(ps,12)}")
        P(f"  d={d} s={s}: " + "; ".join(row))
    P("## (B) dimension one")
    for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        z0 = mp.mpf('0.2') * b + mp.mpc(0, '0.7')
        P(f"  beta={b}: H closed vs Beta-form at z={mp.nstr(z0,3)}: {mp.nstr(H_closed(b,z0),12)} | {mp.nstr(H_beta(b,z0),12)}")
        for lam in [mp.mpf('1.25'), mp.mpf(2), mp.mpf(5), mp.mpf(30)]:
            row = []
            for kap in [b + mp.mpf('0.05'), (b + 1 + b / 2) / 2, 1 + b / 2, 1 + b / 2 + (b / 2) * mp.mpf('0.5')]:
                dd, dp = D_direct(b, lam, kap), D_poisson(b, lam, kap)
                row.append(f"k={mp.nstr(kap,4)}: {mp.nstr(dd,10)}/{mp.nstr(dp,10)}")
            P(f"    lam={mp.nstr(lam,3)} D direct/Poisson: " + "; ".join(row))
        # sign of D on (beta, 1+beta/2] (direct), grid of 60 points, several lam
        mins = []
        for lam in [mp.mpf('1.05'), mp.mpf('1.25'), mp.mpf(2), mp.mpf(5), mp.mpf(30), mp.mpf(1000)]:
            vals = [D_direct(b, lam, b + (1 - b / 2) * mp.mpf(i) / 60) for i in range(1, 61)]
            mins.append(f"lam={mp.nstr(lam,4)}: min D={mp.nstr(min(vals),6)}")
        P("    D on (beta,1+beta/2] (60-pt grid): " + "; ".join(mins))
        # Re H on the strip
        mn = None
        for i in range(0, 41):
            kap = b + (1 - b / 2) * mp.mpf(i) / 40 + (mp.mpf('1e-6') if i == 0 else 0)
            for jx in range(1, 400):
                xi = mp.mpf(jx) ** 2 / 100
                v = mp.re(H_closed(b, kap - 1j * xi))
                if mn is None or v < mn[0]:
                    mn = (v, kap, xi)
        P(f"    min Re H(kappa - i xi) over 41x399 grid of [beta,1+beta/2] x (0,1600): {mp.nstr(mn[0],6)} at kappa={mp.nstr(mn[1],5)}, xi={mp.nstr(mn[2],5)}")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "poisson.out")
    with open(path, "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
