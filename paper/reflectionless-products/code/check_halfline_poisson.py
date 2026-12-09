"""Re-check of D_direct = D_poisson for Theorem L with an Euler-Maclaurin tail for the slowly convergent
Fourier side (terms ~ n^(beta-2)).  Evidence only.
Paper numbering (version 3): Theorem Q and the formula for D(kappa) in Section 10."""
import mpmath as mp
from halfline_poisson_tools import M, D_direct

mp.mp.dps = 25


def poisson_sum_em(f, N, b):
    """sum_{n>=1} f(n), f smooth with f(x) = c x^(b-2)(1+O(1/x)): partial sum to N-1 + Euler-Maclaurin tail from N;
    the tail integral is taken in t = log x up to X = N e^50, plus the asymptotic remainder f(X) X/(1-b)."""
    s = mp.fsum(f(n) for n in range(1, N))
    a = mp.log(N)
    T = a + 50
    X = mp.e ** T
    integral = mp.quad(lambda t: f(mp.e ** t) * mp.e ** t, [a, a + 2, a + 6, a + 20, T]) + f(X) * X / (1 - b)
    tail = integral + f(N) / 2 - mp.diff(f, N) / 12 + mp.diff(f, N, 3) / 720
    return s + tail


def D_poisson_em(kap, lam, b, N=400):
    """At 40 digits: Re M(kappa+i w) is a small fraction of |M| for large w."""
    with mp.workdps(40):
        L = mp.log(lam)
        w = 2 * mp.pi / L
        f = lambda x: mp.re(M(kap + 1j * w * x, b))
        res = (lam ** (kap - b) - 1) / L * (M(kap, b) + 2 * poisson_sum_em(f, N, b))
    return +res


if __name__ == "__main__":
    out = []
    for b in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")]:
        for lam in [mp.mpf("1.25"), mp.mpf(2), mp.mpf(30)]:
            for kap in [b + mp.mpf("0.05"), 1 + b / 2, 1 + 0.75 * b]:
                d1 = D_direct(kap, lam, b)
                d2 = D_poisson_em(kap, lam, b)
                out.append(f"beta={b} lam={mp.nstr(lam,4)} kappa={mp.nstr(kap,6)}: D_direct={mp.nstr(d1,15)} "
                           f"D_poisson(EM)={mp.nstr(d2,15)} diff={mp.nstr(abs(d1-d2),3)}")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write(txt + "\n")
