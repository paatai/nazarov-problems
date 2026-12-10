"""R2: (i) curvature function of the zonoid Z(g sigma) equals det(2 int_{u^perp} v v^T g ds) (checked on general
ellipsoids, where g and the curvature function are known in closed form); (ii) for random positive even f on S^2,
with M(u) = (1/pi) int_{u^perp} v v^T f ds:  log det M >= (1/pi) R(log f)  and  sqrt(det M) <= R f/(2 pi);
(iii) int_{S^2} R phi dsigma = 2 pi int phi dsigma.
R6: W[t^k] = (C_k/4^k) s^k, U[t^k] = (2k+1)(C_k/4^k) s^k."""
import numpy as np
from math import comb
from scipy.special import roots_legendre
from revzon import W_of, U_of

rng = np.random.default_rng(7)
pi = np.pi
NA = 2048
alpha = np.arange(NA) * 2 * pi / NA


def circle(u):
    u = u / np.linalg.norm(u)
    a = np.cross(u, [0.3, 0.5, 0.8]); a /= np.linalg.norm(a)
    b = np.cross(u, a)
    return np.outer(np.cos(alpha), a) + np.outer(np.sin(alpha), b), a, b


def Mmat(fun, u, scale):
    V, a, b = circle(u)
    fv = fun(V)
    B = np.stack([a, b])  # basis of u^perp
    P = V @ B.T  # coordinates
    return scale * (P.T * fv) @ P * (2 * pi / NA), V, fv


print("== R2 (i): curvature function of general ellipsoids ==")
for trial in range(3):
    T = np.diag(rng.uniform(0.5, 2.0, 3))
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    T = Q @ T @ Q.T  # symmetric positive definite
    Ti = np.linalg.inv(T); dT = np.linalg.det(T)
    g = lambda V: 1.0 / (2 * pi * dT * np.linalg.norm(V @ Ti.T, axis=1) ** 4)  # generating density of T B
    errs = []
    for _ in range(5):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        M, _, _ = Mmat(g, u, 2.0)
        f_exact = dT ** 2 / np.linalg.norm(T @ u) ** 4
        errs.append(abs(np.linalg.det(M) / f_exact - 1))
    print(f"trial {trial}: max rel err det(2 int vv^T g) vs (det T)^2/|Tu|^4 = {max(errs):.2e}")

print("\n== R2 (ii): pointwise inequalities for random positive even f ==")
worst1, worst2 = np.inf, np.inf
for trial in range(200):
    A = rng.normal(size=(3, 3)); A = (A + A.T) / 2
    c4 = rng.normal(size=3) * 0.7
    amp = rng.uniform(0.2, 2.0)
    f = lambda V, A=A, c4=c4, amp=amp: np.exp(amp * (np.einsum('ij,jk,ik->i', V, A, V) + (V ** 4) @ c4))
    u = rng.normal(size=3); u /= np.linalg.norm(u)
    M, V, fv = Mmat(f, u, 1.0 / pi)
    lhs1 = np.log(np.linalg.det(M)); rhs1 = np.mean(np.log(fv)) * 2  # (1/pi) int log f ds = 2 * mean
    lhs2 = np.sqrt(np.linalg.det(M)); rhs2 = np.mean(fv)  # (1/(2pi)) int f ds = mean
    worst1 = min(worst1, lhs1 - rhs1); worst2 = min(worst2, rhs2 - lhs2)
print(f"min over 200 trials of [log det M - R(log f)/pi] = {worst1:.3e} (should be >= 0)")
print(f"min over 200 trials of [R f/(2pi) - sqrt det M]   = {worst2:.3e} (should be >= 0)")
# equality case f = const
M, V, fv = Mmat(lambda V: 3.0 * np.ones(len(V)), np.array([0, 0, 1.0]), 1 / pi)
print("f = 3: det M =", np.linalg.det(M), " (equality: log det M = 2 log 3 =", 2 * np.log(3), ")")

print("\n== R2 (iii): int R phi dsigma = 2 pi int phi dsigma ==")
phi = lambda V: np.exp(V[:, 0] * V[:, 1] + 0.3 * V[:, 2] ** 2)
z, wz = roots_legendre(80); NP = 160
ph = np.arange(NP) * 2 * pi / NP
pts = np.array([[np.sqrt(1 - zz ** 2) * np.cos(p), np.sqrt(1 - zz ** 2) * np.sin(p), zz] for zz in z for p in ph])
wts = np.repeat(wz, NP) * (2 * pi / NP)
Rphi = np.array([np.mean(phi(circle(u)[0])) * 2 * pi for u in pts])
print("int R phi =", np.sum(wts * Rphi), "  2 pi int phi =", 2 * pi * np.sum(wts * phi(pts)))

print("\n== R6: W and U on monomials ==")
s = np.array([0.3, 0.7, 1.0])
for k in range(0, 9):
    bk = comb(2 * k, k) / (k + 1) / 4 ** k
    mono = lambda t, k=k: t ** k
    eW = np.max(np.abs(W_of(mono, s) - bk * s ** k)); eU = np.max(np.abs(U_of(mono, s) - (2 * k + 1) * bk * s ** k))
    print(f"k={k}: b_k=C_k/4^k={bk:.10f}  |W-b_k s^k|={eW:.1e}  |U-(2k+1)b_k s^k|={eU:.1e}")
