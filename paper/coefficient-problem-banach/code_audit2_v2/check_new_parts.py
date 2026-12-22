# Curated by Paata Ivanisvili
# Paper audit 2, version 2: own tests of Sections 6 and 7 (evidence, not part of a proof).  Written from main.tex only.
import numpy as np
from mpmath import mp, mpf, log, exp, sqrt
from scipy.optimize import linprog
rng = np.random.default_rng(20261222); print('Curated by Paata Ivanisvili\n'); mp.dps = 30
# (1) every constant of Section 6
e_ = exp(1); ok = lambda name, c: print(('ok    ' if c else 'FAILS ')+name)
ok('24/23*6 < 16 ln(3/2)', mpf(24)/23*6 < 16*log(mpf(3)/2)); ok('6/(1-e^(-1/8)) <= 54', 6/(1-exp(-mpf(1)/8)) <= 54); ok('6 ln 108 <= 29', 6*log(108) <= 29); ok('29^(1/9) < 3/2', mpf(29)**(mpf(1)/9) < mpf(3)/2)
ok("kappa' >= 1/6 and 54/kappa' <= 324", exp(-mpf(1)/2)/3*(mpf(3)/2)**(-mpf(1)/9) >= mpf(1)/6); ok('ln 144 > 4, 4 ln 108 > 1, 1/144 <= 1/e', log(144) > 4 and 4*log(108) > 1 and mpf(1)/144 <= 1/e_); ok('(ln 2+1)/4 <= 1 (n >= 1 in (6.4))', (log(2)+1)/4 <= 1)
ok('9 eta^2 <= 1/4 and 6 eta <= 1/24 for eta <= 1/144', 9*mpf(1)/144**2 <= mpf(1)/4 and 6*mpf(1)/144 <= mpf(1)/24); print('      kappa = ln2/ln(3/2) =', mp.nstr(log(2)/log(mpf(3)/2), 8))
# (2) Lemma 6.1 at random and adversarial configurations: mean of Phi(F+h), Phi(F-h) against Phi(F)-w/2.  factor=3 is the paper; other factors are controls.
def lemma61(cplx, eta, factor=3.0, gap=6.0):
    n = rng.integers(2, 40); a = np.exp(-rng.uniform(0, 6, n)); t = rng.uniform(.3, 2); tp = (1-gap*eta)*t; ph = lambda k: np.exp(2j*np.pi*rng.random(k)) if cplx else rng.choice([-1., 1.], k)
    u = a*t*np.where(rng.random(n) < .5, rng.uniform(0, 1, n), rng.uniform(.9, 1.3, n))*ph(n); bad = np.flatnonzero(np.abs(u) < tp*a)
    if not len(bad): return None
    B = bad[rng.random(len(bad)) < .8]; B = B if len(B) else bad[:1]; w = (a[B]**2).sum(); b = np.zeros(n); b[B] = a[B]/np.sqrt(w); mode = rng.integers(3); err = np.zeros(n)
    if mode == 0: err = rng.normal(size=n)
    elif mode == 1: err[B[np.argmin(a[B])]] = -1; out = np.setdiff1d(np.arange(n), B); err[out[:1]] = 1
    else:
        out = np.setdiff1d(np.arange(n), B); near = out[np.argsort(np.abs(np.abs(u[out])-tp*a[out]))[:3]] if len(out) else []; err[near] = 1; err[B[:1]] += -.3
    err *= eta/max(np.linalg.norm(err), 1e-300)*rng.choice([1, 1, rng.random()]); mod = np.abs(b+err); mod *= 1; mod = np.where(np.abs(mod-b) <= np.abs(err)+1e-15, mod, b); f = mod*ph(n)
    assert ((np.abs(f)-b)**2).sum() <= eta**2*(1+1e-9); h = factor*t*np.sqrt(w)*f; phi = lambda s: np.minimum(1, (np.maximum(t-s, 0)/(gap*eta*t))**2); P = lambda v: (a**2*phi(np.abs(v)/a)).sum()
    return ((P(u+h)+P(u-h))/2-P(u)+w/2)/w
for cplx in (False, True):
    for eta in (1/6.001, 1/40, 1/144): r = [x for x in (lemma61(cplx, eta) for _ in range(20000)) if x is not None]; print('(2) %s eta=%.4f: %d cases, largest (mean-Phi+w/2)/w = %.4f (must be <= 0)' % ('complex' if cplx else 'real   ', eta, len(r), max(r)))
for fac, gap in ((1.0, 6.0), (3.0, 1.0)): r = [x for x in (lemma61(False, 1/40, fac, gap) for _ in range(20000)) if x is not None]; print('    control, factor %.0f instead of 3, 1-%.0f eta instead of 1-6 eta: largest value %.3f' % (fac, gap, max(r)))
# (3) Proposition 6.3 / Step 1 of Theorem 8(a) as a program in coordinates: h is prescribed by its coefficient vector, the norm by the bound 3 t w^(1/2)
def iterate(eta, n=3000, stages=14, shifts=True):
    a = np.exp(-rng.uniform(0, 1, n)*rng.choice([3, 12, 40], n)); a *= np.exp(-.5)/np.linalg.norm(a); u = a*rng.uniform(-2, 2, n)*rng.choice([0, 1, 1e3], n) if shifts else np.zeros(n); t, rho, norm, worst, hist, steps = 1.0, np.exp(-1), 0.0, 0.0, [], 0
    for k in range(stages):
        hist.append((t, rho, u.copy(), norm)); tp = (1-6*eta)*t; cost = 0.0
        while True:
            bad = np.abs(u) < tp*a; w = (a[bad]**2).sum()
            if w <= rho**1.5: break
            b = np.where(bad, a/np.sqrt(w), 0); er = np.zeros(n); i = np.flatnonzero(bad); j = np.flatnonzero(~bad)      # adversary: spend the whole error on making as much mass as possible fail again
            if rng.random() < .75 or not len(j):
                o = i[rng.permutation(len(i))] if rng.random() < .5 else i[np.argsort(-a[i])]; c2 = np.cumsum(b[o]**2)*(.34**2); keep = o[c2 <= eta**2]; er[keep] = -.34*b[keep] if len(keep) else 0
                if not len(keep): er[i[np.argmin(a[i])]] = -1
                sg = -np.sign(u); sg[sg == 0] = 1
            else: q = j[np.argsort(np.abs(np.abs(u[j])/a[j]-t))[:200]]; er[q] = a[q]; sg = -np.sign(u); sg[sg == 0] = 1
            er *= min(1, eta/np.linalg.norm(er)) if np.linalg.norm(er) > eta or len(j) == 0 or not (er < 0).any() else 1; er = er*(eta/np.linalg.norm(er) if not (er < 0).any() else 1); m = np.maximum(b+er, 0); f = m*(sg if rng.random() < .5 else rng.choice([-1., 1.], n)); assert ((np.abs(f)-b)**2).sum() <= eta**2*(1+1e-9); h = 3*t*np.sqrt(w)*f; ph = lambda v: (a**2*np.minimum(1, (np.maximum(t-np.abs(v)/a, 0)/(6*eta*t))**2)).sum(); p0, p1, p2 = ph(u), ph(u+h), ph(u-h); assert min(p1, p2) <= p0-w/2+1e-15; u = u+h if p1 <= p2 else u-h; cost += 3*t*np.sqrt(w); steps += 1
        worst = max(worst, cost/(6*t*rho**.25)); norm += cost; t, rho = tp, rho**1.5
    low = min((np.abs(u)/(a/3*np.log(np.e/a)**(-16*eta)))[a > 0]); return worst, norm, low, steps
for eta in (1/144, 1/400): r = [iterate(eta) for _ in range(12)]; print('(3) eta=1/%d: %d stages x 12 runs, %d steps; largest cost/(6 t rho^(1/4)) = %.3f, largest norm %.2f <= 54, smallest |z+x_j(F)|/(claimed bound) = %.2f >= 1' % (round(1/eta), 14, sum(x[3] for x in r), max(x[0] for x in r), max(x[1] for x in r), min(x[2] for x in r)))
# (4) Proposition 11: V = polytope conv{+-p_i} with interior points, ||y|| = max|<p_i,y>|; a with no v in Lambda V, |v_j| >= a_j; b^tau by linear programming; exact conditional expectations along simulated paths
def btau(P, a, tau, Lam):                                     # maximize sum a_j b_j subject to Lam*||tau b|| <= 1, b >= 0; feasible for the proof if the value is > 1
    A = np.vstack([P*tau, -P*tau])*Lam; r = linprog(-a, A_ub=A, b_ub=np.ones(len(A)), bounds=[(0, None)]*len(a), method='highs'); return (r.x/(-r.fun), -r.fun) if r.status == 0 else (None, 0)
def mart(P, a, Lam, c, paths=40):
    nrm = lambda y: np.abs(P@y).max(); m = len(a); cache = {}; mx = [0, 0]; S = []
    for _ in range(paths):
        tau = rng.choice([-1., 1.], m); D = np.zeros(m); s = q = 0.0
        while s < Lam:
            k = tuple(tau)
            if k not in cache: cache[k] = btau(P, a, tau, Lam)
            b, val = cache[k]; assert b is not None and val > 1 and nrm(tau*b) < 1/Lam; tt = 1/(b/a).sum(); pr = tt*b/a; assert tt <= 1+1e-12 and abs(pr.sum()-1) < 1e-9; drift = -2*tt*tau*b; inc = np.array([nrm(-2*tau[j]*a[j]*np.eye(m)[j]-drift) for j in range(m)]); cond = (pr*inc**2).sum(); assert cond >= c*c*tt-1e-12; q += cond; s += tt
            D = D+drift; j = rng.choice(m, p=pr/pr.sum()); tau = tau.copy(); tau[j] *= -1; mx = [max(mx[0], nrm(tau*a-D)), max(mx[1], nrm(D))]
        S.append(q)
    return mx, np.mean(S)
for m, Lam in ((9, 2.0), (12, 2.0), (16, 3.0)):
    a = np.ones(m)/np.sqrt(m); P = np.eye(m); r = mart(P, a, Lam, 1.0); print('(4) V = l^1 ball, m=%d, Lambda=%.1f < L(V)=%.2f: max ||W|| = %.2f <= 4, max ||D|| = %.2f <= 3, sum of conditional second moments %.2f >= c^2 Lambda = %.2f' % (m, Lam, np.sqrt(m), *r[0], r[1], Lam))
done = 0
while done < 6:
    m = int(rng.integers(9, 13)); P = np.vstack([np.eye(m)*rng.uniform(.75, 1, m), .3*rng.normal(size=(4, m))/np.sqrt(m)]); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]; c = min(1, np.abs(P).max(0).min()); Lam = 2/c; a = np.abs(rng.normal(1, .15, m)); a /= np.linalg.norm(a)
    if any(btau(P, a, rng.choice([-1., 1.], m), Lam)[1] <= 1.01 for _ in range(60)): continue
    try: r = mart(P, a, Lam, c, 15)
    except AssertionError: continue
    done += 1; print('    random V, m=%d, c=%.2f, Lambda=2/c=%.2f: max ||W|| = %.2f, max ||D|| = %.2f, second moments %.2f >= %.2f' % (m, c, Lam, *r[0], r[1], c*c*Lam))
# (5) Step 1 of Proposition 10 on random hypergraphs whose graph on the heavy vertices is a forest: |sum_E s_j b_j| <= eps sqrt n
def signs(n, eps, edges, b):
    m = len(b); B = np.flatnonzero(b > eps/(2*np.sqrt(n))); inB = np.zeros(m, bool); inB[B] = True; E = [e for e in range(len(edges)) if inB[edges[e]].sum() >= 2]; adj = {j: [e for e in E if j in edges[e]] for j in B}; s = np.zeros(m); usedE = set()
    for root in B:
        if s[root]: continue
        s[root] = 1; st = [root]
        while st:
            j = st.pop()
            for e in adj[j]:
                if e in usedE: continue
                usedE.add(e); els = [i for i in edges[e] if inB[i]]; fixed = [i for i in els if s[i]]
                if len(fixed) != 1: return None                      # a cycle
                p = s[fixed[0]]*b[fixed[0]]
                for i in els:
                    if not s[i]: s[i] = -1 if p > 0 else 1; p += s[i]*b[i]; st.append(i)
    s[s == 0] = 1; return s
worst, cnt = 0, 0
for _ in range(3000):
    eps = rng.uniform(.5, .95); n = int(np.ceil(4/eps**2)); m = int(rng.integers(8*n, 40*n)); edges = [rng.choice(m, n, replace=False) for _ in range(int(rng.integers(2, 14)))]; k = int(rng.integers(1, 4*n/eps**2)); b = np.zeros(m); idx = rng.choice(np.unique(np.concatenate(edges)), min(k, len(np.unique(np.concatenate(edges)))), replace=False); b[idx] = rng.exponential(size=len(idx))**2; b += 1e-3*rng.random(m); b /= np.linalg.norm(b); s = signs(n, eps, edges, b)
    if s is None: continue
    cnt += 1; worst = max(worst, max(abs((s[e]*b[e]).sum()) for e in edges)/(eps*np.sqrt(n)))
print('(5) %d configurations without cycles: largest |sum_E s_j b_j|/(eps sqrt n) = %.3f <= 1' % (cnt, worst))
