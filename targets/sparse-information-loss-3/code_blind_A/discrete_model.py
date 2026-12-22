# Curated by Paata Ivanisvili
"""Discrete model of the example for Statement 2 (Section 6 of the report), p = 2, n = 2.  Evidence only.
Cells: shells E_i (i = 0..L), core B_*, and the shells B_{i,m} of the balls B_i (i <= L').  Each cell has a volume, a weight and a centre distance.
The kernel is replaced by the upper bounds used in the report (positive matrix); its norm on l^2(w) must be <= C L.
A_S is the sparse operator with the cubes R_i, computed on the same cells.  Printed: norm/L, ||A_S||/L^2, [w]/L^3 (over the cubes R_i)."""
import numpy as np


def model(L, n=2, p=2.0):
    s = 2.0 ** -np.arange(L + 1) / 8; Lp = L - int(np.ceil(np.log2(L))); kap = L ** -2.0; M = int(np.ceil(np.log2(1 / kap)))
    typ, vol, w, sc, mm = [], [], [], [], []
    for i in range(L + 1): typ.append('E'); vol.append(s[i] ** n); w.append(s[i] ** -n / L); sc.append(i); mm.append(0)
    typ.append('C'); vol.append(s[L] ** n); w.append(s[L] ** -n); sc.append(L); mm.append(0)
    for i in range(Lp + 1):
        for m in range(M + 1):
            r = 2.0 ** -m; typ.append('B'); vol.append((s[i] * r) ** n); w.append(s[i] ** -n / L * r ** (n * (p - 1) + p / 2)); sc.append(i); mm.append(m)
    typ = np.array(typ); vol = np.array(vol); w = np.array(w); sc = np.array(sc); mm = np.array(mm); K = len(vol); G = np.zeros((K, K))
    for a in range(K):                      # output cell a, input cell b
        for b in range(K):
            i, k = sc[a], sc[b]; big = s[min(i, k)] ** -n
            if typ[a] == 'B' and typ[b] == 'B' and i == k: g = (s[i] * 2.0 ** -min(mm[a], mm[b])) ** -n
            elif typ[b] == 'B' and k <= i - 3 or (typ[b] == 'B' and typ[a] == 'C'): g = big * min(1, s[i] / s[k] + 2.0 ** -mm[b])
            else: g = big
            G[a, b] = g
    sig = 1 / w
    N = np.linalg.norm(np.sqrt(w * vol)[:, None] * G * np.sqrt(sig * vol)[None, :], 2)
    A = sum(np.outer(sc >= i, sc >= i) * (2.0 ** -i) ** -n for i in range(Lp + 1))
    An = np.linalg.norm(np.sqrt(w * vol)[:, None] * A * np.sqrt(sig * vol)[None, :], 2)
    ch = max((w * vol)[sc >= i].sum() * (sig * vol)[sc >= i].sum() * 4.0 ** (n * i) for i in range(Lp + 1))
    return N / L, An / L ** 2, ch / L ** 3


for L in [16, 32, 64, 128]: print(L, *['%.4g' % x for x in model(L)], flush=True)
