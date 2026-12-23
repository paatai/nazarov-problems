# Curated by Paata Ivanisvili
# Test, not part of the proof: Lemma 2, Case B. P lies in L = {B(w,.) = 0} with w timelike or null (w in the closed past cone),
# 0 is in conv P; in the null case sometimes -w/|w| belongs to P. Check (i) and (ii).
import numpy as np
from scipy.optimize import linprog
from ballfun import Fixed
rng = np.random.default_rng(11)
for d in (3, 4, 6):
    Pq = Fixed(d); h, rho = float(Pq.h.mid()), float(Pq.rho.mid()); res = {'timelike': [0, 0, 0], 'null': [0, 0, 0], 'null with -w': [0, 0, 0]}
    for kind in res:
        while res[kind][0] < 40:
            v = rng.normal(size=d); v /= np.linalg.norm(v); e = rng.normal(size=d); e -= (e@v)*v; e /= np.linalg.norm(e)
            w = -v + e*np.sqrt(rho)*(rng.uniform(0, .97) if kind == 'timelike' else 1)
            B = np.eye(d) - (1 + rho)*np.outer(v, v); nrm = B@w
            pts = rng.normal(size=(d + 1, d)); pts -= np.outer(pts@nrm, nrm)/(nrm@nrm)
            if kind == 'null with -w': pts[0] = -w
            pts /= np.linalg.norm(pts, axis=1)[:, None]
            lp = linprog(rng.normal(size=d + 1), A_eq=np.vstack([pts.T, np.ones(d + 1)]), b_eq=np.r_[np.zeros(d), 1])
            if lp.status != 0: continue
            I = np.where(lp.x > 1e-9)[0]
            if kind == 'null with -w' and 0 not in I: continue
            lam = lp.x[I]; p = pts[I]; assert (np.linalg.norm(p + 0*lam[:, None], axis=1) > .99).all()
            q = np.einsum('ij,jk,ik->i', p, B, p)
            if kind == 'null with -w': p, lam = p[1:], lam[1:]/lam[1:].sum(); q = q[1:]
            if (p@v < 0).any() and (q[p@v < 0] <= 1e-9).any(): continue      # single cone case
            x = lam@p; a = p - x; aa = np.einsum('ij,jk,ik->i', a, B, a); assert (aa > 1e-12).all()
            n = a/np.sqrt(aa)[:, None]; S = p@B@n.T
            ok1 = (S[np.arange(len(p)), np.arange(len(p))] >= S.max(axis=1) - 1e-7).all()
            U = rng.normal(size=(3000, d))*.3 + v*rng.uniform(.4, 1.5, 3000)[:, None]; U /= np.linalg.norm(U, axis=1)[:, None]; U = U[U@v >= h]
            j = np.argmax(U@B@n.T, axis=1); bad = (np.einsum('ij,jk,ik->i', p[j], B, U) < -1e-7).sum()
            r = res[kind]; r[0] += 1; r[1] += len(U); r[2] += int(bad) + int(not ok1)
    print('d', d, {k: '%d configurations, %d directions, violations %d' % tuple(r) for k, r in res.items()})
