"""Constructor C: convergence in N of the Euler-Maclaurin evaluation of the Poisson series for the hardest cases
(beta close to 1, terms decaying like n^(beta-2)).  Evidence only.  Writes poisson_tail.out.
Run: nice -n 10 python3 poisson_tail.py
"""
import os
import mpmath as mp
from spheres import Sph
from mellin import Mclosed2

mp.mp.dps = 40


def em_sum(f, N, beta, X=mp.mpf(10) ** 6):
    """sum_{n>=1} f(n): exact terms n<N, Euler-Maclaurin on [N,X], and beyond X the leading asymptotic
    f(x) ~ f(X) (x/X)^(beta-2).  (Evaluating Re M at |Im| >> 1e6 in double-digit precision loses the tiny
    real part; that, not the identity, limited the agreement in poisson.out.)"""
    s = mp.fsum(f(mp.mpf(n)) for n in range(1, N))
    pts = [mp.mpf(N) * mp.mpf(4) ** k for k in range(0, 60) if mp.mpf(N) * mp.mpf(4) ** k < X] + [X]
    s += mp.quad(f, pts) + f(mp.mpf(N)) / 2 - mp.diff(f, mp.mpf(N)) / 12
    s += f(X) * X / (1 - beta)
    return s


def main():
    out = ["# poisson_tail.py output (mp.dps=40): Psi_lam(1) direct vs Poisson with N terms + E-M tail"]
    for (d, s) in [(2, 1.8), (3, 2.9)]:
        S = Sph(d, mp.mpf(s))
        lam = mp.mpf(2)
        eps = mp.log(lam)
        f = lambda n: mp.re(Mclosed2(S, 1 - 2j * mp.pi * n / eps))
        direct = S.Psi(lam, 1, 60)
        row = [f"N={N}: {mp.nstr(2 / eps * em_sum(f, N, S.beta), 12)}" for N in (50, 200, 800)]
        out.append(f"d={d} s={s} lam=2: direct {mp.nstr(direct, 12)}; Poisson " + "; ".join(row))
    from poisson import H_closed, D_direct
    b = mp.mpf('0.8')
    for lam in (mp.mpf('1.25'), mp.mpf(5)):
        eps = mp.log(lam)
        for kap in (mp.mpf('1.1'), mp.mpf('1.4')):
            f = lambda n: mp.re(H_closed(b, kap - 2j * mp.pi * n / eps))
            dp = (lam ** (kap - b) - 1) / eps * (H_closed(b, kap) + 2 * em_sum(f, 200, b))
            out.append(f"1D beta=0.8 lam={mp.nstr(lam,3)} kappa={kap}: D direct {mp.nstr(D_direct(b, lam, kap), 12)}; "
                       f"Poisson {mp.nstr(dp, 12)}")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "poisson_tail.out")
    with open(path, "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
