# Curated by Paata Ivanisvili
"""Attack on the theorem of constructor_A7.md with functions that have MANY peaks (clusters of clusters), n = 4, 5, p = n/(n-2).  Evidence only.
f(x) = sum_i a_i |x - y_i|^(2-n) phi_i(log|x - y_i|): each peak has a flux that grows like exp(gamma l), gamma = c*lambda, from its core up to a common cut-off radius; the positions form a random
hierarchical set (1 to 3 generations, 1 to 27 peaks).  This is the obstruction named in NOTE_endpoint.md for n >= 5: many small peaks that merge.
Integrals by Monte Carlo with importance sampling (density sum_i w_i |x - y_i|^(-n)); M_lambda f as a supremum over a finite set of radii and shifts (towards and away from the nearest peaks), so the gain is not
overestimated.  Compared with one peak with the same parameters."""
import numpy as np, sys, time
import two_peaks as tp
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 1)

def evaluate(tb, lam, Y, a, ls, lR, gam, M=2500, w=.15):
    n = tb.n; p = n/(n - 2); x = tb.x; m = len(Y)
    prof = [np.where(x < s, np.exp(gam*s + (n - 2)*(x - s)), np.exp(gam*x))*np.exp(-np.maximum(x - lR, 0)/w)*(x < lR + 12*w)*np.exp(-gam*lR) for s in ls]
    keys = {}; T = []
    for s, pr in zip(ls, prof):
        if s not in keys: keys[s] = tb.table(pr)
        T.append(keys[s])
    lo, hi = ls.min() - 2.5, lR + 2.0; wt = a**p*(lR - ls + 4) + 1e-3*a.max()**p; wt /= wt.sum()
    i = rng.choice(m, size=M, p=wt); d = rng.normal(size=(M, n)); d /= np.linalg.norm(d, axis=1)[:, None]; li = ls[i] - 2.5; X = Y[i] + d*np.exp(li + (hi - li)*rng.random(M))[:, None]
    D = np.linalg.norm(X[:, None, :] - Y[None], axis=2); area = 2*np.pi**(n/2)/__import__('math').gamma(n/2)
    dens = sum(wt[j]*(D[:, j] > np.exp(ls[j] - 2.5))*(D[:, j] < np.exp(hi))/(area*(hi - ls[j] + 2.5)*D[:, j]**n) for j in range(m))
    f = sum(a[j]*tb.value(prof[j], D[:, j]) for j in range(m)); F = f.copy(); near = np.argsort(D, axis=1)[:, :min(3, m)]; dmin = D.min(1)
    com = (a[:, None]*Y).sum(0)/a.sum(); dirs = [np.zeros((M, n))]
    for c in [Y[near[:, k]] for k in range(near.shape[1])] + [np.broadcast_to(com, X.shape)]:
        u = c - X; u = u/np.maximum(np.linalg.norm(u, axis=1), 1e-12)[:, None]; dirs += [u, -u, .5*u]
    scales = np.exp(np.concatenate([np.linspace(-2.5, -.3, 6), np.linspace(-.2, .5, 12), np.linspace(.7, 3., 7)])); base = [dmin] if m == 1 else [dmin, np.linalg.norm(X - com, axis=1)]
    for b in base:
        for q in scales:
            r = q*b
            for v in dirs:
                Z = X + lam*r[:, None]*v; F = np.maximum(F, sum(a[j]*tb.mean(T[j], np.linalg.norm(Z - Y[j], axis=1), r) for j in range(m)))
    A, B = (F**p - f**p)/dens, f**p/dens; J = A.mean()/B.mean(); err = np.std(A - J*B)/np.sqrt(M)/B.mean(); return J/lam, err/lam

def cluster(n, gens):
    Y = np.zeros((1, n)); size = 1.0; info = []
    for g in range(gens):
        k = rng.integers(2, 4); size *= np.exp(-rng.uniform(1.0, 5.0)) if g else 1.0; info.append((int(k), round(float(np.log(size)), 1)))
        Y = np.concatenate([y + size*rng.normal(size=(k, n)) for y in Y])
    return Y, info, np.log(size)

if __name__ == "__main__":
    for n in [int(q) for q in sys.argv[1].split(',')]:
        tb = tp.Tables(n, lo=-34.0, hi=16.0)
        for lam in [float(q) for q in sys.argv[2].split(',')]:
            t0 = time.time(); one, many = [], []
            for tr in range(int(sys.argv[3])):
                c = rng.uniform(1, 12); gam = c*lam; lR = rng.uniform(2.5, 6); gens = int(rng.integers(1, 4)); Y, info, small = cluster(n, gens); m = len(Y)
                ls = np.round(np.full(m, small - rng.uniform(1, min(1.5/lam/4, 14))), 2); a = np.ones(m) if rng.random() < .5 else rng.uniform(.05, 1, m)
                many.append(evaluate(tb, lam, Y, a, ls, lR, gam) + (c, m, info, lR)); one.append(evaluate(tb, lam, Y[:1]*0, a[:1], ls[:1], lR, gam) + (c,))
            r = np.array([z[0] for z in many]); s = np.array([z[0] for z in one]); k = int(r.argmin()); z = many[k]
            print(f"n={n} lambda={lam:.3f}, {len(r)} random clusters: min J/lambda = {r.min():.2f} (+-{z[1]:.2f}; {z[3]} peaks, growth {z[2]:.1f} lambda, generations (branching, log size) {z[4]}), median {np.median(r):.2f};"
                  + f"  one peak with the same parameters: min {s.min():.2f}, median {np.median(s):.2f};  cluster/one peak: min {np.min(r/s):.2f}, median {np.median(r/s):.2f};  {time.time() - t0:.0f} s", flush=True)
