"""Auditor 2: brute-force test of Lemma X and Lemma 3.7 on SO(3) = SS^2, independent of the proof.

F ranges over all polynomials of degree <= d in the nine entries of g = [theta | tau | tau^perp]
(this space is the sum of the full l-isotypic components, l <= d). With exact quadrature:
  G(F,F) = ||F||^2_{L^2(mu)} + ||d_psi F||^2,  d_psi F(g) = d/dpsi F(g R_1(psi)) at 0,
  A(F,F) = ||IF||^2_{H^{1/2}},  IF(g e_3) = int_0^{2pi} F(g R_3(t)) dt,
  ||h||^2_{H^{1/2}} = sum_l (1+l(l+1))^{1/2} ||h_l||^2, h_l via the kernel (2l+1) P_l(<u,u'>).
Lemma X predicts generalized eigenvalues A/G equal to 4 pi^2 T_l with multiplicity 2l+1 (l <= d), all others 0.
For F = h(g e_1) (Funk transform), A/||h||^2 should be 4 pi^2 s_a on H_{2a} and 0 on odd degrees.
"""
import itertools
import math
import numpy as np
from numpy.polynomial.legendre import leggauss, legval

d = 4


def Rz(a):
    c, s = np.cos(a), np.sin(a)
    out = np.zeros(a.shape + (3, 3)); out[..., 0, 0] = c; out[..., 0, 1] = -s; out[..., 1, 0] = s; out[..., 1, 1] = c; out[..., 2, 2] = 1
    return out


def Ry(b):
    c, s = np.cos(b), np.sin(b)
    out = np.zeros(b.shape + (3, 3)); out[..., 0, 0] = c; out[..., 0, 2] = s; out[..., 2, 0] = -s; out[..., 2, 2] = c; out[..., 1, 1] = 1
    return out


def R1(p):
    c, s = np.cos(p), np.sin(p)
    out = np.zeros(np.shape(p) + (3, 3)); out[..., 0, 0] = 1; out[..., 1, 1] = c; out[..., 1, 2] = -s; out[..., 2, 1] = s; out[..., 2, 2] = c
    return out


def R3(t):
    return Rz(np.asarray(t, dtype=float))


# Haar quadrature, ZYZ Euler angles
Na, Nb = 20, 10
xb, wb = leggauss(Nb)
al = 2 * np.pi * np.arange(Na) / Na
A_, B_, C_ = np.meshgrid(al, np.arccos(xb), al, indexing="ij")
W1, W2, W3 = np.meshgrid(np.ones(Na) / Na, wb / 2, np.ones(Na) / Na, indexing="ij")
g = Rz(A_.ravel()) @ Ry(B_.ravel()) @ Rz(C_.ravel())
wq = (W1 * W2 * W3).ravel()
wq = wq / wq.sum()
gram = np.einsum("n,nij,nkl->ijkl", wq, g, g)
print("Haar quadrature check: max |int g_ij g_kl - delta_ik delta_jl/3| = %.2e"
      % np.max(np.abs(gram - np.einsum("ik,jl->ijkl", np.eye(3), np.eye(3)) / 3)))
X1 = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], dtype=float)
dg = g @ X1  # derivative of g R_1(psi) at psi = 0

# S^2 quadrature and frames g_u with g_u e_3 = u
Nt_, Np_ = 10, 20
xt, wt = leggauss(Nt_)
TH, PH = np.meshgrid(np.arccos(xt), 2 * np.pi * np.arange(Np_) / Np_, indexing="ij")
wu = np.outer(wt / 2, np.ones(Np_) / Np_).ravel()
gu = Rz(PH.ravel()) @ Ry(TH.ravel())
U = gu[:, :, 2]
Nt = 10
tt = 2 * np.pi * np.arange(Nt) / Nt
gut = gu[:, None, :, :] @ R3(tt)[None, :, :, :]  # (nu, Nt, 3, 3)

combos = [c for deg in range(d + 1) for c in itertools.combinations_with_replacement(range(9), deg)]


def eval_monomials(gm, dgm=None):
    flat = gm.reshape(-1, 9)
    vals = np.empty((flat.shape[0], len(combos)))
    ders = None if dgm is None else np.empty_like(vals)
    dflat = None if dgm is None else dgm.reshape(-1, 9)
    for j, c in enumerate(combos):
        v = np.ones(flat.shape[0]); dv = np.zeros(flat.shape[0])
        for i in c:
            if dgm is not None:
                dv = dv * flat[:, i] + v * dflat[:, i]
            v = v * flat[:, i]
        vals[:, j] = v
        if dgm is not None:
            ders[:, j] = dv
    return vals, ders


Phi, dPhi = eval_monomials(g, dg)
G = Phi.T @ (wq[:, None] * Phi) + dPhi.T @ (wq[:, None] * dPhi)
vals_t, _ = eval_monomials(gut)
IF = (2 * np.pi / Nt) * vals_t.reshape(U.shape[0], Nt, -1).sum(axis=1)  # (nu, nb)
cosg = np.clip(U @ U.T, -1, 1)
Kmat = np.zeros_like(cosg)
for l in range(d + 1):
    coef = np.zeros(l + 1); coef[l] = 1
    Kmat += math.sqrt(1 + l * (l + 1)) * (2 * l + 1) * legval(cosg, coef)
A = IF.T @ ((wu[:, None] * Kmat) * wu[None, :]) @ IF


def gen_eigs(A, G, tol=1e-10):
    lam, V = np.linalg.eigh(G)
    keep = lam > tol * lam.max()
    Bm = V[:, keep] / np.sqrt(lam[keep])
    M = Bm.T @ A @ Bm
    return np.sort(np.linalg.eigvalsh((M + M.T) / 2))[::-1], keep.sum()


ev, rank = gen_eigs(A, G)
from fractions import Fraction as Fr
w = [Fr(1)]
for a in range(1, 20):
    w.append(w[-1] * Fr(2 * a - 1, 2 * a))
T = [math.sqrt(1 + l * (l + 1)) * sum(float(w[a] * w[l - a]) / (1 + (2 * a - l) ** 2) for a in range(l + 1)) for l in range(d + 1)]
pred = sorted([4 * math.pi ** 2 * T[l] for l in range(d + 1) for _ in range(2 * l + 1)], reverse=True)
print("Lemma X, polynomials of degree <= %d in the entries of g: dim of space on SO(3) = %d (expected %d)"
      % (d, rank, sum((2 * l + 1) ** 2 for l in range(d + 1))))
print("top generalized eigenvalues / (4 pi^2):")
print("   computed :", np.round(ev[:len(pred)] / (4 * math.pi ** 2), 9))
print("   predicted:", np.round(np.array(pred) / (4 * math.pi ** 2), 9))
print("   max |computed - predicted| / (4 pi^2) = %.2e ; next eigenvalue / (4 pi^2) = %.2e"
      % (np.max(np.abs(ev[:len(pred)] - pred)) / (4 * math.pi ** 2), ev[len(pred)] / (4 * math.pi ** 2)))
print("   T_l, l=0..%d:" % d, np.round(T, 9))

# Funk transform: F = h(g e_1), h polynomial of degree <= d in theta
combos_theta = [c for deg in range(d + 1) for c in itertools.combinations_with_replacement(range(3), deg)]


def eval_theta(th):
    out = np.empty((th.shape[0], len(combos_theta)))
    for j, c in enumerate(combos_theta):
        v = np.ones(th.shape[0])
        for i in c:
            v = v * th[:, i]
        out[:, j] = v
    return out


Ph = eval_theta(g[:, :, 0])
Gh = Ph.T @ (wq[:, None] * Ph)
Rh = (2 * np.pi / Nt) * eval_theta(gut[..., :, 0].reshape(-1, 3)).reshape(U.shape[0], Nt, -1).sum(axis=1)
Ah = Rh.T @ ((wu[:, None] * Kmat) * wu[None, :]) @ Rh
evh, rankh = gen_eigs(Ah, Gh)
s = [math.sqrt(4 * a * a + 2 * a + 1) * float(w[a]) ** 2 for a in range(d // 2 + 1)]
predh = sorted([s[a] for a in range(d // 2 + 1) for _ in range(4 * a + 1)], reverse=True)
print("Lemma 3.7 (Funk transform), polynomials of degree <= %d on S^2: dim %d" % (d, rankh))
print("   computed  ||Rh||^2/(4 pi^2 ||h||^2):", np.round(evh[:len(predh)] / (4 * math.pi ** 2), 9))
print("   predicted s_a                    :", np.round(predh, 9))
print("   remaining eigenvalues (odd degrees) max = %.2e ; 2/pi = %.6f" % (np.max(np.abs(evh[len(predh):])) / (4 * math.pi ** 2), 2 / math.pi))
