"""Audit A: which generating sets are covered, by the sheet's existing items applied to subsets, or by the new theorems.

Criteria for a finite symmetric generating set S of Gamma_rho (torsion-free, so A = 1 in (4)(b)):
  (4)(a) on <T>, T a symmetric subset of S: dim H1(<T>; F2) >= 2 (with <T> infinite), then lift to S;
  (4)(b) with A = 1 on <T>: <T> not cyclic and some homomorphism f: <T> -> Z/2 has f = 1 on T (BKS Theorem 1.4 + coset lift);
  (5)(a)/(b) on <T> when <T> = M x|_{rho^d} Z has rank 2 and (R), i.e. is a tricosm or hexacosm group: the first two
         clauses (= Theorems 1/2 for n = 2) and the exponent-2 clauses (then lift; Borel-matchability restricts);
  Theorem 1 / Theorem 2 of constructor A applied to S, and to <T> of rank >= 4 satisfying (R) (then lift);
  Corollary 3: <S_odd> not cyclic.
Run:  nice -n 10 python3 coverage_audit.py > logs/coverage_audit.log
"""
import random
from itertools import product

import sympy

from gamma import Gamma, cyclotomic_companion, block_diag, rank_Q
from subgroups import Subgroup, coverage, sym_classes

rng = random.Random(4242)


def comp(m):
    return cyclotomic_companion(m)


def companion_of_poly(coeffs):
    # coeffs c_0..c_{d-1} of monic x^d + ... ; companion e_i -> e_{i+1}, e_d -> -sum c_i e_i
    d = len(coeffs)
    C = [[0] * d for _ in range(d)]
    for i in range(d - 1):
        C[i + 1][i] = 1
    for i in range(d):
        C[i][d - 1] = -coeffs[i]
    return C


def sym(G, gens):
    S = []
    for g in gens:
        S.append(g)
        S.append(G.inv(g))
    return S


def index_of(G, S):
    K = Subgroup(G, S)
    if K.d != 1 or K.rank() < G.n:
        return None if K.d == 0 else ('h-index %d, rank %d' % (K.d, K.rank()))
    return abs(sympy.Matrix(K.M).det())


def show(G, label, gens):
    S = sym(G, gens)
    res = coverage(G, S)
    idx = index_of(G, S)
    print('%-58s generates=%s (index %s)' % (label, res['generates'], idx))
    for key in ['existing', 'new_direct', 'new_sub']:
        for name, why in res[key]:
            print('      %-10s T=%-40s %s' % (key, name, why))
    if not (res['existing'] or res['new_direct'] or res['new_sub']):
        print('      covered by NOTHING (sheet (4)(a)/(4)(b)/(5)(a)-(b) on subsets, Theorems 1/2 on S or on subgroups,'
              ' Corollary 3)')
    return res


def e(i, n):
    return tuple(int(j == i) for j in range(n))


def main():
    print('== 1. Index cross-checks of constructor A, section 7.3 ({(e1 t^3), t^4} non-generation indices)')
    groups = {
        'hexacosm': comp(6), 'Phi10': comp(10), 'Phi12': comp(12), 'Phi14': comp(14), 'Phi18': comp(18),
        'comp(Phi3*Phi6)': companion_of_poly([1, 0, 1, 0]), 'Phi20': comp(20),
        'tricosm': comp(3), 'Phi5': comp(5), 'Phi7': comp(7), 'Phi9': comp(9), 'Phi15': comp(15), 'Phi24': comp(24)}
    expected = {'hexacosm': 3, 'Phi10': 5, 'Phi12': 9, 'Phi14': 7, 'Phi18': 3, 'comp(Phi3*Phi6)': 3, 'Phi20': 25}
    for name, rho in groups.items():
        G = Gamma(rho)
        n = G.n
        S = sym(G, [(e(0, n), 3), (tuple([0] * n), 4)])
        idx = index_of(G, S)
        exp = expected.get(name, 1)
        print('  %-16s index of <e1 t^3, t^4> = %s (constructor: %s) %s' % (name, idx, exp, 'OK' if idx == exp else 'MISMATCH'))

    print('== 2. Examples of the constructor and of the sheet')
    n2 = 2
    for nm, rho in [('tricosm', comp(3)), ('hexacosm', comp(6))]:
        G = Gamma(rho)
        z = tuple([0] * 2)
        show(G, nm + ' (N)(b) example {(e1t3),(t3),(t4)}', [(e(0, 2), 3), (z, 3), (z, 4)])
        show(G, nm + ' sheet (5)(d) example', [(e(0, 2), 3), (z, 4)] if nm == 'tricosm' else [(e(0, 2), 3), (e(0, 2), 2)])
        show(G, nm + ' S_e1 = {(e1t3),(e1t4)}', [(e(0, 2), 3), (e(0, 2), 4)])
    for nm, rho in [('Phi5', comp(5)), ('Phi12', comp(12)), ('Phi10', comp(10)), ('Phi7', comp(7))]:
        G = Gamma(rho)
        n = G.n
        show(G, nm + ' S_e1 = {(e1t3),(e1t4)}', [(e(0, n), 3), (e(0, n), 4)])
        show(G, nm + ' {(t3),(e1t4)}', [(tuple([0] * n), 3), (e(0, n), 4)])
    blocks = {'Phi3+Phi6': block_diag(comp(3), comp(6)), 'Phi3+Phi12': block_diag(comp(3), comp(12)),
              'Phi3+Phi3': block_diag(comp(3), comp(3))}
    for nm, rho in blocks.items():
        G = Gamma(rho)
        n = G.n
        z = tuple([0] * n)
        show(G, nm + ' 7.3(c) {(e1t3),(t4),(e3t4)}', [(e(0, n), 3), (z, 4), (e(2, n), 4)])
    rho = block_diag(comp(5), comp(3))
    G = Gamma(rho)
    show(G, 'Phi5+Phi3 {(e5t3),(e1t4)}', [(e(4, 6), 3), (e(0, 6), 4)])
    print('  -- candidates considered and rejected by this audit (all must be covered):')
    G = Gamma(blocks['Phi3+Phi6'])
    z4 = tuple([0] * 4)
    show(G, 'Phi3+Phi6 {(t4),(e1t5),(e3t6)}', [(z4, 4), (e(0, 4), 5), (e(2, 4), 6)])
    show(G, 'Phi3+Phi6 {(e1t3),(t4),(e3t2)}', [(e(0, 4), 3), (z4, 4), (e(2, 4), 2)])
    show(G, 'Phi3+Phi6 {(e1t3),(t4),(e3t8)}', [(e(0, 4), 3), (z4, 4), (e(2, 4), 8)])
    print('  -- replacement examples proposed by this audit (must be covered by nothing):')
    show(G, 'Phi3+Phi6 {(t5),(e3t6),(e1t8)}', [(z4, 5), (e(2, 4), 6), (e(0, 4), 8)])
    show(Gamma(blocks['Phi3+Phi3']), 'Phi3+Phi3 {(t5),(e3t6),(e1t8)}', [(z4, 5), (e(2, 4), 6), (e(0, 4), 8)])
    z6 = tuple([0] * 6)
    show(Gamma(blocks['Phi3+Phi12']), 'Phi3+Phi12 {(t4),(e4t5),((e2+e4)t6)}',
         [(z6, 4), (e(3, 6), 5), ((0, 1, 0, 1, 0, 0), 6)])
    print('  -- controls for the exponent-2 clauses (n = 2):')
    Gt, Gh = Gamma(comp(3)), Gamma(comp(6))
    show(Gt, 'tricosm {(e1t3),(e1t2)}  [expected: exponent-2 clause]', [(e(0, 2), 3), (e(0, 2), 2)])
    show(Gh, 'hexacosm {(t2),(e1t3),(e1t4)}  [expected: exponent-2 clause on S]',
         [((0, 0), 2), (e(0, 2), 3), (e(0, 2), 4)])
    show(Gh, 'hexacosm {(e1t3),(e1t2)} = sheet (5)(d)  [expected: nothing]', [(e(0, 2), 3), (e(0, 2), 2)])

    print('== 3. Lemma 4(b) cross-check on random generating sets (2-3 generators, |h| <= 6)')
    for nm, rho in [('tricosm', comp(3)), ('hexacosm', comp(6)), ('Phi5', comp(5)), ('Phi12', comp(12)),
                    ('Phi3+Phi6', block_diag(comp(3), comp(6)))]:
        G = Gamma(rho)
        n = G.n
        tested = agree = leftover = left_cov_exist = left_cov_sub = left_none = 0
        for _ in range(400):
            r = rng.choice([2, 3])
            gens = []
            for _ in range(r):
                v = tuple(rng.choice([0, 0, 0, 1, -1]) for _ in range(n))
                h = rng.randint(-6, 6)
                if not any(v) and h == 0:
                    h = 4
                gens.append((v, h))
            S = sym(G, gens)
            res = coverage(G, S)
            if not res['generates']:
                continue
            tested += 1
            has_trans = any(s[1] == 0 for s in S)
            has_pm1 = any(abs(s[1]) == 1 for s in S)
            Ko = Subgroup(G, [s for s in S if s[1] % 2])
            lemma4b = (not has_trans) and (not has_pm1) and Ko.is_cyclic()
            direct = bool(res['lemma4'])
            agree += (lemma4b == (not direct))
            if lemma4b:
                leftover += 1
                if res['existing']:
                    left_cov_exist += 1
                elif res['new_sub']:
                    left_cov_sub += 1
                else:
                    left_none += 1
        print('  %-10s generating sets tested %d; Lemma 4(b) agrees with direct check in %d; left over by Theorems 1, 2,'
              ' Cor 3: %d, of which covered by existing sheet items (4)(a)/(4)(b)/(5)(a)-(b) on a subset (or on S): %d,'
              ' by Theorem 1/2 on a subgroup of rank >= 4 only: %d, by nothing: %d'
              % (nm, tested, agree, leftover, left_cov_exist, left_cov_sub, left_none))

    print('== 4. Search: 6-element generating sets of the block sums covered by nothing')
    print('   (generators (v, h) with 2 <= h1 <= h2 <= h3, v in a fixed set of 10 vectors; levels by max h; the search')
    print('    finishes the first level max h = H at which uncovered sets occur, and reports all of them)')
    for nm, rho in blocks.items():
        G = Gamma(rho)
        n = G.n
        z = tuple([0] * n)

        def vsum(*idx, sgn=None):
            v = [0] * n
            for j, i in enumerate(idx):
                v[i] += 1 if not sgn else sgn[j]
            return tuple(v)
        vecs = [z, e(0, n), e(1, n), e(2, n), e(3, n), vsum(0, 2), vsum(1, 3), vsum(0, 3), vsum(1, 2),
                vsum(0, 2, sgn=[1, -1])]
        found = []
        seen = set()
        tested_gen = 0
        level_done = None
        for H in range(2, 11):
            if level_done is not None:
                break
            for h1 in range(2, H + 1):
                for h2 in range(h1, H + 1):
                    h3 = H
                    if h2 > h3:
                        continue
                    hs = (h1, h2, h3)
                    if all(x % 2 for x in hs):
                        continue  # all odd: (4)(b) on S
                    for v1, v2, v3 in product(vecs, repeat=3):
                        gens = [(v1, h1), (v2, h2), (v3, h3)]
                        key = tuple(sorted(gens))
                        if key in seen:
                            continue
                        seen.add(key)
                        S = sym(G, gens)
                        K = Subgroup(G, S)
                        if not (K.d == 1 and K.rank() == n and abs(sympy.Matrix(K.M).det()) == 1):
                            continue
                        tested_gen += 1
                        res = coverage(G, S)
                        if res['existing'] or res['new_direct'] or res['new_sub']:
                            continue
                        found.append((h1 + h2 + h3, gens))
            if found:
                level_done = H
        found.sort()
        hsets = sorted(set((g[0][1], g[1][1], g[2][1]) for _, g in found))
        print('  %s: generating sets tested %d; minimal max h with an uncovered set: %s; uncovered sets at that level: %d;'
              ' t-exponent triples: %s; first ones:' % (nm, tested_gen, level_done, len(found), hsets))
        for sm, gens in found[:10]:
            print('     ', gens)


if __name__ == '__main__':
    main()
