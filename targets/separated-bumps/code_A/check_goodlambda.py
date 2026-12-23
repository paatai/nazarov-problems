# Curated by Paata Ivanisvili
# Numerical sanity check (not a proof) of the good-lambda step (Prop. 5.4 / 6.4 of constructor_A.md) in a regime where the set
# E_lambda = {H > 4 lambda, max summand <= lambda/2} is NOT empty: dyadic model in R^2 (4 children), D generations, families S with
# 2 of 4 children (so exactly 1/2-sparse, chains of length D+1), u nearly constant on coarse scales and rough on fine scales,
# v concentrated where H is large. Also tests the decomposition of Lemma 4.4 on sample points.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
D = 10; b = 4

def levels(m):
    out = [None]*(D+1); out[D] = m
    for k in range(D-1, -1, -1): out[k] = out[k+1].reshape(-1, b).mean(1)
    return out

def Phi_of(p, kind):
    if kind == 'log':
        be = 1.3/(p-1); return lambda t: t*(1+np.log(np.maximum(t, 1.0)))**be
    T = [0.0]+[2.0**(2.0**j) for j in range(0, 7)]
    m = np.maximum.accumulate([1.0]+[max(1.0, (2.0**j*(j+1)**2)**(1/(p-1))) for j in range(0, 7)])
    def f(t):
        r = np.zeros_like(t)
        for j in range(len(T)):
            hi = T[j+1] if j+1 < len(T) else np.inf
            r += m[j]*np.clip(np.minimum(t, hi)-T[j], 0, None)
        return r
    return f

def cascade(rough):                 # rough[k] = size of the oscillation at generation k
    m = np.ones(1)
    for k in range(D):
        w = np.exp(rough[k]*rng.normal(size=(m.size, b))); w /= w.mean(1, keepdims=True); m = (m[:, None]*w).ravel()
    return m

best = {}; nonempty = {}
for p in (1.5, 2.0, 3.0):
    a = (p-1)/2; G = lambda r: 1-r**(-a)
    for kind in ('log', 'kink'):
        Phi = Phi_of(p, kind)
        for trial in range(8):
            cut = int(rng.integers(5, D)); r = np.where(np.arange(D) < cut, rng.choice([.02, .08, .15]), rng.choice([.5, 1.2, 2.5]))
            u = cascade(r); U = levels(u); A = [np.full(b**k, np.inf) for k in range(D+1)]
            for lam in np.exp(np.linspace(np.log(.05), np.log(u.max()*30), 40)):
                lv = levels(Phi(u/lam))
                for k in range(D+1): A[k] = np.minimum(A[k], lam*(1+lv[k]))
            rho = [A[k]/U[k] for k in range(D+1)]; um = [U[k]*float(b)**-k for k in range(D+1)]
            S = [np.ones(1, bool)]
            for k in range(D):
                o = np.argsort(rng.random((b**k, b)), 1) < 2; S.append((o & S[k][:, None]).ravel())
            s = [U[0].copy()]; Lm = [U[0].copy()]
            for k in range(1, D+1):
                add = np.where(S[k], U[k], 0); s.append(np.repeat(s[k-1], b)+add); Lm.append(np.maximum(np.repeat(Lm[k-1], b), add))
            H, M = s[D], Lm[D]
            v = np.where(H > rng.choice([6, 8, 9]), 1.0, 1e-6)*cascade(np.full(D, rng.choice([0., .3]))); V = levels(v)
            v = v/max((V[k]*A[k]**(p-1)).max() for k in range(D+1))
            e = [um[k]*G(rho[k])-(um[k+1]*G(rho[k+1])).reshape(-1, b).sum(1) for k in range(D)]
            assert min(x.min() for x in e) > -1e-12
            for lam in np.linspace(.8, 4, 33):
                E = (H > 4*lam) & (M <= lam/2); lhs = lam**p*v[E].sum()/b**D
                if lhs <= 0: continue
                rhs = 0.0
                for k in range(D+1):
                    P = S[k] & (s[k]-U[k] <= lam) & (s[k] > lam) & (U[k] <= lam/2); rhs += (um[k]*rho[k]**(-(p-1))*P).sum()
                    if k < D: rhs += (e[k]*((s[k] > lam) & (s[k] <= 4*lam))).sum()
                key = (p, kind); nonempty[key] = nonempty.get(key, 0)+1
                if lhs/rhs > best.get(key, (0,))[0]: best[key] = (lhs/rhs, lam, E.mean(), max(x.max() for x in rho))
for p in (1.5, 2.0, 3.0):
    a = (p-1)/2; bb = 1/(2*p/(p-1)); c0 = 1-2**(-bb); cs = 1-2**(-a)*(1+a/2); C3 = 3*(4*(p+1))**p; C4 = 4**(p-1)*C3*max(2**p, c0**(-p)/cs)
    for kind in ('log', 'kink'):
        k = (p, kind); print('p=%.1f %-4s nonempty E_lambda: %d cases; max of LHS/RHS = %.3g (lambda=%.2f, |E|=%.3g, max rho=%.3g); proved bound C_4 = %.3g' % (p, kind, nonempty.get(k, 0), *best.get(k, (0, 0, 0, 0)), C4))
