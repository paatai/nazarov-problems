# Curated by Paata Ivanisvili
"""The distributional inequality in Lemma 7(b), exactly: for a polytope K in R^3 the gauge g is linear in each facet cone, so (Delta_S+2)g is the measure
|y_i-y_j| ds on the arcs over the edges of K (y_i, y_j the vertices of the polar body that belong to the two facets).  Hence for Lipschitz f
  (n-1)E[f g]-E<grad f,grad g> = (4 pi)^-1 sum over edges of |y_i-y_j| * integral of f over the arc  >= 0  if f >= 0.
Test: left side by quadrature on grids of growing size, right side by Gauss quadrature on the arcs; f = e^phi r d and f = e^{a psi+b phi}.
usage: OPENBLAS_NUM_THREADS=1 python3 edges.py"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(11); gl, gwt = np.polynomial.legendre.leggauss(60)
def fields(W, V, Y):
    S = W@Y.T; i = S.argmax(1); g = S.max(1); Gg = Y[i]-g[:, None]*W
    T = W@V.T; j = T.argmax(1); h = T.max(1); Gh = V[j]-h[:, None]*W
    return -np.log(g), np.log(h), -Gg/g[:, None], Gh/h[:, None], g
def test(phi, psi, a, b, kind):                                     # f and the coefficients of grad psi, grad phi in grad f
    d = psi-phi
    if kind == 0: f = np.exp(3*phi)*d; return f, np.exp(3*phi), np.exp(3*phi)*(3*d-1)
    f = np.exp(a*psi+b*phi); return f, a*f, b*f
for trial in range(4):
    m = [5, 9, 14, 6][trial]; V = rng.standard_normal((m, 3))*np.array([1, 1, [1, .4, 2.5, .3][trial]]); V = np.vstack([V, -V]); H = ConvexHull(V)
    Yf = -H.equations[:, :3]/H.equations[:, 3:]; V2 = V[H.vertices]
    a, b = rng.uniform(-6, 6, 2)
    for kind in (0, 1):
        ex = 0.
        for s in range(len(Yf)):                                    # triangular facets; each edge counted once
            for k in range(3):
                t = H.neighbors[s, k]
                if t < s: continue
                e = [H.simplices[s][z] for z in range(3) if z != k]; p, q = V[e[0]], V[e[1]]; jump = np.linalg.norm(Yf[s]-Yf[t])
                if jump < 1e-11: continue
                p, q = p/np.linalg.norm(p), q/np.linalg.norm(q); L = np.arccos(np.clip(p@q, -1, 1)); x = (gl+1)/2*L
                o = q-(p@q)*p; o /= np.linalg.norm(o); w = np.outer(np.cos(x), p)+np.outer(np.sin(x), o)
                ph, ps, *_ = fields(w, V2, Yf); ex += jump*(test(ph, ps, a, b, kind)[0]*gwt).sum()*L/2
        ex /= 4*np.pi; out = []
        for M in (250, 500, 1000):
            u, uw = np.polynomial.legendre.leggauss(M); az = (np.arange(2*M)+.5)*np.pi/M; tot = 0.
            for c in range(0, M, 125):
                uu = u[c:c+125]; sn = np.sqrt(1-uu**2)[:, None]
                W = np.stack([(sn*np.cos(az)).ravel(), (sn*np.sin(az)).ravel(), (uu[:, None]*np.ones(2*M)).ravel()], 1); wq = np.repeat(uw[c:c+125], 2*M)/(4*M)
                ph, ps, dph, dps, g = fields(W, V2, Yf); f, ca, cb = test(ph, ps, a, b, kind)
                gd = -g*((ca*(dps*dph).sum(1))+cb*(dph**2).sum(1)); tot += (wq*(2*f*g-gd)).sum()
            out.append(tot)
        print("polytope %d, %2d facets, f = %s: grids 250/500/1000: %s | edge integral %.6e" % (trial, len(Yf), "e^phi r d" if kind == 0 else "e^{%.1f psi%+.1f phi}" % (a, b), " ".join("%.6e" % z for z in out), ex))
