"""Audit 1 of version 3: finite differences for the swept potential q of Section 11 (Lemma 11.3), evidence only.
Model: O = unit disk (rho = 1) and the straight strip {x > 1/2, |y| < eta} up to x = 3 (reflecting there); kappa = 0 in the disk and
kappa = 1 + 0.3 cos x outside.  Checked: max q <= C eta^2, |grad q| <= C eta on E, |grad q| <= C eta^2 on D(0, 1/2), and
q_1 = q - kappa(x)(eta^2 - y^2): |grad q_1| <= C eta^2, |D^2 q_1| <= C eta for x >= 1.25, |y| <= 3 eta/4.
Also the barrier b in the proof of Lemma 11.3(b)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
kap = lambda x: 1+.3*np.cos(x)
for eta in (.2, .1, .05):
    h = eta/12; nx, ny = int(round(3/h)), int(round(1/h)); X, Y = np.meshgrid(np.arange(nx+1)*h, np.arange(ny+1)*h, indexing='ij')
    # quarter domain x >= 0, y >= 0 with even reflection (the disk has a strip on both sides; this does not matter)
    disk = X**2+Y**2 < 1-1e-12; O = disk | ((X > .5) & (Y < eta-1e-9)); idx = -np.ones(O.shape, int); idx[O] = np.arange(O.sum())
    I, J = np.nonzero(O); n = len(I); rows, cols, vals = [], [], []; rhs = np.where(disk[I, J], 0.0, -2*kap(X[I, J])*h*h)
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = abs(I+di), abs(J+dj); a = np.where(a > nx, nx-1, a); b = np.minimum(b, ny); k = idx[a, b]; ok = k >= 0
        rows.append(np.arange(n)[ok]); cols.append(k[ok]); vals.append(np.ones(ok.sum()))
    rows.append(np.arange(n)); cols.append(np.arange(n)); vals.append(-4*np.ones(n))
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (n, n)).tocsc()
    q = np.zeros(O.shape); q[O] = sl.spsolve(A, rhs); gx, gy = np.gradient(q, h)
    half = (X**2+Y**2 < .25); q1 = q-kap(X)*(eta**2-Y**2); g1x, g1y = np.gradient(q1, h); hxx = np.gradient(g1x, h, axis=0); hyy = np.gradient(g1y, h, axis=1); hxy = np.gradient(g1x, h, axis=1)
    # E: distance >= eta/8 from the boundary of O (inside the strip or the disk of radius 1 - eta/8)
    E = (X**2+Y**2 < (1-eta/8)**2) | ((X > 1) & (Y < 7*eta/8)); S = (X >= 1.25) & (X <= 2.75) & (Y <= .75*eta)
    print("eta = %-5s max q/eta^2 = %.3f; |grad q|/eta on E: %.3f; |grad q|/eta^2 on D(0,1/2): %.3f; x >= 1.25: |grad q_1|/eta^2 = %.3f, |D^2 q_1|/eta = %.3f; min q = %.1e" % (
        eta, q.max()/eta**2, np.hypot(gx, gy)[E].max()/eta, np.hypot(gx, gy)[half].max()/eta**2, np.hypot(g1x, g1y)[S].max()/eta**2, (abs(hxx)+abs(hyy)+abs(hxy))[S].max()/eta, q[O].min()))
# barrier: Laplacian of cos(pi y/(4 eta)) exp(-t/(2 eta)) in the metric (1-c y)^2 dt^2 + dy^2 is negative for |y| <= eta, |c| eta small
for eta in (.1, .01):
    worst = -9e9
    for c in (-2, 0, 2):
        y = np.linspace(-eta, eta, 401); f = np.cos(np.pi*y/4/eta); fy = -np.pi/4/eta*np.sin(np.pi*y/4/eta); m = 1-c*y
        lap = f/(4*eta**2)/m**2+(-(np.pi/4/eta)**2*f)+(-c/m)*fy; worst = max(worst, (lap*eta**2/f).max())
    print("barrier: eta = %-5s max of eta^2 Lap(f)/f over |y| <= eta, curvature -2, 0, 2: %.3f (< 0; limit 1/4 - pi^2/16 = %.3f)" % (eta, worst, .25-np.pi**2/16))
