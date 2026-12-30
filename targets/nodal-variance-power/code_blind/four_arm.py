# Curated by Paata Ivanisvili
# Test of Theorem 1: four-arm probability pi_4(r) of the random plane wave F, at saddles x with |F(x)| < alpha,
# using the level sets {F > F(x)}, {F < F(x)} in B(x,r) (Kac-Rice weight |det| is automatic when saddles are counted).
import numpy as np, sys
from scipy.ndimage import label
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
h, n, K, alpha = 0.22, 2200, 600, 0.08; rs = [2., 4., 8., 16., 32., 64.]; m = int(rs[-1]/h)+3
cnt = np.zeros(len(rs)); tot = 0
yy, xx = np.mgrid[-m:m+1, -m:m+1]*h; dist = np.hypot(xx, yy); st = np.ones((3, 3), int)
for rep in range(int(sys.argv[2]) if len(sys.argv) > 2 else 4):
    th = rng.uniform(0, 2*np.pi, K); c = (rng.normal(size=K)+1j*rng.normal(size=K))/np.sqrt(K); g = np.arange(n)*h
    X, Y = np.exp(1j*np.outer(g, np.cos(th)))*c, np.exp(1j*np.outer(g, np.sin(th)))
    ker = lambda a: (X*a @ Y.T).real
    F = ker(1.); kx, ky = np.cos(th), np.sin(th); Fx, Fy = ker(1j*kx), ker(1j*ky)
    # cells in which the gradient vanishes: Newton step from grid points of small gradient
    Fxx, Fxy = ker(-kx*kx), ker(-kx*ky); Fyy = -F-Fxx; det = Fxx*Fyy-Fxy**2
    dx, dy = -(Fyy*Fx-Fxy*Fy)/det, -(Fxx*Fy-Fxy*Fx)/det
    ok = (np.abs(dx) <= h/2) & (np.abs(dy) <= h/2) & (det < 0); F0 = F+.5*(Fx*dx+Fy*dy)
    I, J = np.where(ok & (np.abs(F0) < alpha)); s = (I >= m) & (I < n-m) & (J >= m) & (J < n-m)
    for i, j in zip(I[s], J[s]):
        W = F[i-m:i+m+1, j-m:j+m+1]-F0[i, j]; H = np.array([[Fxx[i, j], Fxy[i, j]], [Fxy[i, j], Fyy[i, j]]]); ev, U = np.linalg.eigh(H)
        x0 = np.array([dx[i, j], dy[i, j]]); q = 3.2*h; tot += 1
        def pt(v): p = np.rint((x0+v)/h).astype(int)+m; return p[0], p[1]
        P = [pt(q*U[:, 1]), pt(-q*U[:, 1])]; M = [pt(q*U[:, 0]), pt(-q*U[:, 0])]
        if not (W[P[0]] > 0 and W[P[1]] > 0 and W[M[0]] < 0 and W[M[1]] < 0): tot -= 1; continue
        near = np.hypot(xx-x0[1], yy-x0[0]) < 2.4*h                        # remove the crossing itself
        for k, r in enumerate(rs):
            b = int(r/h)+2; w = slice(m-b, m+b+1); D = (dist[w, w] < r); nn = near[w, w]; Ws = W[w, w]; o = m-b
            lp, _ = label((Ws > 0) & D & ~nn); a = lp[P[0][0]-o, P[0][1]-o] == lp[P[1][0]-o, P[1][1]-o]
            if a: break
            ln, _ = label((Ws < 0) & D & ~nn); a = ln[M[0][0]-o, M[0][1]-o] == ln[M[1][0]-o, M[1][1]-o]
            if a: break
            cnt[k] += 1
    p = cnt/tot; print("saddles", tot, " pi_4(r):", " ".join(f"r={r:g}:{q:.4f}" for r, q in zip(rs, p)), flush=True)
print("local exponents -log2(pi(2r)/pi(r)):", np.round(-np.diff(np.log2(np.maximum(p, 1e-9))), 2))
