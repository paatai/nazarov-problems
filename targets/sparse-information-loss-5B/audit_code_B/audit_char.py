# Curated by Paata Ivanisvili
# Characteristic of the weights of Propositions 2, 3, 4 (n = 1) over a dense set of intervals.
# All end points are taken from a grid that is geometrically refined at every singular point.
import numpy as np, sys
def refine(centers, scales, dmin, npd=5):
    """points c +- geometric distances from dmin*scale to scale"""
    pts = []
    for c, s, d in zip(centers, scales, dmin):
        r = np.geomspace(d*s, s, int(npd*np.log2(1/d))+2); pts += [c+r, c-r, np.array([c])]
    return np.unique(np.concatenate(pts))
def cumint(f, x):
    """cumulative integrals with 6-point Gauss on every cell"""
    g, wg = np.polynomial.legendre.leggauss(6)
    a, b = x[:-1], x[1:]; h = (b-a)/2; m = (a+b)/2
    v = sum(wq*f(m+h*t, m, h*t) for t, wq in zip(g, wg))*h
    return np.concatenate([[0], np.cumsum(v)])
def sup_char(x, W, S, exps, Pexp):
    best = 0; n = len(x)
    for i in range(n-1):
        l = x[i+1:]-x[i]; val = (W[i+1:]-W[i])/l
        for s, e in zip(S, exps): val = val*((s[i+1:]-s[i])/l)**e
        k = np.argmax(val)
        if val[k] > best: best = val[k]; arg = (x[i], x[i+1+k])
    return best**(1/Pexp), arg
def prop2(q, J, C2=2.0):
    m = len(q); P = 1/sum(1/t for t in q); r = m*P; rho = .01; al = 1+P/2; de = J**-2.0
    L0 = int(np.ceil(C2*np.log2(J))); idx = np.arange(2, J-L0+1)
    # work with relative coordinates at the peaks to avoid cancellation
    x = [0.0]; cen = [0.0]+[2.0**-i for i in idx]; sc = [4.0]+[2.0**-i/2.0 for i in idx]; dm = [2.0**-(J+4)]+[de/8]*len(idx)
    pts = refine(cen, sc, dm, 4); extra = np.array([s*(1+t*rho) for s in 2.0**-idx for t in (-1, 1)])
    pts = np.unique(np.concatenate([pts, extra, 2.0**-np.arange(0, J+1), [-1.0, 1.0]]))
    def sig0(y):
        a = np.abs(y); a2 = np.maximum(a, 2.0**-J)
        return np.where(a > 1, 1/J, np.maximum(1/(J*a2), 2.0**-J/a2**2))
    def g(y):
        a = np.abs(y); i = np.clip(np.round(-np.log2(np.maximum(y, 1e-300))), 2, None); z = np.abs(y*2.0**i-1)
        ok = (y > 0) & (i <= J-L0) & (z <= rho)
        return np.where(ok, (np.maximum(z, de)/rho)**-al, 1.0)
    fW = cumint(lambda y, *_: sig0(y)**(1-r)*g(y), pts)
    fS = [cumint(lambda y, *_, t=t: sig0(y)*g(y)**(-1/(t-1)), pts) for t in q]
    k, arg = sup_char(pts, fW, fS, [P*(1-1/t) for t in q], P)
    return k/J**(m+1-1/P), arg, len(pts)
def tree(J, L):
    """centres c_I with levels; positions are relative so that differences are exact enough"""
    lam = 2.0**-L; lev = [np.array([0.0])]
    for k in range(J): lev.append(np.sort(np.concatenate([lev[-1]-lam**k/4, lev[-1]+lam**k/4])))
    return lam, lev
def treeweights(J, L, kind, q):
    m = len(q); P = 1/sum(1/t for t in q); r = m*P; lam, lev = tree(J, L); rho = .01
    chi = J**.5 if P >= 2 else J**(1-1/P)
    de = chi**-4 if kind == 3 else J**-P
    cen = []; sc = []; dm = []
    for k in range(J+1):
        for c in lev[k]:
            cen.append(c); sc.append(lam**k/2); dm.append(min(de*rho, .001) if k <= J-2 else .05)
            if k > 0: cen.append(c); sc.append(lam**(k-1)/8); dm.append(lam)
    pts = refine(cen, sc, dm, 2); pts = pts[np.abs(pts) <= .5]
    ext = np.concatenate([lev[k]+s*lam**k*rho for k in range(J-1) for s in (-1, 1)]+[np.array([-3, -1, -.5, .5, 1, 3.0])])
    pts = np.unique(np.concatenate([pts, ext]))
    pts = pts[np.concatenate([[True], np.diff(pts) > 1e-15])]
    def base(y):
        k = np.zeros(y.shape, int); c = np.zeros(y.shape); inside = np.abs(y) <= .5
        for lv in range(J):       # descend while in a child ball
            lk = lam**k; act = inside & (k == lv); s = np.where(y > c, 1., -1.); cc = c+s*lk/4
            go = act & (np.abs(y-cc) <= lam*lk/2); c = np.where(go, cc, c); k = np.where(go, k+1, k)
        lk = lam**k; d = np.minimum(np.abs(y-c-lk/4), np.abs(y-c+lk/4)); d = np.maximum(d, lam*lk/2*(1-1e-9))
        w0 = np.where(k == J, 2.0**(-J+1)/(lk/2), 2.0**-k/(J*L*d))
        w0 = np.where(k == J-1, 2.0**-k*np.maximum(1/(J*L*d), (lam*lk/2)/d**2), w0); w0 = np.where(inside, w0, 1/(J*L))
        z = np.abs(y-c)/lk; pk = inside & (k <= J-2) & (z <= rho)
        return w0, np.where(pk, np.maximum(z, de)/rho, 1.0)
    if kind == 3:
        gg = [1+(1/(1-1/t))/4 for t in q]            # n + q_j'/4
        fw = lambda y, *_: base(y)[0]*base(y)[1]**sum(P*(1-1/t)*e for t, e in zip(q, gg))
        fs = [lambda y, *_, e=e: base(y)[0]**(-1/(r-1))*base(y)[1]**(-e) for e in gg]
        pred = (J*L)**(1/P)*chi**m; ex = [P*(1-1/t) for t in q]
    else:
        fw = lambda y, *_: base(y)[0]**(1-r)*base(y)[1]**-1.5
        fs = [lambda y, *_: base(y)[0]*base(y)[1]**(1.5/(r-1))]; ex = [r-1]
        pred = ((J*L)**(r-1)*J**(P/2))**(1/P)
    W = cumint(fw, pts); S = [cumint(f, pts) for f in fs]
    k, arg = sup_char(pts, W, S, ex, P); return k/pred, arg, len(pts)
if __name__ == "__main__":
    print("Prop. 2: sup characteristic / J^{m+1-1/P}")
    for q in ([4., 2.], [4., 4.], [1.5, 6.], [3., 3., 3.]):
        print("  q =", q, [round(float(prop2(q, J)[0]), 4) for J in (20, 40, 80, 160)], flush=True)
    print("Prop. 3 (P>=2) and first example of 6.5 (P<2): sup characteristic / predicted size")
    for q in ([4., 4.], [3., 6.], [2.5, 2.5], [3., 2.8]):
        print("  q =", q, [round(float(treeweights(J, 4, 3, q)[0]), 4) for J in (4, 5, 6, 7, 8)], flush=True)
    print("Prop. 4 (P<=2): sup characteristic / predicted size")
    for q in ([2.5, 2.5], [4., 4.], [3., 2.8], [6., 6., 6.]):
        print("  q =", q, [round(float(treeweights(J, 4, 4, q)[0]), 4) for J in (4, 5, 6, 7, 8)], flush=True)
