"""Constructor C, Mellin transform of the sphere field (evidence only).

M(kappa) = int_0^inf u^(beta-kappa-1) phi(u) du  (radial field at e_1 of |x|^(kappa-1) dm_d).
Closed form (Riesz composition formula + analytic continuation):
  M(kappa) = 2 pi^(d/2) Gamma(1-beta/2) Gamma((d-1+kappa)/2) Gamma((beta+1-kappa)/2)
             / ((s-1) Gamma((s-1)/2) Gamma((1-kappa)/2) Gamma((2d-s+kappa)/2)).
Checks:
 (1) closed form vs direct quadrature of the Mellin integral (real kappa);
 (2) Riemann-sum limit: log(lam) * Psi_lam(kappa) -> M(kappa) as lam -> 1;
 (3) Poisson summation: Psi_lam(1) = (2/eps) sum_{n>=1} Re M(1 - 2 pi i n/eps), eps = log lam;
 (4) sign of Re M(1 - i xi) on a grid xi in (0, 2000], and the asymptotic
     Re M(1-i xi) ~ |M| (A-B)(1-B)/eta, eta = xi/2, A = d/2, B = beta/2.
Run:  nice -n 10 python3 mellin.py   (single core; writes mellin.out)
"""
import os
import mpmath as mp
from spheres import Sph

mp.mp.dps = 25


def Mclosed2(S, kap):
    d, s, b = S.d, S.s, S.beta
    return (2 * mp.pi ** (mp.mpf(d) / 2) / (s - 1) * mp.gamma(1 - b / 2)
            * mp.gamma((d - 1 + kap) / 2) * mp.gamma((b + 1 - kap) / 2)
            * mp.rgamma((1 - kap) / 2)
            / (mp.gamma((s - 1) / 2) * mp.gamma((2 * d - s + kap) / 2)))


def Mquad(S, kap):
    b = S.beta
    f = lambda u: u ** (b - kap - 1) * S.phi(u)
    return mp.quad(f, [0, mp.mpf(1) / 2, 1, 2, mp.inf])


def main():
    out = []
    P = out.append
    P("# mellin.py output (mp.dps=25)")
    cases = [(2, 1.2), (2, 1.5), (2, 1.8), (3, 2.3), (3, 2.5), (3, 2.9), (4, 3.5)]
    for (d, s) in cases:
        S = Sph(d, mp.mpf(s))
        b = S.beta
        P(f"## d={d} s={s} beta={mp.nstr(b,3)}")
        errs = []
        for kap in [S.kH + mp.mpf('0.1'), mp.mpf(0), mp.mpf('0.5'), mp.mpf('0.9'), mp.mpf(1),
                    1 + b / 3, 1 + 2 * b / 3]:
            mq = Mquad(S, kap)
            mc = Mclosed2(S, kap)
            errs.append((mp.nstr(kap, 4), mp.nstr(mq, 12), mp.nstr(mc, 12)))
        P("  (1) kappa, M(quad), M(closed): " + "; ".join(f"{a}: {q} | {c}" for a, q, c in errs))
        # (2) Riemann sum limit at kappa = 0.5 and 1.2-ish
        for kap in [mp.mpf('0.5'), 1 + b / 2]:
            vals = []
            for lam in [mp.mpf(2), mp.mpf('1.2'), mp.mpf('1.05'), mp.mpf('1.01')]:
                vals.append(mp.nstr(mp.log(lam) * S.Psi(lam, kap, 60 if lam > 1.1 else 400), 8))
            P(f"  (2) kappa={mp.nstr(kap,4)}: log(lam)*Psi for lam=2,1.2,1.05,1.01: {vals}; M={mp.nstr(Mclosed2(S,kap),8)}")
        # (3) Poisson summation at kappa = 1
        for lam in [mp.mpf('1.5'), mp.mpf(2), mp.mpf(4), mp.mpf(10)]:
            eps = mp.log(lam)
            ps = 2 / eps * mp.nsum(lambda n: mp.re(Mclosed2(S, 1 - 2j * mp.pi * n / eps)), [1, mp.inf])
            direct = S.Psi(lam, mp.mpf(1), 60)
            P(f"  (3) lam={mp.nstr(lam,3)}: Psi_lam(1) direct={mp.nstr(direct,12)} Poisson={mp.nstr(ps,12)}")
        # (4) sign of Re M(1 - i xi)
        A, B = mp.mpf(d) / 2, b / 2
        mn = None
        for k in range(1, 4001):
            xi = mp.mpf(k) / 2
            v = mp.re(Mclosed2(S, 1 - 1j * xi))
            if mn is None or v < mn[1]:
                mn = (xi, v)
        xi = mp.mpf(2000)
        z = Mclosed2(S, 1 - 1j * xi)
        P(f"  (4) min Re M(1-i xi) over xi in (0,2000] step 0.5: {mp.nstr(mn[1],6)} at xi={mp.nstr(mn[0],5)}; "
          f"at xi=2000: Re={mp.nstr(mp.re(z),6)}, |M|(A-B)(1-B)/eta={mp.nstr(abs(z)*(A-B)*(1-B)/(xi/2),6)}")
        sm = [mp.nstr(mp.re(Mclosed2(S, 1 - 1j * mp.mpf(x))), 5) for x in ['0.01', '0.1', '1', '5', '20']]
        P(f"      Re M(1-i xi) at xi=0.01,0.1,1,5,20: {sm}")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mellin.out")
    with open(path, "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
