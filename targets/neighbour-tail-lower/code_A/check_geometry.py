# Curated by Paata Ivanisvili
"""Brute-force check of Lemma 5.2: distance of the cores of non-adjacent edges divided by mu_M (claim: >= 1/2),
and the number of e' for given e and M (claim: <= 2^{M+2})."""
import numpy as np
from check_tree import Tree


def segdist(a, b):
    """distance of two axis-parallel segments given by their end points (complex)."""
    def box(s):
        return min(s[0].real, s[1].real), max(s[0].real, s[1].real), min(s[0].imag, s[1].imag), max(s[0].imag, s[1].imag)
    A, B = box(a), box(b)
    dx = max(0, B[0] - A[1], A[0] - B[1])
    dy = max(0, B[2] - A[3], A[2] - B[3])
    return (dx * dx + dy * dy) ** .5


for n, G, mu in [(5, 3, 1000), (8, 3, 1000), (9, 1e-6, 1.0)]:
    T = Tree(n, G, mu)
    E = T.edges
    anc = []
    for i, e in enumerate(E):
        c, p = [i], e['parent']
        while p is not None:
            c.append(p)
            p = E[p]['parent']
        anc.append(c)
    core = [(e['w'] - 3 * T.g[e['j'] + 1] * e['tau'], e['w'] + T.l[e['j']] * e['tau']) for e in E]
    worst, cnt = 9e9, {}
    for i in range(len(E)):
        for k in range(len(E)):
            if i == k or E[i]['parent'] == k or E[k]['parent'] == i or E[i]['parent'] == E[k]['parent']:
                continue
            if k in anc[i]:
                M = E[k]['j']
            elif i in anc[k]:
                M = E[i]['j']
            else:
                s = set(anc[i])
                M = next(E[q]['j'] for q in anc[k] if q in s) - 1
            assert M >= max(E[i]['j'], E[k]['j'])
            worst = min(worst, segdist(core[i], core[k]) / (mu * 2 ** (.3 * M)))
            cnt[(i, M)] = cnt.get((i, M), 0) + 1
    print(f"n={n} G={G} mu={mu}: min dist/mu_M = {worst:.4f}; max count/2^(M+2) = {max(c / 2 ** (M + 2) for (i, M), c in cnt.items()):.3f};",
          "f_n/2^(n/2)/mu = %.3f" % (T.f[-1] / 2 ** (n / 2) / mu))
