"""Second, independent exact verification of the certificates.
 - the identity is checked with a computer algebra system from the definition
       P = w^q - u^q - m^q + dF/dx + dF/du (m + x u - w) - x F ,   F = N/D^k  (symbolic differentiation of the quotient);
 - positive definiteness is checked by Sylvester's criterion: all leading principal minors, computed as integers
   by fraction-free (Bareiss) elimination after clearing denominators, are > 0."""
import json, sys, time
from fractions import Fraction
from math import lcm
import sympy as sp

x, u, m, w = sp.symbols("x u m w", real=True)


def minors_positive(G):
    L = 1
    for r in G:
        for v in r:
            L = lcm(L, v.denominator)
    A = [[int(v * L) for v in r] for r in G]
    n, prev = len(A), 1
    for i in range(n):
        if A[i][i] <= 0:                 # after step i-1 this entry is the (i+1)-st leading principal minor
            return False
        for r in range(i + 1, n):
            for s in range(i + 1, n):
                num = A[r][s] * A[i][i] - A[r][i] * A[i][s]
                assert num % prev == 0
                A[r][s] = num // prev
        prev = A[i][i]
    return True


def run(path):
    t0 = time.time()
    C = json.load(open(path))
    q, k, K, c = C["q"], C["k"], C["K"], sp.Rational(C["c"])
    D = 1 + c * x**2
    F = q * m**(q - 1) * u + sum(sp.Rational(v) * x**d * u**j * m**(q - j) for j, d, v in C["N"]) / D**k
    P = w**q - u**q - m**q + sp.diff(F, x) + sp.diff(F, u) * (m + x * u - w) - x * F
    num, den = sp.fraction(sp.together(P * D**K))
    lhs = sp.Poly(sp.expand(sp.cancel(num / den)), x, u, m, w)
    t = w - m
    rhs = sp.Poly(0, x, u, m, w)
    pd = []
    for B, G in zip(C["bases"], C["gram"]):
        z = [sp.Poly(m**a * t**b * u**e * x**d, x, u, m, w) for a, b, e, d in B]
        for i, zi in enumerate(z):
            row = sp.Poly(0, x, u, m, w)
            for j, zj in enumerate(z):
                if G[i][j] != "0":
                    row = row + zj * sp.Rational(G[i][j])
            rhs = rhs + zi * row
        Gf = [[Fraction(v) for v in r] for r in G]
        assert all(Gf[i][j] == Gf[j][i] for i in range(len(B)) for j in range(len(B)))
        pd.append(minors_positive(Gf))
    ident = (lhs - rhs).is_zero
    print(path, "identity:", ident, " leading principal minors > 0:", pd, f" ({time.time()-t0:.1f} s)")
    return ident and all(pd)


if __name__ == "__main__":
    r = [run(p) for p in sys.argv[1:]]
    print("ALL VALID" if all(r) else "FAILED")
    sys.exit(0 if r and all(r) else 1)
