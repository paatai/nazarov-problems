"""H_1 of the ten closed flat 3-manifold groups from the presentations of J. H. Conway, J. P. Rossetti, "Describing the
platycosms", arXiv:math/0311476, Section 7 and Table 6 (hostile audit C).

Table 6 notation: "X <-> Y" means X, Y commute; "Z : X -> A, Y -> B" means Z^{-1} X Z = A, Z^{-1} Y Z = B (the direction of
conjugation does not affect the abelianisation); for c6, "X -> XY -> Y" means X -> XY and XY -> Y.
Run: python3 -B h1_platycosms.py
"""
import sys
sys.dont_write_bytecode = True
from h1_wallpaper import smith_invariants


def w(s):
    """'x Y z' style words: a letter in lower case is the inverse of the upper-case generator."""
    out = []
    for ch in s.replace(' ', ''):
        out.append((ch.upper(), 1 if ch.isupper() else -1))
    return out


def comm(a, b):
    return w(a + b + a.lower() + b.lower())


P = {
    'c1 (torocosm)': ('XYZ', [comm('X', 'Y'), comm('Y', 'Z'), comm('Z', 'X')]),
    'c2 (dicosm)': ('XYZ', [comm('X', 'Y'), w('zXZX'), w('zYZY')]),
    'c3 (tricosm)': ('XYZ', [comm('X', 'Y'), w('zXZy'), w('zYZXY')]),
    'c4 (tetracosm)': ('XYZ', [comm('X', 'Y'), w('zXZy'), w('zYZX')]),
    'c6 (hexacosm)': ('XYZ', [comm('X', 'Y'), w('zXZyx'), w('zXYZy')]),
    'c22 (didicosm)': ('XY', [w('xYYXYY'), w('yXXYXX')]),
    '+a1 (first amphicosm)': ('WXZ', [w('xZXZ'), w('wZWZ'), comm('X', 'W')]),
    '-a1 (second amphicosm)': ('WXZ', [w('xZXZ'), w('wZWZ'), comm('X', 'W') + w('z')]),
    '+a2 (first amphidicosm)': ('WXZ', [w('xZXZ'), w('wZWZ'), w('wXWX')]),
    '-a2 (second amphidicosm)': ('WXZ', [w('xZXZ'), w('wZWZ'), w('wXWzX')]),
}

EXPECTED = {  # constructor_C.md, Corollary C2.1(6)
    'c1 (torocosm)': ([], 3), 'c2 (dicosm)': ([2, 2], 1), 'c3 (tricosm)': ([3], 1), 'c4 (tetracosm)': ([2], 1),
    'c6 (hexacosm)': ([], 1), 'c22 (didicosm)': ([4, 4], 0), '+a1 (first amphicosm)': ([2], 2),
    '-a1 (second amphicosm)': ([], 2), '+a2 (first amphidicosm)': ([2, 2], 1), '-a2 (second amphidicosm)': ([4], 1),
}

if __name__ == '__main__':
    ok = True
    for name, (gens, rels) in P.items():
        rows = []
        for r in rels:
            v = [0] * len(gens)
            for g, e in r:
                v[gens.index(g)] += e
            rows.append(v)
        inv, free = smith_invariants(rows, len(gens))
        d = free + sum(1 for x in inv if x % 2 == 0)
        good = (inv, free) == EXPECTED[name]
        ok &= good
        print('%-26s H1 = %-16s dim_F2 = %d   %s' % (name, ' + '.join(['Z'] * free + ['Z/%d' % x for x in inv]) or '0', d,
                                                  'matches constructor_C' if good else 'MISMATCH'))
    print('ALL MATCH' if ok else 'MISMATCH FOUND')
