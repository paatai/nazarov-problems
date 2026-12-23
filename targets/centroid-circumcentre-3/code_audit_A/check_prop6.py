# Own tests for Proposition 6 (evidence only): pointwise inequalities, conditional means, and the minimum of (W-1)/eps.
import numpy as np, functools
print = functools.partial(print, flush=True)
rng = np.random.default_rng(8); Eg = np.sqrt(2/np.pi)
def lam_of(P):
    """some weights lam > 0 with lam@P = 0 (P built so that they are known)"""
    raise NotImplementedError
def conf(n, kind):
    """unit vectors with sum lam p = 0 in R^n; first coordinate = direction v; returns P, lam"""
    k = rng.integers(1, n+1)
    if kind == 0: r = rng.uniform(-1, 1, k)
    elif kind == 1: r = np.where(rng.random(k) < .5, 1, -1)*(1-10.**rng.uniform(-7, -1, k))
    else: r = np.r_[1-10.**rng.uniform(-9, -2), -(1-10.**rng.uniform(-6, -1)*np.ones(k))]; k += 1
    q = rng.normal(size=(k, n-1)); q *= (np.sqrt(1-r*r)/np.linalg.norm(q, axis=1))[:, None]; P = np.c_[r, q]; lam = rng.dirichlet(np.ones(k))
    if kind == 2: lam = np.r_[.5, .5*rng.dirichlet(np.ones(k-1))]
    z = -(lam@P); m = np.linalg.norm(z)
    if m > 1e-13: P = np.r_[P, [z/m]]; lam = np.r_[lam, m]
    return P, lam/lam.sum()
w1 = w2 = w5 = 9; n5 = 0
for t in range(60000):
    n = rng.integers(2, 8); P, lam = conf(n, t % 3); g = rng.normal(size=n)*rng.choice([.3, 1, 5]); a = P@g; A = lam@abs(a); x = rng.normal(size=n)*[1]+(np.eye(n)[0]*rng.choice([0, 3, 100])); x /= np.linalg.norm(x)*rng.uniform(1, 1.3); X = x@g
    w = max(a.max(), X)-min(a.min(), X); w1 = min(w1, w-2*A); w2 = min(w2, w-2*A-max(abs(X)-A, 0)**2/abs(X))
    # (4.5) with x-hat = v = e_1 and y > 0
    y = abs(g[0]); r = P[:, 0]; a = r*y+P[:, 1:]@g[1:]; X = y*rng.uniform(.9, 1); Jp = r > 0; mp = lam[Jp].sum(); mm = 1-mp; m = 1-lam@r**2
    if mp > 0 and mm > 1e-12 and m < .5 and abs(mp-mm) <= m+1e-12 and 4*(mp-mm)**2/(1-(mp-mm)**2) <= 1:
        Sp = lam[Jp]@a[Jp]/mp; Sm = -(lam[~Jp]@a[~Jp])/mm; Dp = lam[Jp]@abs(a[Jp]-Sp)/mp; Dm = lam[~Jp]@abs(-a[~Jp]-Sm)/mm
        Es = lam[Jp]@np.maximum(-a[Jp], 0)+lam[~Jp]@np.maximum(a[~Jp], 0); A = lam@abs(a); assert abs(A-2*mp*Sp-2*Es) < 1e-9*(1+A)
        w = max(a.max(), X)-min(a.min(), X); w5 = min(w5, w-2*A-(max(X-Sp, 0)/2+Dp/4+Dm/2-5*Es)); n5 += 1
print('smallest value of (4.1) %.1e, (4.2) %.1e, (4.5) %.1e (%d cases); all have to be >= -1e-14' % (w1, w2, w5, n5))
# conditional means for y in [10,11] and m < 0.01 against (4.7) = 0.18 m - 5.5 delta
low = 9
for t in range(400):
    n = rng.integers(2, 8); P, lam = conf(n, 2 if t % 2 else 1); m = 1-lam@P[:, 0]**2; eps = min(1, 2*(1+P[:, 0].min()))
    if m >= .01 or eps <= 0: continue
    dl = eps/1000; y = rng.uniform(10, 11); B = rng.normal(size=(20000, n-1))@P[:, 1:].T; a = P[:, 0]*y+B; X = (1-dl)*y; w = np.maximum(a.max(1), X)-np.minimum(a.min(1), X)
    low = min(low, (w-2*abs(a)@lam).mean()/(.18*m-5.5*dl))
print('smallest quotient E[w-2A | y]/(0.18 m - 5.5 delta): %.2f (has to be >= 1)' % low)
# the minimum of (W-1)/eps over configurations (x = v): evidence for a positive constant that does not depend on the dimension
for n in (2, 3, 5, 9, 17):
    N = 20000; G = rng.normal(size=(N, n)); best = 9; at = None
    for run in range(30):
        k = rng.integers(2, min(n, 8)+2)
        def build(Z):
            Q = Z/np.linalg.norm(Z, axis=1)[:, None]; l = lamb; z = -(l@Q); nz = np.linalg.norm(z); return (np.r_[Q, [z/nz]], np.r_[l, nz]/(l.sum()+nz)) if nz > 1e-9 else (Q, l)
        lamb = rng.dirichlet(np.ones(k-1)) if k > 1 else np.ones(1); Z = rng.normal(size=(k-1, n)); Z[:, 0] += rng.choice([-2, 0, 2], size=k-1)
        def val(Z):
            P, l = build(Z); eps = 1+P[:, 0].min()
            if eps < 1e-7: return 9., eps
            a = G@P.T; X = G[:, 0]; w = np.maximum(a.max(1), X)-np.minimum(a.min(1), X); return (w-2*abs(a)@l).mean()/(2*Eg)/min(eps, 1), eps
        v, e = val(Z); st = .5
        for it in range(250):
            Y = Z+st*rng.normal(size=Z.shape)*rng.choice([.05, 1]); u, f = val(Y)
            if u < v: Z, v, e = Y, u, f
            else: st = max(st*.99, .005)
        if v < best: best, at = v, e
    print('n = %2d: smallest (W-1)/eps found %.4f at eps = %.3g' % (n, best, at))
