"""Hostile audit D, item 11: two-generator sets S = {a^{+-1}, b^{+-1}} in the class of Lemma 6.1 that are covered by
neither Corollary D''' nor Corollary F (so |S| = 4 open examples exist; §8 calls the Theorem D example "the smallest").

Class of Lemma 6.1 for S = {a^{+-1}, b^{+-1}}, a odd, b even: b not a translation, |h(a)| >= 3, <a> of infinite index
(automatic, <a> is infinite cyclic in a group of Hirsch length 3). D''' needs t^{+-2} in S. Corollary F needs (tricosm)
an element of t-exponent +-2, (hexacosm) an element (w, 2) with w in (I + rho)Z^2, i.e. w_x + w_y = 0 mod 3.
Generation is certified exactly: the words of length <= 8 with t-exponent 0 give translations spanning Z^2, and the
t-exponents have gcd 1.
Run: python3 small_open_sets.py
"""
from math import gcd

from gamma_group import Group


def generates(G, S, radius=8):
    seen = G.words(S, radius)
    trans = [(g[0], g[1]) for g in seen if g[2] == 0 and (g[0], g[1]) != (0, 0)]
    hs = 0
    for g in S:
        hs = gcd(hs, abs(g[2]))
    if hs != 1:
        return False
    idx = 0
    for i in range(len(trans)):
        for j in range(i + 1, min(len(trans), i + 60)):
            idx = gcd(idx, abs(trans[i][0] * trans[j][1] - trans[i][1] * trans[j][0]))
            if idx == 1:
                return True
    return False


def covered_F(name, G, b):
    if abs(b[2]) != 2:
        return False
    if name == 'tri':
        return True
    bb = b if b[2] == 2 else G.inv(b)
    return (bb[0] + bb[1]) % 3 == 0


for name in ('tri', 'hex'):
    G = Group(name)
    found = []
    for ha in (3, -3, 5):
        for wa in [(0, 0), (1, 0), (0, 1), (1, 1), (-1, 0)]:
            for hb in (2, 4, -4, 6):
                for wb in [(0, 0), (1, 0), (0, 1), (1, 1), (1, -1), (2, 0)]:
                    a, b = (wa[0], wa[1], ha), (wb[0], wb[1], hb)
                    if (b[0], b[1], abs(b[2])) == (0, 0, 2):
                        continue
                    if covered_F(name, G, b):
                        continue
                    S = [a, G.inv(a), b, G.inv(b)]
                    if generates(G, S):
                        found.append((a, b))
    print(f'{name}: {len(found)} uncovered two-generator sets found; first few:', found[:6])
