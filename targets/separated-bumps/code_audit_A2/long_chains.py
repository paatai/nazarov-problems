# Curated by Paata Ivanisvili
# Theorem A on long chains Q_0 > Q_1 > ... > Q_n, |Q_k| = 2^-k, with one or two heights of u: the worst v is known exactly (greedy LP).
# Prints int(sum u_Q 1_Q)^p v / ((1+I(T)) K_1 u(R)), I(T) = int_1^T, T = max u/lambda_Q; must stay bounded as n grows.
import sys, numpy as np
sys.setrecursionlimit(20000)
from trees import *; from testing_bounds import growth, integral, lux
def chain(n, H1, H2, split, th):
    """mass th of height H1 leaves the chain at generation split, mass 1-th of height H2 sits in the last cube"""
    top = None; prev = None
    for k in range(n + 1):
        q = Node(); q.vol = 2.0 ** -k; q.kids = []; q.parent = prev; q.depth = n - k; q.x = None; q.atoms = []
        rem = q.vol - (2.0 ** -(k + 1) if k < n else 0.0)
        if k == split and th > 0: a = min(rem / 2, th / H1); q.atoms.append((a, th / a)); rem -= a
        if k == n: a = min(rem, (1 - th) / H2); q.atoms.append((a, (1 - th) / a)); rem -= a
        if rem > 0: q.atoms.append((rem, 0.0))
        if prev is None: top = q
        else: prev.kids.append(q)
        prev = q
    while prev is not None:
        prev.mass = sum(a * b for a, b in prev.atoms) + sum(c.mass for c in prev.kids); prev.uQ = prev.mass / prev.vol; prev = prev.parent
    return top
if __name__ == "__main__":
    for p in (2.0, 1.4, 3.0):
        for kind in ("loglog", "power", "stairs", "bigsteps"):
            Phi = growth(kind); out = []
            for n in (12, 25, 50, 100, 200, 400):
                if p * n > 850: continue
                best = 0
                for e1, e2, sp, th in ((1, 1, 0, 0.0), (1, 2, n // 2, 0.5), (n // 2, 5, n // 2, 0.5), (9 - n // 3, 1, n // 3, 0.9), (0, 20, 2 * n // 3, 0.1)):
                    R = chain(n, 2.0 ** (n + e1), 2.0 ** (n + e2), sp, th); c = {}; x1 = 0.0
                    for q in nodes(R):
                        st = steps(q); lam = lux(st, q.vol, Phi); c[q] = lam ** (-(p - 1)); x1 = max(x1, np.log2(max(h for _, h in st) / lam))
                    best = max(best, best_v(R, c, p)[0] / R.mass / (1 + integral(Phi, p, x1)))
                out.append("n=%d %.2f" % (n, best))
            print("p=%.1f %-9s: %s" % (p, kind, ", ".join(out)), flush=True)
    import math
    for p in (2.0, 1.4, 3.0):                       # Theorems B and C on the chain with one height: C_alpha and D_psi are the right constants
        for a in (0.2, 1.0):
            al = lambda t: (1 + math.log(t)) ** (1 + a); ps = lambda t: (1 + abs(math.log(t))) ** (1 + a); B = []; C = []
            for n in (12, 50, 200):
                R = chain(n, 1.0, 2.0 ** (n + 1), 0, 0.0); c = {}; d = {}
                for q in nodes(R):
                    r = 1 + math.log(2.0 ** (n + 1) / q.uQ); c[q] = 1 / (q.uQ ** (p - 1) * r * al(r)); w = q.uQ * 2.0 ** (-n / 2); d[q] = 1 / (q.uQ ** (p - 1) * ps(w))
                B.append("n=%d %.2f" % (n, best_v(R, c, p)[0] / R.mass / (1 + 1 / a))); C.append("n=%d %.2f" % (n, best_v(R, d, p)[0] / R.mass / (1 + 2 / a)))
            print("p=%.1f a=%.1f  Theorem B: %s;  Theorem C: %s" % (p, a, ", ".join(B), ", ".join(C)), flush=True)
