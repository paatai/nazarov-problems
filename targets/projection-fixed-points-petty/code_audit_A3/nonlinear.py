# Curated by Paata Ivanisvili
"""Hostile audit A3, the full operator.
(A) first-order formula T1_b = l T0 of Lemma 3 for random main classes, blocks 2+2, 3+1 (R^4), 3+2 (R^5), 3+3, 4+2 (R^6);
(B) random zonotopes K near L = C1+C2 in R^4 (tilts and additional vectors): r = F(Pi^2 K)/(c F(K)), F(K) = min over off-diagonal A of int Phi((1+A)v)dN_K, c = |Pi K|/|K|. A solution has r = 1;
(C) L = B^3 + [-1,1] in R^4: G(w)/(c_L Phi(w)) by Monte Carlo from the definition and from Lemma 4."""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize
from exact_r4 import star, Pi, vol, Sum, polygon

rng = np.random.default_rng(11)


def test_first_order(ma, mb, F, reps=60):
    """T in P_a; tuples: mb normals in P_b (ma vectors of P_a, mb-1 of P_b), ma-1 normals in P_a (ma-1 of P_a, mb of P_b)"""
    d = ma+mb; worst = 0
    for _ in range(reps):
        def vec(bl, k):
            u = np.zeros((k, d)); t = np.zeros((k, d)); s = slice(0, ma) if bl == 'a' else slice(ma, d); o = slice(ma, d) if bl == 'a' else slice(0, ma)
            x = rng.normal(size=(k, s.stop-s.start)); u[:, s] = x/np.linalg.norm(x, axis=1)[:, None]; t[:, o] = rng.normal(size=(k, o.stop-o.start)); return u, t
        n, n0, ell = [], [], []
        for i in range(d-1):
            inb = i < mb; ua, ta = vec('a', ma if inb else ma-1); ub, tb = vec('b', mb-1 if inb else mb); p = rng.permutation(d-1)
            n.append(star((np.vstack([ua, ub])+F*np.vstack([ta, tb]))[p])); n0.append(star(np.vstack([ua, ub])[p]))
            if inb: ell.append(np.linalg.solve(ua[:, :ma], ta[:, ma:]).T)
        p = rng.permutation(d-1); T = star(np.array(n)[p]); T0 = star(np.array(n0)[p])[:ma]
        nb = np.array(n0)[:mb, ma:]; L = np.linalg.solve(nb, np.array([nb[i]@ell[i] for i in range(mb)]))
        worst = max(worst, np.linalg.norm(T[ma:]/F-L@T0)/(np.linalg.norm(L@T0)+np.linalg.norm(T0)), np.linalg.norm(T[:ma]-T0)/np.linalg.norm(T0))
    return worst


def Fmin(L, V, A0=None):
    """min over off-diagonal A of sum Phi((1+A)v); smoothed L^1 problem, 2+2 blocks"""
    Va, Vb = V[:, :2], V[:, 2:]
    def f(x, dl):
        A = x[:4].reshape(2, 2); B = x[4:].reshape(2, 2); a = Va+Vb@B.T; b = Vb+Va@A.T
        pa, pb = a@L.Hv[0].T, b@L.Hv[1].T; qa, qb = np.sqrt(pa**2+dl**2), np.sqrt(pb**2+dl**2); Ha, Hb = qa.sum(1), qb.sum(1); s = Ha < Hb
        gb = ((pb/qb)@L.Hv[1])*(~s)[:, None]; ga = ((pa/qa)@L.Hv[0])*s[:, None]
        return np.where(s, Ha, Hb).sum(), np.r_[(gb.T@Va).ravel(), (ga.T@Vb).ravel()]
    x = np.zeros(8) if A0 is None else A0; sc = np.abs(V).max()
    for dl in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7): x = minimize(f, x, args=(dl*sc,), jac=True, method='L-BFGS-B', options=dict(maxiter=600, ftol=1e-15, gtol=1e-13)).x
    return f(x, 1e-12*sc)[0], x


def ratio(L, K):
    P = Pi(K); P = P[np.abs(P).sum(1) > 1e-14]; Q = Pi(P); c = vol(P)/vol(K); a = Fmin(L, K)[0]; b = Fmin(L, Q)[0]; return b/(c*a), a/L.Phi(np.eye(4)[:1]*0+1).sum()


if __name__ == '__main__':
    print('(A) relative error of T_b/F = l T0:')
    for ma, mb in ((2, 2), (3, 1), (1, 3), (3, 2), (2, 3), (3, 3), (4, 2), (2, 4)):
        e = [test_first_order(ma, mb, F) for F in (1e-4, 1e-6)]; print('  blocks %d+%d, T in the first: F=1e-4 %.1e, F=1e-6 %.1e' % (ma, mb, *e))
    print('(B) r = F(Pi^2 K)/(c F(K)) for random K near L = C1+C2 (min / median / max)')
    for name, k1, k2, irr in (('regular 3+3 lines', 3, 3, 0), ('irregular 3+3 lines', 3, 3, 1), ('irregular 4+3 lines', 4, 3, 1), ('regular 3 + parallelogram', 3, 2, 0), ('irregular 3 + parallelogram', 3, 2, 1), ('two parallelograms', 2, 2, 0)):
        for kind in ('tilts', 'extra vector', 'both'):
            R = []
            for t in range(12):
                L = Sum([polygon(k1, irr), polygon(k2, irr)]); K = L.A.copy(); eta = 10**rng.uniform(-4, -2.3)
                if kind != 'extra vector':
                    # tilts of all generators; every generator is split in two so that the law of the tilt is not a single map
                    K = np.vstack([K/2, K/2]) if len(K) <= 4 else K; K = K+eta*rng.normal(size=K.shape)*np.linalg.norm(K, axis=1)[:, None]
                if kind != 'tilts': K = np.vstack([K, eta*rng.normal(size=(1, 4))*np.exp(rng.normal(0, 1, 4))])
                R.append(ratio(L, K)[0])
            print('  %-28s %-13s %.4f %.4f %.4f' % (name, kind, min(R), np.median(R), max(R))); sys.stdout.flush()
    print('(C) L = B^3+[-s,s], nu_a uniform on S^2 (mass 1), nu_b of mass s')
    s = .8; M = 4_000_000
    def sph(k): x = rng.normal(size=(k, 3)); return x/np.linalg.norm(x, axis=1)[:, None]
    u, v, x, y, z = sph(M), sph(M), sph(M), sph(M), sph(M)
    absdet = np.abs(np.einsum('ij,ij->i', u, np.cross(v, x))); Za = absdet.mean(); h0 = math.pi/8*1.0
    crossmean = np.linalg.norm(np.cross(u, v), axis=1).mean(); H1 = crossmean/2      # H_a(p) = E|p.(u x v)| = |p| E|uxv|/2
    # volumes: K = r B^3 with h = 1/2 (nu uniform of mass 1), L = K x [-s,s]; Pi K = pi/4 B^3; Pi(K+[-s,s]) = 2s Pi K + |K| [-1,1]
    volK = 4/3*math.pi/8; cL = (4/3*math.pi*(2*s*math.pi/4)**3*2*volK)/(volK*2*s)
    # nu_a* : law of u x v; I_ab = s int min(|w_a.X| H_a(Y), |w_b| |X.Y|)
    X = np.cross(u, v); Y = x; W = []
    for ta in (0., .02, .3, 1., 3., 50., 1e9):
        # w = (e, tau) in units with H_a(w_a) = 1, H_b(w_b) = tau; Phi = min(1, tau)
        e = np.array([1/H1, 0, 0]); tau = max(ta, 1e-9)
        I = s*np.minimum(np.abs(X@e)*H1, tau*np.abs(np.einsum('ij,ij->i', X, Y))).mean(); W.append((tau, 3*I/(Za*s)/min(1, tau)))
    print('  Z_a %.5f (exact pi/8 = 0.39270), G/(c_L Phi) from Lemma 4:' % Za, ' '.join('tau=%.2g: %.4f' % q for q in W))
    # from the definition: 9 places; vectors from N0 = nu_a + nu_b by stratification over all assignments of blocks to the 8 other vectors
    def draw(b, k): return np.c_[sph(k), np.zeros(k)] if b == 0 else np.tile([0., 0, 0, 1], (k, 1))
    L0 = lambda V: np.minimum(H1*np.linalg.norm(V[:, :3], axis=1), np.abs(V[:, 3]))
    m = 60000; gam = 8/6
    for tau in (.3, 1., 3.):
        w = np.array([1/H1, 0, 0, tau]); tot = 0.
        # by symmetry w is in the first place of the first tuple (factor 9)
        for asg in itertools.product((0, 1), repeat=8):
            q = [np.tile(w, (m, 1))]+[draw(b, m) for b in asg]; ns = [star(np.stack(q[3*i:3*i+3], 1)) for i in range(3)]; val = L0(star(np.stack(ns, 1)))
            tot += s**sum(asg)*val.mean()
        print('  tau=%.1f: G/(c_L Phi) from the definition %.4f' % (tau, gam**4*9*tot/(cL*min(1, tau))))
