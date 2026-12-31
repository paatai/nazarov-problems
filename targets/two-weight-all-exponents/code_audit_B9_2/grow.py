# Curated by Paata Ivanisvili
# Continuation of local_tests.py: start from the best configuration found with few points, add one sigma-point and one w-point of small mass at a time (on random scales), and continue the hill climbing.
# If the constant in Theorem B20 were infinite, one would expect the largest quotient to keep growing with the number of points.
import numpy as np, sys, time
from local_tests import flat, plane
def insert(z, ns, nw, model, rng):
    if model == 'flat': x, y, v, u, lw, ls = np.split(z, np.cumsum([nw, ns, nw, ns, nw]))
    else: X, Y, lw, ls = z[:2*nw].reshape(nw, 2), z[2*nw:2*nw+2*ns].reshape(ns, 2), z[2*nw+2*ns:3*nw+2*ns], z[3*nw+2*ns:]
    if model == 'flat':
        p = np.r_[x, y]; q = np.r_[v, u]; new = []
        for _ in range(2): i = rng.integers(len(p)); j = rng.integers(len(p)); r = (abs(p[i]-p[j])+1e-3)*np.exp(rng.normal()*2); new.append((p[i]+r*rng.choice([-1, 1]), q[i]+(q[j]-q[i])*rng.normal()+.01*rng.normal()))
        return np.r_[x, new[0][0], y, new[1][0], v, new[0][1], u, new[1][1], lw, lw[rng.integers(nw)]-3*rng.random(), ls, ls[rng.integers(ns)]-3*rng.random()]
    P = np.r_[X, Y]; new = []
    for _ in range(2): i = rng.integers(len(P)); j = rng.integers(len(P)); r = (np.linalg.norm(P[i]-P[j])+1e-3)*np.exp(rng.normal()*2); new.append(P[i]+r*rng.normal(size=2))
    return np.r_[np.r_[X, new[0][None]].ravel(), np.r_[Y, new[1][None]].ravel(), lw, lw[rng.integers(nw)]-3*rng.random(), ls, ls[rng.integers(ns)]-3*rng.random()]
def improve(f, z, ns, nw, goal, sec, rng):
    c = f(z, ns, nw, 0)[goal]; t0 = time.time(); h = .5; it = 0
    while time.time()-t0 < sec:
        y = z.copy(); m = rng.random(len(z)) < rng.choice([1.2/len(z), 3/len(z), .3]); y[m] += h*rng.normal(size=m.sum())*np.where(rng.random(m.sum()) < .5, 1, np.abs(y[m])); it += 1; n = f(y, ns, nw, 0)[goal]
        if np.isfinite(n) and n > c: z, c = y, n; h = min(h*1.4, 2)
        else: h = h*.97 if h > 1e-3 else .5
    return z, c, it
if __name__ == '__main__':
    model, goal, start, end, sec, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]); f = {'flat': flat, 'plane': plane}[model]; rng = np.random.default_rng(seed); m = start; cand = []
    for _ in range(5):
        z = np.r_[np.cumsum(np.exp(rng.normal(size=2*m)*1.5))[rng.permutation(2*m)], rng.normal(size=2*m), rng.normal(size=2*m)*2] if model == 'flat' else np.r_[rng.normal(size=4*m), rng.normal(size=2*m)*2]
        cand.append(improve(f, z, m, m, goal, sec, rng)[:2])
    z, c = max(cand, key=lambda t: t[1]); line = ['%d: %.3f' % (2*m, c)]
    while m < end:
        tries = [insert(z, m, m, model, rng) for _ in range(60)]; vals = [f(t, m+1, m+1, 0)[goal] for t in tries]; m += 1; order = np.argsort(vals)[::-1][:2]
        z, c = max((improve(f, tries[i], m, m, goal, sec*(1+m/8), rng)[:2] for i in order), key=lambda t: t[1]); line.append('%d: %.3f' % (2*m, c))
    print('%s, %s, seed %d: number of points: largest quotient:  %s' % (model, ('||T||^2/TL^2', 'A_P^2/TL^2')[goal], seed, ',  '.join(line)), flush=True)
