# Curated by Paata Ivanisvili
# Brute force: best constants of the five conditions over ALL dyadic test intervals I in [0,1),
# for weights that are constant on the dyadic cells of length 2^-L and coefficients a(l, i) for the
# interval [i 2^-l, (i+1) 2^-l). Floating point (double).
#  (1)   max_J a_J^2 <v>_J <w>_J
#  (2_w) max_I sum_{J in I} a_J^2 |D_J w|^2 <v>_J |J| / w(I)          (2_v) symmetric
#  (S_w) max_I int_I (sum_{J in I} a_J |A^w_J A^v_J| <w>_J chi_J)^2 v / w(I)   (S_v) symmetric
import numpy as np

def constants(w, v, afun):
    w = np.asarray(w, float); v = np.asarray(v, float)
    n = len(w); L = int(round(np.log2(n))); assert 2 ** L == n
    mw = [None] * (L + 1); mv = [None] * (L + 1)
    mw[L] = w.copy(); mv[L] = v.copy()
    for l in range(L - 1, -1, -1):
        mw[l] = 0.5 * (mw[l + 1][0::2] + mw[l + 1][1::2]); mv[l] = 0.5 * (mv[l + 1][0::2] + mv[l + 1][1::2])
    a = [np.array([afun(l, i) for i in range(2 ** l)], float) for l in range(L + 1)]
    c1 = max(float(np.max(a[l] ** 2 * mw[l] * mv[l])) for l in range(L + 1))
    Dw = [0.5 * (mw[l + 1][1::2] - mw[l + 1][0::2]) for l in range(L)] + [np.zeros(n)]
    Dv = [0.5 * (mv[l + 1][1::2] - mv[l + 1][0::2]) for l in range(L)] + [np.zeros(n)]
    def A(D, m):
        out = np.zeros_like(D); nz = m > 0; out[nz] = D[nz] / m[nz]; return out
    Aw = [A(Dw[l], mw[l]) for l in range(L + 1)]; Av = [A(Dv[l], mv[l]) for l in range(L + 1)]
    res = {'1': c1}
    for name, D, mo, ms in (('2_w', Dw, mv, mw), ('2_v', Dv, mw, mv)):
        # bottom-up sums of a^2 |D|^2 <other> |J|
        S = [None] * (L + 1)
        S[L] = a[L] ** 2 * D[L] ** 2 * mo[L] * 2.0 ** (-L)
        for l in range(L - 1, -1, -1):
            S[l] = a[l] ** 2 * D[l] ** 2 * mo[l] * 2.0 ** (-l) + S[l + 1][0::2] + S[l + 1][1::2]
        best = 0.0
        for l in range(L + 1):
            mass = ms[l] * 2.0 ** (-l)
            nz = mass > 0
            if np.any(S[l][~nz] > 1e-300): best = np.inf
            if np.any(nz): best = max(best, float(np.max(S[l][nz] / mass[nz])))
        res[name] = best
    for name, mt, wt_int, ms in (('S_w', mw, v, mw), ('S_v', mv, w, mv)):
        coef = [a[l] * np.abs(Aw[l] * Av[l]) * mt[l] for l in range(L + 1)]
        G = np.zeros(n); best = 0.0
        for l in range(L, -1, -1):
            G = G + np.repeat(coef[l], 2 ** (L - l))
            integ = (G ** 2 * wt_int * 2.0 ** (-L)).reshape(2 ** l, -1).sum(axis=1)
            mass = ms[l] * 2.0 ** (-l); nz = mass > 0
            if np.any(integ[~nz] > 1e-300): best = np.inf
            if np.any(nz): best = max(best, float(np.max(integ[nz] / mass[nz])))
        res[name] = best
    return res

def fmt(r):
    return '  '.join('%s=%.4g' % (k, r[k]) for k in ('1', '2_w', '2_v', 'S_w', 'S_v'))
