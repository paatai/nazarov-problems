# Curated by Paata Ivanisvili
"""(a) Attempt to violate Corollary 14: minimise rho(a) = int_I |sum a_j e(l_j t)| / sum |a_j|/j over complex a on sets with one exception between two
long integer runs, periodic exceptions, exceptions in dyadic chains; starts include vectors that are nearly extremal at length 1.
Every printed value is the ratio of an explicit vector (up to quadrature), hence an upper bound for the infimum.
(b) L^2 theory at the critical length: smallest eigenvalue of the Gram matrix (int_I e((l_j-l_k)t) dt).  Lemma 2.1 implies a lower bound that
depends only on K0; for a block of L consecutive points of 1/2+Z between two integer runs it must tend to 0 as L grows.  Evidence only."""
import sys
import numpy as np
from dual_A4 import build


def ratio_min(lam, extra=(), starts=3, outer=22, inner=5, seed=0):
    N = len(lam); lam = lam - (lam[0] + lam[-1]) / 2; w = 1 / np.arange(1, N + 1); K = int(max(400, 6 * (lam[-1] - lam[0]))) // 40 + 1
    x, g = np.polynomial.legendre.leggauss(40); ed = np.linspace(-.5, .5, K + 1); t = (ed[:-1, None] + (x + 1) / 2 / K).ravel(); q = np.tile(g / 2 / K, K)
    E = np.exp(2j * np.pi * np.outer(t, lam)); rng = np.random.default_rng(seed); best = (9., None); r = np.arange(1, N + 1)
    inits = [w.astype(complex), w * (-1.) ** r, w * np.exp(1j * np.pi * lam), w * np.exp(1j * np.pi * lam) * (-1.) ** np.floor(np.log2(r))] + list(extra) + [w * np.exp(2j * np.pi * rng.random(N)) for _ in range(starts)]
    for a in inits:
        a = np.asarray(a, complex); u = a / np.maximum(np.abs(a), 1e-300); last = 9.
        for it in range(outer):
            for _ in range(inner):
                f = np.abs(E @ a); W = q / np.maximum(f, 1e-3 * f.max() * .7 ** it + 1e-12); H = (E.conj().T * W) @ E; H[np.diag_indices(N)] += 1e-12 * np.trace(H).real / N
                a = np.linalg.solve(H, u * w); a = a / (np.conj(u) * a * w).sum().real
            v = (q * np.abs(E @ a)).sum() / (np.abs(a) * w).sum()
            if v < best[0]:
                best = (v, a.copy())
            u = np.where(np.abs(a) > 0, a / np.maximum(np.abs(a), 1e-300), 1)
            if last - v < 1e-5 * v and it > 5:
                break
            last = v
    return best


def gram_min(lam):
    v, V = np.linalg.eigh(np.sinc(lam[:, None] - lam[None, :])); return v[0], V[:, 0]


if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'ab'
    if 'b' in part:
        print("(b) smallest eigenvalue of the Gram matrix on I")
        for name, F in (('one exception f=.5 between runs n, n', lambda n: build([('R', n), ('S', [.5]), ('R', n)])), ('one exception f=.01', lambda n: build([('R', n), ('S', [.01]), ('R', n)])),
                        ('periodic: run 7, f=.5', lambda n: build([('R', 7), ('S', [.5])] * (n // 4))), ('periodic: run 40, f=.5', lambda n: build([('R', 40), ('S', [.5])] * (n // 20))),
                        ('blocks of 3 (f=.5) between runs of 20', lambda n: build([('R', 20), ('S', [.5] * 3)] * (n // 11))), ('random runs <= 60, f random', lambda n: build(sum(([('R', int(a)), ('S', [b])] for a, b in zip(np.random.default_rng(1).integers(1, 60, n // 15), np.random.default_rng(2).random(n // 15))), [])))):
            print("   %-40s" % name, "  ".join("n=%d: %.4f" % (n, gram_min(F(n))[0]) for n in (40, 120, 400)), flush=True)
    if 'c' in part:
        for f in (.5, .3):
            print("(c) smallest eigenvalue, block of L points of %g+Z between two integer runs of length 300 (hypothesis only with K0=L):" % f)
            print("      ", "  ".join("L=%d: %.4f" % (L, gram_min(build([('R', 300), ('S', [f] * L), ('R', 300)]))[0]) for L in (1, 4, 16, 64, 256)), flush=True)
    if 'a' in part:
        print("(a) smallest ratios found")
        fam = (('integers', lambda n: build([('R', 2 * n + 1)])), ('one exception f=.5 in the middle', lambda n: build([('R', n), ('S', [.5]), ('R', n)])), ('one exception f=.5 at rank 8', lambda n: build([('R', 7), ('S', [.5]), ('R', 2 * n - 7)])),
               ('one exception f=.01 in the middle', lambda n: build([('R', n), ('S', [.01]), ('R', n)])), ('periodic: run 7, f=.5', lambda n: build([('R', 7), ('S', [.5])] * (n // 4))), ('dyadic runs, one exception f=.5 each', lambda n: build(sum(([('R', 2 ** i), ('S', [.5])] for i in range(1, int(np.log2(n)) + 1)), []))),
               ('two blocks, shift .5 (not covered)', lambda n: build([('R', n), ('S', [.5] * n)])))
        for name, F in fam:
            row = []
            for n in (8, 16, 32, 64):
                lam = F(n); g = gram_min(lam)[1]; row.append("N=%d: %.4f" % (len(lam), ratio_min(lam, extra=(g,), starts=2 if n < 64 else 1)[0]))
            print("   %-40s" % name, "  ".join(row), flush=True)
