"""Auditor 2 (version 3): checks of Lemma 10.1 (Turan lemma for the distance to a subspace).

(1) Identity (10.1), dist(y,V)^2 = sum_{|S|=d+1} |det A_S(y)|^2, for complex y, V of dimension d, with
    |I| up to 10 (independent implementation via the Schur complement / Gram determinant).
(2) For curves x(theta) = (alpha_i e(lambda_i theta)) with REAL, partly REPEATED frequencies, the functions
    p_S(theta) = det A_S(x(theta)) are exponential polynomials whose distinct frequencies lie in
    {lambda_i : i in S}; the decomposition F = sum_S |p_S|^2 holds pointwise, and
        int_G F >= min_S rho_S int_0^1 F,   rho_S = int_G |p_S|^2 / int_0^1 |p_S|^2,
    which is the A-free content of the lemma (Theorem 2.6 then gives rho_S >= (m(G)/A)^{2 ord - 1}).
    Also checked: the number of distinct frequencies of each p_S is at most d+1.
(3) Sharpness example: alpha_i = sqrt(d+1) C(d,i) (-1)^(d-i), V = u^perp, F = |e(theta)-1|^{2d}; the ratio
    int_G F / int_0^1 F for G = [-eps, eps] behaves like eps^{2d+1} (log-log slope -> 2d+1).
Run:  OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 lemma101_curve.py
"""
import itertools
import math
import sys

import numpy as np

rng = np.random.default_rng(1012026)
ok_all = True


def orth(Z):
    Q, _ = np.linalg.qr(Z)
    return Q


# (1) identity (10.1) via Gram determinants
maxerr = 0.0
for _ in range(300):
    nI = int(rng.integers(1, 11))
    d = int(rng.integers(0, min(nI - 1, 4) + 1)) if nI > 1 else 0
    V = orth(rng.normal(size=(nI, d)) + 1j * rng.normal(size=(nI, d))) if d > 0 else np.zeros((nI, 0))
    y = rng.normal(size=nI) + 1j * rng.normal(size=nI)
    # Gram determinant of (y, v_1..v_d) equals dist^2 since the v_j are orthonormal (Schur complement)
    Amat = np.column_stack([y, V])
    gram = np.real(np.linalg.det(Amat.conj().T @ Amat))
    cb = sum(abs(np.linalg.det(Amat[list(S), :])) ** 2 for S in itertools.combinations(range(nI), d + 1))
    proj = V @ (V.conj().T @ y) if d > 0 else 0 * y
    dist2 = np.linalg.norm(y - proj) ** 2
    maxerr = max(maxerr, abs(gram - dist2) / max(1, dist2), abs(cb - dist2) / max(1, dist2))
ok1 = maxerr < 1e-9
ok_all &= ok1
print(("PASS" if ok1 else "FAIL") + " (10.1) Gram determinant = dist^2 = Cauchy-Binet sum: 300 cases, |I|<=10, d<=4, max rel err %.1e" % maxerr)

# (2) real, repeated frequencies; G a random union of arcs; A-free inequality
th = (np.arange(20000) + 0.5) / 20000
ok2 = True
worst_margin = np.inf
ordviol = 0
for trial in range(60):
    nI = int(rng.integers(3, 9))
    d = int(rng.integers(1, min(nI - 1, 3) + 1))
    base = rng.uniform(-6, 6, size=nI)
    # force repetitions
    for i in range(nI):
        if rng.random() < 0.3:
            base[i] = base[int(rng.integers(nI))]
    lam = base
    alpha = (rng.normal(size=nI) + 1j * rng.normal(size=nI)) / np.arange(1, nI + 1)
    V = orth(rng.normal(size=(nI, d)) + 1j * rng.normal(size=(nI, d)))
    X = alpha[None, :] * np.exp(2j * np.pi * np.outer(th, lam))      # rows x(theta)
    proj = (X @ V.conj()) @ V.T                                       # rows: projection onto V
    F = np.linalg.norm(X - proj, axis=1) ** 2
    # G: union of random arcs, as a mask on the midpoint grid
    G = np.zeros(th.size, dtype=bool)
    for _ in range(int(rng.integers(1, 4))):
        s = rng.random()
        ln = rng.uniform(0.005, 0.2)
        G |= ((th - s) % 1.0) < ln
    intF, intGF = F.mean(), (F * G).mean()
    total = np.zeros_like(F)
    rhos = []
    for S in itertools.combinations(range(nI), d + 1):
        S = list(S)
        stack = np.concatenate([X[:, S][:, :, None], np.broadcast_to(V[S, :], (th.size, d + 1, d))], axis=2)
        pS = np.linalg.det(stack)
        total += np.abs(pS) ** 2
        nrm = np.mean(np.abs(pS) ** 2)
        if nrm > 1e-14 * max(1.0, intF):
            rhos.append(np.mean(np.abs(pS) ** 2 * G) / nrm)
        # cofactor expansion along the first column: p_S = sum_{i in S} alpha_i e(lambda_i theta) C_i
        cof = np.array([(-1) ** r * np.linalg.det(np.delete(V[S, :], r, axis=0)) if d > 0 else 1.0
                        for r in range(d + 1)])
        expo = (alpha[S][None, :] * np.exp(2j * np.pi * np.outer(th, lam[S]))) @ cof
        if np.max(np.abs(expo - pS)) > 1e-9 * max(1.0, np.max(np.abs(pS))):
            ordviol += 1
    err = np.max(np.abs(total - F)) / max(1.0, F.max())
    lower = min(rhos) * intF
    worst_margin = min(worst_margin, intGF / lower if lower > 0 else np.inf)
    if err > 1e-8 or intGF < lower * (1 - 1e-9):
        ok2 = False
ok2 = ok2 and ordviol == 0
ok_all &= ok2
print(("PASS" if ok2 else "FAIL") + " Lemma 10.1, real/repeated frequencies: F = sum_S |p_S|^2 pointwise and int_G F >= min_S rho_S int F"
      " (60 curves, |I|<=8, d<=3): min (int_G F)/(min_S rho_S int F) = %.3f (equality when one S carries F);"
      " p_S != sum_(i in S) alpha_i e(lambda_i theta) C_i (so order <= d+1): %d" % (worst_margin, ordviol))

# (3) sharpness: slope of log(int_G F / int F) versus log m(G)
ok3 = True
slopes = []
for d in range(1, 7):
    eps = np.array([1e-2, 3e-3, 1e-3])
    vals = []
    for e in eps:
        t = np.linspace(-e, e, 200001)
        Fv = np.abs(np.exp(2j * np.pi * t) - 1) ** (2 * d)
        vals.append(np.trapezoid(Fv, t) / math.comb(2 * d, d))
    sl = np.polyfit(np.log(2 * eps), np.log(vals), 1)[0]
    slopes.append(sl)
    ok3 = ok3 and abs(sl - (2 * d + 1)) < 1e-3
ok_all &= ok3
print(("PASS" if ok3 else "FAIL") + " Lemma 10.1 sharpness: log-log slopes of int_G F / int F for d = 1..6: " + ", ".join("%.4f" % s for s in slopes))

print("ALL PASS" if ok_all else "SOME FAIL")
sys.exit(0 if ok_all else 1)
