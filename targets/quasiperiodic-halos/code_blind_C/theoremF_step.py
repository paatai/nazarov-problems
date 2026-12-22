"""Curated by Paata Ivanisvili
Test of Section 7 of blind_reconstruction_C.md (evidence only).  For several theta in R^2 (also with rational relations and with a very
good simultaneous approximation) and several N: the best approximation j_1 of Step 1, the inequalities (7.1), (7.2), the identity
R_N n (a_beta+Gamma') = {k in a_beta+Gamma' : k/N in D_beta} of Step 3 for all beta (sampled), and the share of thin rows for the best
beta (rows: lines of Gamma' in the direction of a shortest basis vector)."""
import numpy as np

def dist(v):
    return np.sqrt(((v-np.rint(v))**2).sum(-1))

def F(y):                      # Hoelder 1/2, compact support, a thin "halo" far from the maximum
    r = np.hypot(y[..., 0]-.2, y[..., 1]+.1); q = np.hypot(y[..., 0]+.7, y[..., 1]-.6)
    return np.maximum(.9*np.sqrt(np.maximum(.35-r, 0)/.35), .02*np.sqrt(np.maximum(.2-q, 0)))

rho = 1.5; Z = .9; cF = Z/(8*rho); rng = np.random.default_rng(0)
g = (np.sqrt(5)-1)/2; liou = 1/7+1e-3*np.sqrt(2)
for name, th in (('generic', np.array([np.sqrt(2), np.sqrt(3)])), ('(sqrt2,0)', np.array([np.sqrt(2), 0.])), ('(g,g/2+1/3)', np.array([g, g/2+1/3])),
                 ('near (1/7,2/7)', np.array([liou, 2/7+1e-3*np.sqrt(3)]))):
    for N in (200., 777.7, 1400.):
        J = np.arange(1, int(np.sqrt(2)*N/(2*cF))+3); D = dist(J[:, None]*th); rec = np.minimum.accumulate(D); best = np.flatnonzero(np.r_[True, D[1:] < rec[:-1]])
        i = next(q for q, b in enumerate(best) if D[b] <= cF*J[b]/N); j1 = int(J[best[i]]); p1 = np.rint(j1*th).astype(int); eta0 = D[best[i-1]]
        r0 = p1/j1; sep = dist(np.arange(1, j1)[:, None]*r0).min() if j1 > 1 else 1.; lam = N*(th-r0)
        K = int(rho*N)+1; kx, ky = np.meshgrid(np.arange(-K, K+1), np.arange(-K, K+1), indexing='ij'); k = np.stack([kx, ky], -1)
        y = k/N; f = F(y); inside = np.hypot(y[..., 0], y[..., 1]) <= rho
        ph = np.mod(k@th, 1.); R = ph < f; cl = np.mod(k@p1, j1)            # coset number: beta = cl/j1
        beta = cl/j1; sel = (beta > Z/2) & (beta < 3*Z/4); Dset = inside & (f-y@lam > beta)
        bad = int((R[sel] != Dset[sel]).sum())
        # rows of Gamma' in the direction of its shortest vector w
        m = int(3*np.sqrt(j1))+3; a = np.stack(np.meshgrid(np.arange(-m, m+1), np.arange(-m, m+1), indexing='ij'), -1).reshape(-1, 2); a = a[(np.mod(a@p1, j1) == 0) & (np.abs(a).sum(1) > 0)]
        w = a[np.argmin((a**2).sum(1))]; share = []
        for b in rng.permutation(np.arange(int(np.ceil(Z/2*j1)), int(np.ceil(3*Z/4*j1))))[:40]:
            pts = k[(cl == b) & Dset]
            if len(pts):
                _, c = np.unique(pts@np.array([-w[1], w[0]]), return_counts=True); share.append((c < np.sqrt(c.max())).mean())
        print(f'{name:15s} N={N:7.1f} j1={j1:6d} |lambda|={np.hypot(*lam):.3f}<= {cF:.3f}  separation*N={sep*N:8.1f} (eta0/2*N={eta0*N/2:7.1f})  mismatches={bad}  shortest vector/N={np.hypot(*w)/N:.3f}  share of thin rows: best {min(share):.3f} mean {np.mean(share):.3f}')
