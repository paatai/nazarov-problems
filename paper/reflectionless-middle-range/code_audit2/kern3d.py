# Curated by Paata Ivanisvili
# The form (4.15) from the kernel for bumps in general position (not on the axis): 3D quadrature, no extension, no vector fields.
import numpy as np, sys
import kern
from kern import Hf, u_du, SP, L
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1); N = 70
gr, wr = np.polynomial.legendre.leggauss(22); gt, wt = np.polynomial.legendre.leggauss(14); nf = 22; ph = 2*np.pi*(np.arange(nf)+.5)/nf
r0 = (gr+1)/2; X = np.stack(np.broadcast_arrays(r0[:, None, None]*gt[None, :, None], r0[:, None, None]*np.sqrt(1-gt**2)[None, :, None]*np.cos(ph), r0[:, None, None]*np.sqrt(1-gt**2)[None, :, None]*np.sin(ph)), -1).reshape(-1, 3)
W0 = np.broadcast_to((wr/2*r0**2*(1-r0**2)**2)[:, None, None]*wt[None, :, None]*(2*np.pi/nf), (22, 14, nf)).ravel(); print('volume check %.10f' % (W0.sum()/(4*np.pi*(1/3-2/5+1/7))))
e1 = np.array([1., 0, 0]); C, R = [], []
while len(C) < N:
    k = rng.integers(4); v = rng.normal(size=3); v /= np.linalg.norm(v); d = 10.**rng.uniform(-3, 0); c = e1+d*v if k == 0 else d*v if k == 1 else v*10.**rng.uniform(0, 2) if k == 2 else rng.uniform(-2, 2, 3)
    m = min(np.linalg.norm(c), np.linalg.norm(c-e1))
    if m > 1e-4: C.append(c); R.append(m*rng.uniform(.15, .6))
C, R = np.array(C), np.array(R)
for s in (1.333, 1.4):
    n0 = 1-(SP-s)/2; h1f = lambda r, b: n0*r**(-s-1)+Hf(s, r, b); q = np.zeros((N, N)); ue = np.array([u_du(np.array(np.linalg.norm(e1-c)), r)[0] for c, r in zip(C, R)]).ravel()
    for i in range(N):
        y = C[i]+R[i]*X; w = W0*R[i]**3; P = y-e1; a = np.linalg.norm(P, axis=1); b = np.linalg.norm(y, axis=1); h1 = h1f(a, b); h0 = b**(L-s-1)*h1f(a/b, 1/b)
        for j in range(N):
            z = y-C[j]; d = np.maximum(np.linalg.norm(z, axis=1), 1e-13); u, du = u_du(d, R[j]); q[i, j] = (w*(-a**(-s-1)*(P*z).sum(1)/d*du+h1*u-h0*ue[j])).sum()
    S = (q+q.T)/2; dg = np.sqrt(np.diag(S)); Y = S/dg[:, None]/dg; ev = np.linalg.eigvalsh(Y); v = ue/dg
    print('s=%.3f: %d bumps in general position, smallest eigenvalues (normalized) %s, inf Q[m]/u(e_1)^2 on the span %.4f' % (s, N, np.round(ev[:4], 5), 1/(v @ np.linalg.solve(Y, v))), flush=True)
