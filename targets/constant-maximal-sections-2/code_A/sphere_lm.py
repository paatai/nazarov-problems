# Curated by Paata Ivanisvili
# Search for smooth odd phi on S^2 with V_phi = const, in symmetry classes, larger degree, Levenberg-Marquardt.
# objective: sum_{n>=2} (n(n+1))^sigma |proj_n V|^2 / (mean V)^2
import numpy as np, sys, time
def legendre_all(L, z):
    # orthonormal (w.r.t. dz on [-1,1]) associated Legendre Pbar[m][k](z), and d/dtheta derivative
    s = np.sqrt(np.maximum(1-z*z, 1e-300)); P = {}; 
    pmm = np.full_like(z, np.sqrt(0.5))
    for m in range(0, L+1):
        if m > 0: pmm = pmm*s*np.sqrt((2*m+1)/(2*m))
        P[(m, m)] = pmm
        if m < L: P[(m+1, m)] = np.sqrt(2*m+3)*z*pmm
        for k in range(m+2, L+1):
            a = np.sqrt((4*k*k-1)/(k*k-m*m)); b = np.sqrt(((k-1)**2-m*m)/(4*(k-1)**2-1))
            P[(k, m)] = a*(z*P[(k-1, m)]-b*P[(k-2, m)])
    return P, s
class Sph:
    def __init__(s, L, cls, sigma, kmin=3):
        s.L = L; s.cls = cls
        nz = L+1; x, w = np.polynomial.legendre.leggauss(2*nz); keep = x > 0; zu = x[keep]; wz = w[keep]
        if cls in ('D2', 'T'): nb = L+1; beta = (np.arange(nb)+0.5)*np.pi/2/nb; per = 2; 
        elif cls == 'S4': nb = L+1; beta = (np.arange(nb)+0.25)*np.pi/2/nb
        elif cls == 'C2': nb = 2*L+2; beta = (np.arange(nb)+0.25)*np.pi/nb
        elif cls[0] == 'R': nf = int(cls[1:]); nb = 2*(2*L//nf)+2; beta = (np.arange(nb)+0.25)*2*np.pi/nf/nb     # C_n rotation symmetry
        elif cls[0] == 'M': nf = int(cls[1:]); nb = 2*L//nf+2; beta = (np.arange(nb)+0.5)*np.pi/nf/nb             # D_n type: sin(n j beta) only
        else: nb = 2*L+2; nb = 4*L+1 if False else 2*(2*L)+2; nb = nb//2*2; nb = 2*L*2+2; nb = nb//1; beta = (np.arange(nb)+0.25)*2*np.pi/nb
        s.zu, s.beta = zu, beta
        Z, Bt = np.meshgrid(zu, beta, indexing='ij'); s.Wu = (np.repeat(wz[:, None], len(beta), 1)/len(beta)).ravel()  # weights sum = 1 (mean over sphere)
        Z = Z.ravel(); Bt = Bt.ravel(); S = np.sqrt(1-Z*Z)
        u = np.stack([S*np.cos(Bt), S*np.sin(Bt), Z], 1)
        e1 = np.stack([-np.sin(Bt), np.cos(Bt), 0*Bt], 1); e2 = np.cross(u, e1)
        na = L+1; al = (np.arange(na)+0.3)*np.pi/na; s.na = na
        th = e1[:, None, :]*np.cos(al)[None, :, None]+e2[:, None, :]*np.sin(al)[None, :, None]
        U = np.repeat(u[:, None, :], na, 1)
        th = th.reshape(-1, 3); U = U.reshape(-1, 3); s.Nu = len(Z)
        zt = np.clip(th[:, 2], -1, 1); bt = np.arctan2(th[:, 1], th[:, 0])
        P, sn = legendre_all(L+1, zt)
        et = np.stack([zt*np.cos(bt), zt*np.sin(bt), -sn], 1); eb = np.stack([-np.sin(bt), np.cos(bt), 0*bt], 1)
        ut = np.sum(U*et, 1); ub = np.sum(U*eb, 1)
        basis = []
        for k in range(kmin, L+1, 2):
            for m in range(0, k+1):
                if cls in ('D2', 'T'):
                    if m % 2 == 0 and m > 0: basis.append((k, m, 1))
                elif cls == 'S4':
                    if m % 4 == 2: basis += [(k, m, 0), (k, m, 1)]
                elif cls == 'C2':
                    if m % 2 == 0: basis += [(k, m, 0)]+([(k, m, 1)] if m > 0 else [])
                elif cls[0] == 'R':
                    if m % nf == 0: basis += [(k, m, 0)]+([(k, m, 1)] if m > 0 else [])
                elif cls[0] == 'M':
                    if m % nf == 0 and m > 0: basis += [(k, m, 1)]
                else: basis += [(k, m, 0)]+([(k, m, 1)] if m > 0 else [])
        s.basis = basis; s.deg = np.array([b[0] for b in basis])
        A = np.zeros((len(zt), len(basis)))
        for j, (k, m, t) in enumerate(basis):
            p = P[(k, m)]; nrm = np.sqrt(2.0) if m == 0 else 2.0     # mean-square one on the sphere
            c = np.sqrt((2*k+1)*(k*k-m*m)/(2*k-1.0)) if k > m else 0.0
            pd = (k*zt*p-(c*P[(k-1, m)] if k > m else 0))/sn          # d/dtheta Pbar_k^m
            if t == 0: f = np.cos(m*bt); g = -m*np.sin(m*bt)
            else: f = np.sin(m*bt); g = m*np.cos(m*bt)
            A[:, j] = nrm*(ut*pd*f+ub*p*g/sn)
        s.sel = None
        if cls == 'T':
            # invariant subspace of the cyclic permutation inside the D2 class
            rng = np.random.default_rng(1); q = rng.normal(size=(4*len(basis), 3)); q /= np.linalg.norm(q, axis=1)[:, None]
            Y1 = s.evalb(q); Y2 = s.evalb(q[:, [1, 2, 0]])
            C = np.linalg.lstsq(Y1, Y2, rcond=None)[0]
            Pr = (np.eye(len(basis))+C+C @ C)/3; Pr = (Pr+Pr.T)/2
            lam, Q = np.linalg.eigh(Pr); Q = Q[:, lam > 0.5]
            # keep degree structure
            Qs = []; dg = []
            for k in sorted(set(s.deg)):
                I = np.nonzero(s.deg == k)[0]; l2, q2 = np.linalg.eigh(Pr[np.ix_(I, I)])
                for i in np.nonzero(l2 > 0.5)[0]:
                    v = np.zeros(len(basis)); v[I] = q2[:, i]; Qs.append(v); dg.append(k)
            s.sel = np.array(Qs).T; A = A @ s.sel; s.deg = np.array(dg)
        A = A.reshape(s.Nu, na, -1); A -= A.mean(1, keepdims=True); s.A = A/np.sqrt(na)
        s.n = A.shape[2]
        # V basis
        PV, _ = legendre_all(2*L, zu)
        cols = []; dv = []
        for n in range(2, 2*L+1, 2):
            for m in range(0, n+1):
                if cls in ('D2', 'T'): ok = m % 2 == 0; tr = (0,)
                elif cls == 'S4': ok = m % 4 == 0; tr = (0, 1)
                elif cls == 'C2': ok = m % 2 == 0; tr = (0, 1)
                elif cls[0] == 'R': ok = m % nf == 0; tr = (0, 1)
                elif cls[0] == 'M': ok = m % nf == 0; tr = (0,)
                else: ok = True; tr = (0, 1)
                if not ok: continue
                for t in tr:
                    if m == 0 and t == 1: continue
                    f = np.cos(m*beta) if t == 0 else np.sin(m*beta)
                    cols.append((np.sqrt(2.0) if m == 0 else 2.0)*np.outer(PV[(n, m)], f).ravel()); dv.append(n)
        s.dv = np.array(dv); B = np.array(cols)            # rows: basis
        s.B = B*s.Wu[None, :]*((s.dv*(s.dv+1.0))**(sigma/2))[:, None]
        s.sigma = sigma
        s.dk = s.deg*(s.deg+1.0)
    def evalb(s, q):
        zt = q[:, 2]; bt = np.arctan2(q[:, 1], q[:, 0]); P, sn = legendre_all(s.L+1, zt)
        return np.array([(np.sqrt(2.0) if m == 0 else 2.0)*P[(k, m)]*(np.cos(m*bt) if t == 0 else np.sin(m*bt)) for (k, m, t) in s.basis]).T
    def V(s, c):
        a = s.A @ c; return np.sum(a*a, 1), a          # V = mean over C_u of (d_u phi - m)^2
    def resid(s, c):
        v, a = s.V(c); Jv = 2*np.einsum('ij,ijk->ik', a, s.A)
        mv = s.Wu @ v; gm = s.Wu @ Jv
        r = s.B @ v; J = s.B @ Jv
        return r/mv, J/mv-np.outer(r, gm)/mv**2, v/mv, mv
def LM(F, c, it=300, tol=1e-6, verbose=False):
    lam = 1e-3; r, J, v, mv = F.resid(c); f = r @ r
    for k in range(it):
        H = J.T @ J; g = J.T @ r; D = np.diag(H)+1e-14; D = D+1e-3*np.mean(D); ok = False
        for t in range(14):
            d = np.linalg.solve(H+lam*np.diag(D), -g); c2 = c+d
            v2, a2 = F.V(c2); r2 = F.B @ v2/(F.Wu @ v2); f2 = r2 @ r2
            if f2 < f: ok = True; break
            lam *= 4
        if not ok: break
        rel = (f-f2)/f; c = c2/np.sqrt(F.Wu @ v2); r, J, v, mv = F.resid(c); f = r @ r; lam = max(lam/6, 1e-13)
        if verbose and k % 10 == 0: print(k, f, lam, flush=True)
        if rel < tol or f < 1e-24: break
    return c, f, v
def report(F, c, f, v, tag):
    e = F.dk*c**2; tot = e.sum(); sp = [(k, np.sqrt(e[F.deg == k].sum()/tot)) for k in sorted(set(F.deg))]
    print(tag, "f=%.4e" % f, "J=f*(meanV/|grad|^2)^2=%.3e" % (f*(1/tot)**2), "V in [%.3f,%.3f]" % (v.min(), v.max()), "spec", " ".join("%d:%.0e" % x for x in sp), flush=True)
if __name__ == "__main__":
    L = int(sys.argv[1]); cls = sys.argv[2]; sigma = float(sys.argv[3]); seeds = int(sys.argv[4]); off = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    t = time.time(); F = Sph(L, cls, sigma)
    print("L", L, cls, "sigma", sigma, "unknowns", F.n, "V-coeffs", len(F.dv), "setup %.1fs" % (time.time()-t), flush=True)
    res = []
    for sd in range(off, off+seeds):
        rng = np.random.default_rng(sd); K = 3+rng.random()*L/3
        c = rng.normal(size=F.n)*np.exp(-F.deg/K)/F.deg
        c, f, v = LM(F, c); res.append((f, sd)); report(F, c, f, v, "seed %d (%.0fs)" % (sd, time.time()-t))
    res.sort(); print("best", res[:3])
