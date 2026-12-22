# Independent floating point sampling of the inequalities certified by verify.cpp (not part of the proof): formulas typed again from the report.
import numpy as np, sys
rng = np.random.default_rng(2); n = 200000; w1 = w2 = -9.; lines = [list(map(float, l.split())) for l in open('certificates.txt')]
for z in lines:
    k = int(z[0]); c1, c2, M, s0, L = z[1:6]; nl, N = int(z[6]), int(z[7]); v = z[8:]; lam, X, sg, kp = np.array(v[:nl]), np.array(v[nl:2*nl]), np.array(v[2*nl:2*nl+N+1]), np.array(v[2*nl+N+1:]); eps = np.sqrt(c2-1)
    def geo(w, g):
        a, b = 1+w, 1-w; P, Q = np.sqrt(a*a+g*g), np.sqrt(b*b+g*g)
        if k == 1: return a, b, P, Q, 1+2*g*g/(1-w*w), a*a/P, b*b/Q              # h_+-, h_+-
        return a, b, P, Q, 1+3*g*g/(1-w*w), a**3/P**2, b**3/Q**2                  # h_+-^2
    # step 1
    sc = np.exp(rng.uniform(-4, 0, n)); w = M*rng.uniform(-1, 1, n); g = np.minimum(8*(eps if k == 1 else np.sqrt(eps)), 3)*rng.uniform(0, 1, n)*sc; x = np.clip(6*eps, 0, .99)*rng.uniform(-1, 1, n)*np.exp(rng.uniform(-3, 0, n))
    a, b, P, Q, r, hp, hm = geo(w, g); fp, fm = P**4/(r*(1+x)**2), Q**4/(r*(1-x)**2)
    if k == 2: fp, fm = fp/a, fm/b
    for l, y in zip(lam, X):
        ok = (fp+fm-l*(hp+hm) <= 2*c2-2*l)&(hp >= 1-M)&(hm >= 1-M)
        if ok.any(): w1 = max(w1, ((2*c2-2*l-fp+l*hp-y)[ok]).max()/eps)
    # step 2
    w = M*rng.uniform(0, 1, n); g = np.minimum(8*eps, 3)*rng.uniform(0, 1, n)*np.exp(rng.uniform(-3, 0, n)); y = np.clip(1+min(8*eps, 1)*rng.uniform(-1, 1, n), 1e-3, 2-1e-3); a, b, P, Q, r, hp, hm = geo(w, g)
    Fp, Fm = (np.minimum(2*c2, (lam[:, None]*h+X[:, None]).min(0)) for h in (hp, hm)); bp, bm = P**4/Fp, Q**4/Fm
    if k == 2: bp, bm = bp/a, bm/b
    ok = (hm >= 1-M)&(bm/y+bp/(2-y) <= 2*r)&(Fm > 0)&(Fp > 0); nd = M*np.arange(N+1)/N; s, ka = np.interp(w, nd, sg), np.interp(w, nd, kp); i = np.minimum((w/M*N).astype(int), N-1); ds, dk = np.diff(sg)[i]*N/M, np.diff(kp)[i]*N/M
    if k == 1: e = a*P+b*Q-2; br = (2*b-b*b*Q*Q/(Fm*y)-y)/Q; gr = g
    else: e = P+Q-2; br = (b-.5*b*Q*Q/(Fm*y)-.5*y)/Q; gr = 2*g
    G = L*e-ds*g*g/Q+s*br+np.sqrt(1+2*(dk*gr)**2)-1-2*s0*ka; w2 = max(w2, (G[ok]/(eps*w[ok]+g[ok]**2)).max()*1.)
print("largest value of the step 1 expression / sqrt(c-1): %.3g; largest value of the step 2 expression (scaled): %.3g  (both must be <= 0)" % (w1, w2))
