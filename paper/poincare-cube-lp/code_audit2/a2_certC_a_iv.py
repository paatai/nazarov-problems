"""Paper audit 2: independent re-certification of Theorem C(a).

Differences from r5_certify.py (arb ball arithmetic, symmetry reduction, tail formula):
  * mpmath interval arithmetic (iv), 30 digits;
  * all n+1 = 20002 levels are built and summed directly (no symmetry, no tail formula);
    terms with G_k = 0 are exactly 0 and terms with |F(k)| = 1 are exactly w_k for every p;
  * E f_* is computed exactly (Fraction) and must be 0;
  * the level formula is compared with brute force on small odd cubes for the same construction.
Also: the bound R_p(f_*) <= N+/D- on [1.11, 1.112] and the resulting kappa_p <= (N+/D-)^(1/p),
maximised over p in [1.11, 1.112] (x^(1/p) with x<1 is increasing in p, so the max is at p = 1.112).
"""
import itertools
import sys
from fractions import Fraction
from math import comb

from mpmath import iv, mp

iv.dps = 30
mp.dps = 40

D = 10 ** 6
n = 20001
m = (n - 1) // 2


def load_N(path):
    return [int(l.split()[0]) for l in open(path) if l.strip() and not l.startswith('#')]


def build_F(n, N):
    m = (n - 1) // 2
    F = [None] * (n + 1)
    for k in range(m + 1, n + 1):
        j = k - m
        F[k] = Fraction(N[j - 1], D) if j <= len(N) else Fraction(1)
    for k in range(m + 1):
        F[k] = -F[n - k]
    return F


def levels(n, F):
    out = []
    for k in range(n + 1):
        G = Fraction(0)
        if k >= 1:
            G += k * ((F[k] - F[k - 1]) / 2) ** 2
        if k <= n - 1:
            G += (n - k) * ((F[k] - F[k + 1]) / 2) ** 2
        out.append((Fraction(comb(n, k), 2 ** n), G, abs(F[k])))
    return out


def I(q):
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def prepare(lv):
    """split the full level list once: nontrivial gradient terms, nontrivial |f| terms, and the exact
    total weight of the levels with |F| = 1 (whose contribution w*1^p = w is exact for every p)."""
    terms_N = [(I(w), I(G)) for w, G, h in lv if G != 0]
    terms_D = [(I(w), I(h)) for w, G, h in lv if h != 0 and h != 1]
    one_weight = sum((w for w, G, h in lv if h == 1), Fraction(0))
    return terms_N, terms_D, I(one_weight)


def enclose(prep, a, b):
    """N+ >= sup_{p in [a,b]} E|grad f|^p,  D- <= inf_{p in [a,b]} E|f|^p (E f = 0 exactly)."""
    terms_N, terms_D, one = prep
    A, B = I(a), I(b)
    Nup = iv.mpf(0)
    Dlo = iv.mpf(0)
    for W, g in terms_N:
        t1, t2 = W * g ** (A / 2), W * g ** (B / 2)
        Nup += iv.mpf([max(t1.b, t2.b)] * 2)
    for W, x in terms_D:
        t1, t2 = W * x ** A, W * x ** B
        Dlo += iv.mpf([min(t1.a, t2.a)] * 2)
    Dlo += one
    return Nup.b, Dlo.a


def brute_force_level_check():
    """level formula vs brute force on odd cubes n=5,7,9 with the same odd construction (random rationals)."""
    import random
    rng = random.Random(7)
    ok = True
    for nn in (5, 7, 9):
        mm = (nn - 1) // 2
        K = mm - 1
        NN = sorted(rng.randint(1, D) for _ in range(K))
        F = [None] * (nn + 1)
        for k in range(mm + 1, nn + 1):
            j = k - mm
            F[k] = Fraction(NN[j - 1], D) if j <= K else Fraction(1)
        for k in range(mm + 1):
            F[k] = -F[nn - k]
        lv = levels(nn, F)
        for x in itertools.product([1, -1], repeat=nn):
            k = x.count(1)
            g2 = Fraction(0)
            for j in range(nn):
                y = list(x); y[j] = -y[j]
                g2 += ((F[k] - F[y.count(1)]) / 2) ** 2
            ok &= (g2 == lv[k][1])
        mean = sum(F[x.count(1)] for x in itertools.product([1, -1], repeat=nn))
        ok &= (mean == 0)
    return ok


if __name__ == '__main__':
    path = sys.argv[1]
    N = load_N(path)
    assert len(N) == 114 and N == sorted(N) and N[0] == 38170 and N[-1] == 999986 and N[-1] < D
    F = build_F(n, N)
    mean = sum(comb(n, k) * F[k] for k in range(n + 1))
    print('E f_* (exact) = ', mean, ' (must be 0)')
    lv = levels(n, F)
    prep = prepare(lv)
    nzG = [k for k, (w, G, h) in enumerate(lv) if G != 0]
    print('levels with G_k != 0:', min(nzG), '..', max(nzG), ' count', len(nzG),
          ' (paper: G_k = 0 for k >= m+116, mirrored)', ' m+115 =', m + 115, ' n-(m+115) =', n - (m + 115))
    print('levels with |F| != 1:', [k for k, (w, G, h) in enumerate(lv) if h != 1][0], '..',
          [k for k, (w, G, h) in enumerate(lv) if h != 1][-1])
    print('brute-force level formula on odd n = 5, 7, 9 (same construction):', brute_force_level_check())

    ivs = [(Fraction(1) + Fraction(i - 1, 500), Fraction(1) + Fraction(i, 500)) for i in range(1, 57)]
    ivs.append((Fraction(1112, 1000), Fraction(5561, 5000)))
    worst = None
    allok = True
    for a, b in ivs:
        Nup, Dlo = enclose(prep, a, b)
        ok = Nup < Dlo
        allok &= ok
        gap = Dlo - Nup
        if worst is None or gap < worst[0]:
            worst = (gap, a, b, Nup, Dlo)
    print(f'57 intervals [1+(i-1)/500, 1+i/500] (i<=56) and [1.112, 1.1122]: all certified = {allok}')
    gap, a, b, Nup, Dlo = worst
    print(f'smallest gap D- - N+ = {iv.nstr(gap, 16)} on [{a}, {b}]  (paper: 0.0022515930981733 on [1.110, 1.112])')
    print(f'   there N+ <= {iv.nstr(Nup, 16)}, D- >= {iv.nstr(Dlo, 16)}')

    a, b = Fraction(111, 100), Fraction(1112, 1000)
    Nup, Dlo = enclose(prep, a, b)
    R = (iv.mpf(Nup) / iv.mpf(Dlo))
    print(f'[1.11, 1.112]: R_p(f_*) <= {iv.nstr(R.b, 12)}  (paper: <= 0.997375)')
    kap = R ** (iv.mpf(1) / I(b))
    print(f'   kappa_p <= max_p R^(1/p) = R^(1/1.112) <= {iv.nstr(kap.b, 12)}  (paper: 0.99764)')
    kap_a = R ** (iv.mpf(1) / I(a))
    print(f'   (at the other end, R^(1/1.11) = {iv.nstr(kap_a.b, 12)})')

    for a, b in [(Fraction(1112, 1000), Fraction(5561, 5000)), (Fraction(5561, 5000), Fraction(5561, 5000))]:
        Nup, Dlo = enclose(prep, a, b)
        R = iv.mpf(Nup) / iv.mpf(Dlo)
        kap = R ** (iv.mpf(1) / I(b))
        print(f'[{float(a)}, {float(b)}]: R_p(f_*) <= {iv.nstr(R.b, 12)}, kappa_p <= {iv.nstr(kap.b, 12)}')

    print('point values of kappa bound (N+/D-)^(1/p) with a=b=p, f_* vs Table 2:')
    for ps in ['1', '1.02', '1.04', '1.05', '1.06', '1.08', '1.1', '1.104', '1.107', '1.109', '1.11', '1.111', '1.1122']:
        p = Fraction(ps)
        Nup, Dlo = enclose(prep, p, p)
        R = iv.mpf(Nup) / iv.mpf(Dlo)
        kap = R ** (iv.mpf(1) / I(p))
        print(f'   p={ps}: R_p(f_*) <= {iv.nstr(R.b, 10)}, kappa_p <= {iv.nstr(kap.b, 10)}')
