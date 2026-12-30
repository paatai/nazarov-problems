# Curated by Paata Ivanisvili
# Independent test (hostile audit) of Lemma 6.1: is Delta(P f) = R f, f = exp(zeta^2/2), solvable in polynomials P?
# Unknown coefficients of P = sum c_{abk} zeta^a zetabar^b w^k; operator (d_w^2 + 4 d_zetabar(d_zeta+zeta)) P; plain linear algebra.
import numpy as np, itertools
def solve(R, n, A, B, C):
    cs = range(C+1) if n == 3 else [0]
    dom = [(a, b, c) for a in range(A+1) for b in range(B+1) for c in cs]
    cod = {m: i for i, m in enumerate((a, b, c) for a in range(A+2) for b in range(B+1) for c in cs)}
    M = np.zeros((len(cod), len(dom)))
    for j, (a, b, c) in enumerate(dom):
        if n == 3 and c >= 2: M[cod[a, b, c-2], j] += c*(c-1)
        if b:
            if a: M[cod[a-1, b-1, c], j] += 4*b*a
            M[cod[a+1, b-1, c], j] += 4*b
    y = np.zeros(len(cod)); y[cod[R]] = 1
    x, *_ = np.linalg.lstsq(M, y, rcond=None)
    return np.linalg.norm(M @ x-y)
print('n=3: max residual over R = zeta^a zetabar^b w^c, a,b,c <= 2:', max(solve(R, 3, 5, 3, 8) for R in itertools.product(range(3), repeat=3)))
# n = 2, R = 1: exact rank test (least squares is misleading: there is an entire, non-polynomial solution of Dawson type)
import sympy as sp
def exact(A, B):
    dom = [(a, b) for a in range(A+1) for b in range(B+1)]; cod = {m: i for i, m in enumerate((a, b) for a in range(A+2) for b in range(B+1))}
    M = sp.zeros(len(cod), len(dom))
    for j, (a, b) in enumerate(dom):
        if b:
            if a: M[cod[a-1, b-1], j] += 4*b*a
            M[cod[a+1, b-1], j] += 4*b
    y = sp.zeros(len(cod), 1); y[cod[0, 0]] = 1
    return M.row_join(y).rank() == M.rank()
print('n=2: polynomial solution for R = 1 of zeta-degree <= 4, 8, 12 exists:', [exact(A, 2) for A in (4, 8, 12)])
