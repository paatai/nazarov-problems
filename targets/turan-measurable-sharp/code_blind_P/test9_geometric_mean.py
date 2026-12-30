# Curated by Paata Ivanisvili
# Test 9: products of N two-term factors with ARBITRARY real h_k:  log|p(t0)| - mean_E log|p| <= N log(2e|I|/|E|).
# One factor suffices (add over k).  I=[0,1].  (a) density claim m(r) <= 2 r/r0;  (b) worst E = sublevel set of the factor.
import numpy as np
rng = np.random.default_rng(9)
n = 200000; t = (np.arange(n)+.5)/n
wa = wb = wc = -9.; best = None
for it in range(6000):
    h = 10**rng.uniform(-2, 2.3) if rng.random() < .8 else 2*np.pi*rng.integers(1, 6)*(1+rng.normal(0, .02))
    d = 2*np.pi/h; x = rng.uniform(0, 1) if rng.random() < .7 else rng.uniform(-d, d+1); t0 = rng.choice([rng.random(), 0., 1.])
    tt = t[::20]; nn = tt.size
    dist = np.abs((tt-x+d/2) % d - d/2); r0 = abs((t0-x+d/2) % d - d/2)
    if r0 < 1e-3*min(1, d): continue
    r = r0*np.linspace(.02, 1, 40); m = np.array([(dist < q).mean() for q in r]); wa = max(wa, float((m - 2*r/r0).max()))
    # (b) exact: E={dist<q}, beta=m(q); int_E log S = beta log S(q) - int_0^q m(r)(pi/d)cot(pi r/d)dr, m(r) exact, log-spaced r
    q = np.exp(np.linspace(np.log(1e-7*min(d, 1)), np.log(min(d/2*(1-1e-9), 2)), 3000)); zz = x + d*np.arange(np.floor((-q[-1]-x)/d)-1, np.ceil((1+q[-1]-x)/d)+2)
    M = np.zeros(q.size)
    for y in zz: M += np.clip(np.minimum(y+q, 1)-np.maximum(y-q, 0), 0, None)
    g = M*(np.pi/d)/np.tan(np.pi*q/d)*q; lq = np.log(q); I0 = M[0]                      # m(r)cot ~ m(r)/r near 0: first piece = m(q0)
    J = I0 + np.concatenate([[0], np.cumsum((g[1:]+g[:-1])/2*np.diff(lq))]); ok = M > 1e-6
    e = (np.log(np.sin(np.pi*r0/d)) - np.log(np.sin(np.pi*q/d)) + J/np.maximum(M, 1e-300) - np.log(2*np.e/np.maximum(M, 1e-300)))[ok]
    if e.size and e.max() > wb: wb = float(e.max()); k = int(np.argmax(e)); best = (float(h), float(x), float(t0), float(M[ok][k]))
print("(a) max of m(r) - 2 r/r0 (grid error 1/10000 per end point allowed):", wa)
print("(b) max of log|f(t0)| - mean_E log|f| - log(2e/|E|):", wb, " at (h,x,t0,|E|) =", best)
# (c) products with several different h_k, random unions of intervals
for it in range(6000):
    N = rng.integers(2, 6); h = 10**rng.uniform(-1, 2, N); c = rng.random(); w = 10**rng.uniform(-2, 0)
    x = c+w*(rng.random(N)-.5); en = np.sort(np.clip(c+3*w*(rng.random(2*rng.integers(1, 5))-.5), 0, 1)); tt = t[::50]
    lp = np.log(np.abs(np.sin(h[None]*(tt[:, None]-x[None])/2))+1e-300).sum(1); In = np.zeros(tt.size, bool)
    for a, b in en.reshape(-1, 2): In |= (tt >= a) & (tt <= b)
    if In.sum() < 40: continue
    wc = max(wc, float(lp.max()-lp[In].mean()-N*np.log(2*np.e/In.mean())))
print("(c) products, random E: max of log(LHS/RHS):", wc)
