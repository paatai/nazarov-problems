"""Self-similar discrete half-line configurations (numerical evidence only).

nu = sum_{j in Z} lambda^{-j kappa} delta_{lambda^{-j}}, lambda > 1, 0 < kappa < 1 + beta.
S(t) = lambda t satisfies S_# nu = lambda^{-kappa} nu, so consecutive field differences
delta_j = W(p_j) - W(p_{j+1}) satisfy delta_{j-1} = lambda^{kappa-beta} delta_j. For kappa > beta/2, (H1) holds and
nu is k-reflectionless iff delta_0(lambda, kappa) = 0 (Proposition 4.2 of constructor_B.md; the support is not locally
finite, so Corollary cor:discrete does not apply directly). Growth: nu([0,R]) ~ R^kappa.
Theorem B3 predicts delta_0 != 0 for kappa < beta.

delta_0 = (1 + lam^-kap)(1 - 1/lam)^-b
          - sum_{i>=2} lam^{-i kap} [ (1/lam - lam^-i)^-b - (1 - lam^-i)^-b ]
          - sum_{m>=1} lam^{m kap} [ (lam^m - 1)^-b - (lam^m - 1/lam)^-b ].
The last sum has terms ~ beta (1-1/lam) lam^{m(kap-1-b)}: summed exactly with an Euler-Maclaurin-free
trick: expand in powers of lam^-m (binomial series) beyond m0.
"""
import mpmath as mp
import sys

mp.mp.dps = 30


def delta0(lam, kap, b):
    lam, kap, b = mp.mpf(lam), mp.mpf(kap), mp.mpf(b)
    pair = (1 + lam ** (-kap)) * (1 - 1 / lam) ** (-b)
    s2 = mp.nsum(lambda i: lam ** (-i * kap) * ((1 / lam - lam ** (-i)) ** (-b) - (1 - lam ** (-i)) ** (-b)), [2, mp.inf])

    # far sum: (lam^m - 1)^-b - (lam^m - 1/lam)^-b = lam^{-mb} [ (1 - x)^-b - (1 - x/lam)^-b ], x = lam^-m
    # = lam^{-mb} sum_{n>=1} binom(-b, n)(-1)^n x^n (1 - lam^-n)
    # => sum_m lam^{m kap} lam^{-mb} sum_n c_n lam^{-mn} (1 - lam^-n) = sum_n c_n (1-lam^-n) sum_m lam^{m(kap-b-n)}
    # with sum_{m>=1} q^m = q/(1-q), q = lam^{kap-b-n} < 1 for n >= 1 since kap < 1+b.
    def term_n(n):
        cn = mp.binomial(-b, n) * (-1) ** n  # coefficient of x^n in (1-x)^-b
        q = lam ** (kap - b - n)
        return cn * (1 - lam ** (-n)) * q / (1 - q)
    s3 = mp.nsum(term_n, [1, mp.inf])
    return pair - s2 - s3


def delta0_brute(lam, kap, b, M=4000):
    """direct partial sums, for a consistency check."""
    lam, kap, b = mp.mpf(lam), mp.mpf(kap), mp.mpf(b)
    k = lambda x: x ** (-b) if x > 0 else (-((-x) ** (-b)) if x < 0 else 0)
    p = lambda j: lam ** (-j)
    w = lambda j: lam ** (-j * kap)
    tot = w(1) * k(p(0) - p(1)) - w(0) * k(p(1) - p(0))
    for i in list(range(2, M)) + list(range(-1, -M // 20, -1)):
        tot += w(i) * (k(p(0) - p(i)) - k(p(1) - p(i)))
    return tot


if __name__ == "__main__":
    b = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf("0.5")
    print(f"beta = {b}")
    print("check vs brute force (lam=2, kap=0.9):", mp.nstr(delta0(2, "0.9", b), 15), mp.nstr(delta0_brute(2, "0.9", b, 400), 15))
    lams = ["1.05", "1.2", "1.5", "2", "3", "5", "10", "100"]
    kaps = [mp.mpf(x) / 20 for x in range(1, int(20 * (1 + b)))]
    for lam in lams:
        vals = [(kap, delta0(lam, kap, b)) for kap in kaps]
        signs = "".join("+" if v > 0 else "-" for _, v in vals)
        roots = []
        for (k1, v1), (k2, v2) in zip(vals[:-1], vals[1:]):
            if v1 * v2 < 0:
                r = mp.findroot(lambda kk: delta0(lam, kk, b), (k1, k2), solver="anderson")
                roots.append(mp.nstr(r, 12))
        print(f"lam={lam:>5}: signs over kappa in (0.05..{mp.nstr(kaps[-1],3)} step .05): {signs}  roots kappa: {roots}")
    print(f"(continuum exponents: beta/2 = {mp.nstr(b/2,6)}, 1+beta/2 = {mp.nstr(1+b/2,6)}; Theorem B3 excludes kappa < beta = {b})")
