# Curated by Paata Ivanisvili
# n = 1, finite measures sigma, w with common point masses.  Kernels: H = 1/(x-y), abs = 1/|x-y|, osc = |x-y|^{-1+3i} (complex, |k| = 1/|x-y|).  k(x,x) = 0.
# TL = largest quotient of the LOCAL tests for ONE interval (these are among the quadratic tests): ||1_R T_a 1_R||_{L^p(w)}/sigma(R)^{1/p} and ||1_R T_a^* 1_R||_{L^p'(sigma)}/w(R)^{1/p'}, all intervals R, 41 smooth truncations a.
# goal tail:     sup_t sigma_t^{1/p'} (sum_{x != t} w_x |x-t|^{-p})^{1/p} / TL            (Lemma 1 of B11)
# goal disjoint: sup w(E)^{1/p} sigma(F)^{1/p'} / (TL |Q|), E, F disjoint in an interval Q   ((1.1) of B11)
# goal norm:     sup_a ||T_a||_{L^2(sigma) -> L^2(w)} / TL, p = 2 only                       (Theorem B22, p = 2)
# goal whole:    sup w(Q)^{1/p} sigma(Q)^{1/p'} / (TL |Q|)   (Lemma 2 of B8 for whole cubes; false with common point masses, see F1)
import numpy as np, sys, time
def chi(s): t = np.clip(s-1, 0, 1); return t**3*(10-15*t+6*t*t)
def norm(F, m, q):                                # rows: (sum_j m_j |F_j|^q)^{1/q}, scaled so that powers neither overflow nor underflow
    F = np.where(m > 0, np.abs(F), 0.); M = F.max(1); return M*(m*(F/np.where(M > 0, M, 1.)[:, None])**q).sum(1)**(1/q)
def quot(z, nc, ns, nw, ker, p, goal):
    q = p/(p-1); pos = z[:nc+ns+nw]; c, y1, x1 = pos[:nc], pos[nc:nc+ns], pos[nc+ns:]; y = np.r_[c, y1]; x = np.r_[c, x1]; s = np.exp(z[nc+ns+nw:2*nc+2*ns+nw]); w = np.exp(z[2*nc+2*ns+nw:])
    d = x[:, None]-y[None]; r = np.abs(d); off = r > 0; R0 = np.where(off, r, 1.)
    if r[off].min() < 1e-9*r.max(): return -1.
    k = np.where(off, 1/R0, 0.)*{'H': np.sign(d), 'abs': 1., 'osc': np.exp(3j*np.log(R0))}[ker]
    P = np.unique(pos); i, j = np.triu_indices(len(P)); lo, hi = P[i][:, None], P[j][:, None]; ms = ((y >= lo) & (y <= hi)).astype(float); mw = ((x >= lo) & (x <= hi)).astype(float)
    A = np.r_[0, np.geomspace(r[off].min()/2, r.max(), 40)]; TL = 0; N = 0; sR = (ms*s).sum(1); wR = (mw*w).sum(1); gs, gw = sR > 0, wR > 0
    for a in A:
        ka = k*chi(r/a) if a > 0 else k; f = norm((ms*s) @ ka.T, mw*w, p); g = norm((mw*w) @ ka, ms*s, q)
        TL = max(TL, (f[gs]/sR[gs]**(1/p)).max(), (g[gw]/wR[gw]**(1/q)).max())
        if goal == 'norm': N = max(N, np.linalg.norm(np.sqrt(w)[:, None]*ka*np.sqrt(s), 2))
    if not np.isfinite(TL) or TL < 1e-200: return -1.
    if goal == 'norm': return N/TL
    if goal == 'tail': Z = np.where(off, 1/R0, 0.); return max((s**(1/q)*norm(Z.T, np.broadcast_to(w, Z.T.shape), p)).max(), (w**(1/p)*norm(Z, np.broadcast_to(s, Z.shape), q)).max())/TL
    L = (hi-lo)[:, 0]; ok = L > 0
    if goal == 'whole': return ((wR**(1/p)*sR**(1/q))[ok]/L[ok]).max()/TL
    best = 0
    for b in range(2**nc):
        e = np.array([(b >> m) & 1 for m in range(nc)], float); E = (mw[:, :nc]*w[:nc]*e).sum(1)+(mw[:, nc:]*w[nc:]).sum(1); F = (ms[:, :nc]*s[:nc]*(1-e)).sum(1)+(ms[:, nc:]*s[nc:]).sum(1); best = max(best, ((E**(1/p)*F**(1/q))[ok]/L[ok]).max())
    return best/TL
def climb(nc, ns, nw, ker, p, goal, sec, rng):
    m = nc+ns+nw; dim = m+2*nc+ns+nw; t0 = time.time(); best = 0; it = 0; arg = None
    while time.time()-t0 < sec:
        z = np.r_[np.cumsum(np.exp(rng.normal(size=m)*rng.uniform(0, 3)))[rng.permutation(m)], rng.normal(size=dim-m)*rng.choice([1, 4])]; c = quot(z, nc, ns, nw, ker, p, goal); bad = 0; h = 1.
        while bad < 250 and time.time()-t0 < sec:
            u = z.copy(); q = rng.random(dim) < rng.choice([1.3/dim, 4/dim]); u[q] += h*rng.normal(size=q.sum())*np.where(rng.random(q.sum()) < .5, 1, np.abs(u[q])); it += 1
            if np.abs(u[m:]).max() > 60: continue
            n = quot(u, nc, ns, nw, ker, p, goal)
            if np.isfinite(n) and n > c*(1+1e-6): z, c, bad = u, n, 0; h = min(h*1.3, 2)
            else: bad += 1; h = max(h*.97, 1e-3)
        if c > best: best, arg = c, z
    return best, it, arg
if __name__ == '__main__':
    sec = float(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); sizes = [tuple(map(int, a.split(','))) for a in sys.argv[3:]]
    for goal in ('tail', 'disjoint', 'norm', 'whole'):
        for ker in ('H', 'osc', 'abs') if goal != 'whole' else ('H',):
            for p in ((2.,) if goal in ('norm', 'whole') else (1.05, 1.2, 2., 5., 21.)):
                print('%-8s %-3s p = %.2f: ' % (goal, ker, p)+';  '.join('%d common + %d + %d points: %.3g' % (nc, ns, nw, climb(nc, ns, nw, ker, p, goal, sec, rng)[0]) for nc, ns, nw in sizes), flush=True)
