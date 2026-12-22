"""Test of Lemma 2 (velocity near the corner) for random odd-odd trigonometric polynomials
on the torus: exact velocity by Fourier multipliers, J(x) by polar quadrature.
Reports the largest observed ratios
  R1 = |v1/x1 - J| / (L+m),   R2 = |v2/x2 + J| / ((L+m)(1+log(x1/x2)))."""
import numpy as np
rng = np.random.default_rng(1)
gr, gw = np.polynomial.legendre.leggauss(60)

def field(c, X):
    K = c.shape[0]; j = np.arange(1, K+1)
    s1, c1 = np.sin(np.outer(X[:,0], j)), np.cos(np.outer(X[:,0], j))
    s2, c2 = np.sin(np.outer(X[:,1], j)), np.cos(np.outer(X[:,1], j))
    lam = np.sqrt(j[:,None]**2 + j[None,:]**2)
    th = np.einsum('ij,jk,ik->i', s1, c, s2)
    psi = c/lam
    v1 = np.einsum('ij,jk,ik->i', s1, psi*j[None,:], c2)       # d2 Lambda^-1
    v2 = -np.einsum('ij,jk,ik->i', c1, psi*j[:,None], s2)      # -d1 Lambda^-1
    return th, v1, v2

def J(c, r0):
    # (6/pi) int_{2 r0<|y|<1, Q} y1 y2 |y|^-5 theta dy ; y = r(cos,sin): r^-2 cs sn theta dr dphi
    nseg = max(2, int(np.ceil(np.log2(1/(2*r0)))))
    edges = np.geomspace(2*r0, 1.0, nseg+1)
    ph = (gr+1)*np.pi/4; wph = gw*np.pi/4
    tot = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        r = (gr+1)*(b-a)/2 + a; wr = gw*(b-a)/2
        R, P = np.meshgrid(r, ph, indexing='ij')
        X = np.stack([(R*np.cos(P)).ravel(), (R*np.sin(P)).ravel()], 1)
        th = field(c, X)[0].reshape(R.shape)
        tot += np.einsum('i,j,ij->', wr, wph, np.cos(P)*np.sin(P)*th/R**2)
    return 6/np.pi*tot

g = np.linspace(0, np.pi, 257)
def norms(c):
    K = c.shape[0]; j = np.arange(1, K+1)
    S, C = np.sin(np.outer(g, j)), np.cos(np.outer(g, j))
    th = S@c@S.T; d1 = (C*j)@c@S.T; d2 = S@c@(C*j).T
    return np.abs(th).max(), np.sqrt(d1**2+d2**2).max()

best1 = best2 = 0
for trial in range(60):
    K = int(rng.integers(1, 17))
    dec = rng.uniform(0, 3)
    j = np.arange(1, K+1)
    c = rng.normal(size=(K, K))/(j[:,None]**2+j[None,:]**2)**(dec/2)
    if trial % 3 == 0: c = np.abs(c)
    if trial % 5 == 0:  # concentrated near the corner: Fejer type coefficients
        c = np.outer(j*np.exp(-(j/K)**2), j*np.exp(-(j/K)**2))/(j[:,None]**2+j[None,:]**2)**1.5
    m, L = norms(c)
    for _ in range(6):
        r = 10**rng.uniform(-4, np.log10(0.5)); q = 10**rng.uniform(-5, 0)
        x1 = r/np.sqrt(1+q*q); x2 = q*x1
        _, v1, v2 = field(c, np.array([[x1, x2]]))
        JJ = J(c, r)
        R1 = abs(v1[0]/x1-JJ)/(L+m); R2 = abs(v2[0]/x2+JJ)/((L+m)*(1+np.log(1/q)))
        if R1 > best1: best1 = R1; a1 = (trial, K, r, q, JJ/(L+m))
        if R2 > best2: best2 = R2; a2 = (trial, K, r, q, JJ/(L+m))
print('max R1', best1, a1); print('max R2', best2, a2)
# single mode check of the constant 6/pi
c = np.array([[1.0]]); r = 1e-3
print('single mode: v1/x1', field(c, np.array([[r, r/4]]))[1][0]/r, ' J', J(c, r*np.sqrt(1+1/16)))
