# Curated by Paata Ivanisvili
# Discrete analogue of Theorem C(i): N = finite measure on n generic points of S^{d-1} with random weights.
# With counting measure the Jacobians are 1, so the chain-rule part of the proof says
#   H(a_1) - H(X_1) = sum_{m=0}^{d-3} E I_1(N_{T_m}).
# This tests the bookkeeping (quotients, exchangeability, iteration) for non-constant weights in d = 3,4,5.
import itertools
from collections import defaultdict
import numpy as np

rng = np.random.default_rng(2)


def H(p):
    p = np.array([v for v in p.values() if v > 0])
    return float(-(p * np.log(p)).sum())


def marg(P, key):
    out = defaultdict(float)
    for t, v in P.items():
        out[key(t)] += v
    return out


for d, n in ((3, 9), (4, 8), (5, 7)):
    X = rng.normal(size=(n, d))
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    w = np.exp(1.5 * rng.normal(size=n))
    P = {}
    for t in itertools.permutations(range(n), d):
        P[t] = abs(np.linalg.det(X[list(t)])) * np.prod(w[list(t)])
    Z = sum(P.values())
    P = {t: v / Z for t, v in P.items()}
    left = H(marg(P, lambda t: frozenset(t[1:]))) - H(marg(P, lambda t: t[0]))
    right = []
    for m in range(d - 2):
        cond = lambda t, m=m: (t[0], t[d - m:])                 # X_1 and T_m (X_1' in the quotient)
        line = lambda t: frozenset(t[:2])                      # X_1 v X_2 (given X_1, T_m)
        hyp = lambda t: frozenset(t[1:])                       # a_1
        I = (H(marg(P, lambda t: (cond(t), line(t)))) + H(marg(P, lambda t: (cond(t), hyp(t))))
             - H(marg(P, lambda t: (cond(t), line(t), hyp(t)))) - H(marg(P, cond)))
        right.append(I)
    print(d, n, "H(a1)-H(X1) = %.12f" % left, " sum of informations = %.12f" % sum(right), ["%.5f" % r for r in right])
