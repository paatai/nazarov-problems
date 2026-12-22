"""Proposition 8 and Lemma 4.1 for polytopes near the ball (exact face, edge and arc formulas, random points on the sphere for the norms),
and for the bodies conv(B u {+-(1+eta)e3}) and B n {|x3| <= 1-eta} (one-dimensional quadrature).  Evidence only."""
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(2)

def rpts(n): X = rng.normal(size=(n, 3)); return X/np.linalg.norm(X, axis=1)[:, None]

def poly(P, nX=4000):
    """P: points; N = conv(P u -P)."""
    P = np.concatenate([P, -P]); H = ConvexHull(P)
    n = H.equations[:, :3]; hf = -H.equations[:, 3]; F = H.simplices
    A = .5*np.linalg.norm(np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]), axis=1)
    e = {}
    for i, t in enumerate(F):
        for a, b in ((0, 1), (1, 2), (0, 2)): e.setdefault(tuple(sorted((t[a], t[b]))), []).append(i)
    E = np.array(list(e.keys())); f12 = np.array(list(e.values())); l = np.linalg.norm(P[E[:, 0]]-P[E[:, 1]], axis=1)
    n1, n2 = n[f12[:, 0]], n[f12[:, 1]]; ok = np.linalg.norm(n1-n2, axis=1) > 1e-9; n1, n2, l = n1[ok], n2[ok], l[ok]
    V = np.unique(F); U = rpts(nX); hv = U@P[V].T; h = hv.max(1); x = P[V][hv.argmax(1)]
    m = np.mean(rpts(60000)@P[V].T.astype(float), 0)*0; mean = np.mean(np.max(rpts(60000)@P[V].T, 1))
    scale = 1/mean                                  # normalize the mean of h to 1
    dh = (x-h[:, None]*U)*scale; r1 = np.sqrt(np.mean(np.sum(dh**2, 1)))
    # radial function: angle g between omega and the normal of the face that it hits
    d = U@n.T; t = np.where(d > 1e-12, hf/np.maximum(d, 1e-12), np.inf); k = t.argmin(1); g = np.arccos(np.clip(d[np.arange(nX), k], -1, 1)); rho = t.min(1)
    r2 = np.sqrt(np.mean(g**2)); viol = np.max((h-rho)-np.linalg.norm(x-h[:, None]*U, axis=1)*np.tan(g))
    # gradient of pi^{-1} h_{Pi N}
    s = np.sign(d); g1 = (s*A)@n/(2*np.pi)*scale**2
    # gradient of 2 R h_N = (1/2pi) sum_e l_e int_arc |X.v| dv
    a, b = U@n1.T, U@n2.T; ang = np.arccos(np.clip(np.sum(n1*n2, 1), -1, 1))
    bis = n1+n2; bis = bis/np.linalg.norm(bis, axis=1)[:, None]*(2*np.sin(ang/2))[:, None]     # int_arc v dv
    same = a*b >= 0; g2 = ((np.where(same, np.sign(a+b), 0))*l)@bis
    i, j = np.nonzero(~same)                       # arcs crossed by the great circle orthogonal to X
    if len(i):
        c = n1[j]*np.abs(b[i, j])[:, None]+n2[j]*np.abs(a[i, j])[:, None]; c /= np.linalg.norm(c, axis=1)[:, None]
        def arc(p, q): th = np.linalg.norm(p-q, axis=1); w = p+q; w /= np.linalg.norm(w, axis=1)[:, None]; return w*th[:, None]    # 2 sin(angle/2) = |p-q|
        z = (np.sign(a[i, j])[:, None]*arc(n1[j], c)+np.sign(b[i, j])[:, None]*arc(c, n2[j]))*l[j][:, None]; np.add.at(g2, i, z)
    g2 = g2/(2*np.pi)*scale
    D = g1-g2; D -= np.sum(D*U, 1)[:, None]*U
    lin = g2-np.sum(g2*U, 1)[:, None]*U
    R = np.linalg.norm(P[V], axis=1).max()*scale; r = hf.min()*scale; eta = max(R-1, 1-r)
    return eta, r1, np.sqrt(np.mean(np.sum(D**2, 1)))/r1, r2/(r1/scale), viol, np.sqrt(np.mean(np.sum(lin**2, 1)))/r1, len(V)

print('polytopes conv(+-p_i):      eta      |grad h|   ratio(Prop 8)  ratio/eta^{1/4}  |g|/|grad h|  max of (h-rho)-|grad h|tan g   |grad 2Rh|/|grad h|  vertices')
def show(name, P):
    e, r1, q, w, v, lin, nv = poly(P); print('%-24s %9.5f %10.5f %12.4f %14.3f %13.3f %18.1e %22.3f %12d' % (name, e, r1, q, q/e**.25, w, v, lin, nv))
for M in (20, 60, 200, 600, 1500): show('random points M=%d' % M, rpts(M))
for M in (200, 600, 1500):
    k = np.arange(M)+.5; ph = np.arccos(1-k/M); th = np.pi*(1+5**.5)*k; show('spiral points M=%d' % M, np.stack([np.sin(ph)*np.cos(th), np.sin(ph)*np.sin(th), np.cos(ph)], 1))
for et in (.05, .02, .01):
    P = rpts(1500); P[:12] *= 1+et; show('12 peaks, height %.2f' % et, P)
for et in (.05, .02, .01):
    P = rpts(1500)*(1-et*rng.random(1500))[:, None]; show('random radii 1-%.2f*u' % et, P)

def axial(kind, eta, nb=4000, nt=6000):
    """f(theta) = h-1 on [0,pi/2] and f'; bodies of revolution; G on a grid of polar angles beta."""
    if kind == 'cone':
        de = np.arccos(1/(1+eta)); f = lambda t: np.where(t < de, (1+eta)*np.cos(t)-1, 0); fp = lambda t: np.where(t < de, -(1+eta)*np.sin(t), 0)
    else:
        de = np.arccos(1-eta); f = lambda t: np.where(t < de, np.cos(de-t)-1, 0); fp = lambda t: np.where(t < de, np.sin(de-t), 0)
    # the support of f' is seen from X only if beta is close to pi/2: use a graded grid
    s = np.concatenate([np.linspace(0, 1.3*de, nb), np.linspace(1.3*de, np.pi/2, 400)[1:]]); beta = np.pi/2-s       # s = pi/2-beta
    G = np.zeros(len(s))
    for i, b in enumerate(beta):
        c0 = np.cos(de)/np.sin(b) if np.sin(b) > 0 else 2      # cos(theta) = sin t sin b > cos(de)
        if c0 < 1:
            t0 = np.arcsin(c0); y, w = np.polynomial.legendre.leggauss(200); t = np.pi/2+(np.pi/2-t0)*y; w = w*(np.pi/2-t0)
            ct = np.clip(np.sin(t)*np.sin(b), -1, 1); th = np.arccos(ct); st = np.sqrt(np.maximum(1-ct**2, 1e-300))
            G[i] = 2*np.sum(w*(f(th)**2-(fp(th)*np.cos(t)*np.sin(b)/st)**2))/(2*np.pi)
    dG = np.gradient(G, s); n1 = np.sqrt(2*2*np.pi*np.trapezoid(dG**2*np.sin(beta), s))
    y, w = np.polynomial.legendre.leggauss(400); t = de*(y+1)/2; n2 = np.sqrt(2*2*np.pi*np.sum(w*de/2*fp(t)**2*np.sin(t)))
    return n1/n2, n2
print('bodies of revolution: eta, ratio(Prop 8) and ratio/eta^{1/4}')
for kind in ('cone', 'cut'):
    for e in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5): r, n2 = axial(kind, e, nb=1200); print('%-5s %8.0e   %.5f   %.4f' % (kind, e, r, r/e**.25))
