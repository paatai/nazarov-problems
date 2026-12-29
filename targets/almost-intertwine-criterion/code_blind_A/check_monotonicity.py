# Curated by Paata Ivanisvili
"""Exact example (rational arithmetic) for section 3 of testing_notes_A.md, and a check of Lemma 0 (Poisson A2 is necessary).

Line version, kernel 1/(y-x). M_A = v1 v1^T d_2 + v2 v2^T d_{-2}, v1=(1,1), v2=(1,-1); M_B = w w^T (d_{1/2}+d_{-1/2}), w=(0,1).
e=(1,0): T(M_A e) is constant on supp M_B (no oscillation), but T(1_{y=2} M_A e) oscillates; 0 <= P' <= P, <E P'e,P'e> > 0 = <E Pe,Pe>.
"""
from fractions import Fraction as F
import numpy as np

v = {F(2): (1, 1), F(-2): (1, -1)}
w, e = (0, 1), (1, 0)
dot = lambda a, b: sum(p * q for p, q in zip(a, b))


def Tw(x, phi):                       # < T(phi M_A e)(x), w >
    return sum(phi[y] * dot(v[y], w) * dot(v[y], e) / (y - x) for y in v)


one, right = {F(2): 1, F(-2): 1}, {F(2): 1, F(-2): 0}
print("phi=1      :", [str(Tw(x, one)) for x in (F(1, 2), F(-1, 2))], " oscillation", Tw(F(1, 2), one) - Tw(F(-1, 2), one))
print("phi=1_{y=2}:", [str(Tw(x, right)) for x in (F(1, 2), F(-1, 2))], " oscillation", Tw(F(1, 2), right) - Tw(F(-1, 2), right))
P = [[sum(F(v[y][i] * v[y][j]) / y ** 2 for y in v) for j in range(2)] for i in range(2)]
Pp = [[F(v[F(2)][i] * v[F(2)][j], 4) for j in range(2)] for i in range(2)]
En = sum(x ** 2 for x in (F(1, 2), F(-1, 2)))          # energy matrix E = En * w w^T
q = lambda M: En * dot([dot(M[i], e) for i in range(2)], w) ** 2
print("P  =", [[str(c) for c in r] for r in P], "  <E P e, P e>   =", q(P))
print("P' =", [[str(c) for c in r] for r in Pp], "  <E P'e, P'e>   =", q(Pp))
D = [[P[i][j] - Pp[i][j] for j in range(2)] for i in range(2)]
print("P-P' >= 0:", D[0][0] >= 0 and D[0][0] * D[1][1] - D[0][1] ** 2 >= 0)

# Lemma 0: || P_lam[M_A]^{1/2} P_lam[M_B]^{1/2} || <= 4 ||X||
rng = np.random.default_rng(5)
haar = lambda d: np.linalg.qr(rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d)))[0]
worst = 0.0
for _ in range(400):
    d1, d2 = rng.integers(2, 7, 2)
    r = int(rng.integers(1, 4))
    # X with K = X U1 - U2 X of rank <= r: solve for X from random A, B (generic disjoint spectra)
    U1, U2 = haar(d1), haar(d2)
    A = rng.standard_normal((d1, r)) + 1j * rng.standard_normal((d1, r))
    B = rng.standard_normal((d2, r)) + 1j * rng.standard_normal((d2, r))
    K = B @ A.conj().T
    X = np.linalg.solve(np.kron(U1.T, np.eye(d2)) - np.kron(np.eye(d1), U2), K.T.reshape(-1)).reshape(d1, d2).T
    assert np.linalg.norm(X @ U1 - U2 @ X - K) < 1e-7 * (1 + np.linalg.norm(X))
    lam = np.sqrt(rng.uniform(0, 1)) * np.exp(2j * np.pi * rng.uniform())
    pois = lambda U, C: (1 - abs(lam) ** 2) * (lambda G: G.conj().T @ G)(np.linalg.solve((U - lam * np.eye(len(U))), C))
    PA = (1 - abs(lam) ** 2) * (lambda G: G.conj().T @ G)(np.linalg.solve((U1 - lam * np.eye(d1)).conj().T, A))
    PB = pois(U2, B)
    val = np.sqrt(max(np.linalg.eigvals(PA @ PB).real))
    worst = max(worst, val / np.linalg.norm(X, 2))
print("Lemma 0: largest || P[M_A]^{1/2} P[M_B]^{1/2} || / ||X|| in 400 random examples: %.3f (bound 4)" % worst)
