# Curated by Paata Ivanisvili
# Test of the inequality on a segment (Lemma in Step 3 of the sheet, Lemma 4.1 of the paper), not used in the proof.
# (1) One-sided bound: the largest nu(F), F in [c,1], |F cap [c,y]| <= delta (y-c), by a linear programme,
#     against the bound nu([z,y]) + delta nu([y,1]) for the point y of the proof, and against 1 - M(X,1).
# (2) Whole lemma: random C (unions of intervals), the largest nu(F) by a linear programme, against 1 - M(nu(C),1).
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(104)
m = 240
edges = np.linspace(0, 1, m + 1); h = 1 / m

def density(alpha):
    # phi = minimum of a few random lines, positive on (0,1); psi = phi^(alpha-1); exact cell masses by fine quadrature
    L = [(rng.normal() * 3, 0) for _ in range(rng.integers(1, 4))]
    L = [(a, max(0, -a) + rng.random() * rng.choice([0, 0.3, 1])) for a, _ in L]
    q = 40
    s = (np.arange(m * q) + 0.5) / (m * q)
    phi = np.min([a * s + b for a, b in L], axis=0)
    psi = np.maximum(phi, 0) ** (alpha - 1)
    mass = psi.reshape(m, q).sum(axis=1) / (m * q)
    tot = mass.sum()
    return mass / tot, (lambda x: np.maximum(np.min([a * x + b for a, b in L], axis=0), 0) ** (alpha - 1) / tot)

def M(X, Y, d, al):
    return (d * X ** (1 / al) + (1 - d) * Y ** (1 / al)) ** al

worst1 = worst2 = 1e9; gapmax = 0; n1 = n2 = 0
for trial in range(400):
    al = rng.choice([1.0, 1.3, 2.0, 3.0, 6.0, 25.0]); d = rng.uniform(0.03, 0.97)
    mass, psi = density(al)
    cum = np.concatenate([[0], np.cumsum(mass)])
    # (1)
    ic = rng.integers(0, m - 2); c = edges[ic]; X = cum[ic]
    N = m - ic
    A = np.tril(np.ones((N, N))) * h; b = d * (edges[ic + 1:] - c)
    r = linprog(-mass[ic:], A_ub=A, b_ub=b, bounds=[(0, 1)] * N, method='highs')
    opt = -r.fun
    worst1 = min(worst1, 1 - M(X, 1, d, al) - opt); n1 += 1
    ys = np.linspace(c, 1, 4001); v = psi(ys); e = ys[np.argmax(v)]
    ys = np.linspace(e, 1, 4001); z = d * c + (1 - d) * ys
    w = np.nonzero(psi(z) >= psi(ys))[0]
    y = ys[w[0]] if len(w) else 1.0
    F = lambda s: np.interp(s, edges, cum)
    bound = F(y) - F(d * c + (1 - d) * y) + d * (1 - F(y))
    gapmax = max(gapmax, abs(bound - opt))
    # (2)
    k = rng.integers(1, 4); C = np.zeros(m, bool)
    for _ in range(k):
        a0 = rng.integers(0, m - 1); C[a0:a0 + rng.integers(1, 30)] = True
    # it is enough to use, for every gap and each of its end points in C, the conditions inside of this gap
    rows, rhs = [], []; i0 = 0
    while i0 < m:
        if C[i0]: i0 += 1; continue
        i1 = i0
        while i1 < m and not C[i1]: i1 += 1
        for j in range(i0 + 1, i1 + 1):
            if i0 > 0:
                row = np.zeros(m); row[i0:j] = h; rows.append(row); rhs.append(d * (j - i0) * h)
            if i1 < m:
                row = np.zeros(m); row[j - 1:i1] = h; rows.append(row); rhs.append(d * (i1 - j + 1) * h)
        i0 = i1
    bd = [(0, 0) if C[i] else (0, 1) for i in range(m)]
    if rows:
        r = linprog(-mass, A_ub=np.array(rows), b_ub=rhs, bounds=bd, method='highs')
        worst2 = min(worst2, 1 - M(mass[C].sum(), 1, d, al) + r.fun); n2 += 1
print('one-sided: %d trials, smallest slack %.2e; |bound of the proof - optimum| <= %.2e (grid %d)' % (n1, worst1, gapmax, m))
print('whole lemma: %d trials, smallest slack %.2e' % (n2, worst2))
