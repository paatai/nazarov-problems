# Numerical tests (evidence only) for blind_reconstruction_A.md, Theorem B:
# 1. Phi_A = Phi o T_m + const and a_0 = 4m for A = m T_m^4 U_m^2
# 2. sum rule functional of J (weight A) = F(T_m(J)) for two-sided finite perturbations
# 3. the matrices X_i, Y_i, Z_i, S_i of Theorem B against those of the symmetrized block matrix
# 4. one-sided J(N): H(J(N)) - F(two-sided cut-off) does not depend on N
# 5. Fact 1 for J_0 + b e_0 e_0^T, weight A = 2 T_2^4 U_2^2: series against the integral
import numpy as np
from numpy.polynomial import polynomial as P
from check_lib import *
rng = np.random.default_rng(7)
def Tpoly(m):
    a, b = np.array([2.]), np.array([0., 1.])
    for _ in range(m): a, b = b, P.polysub(P.polymulx(b), a)
    return a
def Upoly(m):   # sin(m phi)/sin(phi), U_1 = 1
    a, b = np.array([0.]), np.array([1.])
    for _ in range(m): a, b = b, P.polysub(P.polymulx(b), a)
    return a
def moments(n):  # (1/pi) int t^k sqrt(4-t^2) dt = 2*Catalan(k/2)
    from math import comb
    return [2*comb(k, k//2)/(k//2+1) if k % 2 == 0 else 0. for k in range(n)]
def PhiA(A):
    mo = moments(len(A)+1); d = np.zeros(len(A)+1); d[1:] += A
    for k in range(1, len(A)):
        for j in range(k): d[k-1-j] -= A[k]*mo[j]
    return P.polyint(d), sum(A[k]*mo[k] for k in range(len(A)))
Phi = np.array([0, 0, -1, 0, -.5, 0, 1/6])
def comp(p, q):
    r = np.array([p[-1]])
    for c in p[-2::-1]: r = P.polyadd(P.polymul(r, q), [c])
    return r
def polyA(m):
    A = np.array([float(m)])
    for _ in range(4): A = P.polymul(A, Tpoly(m))
    return P.polymul(P.polymul(A, Upoly(m)), Upoly(m))
for m in (1, 2, 3, 4):
    f, a0 = PhiA(polyA(m)); g = comp(Phi, Tpoly(m)); d = P.polysub(f, g); d[0] = 0
    print('1. m=%d  max|coefficients of Phi_A - Phi(T_m) - const| = %.1e   a_0 = %.6f' % (m, np.abs(d).max(), a0))
def mat(p, X):
    R = p[-1]*np.eye(len(X))
    for c in p[-2::-1]: R = R@X + c*np.eye(len(X))
    return R
def jac(p, q):   # p[k] couples k-1 and k (p[0] unused)
    return np.diag(q) + np.diag(p[1:], 1) + np.diag(p[1:], -1)
for m in (1, 2, 3):
    n = 40*m; p = np.ones(n); q = np.zeros(n); s = slice(15*m, 24*m); p[s] += .08*rng.normal(size=9*m); q[s] += .08*rng.normal(size=9*m)
    J, J0 = jac(p, q), jac(np.ones(n), np.zeros(n)); f, a0 = PhiA(polyA(m))
    H = np.trace(mat(f, J)-mat(f, J0)) - a0*np.log(p[1:]).sum()
    G = mat(Tpoly(m), J); A, B = blocks(G, m); w = slice(8, 32); A, B = A[w], B[w]
    F = Fdirect(A, B, m); As, Bs = symmetrize(A, B); Fs = Fdirect(As, Bs, m)
    t1 = terms_raw(A, B, 8); t2 = terms_sym(As, Bs, 8)
    print('2. m=%d  H(J)=%.10f  F(T_m(J))=%.10f  F(symmetrized)=%.10f' % (m, H, F, Fs))
    print('3. m=%d  largest difference of the terms |X|^2,|Y|^2,|Z|^2,tr S^3: %.1e  (largest term %.1e)' % (m, np.abs(t1-t2).max(), np.abs(t2).max()))
for m in (2, 3):
    n = 420*m; k = np.arange(n); p0 = 1+.3*np.cos(np.pi*k/m)/(k+4)**.4; q0 = .3*np.cos(np.pi*k/m+1)/(k+4)**.4; f, a0 = PhiA(polyA(m)); out = []
    for Nc in (100*m, 200*m, 300*m+1, 350*m):
        p, q = p0.copy(), q0.copy(); p[Nc:] = 1; q[Nc:] = 0
        H = np.trace(mat(f, jac(p, q))-mat(f, jac(np.ones(n), np.zeros(n)))) - a0*np.log(p[1:]).sum()
        A, B = blocks(mat(Tpoly(m), jac(p, q)), m); i1 = 20; A, B = symmetrize(A[i1:410], B[i1:410]); out.append((H, H-Fdirect(A, B, m)))
    print('4. m=%d  H(J(N)): %s   H-F: %s' % (m, ['%.5f' % x[0] for x in out], ['%.10f' % x[1] for x in out]))
m = 2; b = .35; f, a0 = PhiA(polyA(m)); n = 60; J = jac(np.ones(n), np.zeros(n)); J1 = J.copy(); J1[0, 0] = b
H = (np.diag(mat(f, J1)-mat(f, J)))[:n//2].sum(); ph = (np.arange(200000)+.5)*np.pi/200000; x = 2*np.cos(ph)
I = np.mean(np.log(np.abs(1-b*np.exp(1j*ph))**2)*P.polyval(x, polyA(m))*4*np.sin(ph)**2)/2
print('5. series %.12f   integral %.12f' % (H, I))
