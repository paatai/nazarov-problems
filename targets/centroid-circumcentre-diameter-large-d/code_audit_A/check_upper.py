# Own tests of the proof of Theorem 1 (b) (evidence only).
import numpy as np, functools
print = functools.partial(print, flush=True)
rng = np.random.default_rng(77)
# 1. the Lemma N <= delta Id, delta >= 1/(k-1), for random contact sets (also of low rank, with repeated and nearly equal points)
worst = 0; w2 = 9
for t in range(20000):
    n = rng.integers(1, 9); k = rng.integers(2, n+4); Q = rng.normal(size=(k, n))*np.exp(rng.normal(size=n)*rng.choice([0, 1.5])); Q /= np.linalg.norm(Q, axis=1)[:, None]; lam = rng.dirichlet(np.ones(k)*rng.choice([.2, 1, 5]))
    if t % 3 == 0 and k > 2: Q[1] = Q[0]+1e-3*rng.normal(size=n); Q[1] /= np.linalg.norm(Q[1])
    z = -(lam@Q); m = np.linalg.norm(z)
    if m > 1e-10: Q = np.r_[Q, [z/m]]; lam = np.r_[lam, m]
    lam = lam/lam.sum(); de = -(Q@Q.T).min(); N = (Q.T*lam)@Q; worst = max(worst, np.linalg.eigvalsh(N).max()/de); w2 = min(w2, de*(len(Q)-1))
print('1. max |N|/delta = %.6f (<= 1), min delta (k-1) = %.6f (>= 1)' % (worst, w2))
# 2. (4.5) with exact calculus on a grid, A = 1
b = np.linspace(0, 6, 600001); H = np.maximum(2-b, 0)/(b*b+1); dH = np.where(b < 2, (b*b-4*b-1)/(b*b+1)**2, 0)
print('2. max AH = %.6f, bH = %.6f, (2/A)b^2H = %.9f, |H\'|(b^2+A^2) = %.6f, H\' <= 0: %s' % (H.max(), (b*H).max(), (2*b*b*H).max(), (-dH*(b*b+1)).max(), (dH <= 0).all()))
# 3. (4.6) by automatic differentiation in complex step, random data (p_j, lam_j, g, x, J, A independent of the geometry of a body)
err = 0
for t in range(4000):
    n = rng.integers(2, 9); k = rng.integers(2, n+3); p = rng.normal(size=(k, n)); p /= np.linalg.norm(p, axis=1)[:, None]; lam = rng.dirichlet(np.ones(k)); J = rng.random(k) < .7
    if not J.any(): continue
    g = rng.normal(size=n)*.2; x = rng.normal(size=n)*.2; A = rng.uniform(.05, .6)
    def parts(x):
        l = (x-g)@p.T; a = (lam*l*l)[J].sum(); b = np.sqrt(a); h = (2*A-b)/(b*b+A*A) if b.real < 2*A else 0*b; return .5*(1-x@x), l, b, h
    u, l, b, h = parts(x); c = p@g; Hp = (b*b-4*A*b-A*A)/(b*b+A*A)**2 if b < 2*A else 0.
    lhs = 0
    for j in np.nonzero(J)[0]:
        y = p[j]-x; f = parts(x+1e-30j*y); lhs += lam[j]*(f[0]*f[3]*(f[1][j]+A)**2).imag/1e-30
    NJ = (p[J].T*lam[J])@p[J]; W = (lam*(l+A)**2)[J].sum(); be = np.array([(NJ@(x-g))@(p[j]-g)/b for j in range(k)])
    rhs = h*((1-2*u)*W-(lam*(c+l)*(l+A)**2)[J].sum())+2*u*h*(lam*(l+A)*(1-c-l))[J].sum()+u*Hp*(lam*(l+A)**2*(be-b))[J].sum(); err = max(err, abs(lhs-rhs)/(1+abs(rhs)))
print('3. (4.6): largest relative deviation %.1e' % err)
# 4. bodies: thin cones about a k-dimensional body Q (limit eps -> 0): x = (xi,y) in Q, weight (y-y0)^(n-1), n = d-k+1.  All terms are means over K.
def simplex(k):
    E = np.eye(k)-1/k; P = E@np.linalg.svd(E)[2].T[:, :k-1]; return P/np.linalg.norm(P, axis=1)[:, None]
def terms(d, x, w, p, lam, de, thr=None):
    """all quantities of Section 4; de is any number with <p_i,p_j> >= -de and <x,p_j> >= -u-de on K; standard error of the flux from 40 batches"""
    w = w/w.sum(); E = lambda f: (w*f).sum(); g = w@x; xp = x-g; u = .5*(1-(x**2).sum(1)); c = p@g; l = xp@p.T; J = c <= (d**-.5 if thr is None else thr); a = (l**2)@(lam*J); b = np.sqrt(a); ast = (l**2)@(lam*~J); A = 2/(d+2); e = l@(lam*J); La = lam[J].sum()
    H = np.maximum(2*A-b, 0)/(b*b+A*A); Hp = np.where(b < 2*A, (b*b-4*A*b-A*A)/(b*b+A*A)**2, 0); L = l+A; W = (L**2)@(lam*J); tau = E(u)+.5*E((xp**2).sum(1))+de/2
    be = (xp@((p[J].T*lam[J])@p[J]))@(p-g).T/np.maximum(b, 1e-300)[:, None]
    div = -(H*((1-2*u)*W-((c+l)*L**2)@(lam*J))+2*u*H*((L*(1-c-l))@(lam*J))+u*Hp*((L**2*(be-b[:, None]))@(lam*J))-d*u*H*W)/A
    M = len(w)//40*40; q = (w*div)[:M].reshape(40, -1).sum(1)/w[:M].reshape(40, -1).sum(1); se = q.std()/np.sqrt(39)
    R = E(H*(((c+l)*L**2)@(lam*J)))+2*E(u*H*((L*(c+l))@(lam*J)))+2*np.sqrt(de)*E(u*abs(Hp)*W); br = 2*A*(1-La)+4*E(abs(e))+2*E(u*H*abs(e))+R
    return dict(g=np.linalg.norm(g), tau=tau, flux=E(div), se=se, L43=tau-(E(u)+E(b)+E(ast)/(2*de)), L44=(1-La)*E(ast)-E(e*e), L47=E(u)+2*E(u*H*abs(e))+R-E(H*W), L48=E(u)+E(b)-(2*A-br), theta=d*de, ups=d*E(u), uu=E(u*u)/E(u)**2, La=La, ess=1/(w**2).sum()/len(w))
def regular(d, k, H0, N):   # facets inclined: y <= H0 k min(beta_j) (planes through the facets of P x {0}); H0 = inf: the bodies of Theorem 1 (a)
    P = simplex(k); n = d-k+1; X = []; Wt = []; got = 0
    while got < N:
        B = rng.exponential(size=(N, k)); B /= B.sum(1)[:, None]; xi = B@P; m = np.sqrt(np.maximum(1-(xi**2).sum(1), 0)); y = m*rng.random(N)**(1/n); ok = y <= H0*k*B.min(1); X.append(np.c_[xi, y][ok]); Wt.append((m**n)[ok]); got += ok.sum()
        if ok.mean() < 1e-3: return None
    return np.concatenate(X), np.concatenate(Wt), np.c_[P, np.zeros(k)], np.ones(k)/k, 1/(k-1)
print('4. regular contact simplex, inclination H0/k (inf: Theorem 1 (a)); 2A = 4/(d+2)')
print('     d   k  H0/k   |g|/D   d(1-sqrt2 r)  sqrt(d)(4-..)  flux/A (s.e.)      (4.3)    (4.7)    (4.8)   (th-1)(up-1)  Eu^2/(Eu)^2  eff.sample')
for d in (6, 10, 20, 50, 100, 200, 400):
    N = 400000 if d < 60 else 100000 if d < 150 else 30000
    for k, c in ((max(3, d//2), np.inf), (max(3, d//2), 3.), (max(3, d//2), 1.), (max(3, d//4), np.inf), (max(3, d//4), 1.)):
        r = regular(d, k, c*k, N)
        if r is None: continue
        t = terms(d, *r); rat = t['g']/np.sqrt(2*(1+r[4])); v = d*(1-np.sqrt(2)*rat)
        print('  %4d %3d %5.1f  %.5f   %.4f      %+.3f       %+.4f (%.4f)  %+.5f %+.5f %+.5f   %6.3f      %.3f       %.2f' % (d, k, c, rat, v, np.sqrt(d)*(4-v), t['flux'], t['se'], t['L43'], t['L47'], t['L48'], (t['theta']-1)*(t['ups']-1), t['uu'], t['ess']))
# 5. random contact points in R^k (not regular, unequal weights, also with <g,p_j> large), K = ball, <x,p_j> >= -u-de, y >= y0; exact inequalities (4.3), (4.4), (4.7), (4.8), flux
bad = dict.fromkeys(('L43', 'L44', 'L47', 'L48', 'flux'), np.inf); cnt = 0; mix = 0
for t in range(1500):
    k = rng.integers(2, 6); q = rng.integers(2, k+3); Q = rng.normal(size=(q, k)); Q[:, -1] = rng.choice([-.3, -.1, 0., 1.5], size=q)*rng.random(q); Q /= np.linalg.norm(Q, axis=1)[:, None]; lam = rng.dirichlet(np.ones(q)); z = -(lam@Q); m = np.linalg.norm(z)
    if m < 1e-6: continue
    p = np.r_[Q, [z/m]]; lam = np.r_[lam, m]/(1+m); de = max(-(p@p.T).min(), 0)*rng.choice([1, 1, 1.3]); y0 = min(p[:, -1].min(), 0.); d = k-1+int(rng.choice([2, 5, 15, 40])); n = d-k+1
    x = rng.normal(size=(150000, k)); x *= (rng.random(len(x))**(1/k)/np.linalg.norm(x, axis=1))[:, None]; u = .5*(1-(x**2).sum(1)); ok = ((x@p.T) >= -u[:, None]-de).all(1) & (x[:, -1] > y0); x = x[ok]
    if len(x) < 4000: continue
    w = (x[:, -1]-y0)**(n-1); w /= w.sum()
    if 1/(w**2).sum() < 1500: continue
    r = terms(d, x, w, p, lam, de, thr=rng.choice([d**-.5, .1, .3])); cnt += 1; mix += r['La'] < 1-1e-9
    for s_ in ('L43', 'L44'): bad[s_] = min(bad[s_], r[s_])
    for s_ in ('L47', 'L48'): bad[s_] = min(bad[s_], (r[s_])/(3*r['se']*2/(d+2)+1e-12))
    bad['flux'] = min(bad['flux'], r['flux']/r['se'])
print('5. %d random bodies (%d of them with contact points outside J): min of (4.3) %.1e, (4.4) %.1e; (4.7) and (4.8) in units of 3 s.e.: %.2f, %.2f (>= -1); flux in units of s.e.: %.2f' % (cnt, mix, bad['L43'], bad['L44'], bad['L47'], bad['L48'], bad['flux']))
