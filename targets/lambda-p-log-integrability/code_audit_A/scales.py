# Curated by Paata Ivanisvili
# Hostile audit A, target lambda-p-log-integrability.  Evidence only, never a proof.
#
# Gluing at growing scales.  Lambda = {1,2} u (m + n{0,1}) with n = f*2+1, m = f*(n+2)+2, f = 9, 30, 100.
# In the limit f -> infinity the law of |f| is that of a Steinhaus sum with four terms; numerically its supremum of E log^2(1+1/|X|) is attained at two
# equal terms, i.e. it equals K_s({0,1}).  At small scales the triple {1, m, m+n} allows a double zero in a window of length about n/m = 1/f,
# so the glued value must exceed K_s({0,1}) by an amount that tends to 0 like (1/f) times a power of log f.  This is the behaviour that Lemma A
# (choice of R) and Theorem 1(2) predict; a failure of the gluing theorem would show up as an excess that does not decrease.
import math

import numpy as np
from scipy.integrate import quad

from block_model import Problem, exact_binomial, random_starts

rng = np.random.default_rng(3)


def steinhaus_four(c, s, N=2000000):
    c = np.asarray(c, float)
    c = c / np.linalg.norm(c)
    z = sum(ci * np.exp(1j * rng.uniform(0, 2 * np.pi, N)) for ci in c)
    return np.mean(np.log1p(1 / np.abs(z)) ** s)


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    s = 2.0
    K = exact_binomial(2, s)
    print(f"K_s({{0,1}}), s=2: value at (1-z)/sqrt2, exact quadrature: {K:.4f}")
    print("independent model (four-term Steinhaus sums), E log^2(1+1/|X|): "
          + ", ".join(f"{lab} {steinhaus_four(c, s):.3f}" for lab, c in {
              "(1,1,0,0)": [1, 1, 0, 0], "(1,1,.1,0)": [1, 1, .1, 0], "(1,1,.3,.3)": [1, 1, .3, .3], "(1,1,1,1)": [1, 1, 1, 1]}.items()))
    for f in (9, 30, 100):
        n = 2 * f + 1
        m = f * (n + 2) + 2
        freq = [1, 2, m, m + n]
        top = m + n
        ng = 2 ** int(math.ceil(math.log2(12 * top)))
        P = Problem(freq, s, ng)
        # starts: double zero at 0 for the triple {1, m, m+n}; two-term polynomials; random
        a, b, c = 1, m, m + n
        dz = np.array([1 / ((a - b) * (a - c)), 0, 1 / ((b - a) * (b - c)), 1 / ((c - a) * (c - b))], complex)
        starts = [dz, np.array([1, -1, 0, 0], complex), np.array([0, 0, 1, -1], complex), np.array([0.01, 0, 1, -1], complex),
                  np.array([0.05, 0.05, 1, -1], complex)] + random_starts(4, 3)
        best, cc = P.maximise(starts, maxiter=60, fine=4)
        print(f"  f={f:4d} n={n:4d} m={m:7d} grid 2^{int(math.log2(ng))}: best value {best:.4f}, excess over K_s({{0,1}}) = {best - K:+.4f};"
              f" |coefficients| {np.round(np.abs(cc), 3)}")
