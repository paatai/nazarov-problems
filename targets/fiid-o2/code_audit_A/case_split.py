"""Corollary Z's case split, checked on generating sets of both groups (auditor's code, exact integer arithmetic).

For every finite symmetric generating set S in the sample:
 1. Lemma 6.1 (cited): S is covered by none of Theorem B, Theorem B'' and Corollary C' iff (ii) and (iii) and (iv).
 2. Sets satisfying (ii)-(iv) (the class of (5)(d)) are routed exactly as in the proofs:
    tricosm  -> Corollary B4 (T1: odd a, 3 does not divide h(a): Theorem B'''(i) needs an even b in S with ab != ba;
                T2: all odd elements have 3 | h, one has w_a != 0: Theorem K needs c in S, h(c) = 2m, 3 not | m,
                with ac != ca) or Corollary B5 (all odd elements central: B'''(iv) needs [Gamma : <a, S_even>] finite,
                and the proof's bound [Gamma : <a, S_even>] <= |h(a)|/3);
    hexacosm -> Corollary O1 (A: c in S with h(c) = +-2 mod 6 and an odd a in S with ac != ca, Theorem K; or
                B: an odd a = (u,q) in S and U with (U,0)^-1 a (U,0) = t^q, checked by group multiplication, and
                b in S non-central with h(b) in 6Z - {0}, with phi(b) = b and phi(S) a generating set containing
                t^{+-q}, Theorem O).
    Every intermediate claim of the proofs of B4 (T1) is also checked (<S_odd> infinite cyclic, all odd elements
    commute with a).  A set of (ii)-(iv) with no route is reported as UNCOVERED.
 3. Sets failing (iv) (Corollary C') and covered by neither Theorem B nor Theorem B'': we record whether any of the
    Borel results quoted in constructor_A applies (Corollary H2/F: t-exponent +-2; Theorem K; Corollary K4: t-exponent
    +-4; tricosm Theorem B'''(i)-(iv); hexacosm Theorem O after conjugation).  Those with none are "C'-only": for them
    only an FIID perfect matching is proved (Corollary C' is FIID only).  This is the content of fix F1.
Negative control: the same router applied to NON-generating sets that satisfy (ii), (iii) and "(iv)"; it must fail
for some of them (the proofs use generation).

Usage: python3 case_split.py [nrandom]
"""

import random
import sys
from itertools import combinations

from gamma import Gamma

NRANDOM = int(sys.argv[1]) if len(sys.argv) > 1 else 4000


def h(g):
    return g[2]


def is_translation(g):
    return g[2] == 0 and (g[0], g[1]) != (0, 0)


def solve_U(G, a):
    """U with (U,0)^-1 a (U,0) = t^{h(a)}, or None.  Uses (U,0)^-1 (u,q) (U,0) = (u - (I - rho^q) U, q)."""
    u = (a[0], a[1])
    q = a[2]
    R = G.pw[q % G.o]
    M = ((1 - R[0][0], -R[0][1]), (-R[1][0], 1 - R[1][1]))
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if det == 0:
        return None
    x = M[1][1] * u[0] - M[0][1] * u[1]
    y = -M[1][0] * u[0] + M[0][0] * u[1]
    if x % det or y % det:
        return None
    U = (x // det, y // det, 0)
    conj = G.mul(G.mul(G.inv(U), a), U)
    if conj != (0, 0, q):
        return None
    return U


def route_dclass(G, S):
    """Route a set satisfying (ii)-(iv) as in Corollaries B4/B5 (tri) and O1 (hex).  Returns (label, ok, detail)."""
    odd = [s for s in S if h(s) % 2]
    even = [s for s in S if h(s) % 2 == 0]
    if G.name == 'tri':
        t1 = [a for a in odd if h(a) % 3]
        if t1:
            a = t1[0]
            # proof of B4 (T1): <S_odd> infinite cyclic, all odd elements commute with a
            d, L, _ = G.subgroup(odd)
            cyc = (len(L) == 0)
            comm = all(G.commute(a, x) for x in odd)
            bs = [b for b in even if not G.commute(a, b)]
            return 'B4-T1 (B3(i))', bool(bs) and cyc and comm, (a, bs[:1], cyc, comm)
        t2 = [a for a in odd if (a[0], a[1]) != (0, 0)]
        if t2:
            a = t2[0]
            cs = [c for c in S if h(c) % 2 == 0 and h(c) != 0 and (h(c) // 2) % 3 and not G.commute(a, c)]
            return 'B4-T2 (K)', bool(cs), (a, cs[:1])
        # B5: all odd elements central
        assert all(G.is_central(a) for a in odd)
        a = odd[0]
        idx = G.index([a] + even)
        bound = abs(h(a)) // 3
        return 'B5 (B3(iv))', idx is not None and idx <= bound, (a, idx, bound)
    # hexacosm, Corollary O1
    for c in S:
        if h(c) % 6 in (2, 4):
            for a in odd:
                if not G.commute(a, c):
                    return 'O1-A (K)', True, (c, a)
    # (A) fails.  Step 1 of the proof: if every odd element has t-exponent in 3Z, then every odd a has u in 2Z^2
    # (so U exists for every odd a); and phi(c) = t^{h(c)} for every c in E2.
    E2 = [c for c in S if h(c) % 6 in (2, 4)]
    step1 = True
    if all(h(a) % 3 == 0 for a in odd):
        step1 = bool(E2) and all(solve_U(G, a) is not None for a in odd)
    for a in odd:
        U = solve_U(G, a)
        if U is None:
            continue
        phi = lambda g: G.mul(G.mul(G.inv(U), g), U)
        if any(phi(c) != (0, 0, h(c)) for c in E2):
            step1 = False
        bs = [b for b in S if h(b) != 0 and h(b) % 6 == 0 and not G.is_central(b)]
        if not bs:
            continue
        b = bs[0]
        phiS = [phi(s) for s in S]
        ok = (step1 and phi(b) == b and (0, 0, abs(h(a))) in phiS and G.generates(phiS)
              and b[2] % 6 == 0 and b[2] != 0 and (b[0], b[1]) != (0, 0))
        return 'O1-B (O)', ok, (a, U, b)
    return 'none', False, None


def borel_results(G, S):
    """Which Borel results of constructor_D / constructor_A apply to S (any S, not only class (d))."""
    odd = [s for s in S if h(s) % 2]
    even = [s for s in S if h(s) % 2 == 0]
    res = []
    if any(is_translation(s) for s in S):
        res.append('B')
    for a in S:
        if abs(h(a)) == 1 and any(not G.in_subgroup(b, [a]) for b in even):
            res.append("B''")
            break
    if any(abs(h(s)) == 2 for s in S):
        res.append('H2/F')
    if any(abs(h(s)) == 4 for s in S):
        res.append('K4')
    for c in even:
        if h(c) != 0 and (h(c) // 2) % 3 and any(not G.commute(a, c) for a in odd):
            res.append('K')
            break
    if G.name == 'tri':
        for a in odd:
            if h(a) % 3 and any(not G.commute(a, b) for b in even):
                res.append('B3(i)')
                break
        for a in odd:
            if G.is_central(a):
                if any((b[0], b[1]) != (0, 0) and h(b) % 3 == 0 for b in even):
                    res.append('B3(ii)')
                    break
        for a in odd:
            if G.is_central(a) and G.index([a] + even) is not None:
                res.append('B3(iv)')
                break
    else:
        for a in odd:
            U = solve_U(G, a)
            if U is not None and any(h(b) != 0 and h(b) % 6 == 0 and not G.is_central(b) for b in S):
                res.append('O')
                break
    return res


def classify(G, S):
    odd = [s for s in S if h(s) % 2]
    even = [s for s in S if h(s) % 2 == 0]
    covB = any(is_translation(s) for s in S) and bool(odd)
    covB2 = any(abs(h(a)) == 1 and any(not G.in_subgroup(b, [a]) for b in even) for a in S)
    covC = G.index(odd) is not None
    ii = not any(is_translation(s) for s in S)
    iii = all(abs(h(s)) >= 3 for s in odd)
    iv = not covC
    lemma61_ok = ((not (covB or covB2 or covC)) == (ii and iii and iv))
    return covB, covB2, covC, ii, iii, iv, lemma61_ok


def sym(G, gens):
    out = set()
    for g in gens:
        out.add(g)
        out.add(G.inv(g))
    out.discard((0, 0, 0))
    return sorted(out)


def run(G, sets, label, stats, examples):
    for gens in sets:
        S = sym(G, gens)
        if not S or not G.generates(S):
            stats['nongen'] = stats.get('nongen', 0) + 1
            continue
        stats['gen'] = stats.get('gen', 0) + 1
        covB, covB2, covC, ii, iii, iv, ok61 = classify(G, S)
        if not ok61:
            stats['LEMMA61_FAIL'] = stats.get('LEMMA61_FAIL', 0) + 1
        if ii and iii and iv:
            lab, good, det = route_dclass(G, S)
            key = 'd-class ' + lab + (' ok' if good else ' FAILED')
            stats[key] = stats.get(key, 0) + 1
            if not good:
                stats['UNCOVERED'] = stats.get('UNCOVERED', 0) + 1
                examples.setdefault('uncovered', []).append(S)
            # (d)-class sets must also be caught by borel_results (consistency)
            if not borel_results(G, S):
                stats['BOREL_LIST_INCONSISTENT'] = stats.get('BOREL_LIST_INCONSISTENT', 0) + 1
        elif covB or covB2:
            stats['B or B2'] = stats.get('B or B2', 0) + 1
        else:
            assert covC
            br = borel_results(G, S)
            if br:
                stats["C' + Borel result"] = stats.get("C' + Borel result", 0) + 1
            else:
                stats["C'-only (FIID only)"] = stats.get("C'-only (FIID only)", 0) + 1
                if len(examples.setdefault('conly', [])) < 3:
                    examples['conly'].append(S)


def negative_control(G, rnd, n):
    """Non-generating sets with (ii), (iii) and <S_odd> of infinite index: the router must fail for some."""
    fails = tried = 0
    for _ in range(n):
        k = rnd.randint(1, 3)
        gens = []
        for _ in range(k):
            gens.append((rnd.randint(-1, 1), rnd.randint(-1, 1), rnd.choice([3, 2, -2, 6, 9, 4, 12])))
        S = sym(G, gens)
        if not S or G.generates(S):
            continue
        odd = [s for s in S if h(s) % 2]
        if not odd or any(is_translation(s) for s in S) or any(abs(h(s)) < 3 for s in odd):
            continue
        if G.index(odd) is not None:
            continue
        tried += 1
        lab, good, _ = route_dclass(G, S)
        if not good:
            fails += 1
    return tried, fails


def main():
    rnd = random.Random(20261221)
    total_bad = 0
    for name in ('tri', 'hex'):
        G = Gamma(name)
        stats, examples = {}, {}
        box = [(x, y, n) for x in (-1, 0, 1) for y in (-1, 0, 1) for n in range(-7, 8) if (x, y, n) != (0, 0, 0)]
        reps = sorted({min(g, G.inv(g)) for g in box})
        ex2 = list(combinations(reps, 2))
        ex3 = list(combinations(reps, 3))
        run(G, ex2, 'exhaustive-2', stats, examples)
        run(G, ex3, 'exhaustive-3', stats, examples)
        rsets = []
        for _ in range(NRANDOM):
            k = rnd.randint(2, 4)
            rsets.append([(rnd.randint(-3, 3), rnd.randint(-3, 3), rnd.randint(-18, 18)) for _ in range(k)])
        run(G, rsets, 'random', stats, examples)
        # targeted class-(d) samples: no translation, odd elements of |h| >= 3, few odd generators
        tsets = []
        for _ in range(NRANDOM):
            a = (rnd.randint(-2, 2), rnd.randint(-2, 2), rnd.choice([3, 5, 7, 9, 15, -3, -5]))
            evs = [(rnd.randint(-2, 2), rnd.randint(-2, 2), rnd.choice([2, 4, 6, 8, 10, 12, -2, -4, -6, 14, 18]))
                   for _ in range(rnd.randint(1, 3))]
            tsets.append([a] + evs)
        run(G, tsets, 'targeted', stats, examples)
        print('==', name, f'(exhaustive: {len(reps)} classes g^+-1 in the box |x|,|y|<=1, |n|<=7; pairs and triples;'
              f' plus {NRANDOM} random and {NRANDOM} targeted sets)')
        for k in sorted(stats):
            print(f'  {k}: {stats[k]}')
        for S in examples.get('conly', []):
            print("  example C'-only set:", S)
        for S in examples.get('uncovered', [])[:5]:
            print('  UNCOVERED example:', S)
        bad = stats.get('UNCOVERED', 0) + stats.get('LEMMA61_FAIL', 0) + stats.get('BOREL_LIST_INCONSISTENT', 0)
        total_bad += bad
        tried, fails = negative_control(G, rnd, 4000)
        print(f'  negative control (non-generating sets with (ii), (iii), (iv)): router failed on {fails} of {tried}'
              ' (must be > 0)')
        if fails == 0:
            total_bad += 1
    # the explicit example of F1
    for name in ('tri', 'hex'):
        G = Gamma(name)
        S = sym(G, [(0, 0, 1), (1, 0, 1)])
        print(f'== {name}: S = {{t^+-1, (e1 t)^+-1}} generates: {G.generates(S)}; '
              f'covered by B/B\'\'/C\': {classify(G, S)[:3]}; Borel results applicable: {borel_results(G, S)}')
    print('TOTAL bad =', total_bad)


if __name__ == '__main__':
    main()
