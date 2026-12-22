# Curated by Paata Ivanisvili
# Audit 1: executes the proof of the lemma on forests of cells (replacement Lemma 6.5) step by step on grid
# forests and asserts every intermediate claim: existence of the exit indices, e_rho-e_{rho/2} > rho/2-1,
# monotonicity of n along paths, existence, distinctness and disjointness of the cells used in type (B), and
# both partial lower bounds.  Unit of length = largest step sqrt(2).  Evidence only, never part of a proof.
import math
import random
import sys

sys.dont_write_bytecode = True
src = open(__file__.replace('check_forest_steps.py', 'check_forest.py')).read().split('good = True')[0]
ns = {}
exec(src, ns)
random.seed(7)


def run(name, par, k):
    N = k * k
    n = [1] * N
    for v in ns['order_from'](par, N):
        if par[v] >= 0:
            n[par[v]] += n[v]
    h, cen = math.sqrt(2), (k - 1) / 2
    inn = [v for v in range(N) if math.hypot(v // k - cen, v % k - cen) < k / 8]
    S = sum(map(math.sqrt, n))
    NA = NB = 0
    lowA = lowB = 0.0
    j = 2
    while 2 ** j * h <= k / 8:
        r = 2 ** j
        cnt, sumA, big = 0, 0.0, []
        for v in inn:
            x0, y0 = divmod(v, k)
            path, w, e_half, e_full, i = [], v, None, None, 0
            while w >= 0:
                x, y = divmod(w, k)
                d = math.hypot(x - x0, y - y0) / h
                if e_half is None and d >= r / 2:
                    e_half = i - 1
                if d >= r:
                    e_full = i - 1
                    break
                path.append(w)
                w = par[w]
                i += 1
            assert e_full is not None and e_half is not None
            assert e_full - e_half > r / 2 - 1 - 1e-9 >= r / 4 - 1e-9
            nr = n[path[e_full]]
            assert all(n[path[t]] <= n[path[t + 1]] for t in range(e_full))
            if nr <= r * r:
                cnt += 1
                sumA += sum(1 / math.sqrt(n[path[t]]) for t in range(e_half + 1, e_full + 1))
            else:
                big.append((v, path[e_full]))
        if 2 * cnt >= len(inn):
            NA += 1
            lowA += sumA
        else:
            NB += 1
            T = []
            for v, q in big:
                x, y = divmod(v, k)
                if all(math.hypot(x - a // k, y - a % k) >= 4 * r * h for a, _ in T):
                    T.append((v, q))
            cells = set()
            for v, q in T:
                w = q
                for t in range(r + 1):
                    assert w >= 0 and n[w] > r * r and w not in cells
                    cells.add(w)
                    w = par[w]
            lowB += 2 ** (j - 1) * len(cells)
        j += 1
    assert S >= lowA - 1e-6 and S >= lowB - 1e-6
    print('%-15s k=%d  N_A=%d N_B=%d  sum sqrt(n)=%.0f  partial bounds %.0f, %.0f  ok' % (name, k, NA, NB, S, lowA, lowB))


for k in (128, 256, 512):
    run('lines', ns['lines'](k), k)
    run('dyadic', ns['diagonal_dyadic'](k), k)
    run('uniform forest', ns['wilson'](k), k)
print('ALL OK')
