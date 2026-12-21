"""Enumerate small generating sets of the 17 wallpaper groups and decide which Cayley graphs are
covered by known results and by the criteria of constructor_C.md.

A generating set is S = T0 u T0^{-1} with |T0| <= 3 (one element per pair {g, g^{-1}}), elements
taken from a window (integer part of the translation in [-R, R]^2). For every nonempty U in T0 the
subgroup K = <U> is computed exactly (wallpaper.Subgroup). Criteria (T = U u U^{-1}):

  E    S contains an element of finite even order (cosets of <s> are even cycles or edges).
  BKS  K infinite, Cay(K,T) bipartite, K not of the form Z x| Delta with |Delta| odd
       (Bowen-Kun-Sabok Thm 1.4) + J1 (constructor_A Prop. 1).  This subsumes C1 and C2 of
       constructor_C (which are statements about the group, not about one S).
  WEI  K abelian, of free rank 2, or of free rank 1 with an element of order 2 (Weilacher Thm 2) + J1.
  B31  U contains rotations r, r' of order 3 with different centres (constructor_B Thm 3.1) + J1.
  BP3  K has a rank-2 lattice and point group C_3, i.e. K is isomorphic to p3 (constructor_B
       Cor. 6.5) + J1.
  C4   (new) K one-ended, A = <r> for a rotation r of order 3 with r^{+-1} in T, and a homomorphism
       phi: K -> Z/2 with phi(A) = 0 and phi(T minus A) = 1 (odd-clique contraction + BKS Cor. 1.2) + J1.

"known" = E or BKS or WEI or B31 or BP3. "C4-only" = covered by C4 but not by "known".
The script prints counts and the types of the C4-only and of the uncovered generating sets.
"""

import sys
from collections import Counter, defaultdict
from itertools import combinations

import wallpaper as W


def rep_key(g):
    return (g[0], g[1])


def reps_up_to_inverse(elems):
    seen = set()
    out = []
    for g in elems:
        k = rep_key(g)
        ki = rep_key(W.inv(g))
        if k in seen or ki in seen:
            continue
        seen.add(k)
        out.append(g)
    return out


class Analyzer:
    def __init__(self, name):
        self.name = name
        self.cache = {}

    def sub(self, U):
        key = frozenset(U)
        if key not in self.cache:
            self.cache[key] = W.Subgroup(list(U))
        return self.cache[key]

    def bipartite(self, U):
        """Cay(<U>, U u U^{-1}) is bipartite iff no generator lies in the subgroup of even words."""
        T = sym(U)
        E = self.sub(tuple(sorted(set(W.mul(a, b) for a in T for b in T))))
        return not E.contains(U[0])

    def crit_BKS(self, U):
        K = self.sub(U)
        if K.rank() == 0:
            return False
        if not self.bipartite(U):
            return False
        if K.rank() == 1 and not K.has_involution():
            return False
        return True

    def crit_WEI(self, U):
        K = self.sub(U)
        if not K.is_abelian():
            return False
        if K.rank() == 2:
            return True
        return K.rank() == 1 and K.has_involution()

    def crit_B31(self, U):
        rots = [g for g in U if W.kind(g) == 'rot3']
        for a, b in combinations(rots, 2):
            if b != W.inv(a) and b != a:
                return True
        return False

    def crit_BP3(self, U):
        K = self.sub(U)
        if K.rank() != 2 or len(K.P) != 3:
            return False
        return all(W.det(M) == 1 for M in K.P)

    def crit_C4(self, U):
        K = self.sub(U)
        if K.rank() != 2:
            return False
        T = sym(U)
        for r in U:
            if W.kind(r) != 'rot3':
                continue
            A = [W.IDENT, r, W.inv(r)]
            rest = [t for t in T if t not in A]
            if not rest:
                continue
            gens = [r]
            for t in rest:
                for a in A:
                    gens.append(W.mul(W.mul(t, a), W.inv(t)))
                for t2 in rest:
                    gens.append(W.mul(t, t2))
            Kp = self.sub(tuple(sorted(set(gens))))
            if not any(Kp.contains(t) for t in rest):
                return True
        return False

    def classify(self, T0):
        res = {}
        res['E'] = any(W.order(g) > 0 and W.order(g) % 2 == 0 for g in T0)
        flags = Counter()
        for k in range(1, len(T0) + 1):
            for U in combinations(T0, k):
                U = tuple(sorted(U))
                if self.crit_BKS(U):
                    flags['BKS'] += 1
                if self.crit_WEI(U):
                    flags['WEI'] += 1
                if self.crit_B31(U):
                    flags['B31'] += 1
                if self.crit_BP3(U):
                    flags['BP3'] += 1
                if self.crit_C4(U):
                    flags['C4'] += 1
        for key in ('BKS', 'WEI', 'B31', 'BP3', 'C4'):
            res[key] = flags[key] > 0
        res['known'] = res['E'] or res['BKS'] or res['WEI'] or res['B31'] or res['BP3']
        return res


def sym(U):
    out = []
    for g in U:
        for h in (g, W.inv(g)):
            if h not in out:
                out.append(h)
    return out


def type_of(T0):
    return tuple(sorted(W.kind(g) for g in T0))


def run(name, R, maxsize=3, verbose=True):
    elems = W.elements(name, R)
    reps = reps_up_to_inverse(elems)
    reps.sort()
    an = Analyzer(name)
    stats = Counter()
    c4_types = Counter()
    unc_types = Counter()
    examples = defaultdict(list)
    for k in range(1, maxsize + 1):
        for T0 in combinations(reps, k):
            if not W.generates(name, list(T0)):
                continue
            stats['gensets'] += 1
            res = an.classify(T0)
            if res['E']:
                stats['E'] += 1
            if res['known']:
                stats['known'] += 1
            elif res['C4']:
                stats['C4-only'] += 1
                c4_types[type_of(T0)] += 1
                if len(examples[('C4', type_of(T0))]) < 2:
                    examples[('C4', type_of(T0))].append(T0)
            else:
                stats['uncovered'] += 1
                unc_types[type_of(T0)] += 1
                if len(examples[('U', type_of(T0))]) < 3:
                    examples[('U', type_of(T0))].append(T0)
    if verbose:
        print('%-5s R=%d  %s' % (name, R, dict(stats)))
        for t, c in sorted(c4_types.items()):
            print('      C4-only type %s: %d   e.g. %s' % (t, c, examples[('C4', t)][0]))
        for t, c in sorted(unc_types.items()):
            print('      UNCOVERED type %s: %d   e.g. %s' % (t, c, examples[('U', t)]))
    return stats, c4_types, unc_types


if __name__ == '__main__':
    names = sys.argv[1:] or list(W.GROUPS)
    R = 1
    total = Counter()
    for name in names:
        s, _, _ = run(name, R)
        total.update(s)
    print('TOTAL', dict(total))
