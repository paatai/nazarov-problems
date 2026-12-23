# Check of (b) on the sphere: regression of N_eta(f_n) on h_n for simulated spherical harmonics.
import numpy as np, sys
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
j = 2.404825557695773
def chi(L, eta): return np.clip((2*np.pi*j+eta-L)/(eta/2), 0, 1)
class Sphere:
    def __init__(s, n, step=.16):
        s.n = n; s.Nt = int(np.ceil(np.pi*n/step)); s.M = 2*s.Nt; s.h = np.pi/s.Nt; s.th = (np.arange(s.Nt)+.5)*s.h
        c, sn = np.cos(s.th), np.sin(s.th); m = np.arange(n+1)[:, None]
        P = np.zeros((n+1, s.Nt)); Pm = np.zeros_like(P); lg = np.log(sn); acc = 0.
        P[0] = 1.
        for l in range(n):                                                     # Theta_l^m -> Theta_{l+1}^m
            Pn = np.zeros_like(P); mm = m[:l+1]
            Pn[:l+1] = ((2*l+1)*c*P[:l+1]-np.sqrt(np.maximum(l*l-mm*mm, 0))*Pm[:l+1])/np.sqrt((l+1)**2-mm*mm)
            acc += .5*np.log((2*l+1)/(2*l+2)); Pn[l+1] = np.exp(acc+(l+1)*lg); Pm, P = P, Pn
        s.P = P; assert np.allclose(P[0]**2+2*(P[1:]**2).sum(0), 1, atol=1e-8)
    def field(s, rng):
        n = s.n; c = np.zeros((s.Nt, s.M//2+1), complex); c[:, 0] = rng.normal()*s.P[0]*s.M
        c[:, 1:n+1] = (s.P[1:]*((rng.normal(size=n)-1j*rng.normal(size=n))/np.sqrt(2))[:, None]).T*s.M
        return np.fft.irfft(c, s.M, axis=1)
    def lengths(s, f):
        n = s.n; lam = np.sqrt(n*(n+1)); u = np.c_[f, f[:, 0]]
        lp, a = label(f > 0); lm, b = label(f <= 0); lab = np.where(f > 0, lp, lm+a)-1; nl = a+b
        l0, l1 = lab[:, -1], lab[:, 0]; same = (f[:, -1] > 0) == (f[:, 0] > 0)
        nc, new = connected_components(coo_matrix((np.ones(same.sum()), (l0[same], l1[same])), shape=(nl, nl)), directed=False)
        lab = new[lab]; lab = np.c_[lab, lab[:, 0]]
        A, B, C, D = u[:-1, :-1], u[:-1, 1:], u[1:, 1:], u[1:, :-1]
        code = (A > 0)*1+(B > 0)*2+(C > 0)*4+(D > 0)*8; I, J = np.nonzero((code > 0) & (code < 15) & (code != 5) & (code != 10)); code = code[I, J]
        A, B, C, D = (v[I, J] for v in (A, B, C, D)); hx = s.h*np.sin(s.th[I]+s.h/2); L = np.zeros(nc)
        with np.errstate(all='ignore'):
            T = np.stack([A/(A-B), 0*A], 1); R = np.stack([0*A+1, B/(B-C)], 1); Bt = np.stack([D/(D-C), 0*A+1], 1); Lf = np.stack([0*A, A/(A-D)], 1)
        H = np.stack([hx, 0*hx+s.h], 1)
        for cs, P, Q, (p1, p2) in (((1, 14), Lf, T, ((0, 0), (0, 1))), ((2, 13), T, R, ((0, 1), (0, 0))), ((4, 11), R, Bt, ((1, 1), (0, 1))),
                                   ((8, 7), Bt, Lf, ((1, 0), (0, 0))), ((3, 12), Lf, R, ((0, 0), (1, 0))), ((6, 9), T, Bt, ((0, 0), (0, 1)))):
            k = np.isin(code, cs); l = np.sqrt((((P-Q)*H)[k]**2).sum(1))*lam
            for di, dj in (p1, p2): L += np.bincount(lab[I[k]+di, J[k]+dj], l, nc)
        L[np.unique(np.r_[lab[0], lab[-1]])] = 0                                # domains containing a pole: ignored
        return L
if __name__ == '__main__':
    n, reps, seed = map(int, sys.argv[1:4]); S = Sphere(n); rng = np.random.default_rng(seed); w = np.sin(S.th)*S.h*2*np.pi/S.M; rows = []
    etas = (.5, 1., 2.)
    for r in range(reps):
        f = S.field(rng); L = S.lengths(f); f2 = f*f
        rows.append([n*(n+1)*(w[:, None]*(f2*f2-6*f2+3)).sum()]+[chi(L[L > 10], e).sum() for e in etas])
        if (r+1) % 50 == 0 or r+1 == reps:
            X = np.array(rows); h = X[:, 0]; print('n=%d samples=%d Var(h_n)/(576 n^2 log n)=%.3f' % (n, r+1, h.var()/(576*n*n*np.log(n))))
            for i, e in enumerate(etas):
                N = X[:, i+1]; b = np.cov(N, h)[0, 1]/h.var(ddof=1); res = N-N.mean()-b*(h-h.mean()); se = res.std()/h.std()/np.sqrt(len(h))
                print('  eta=%.1f  E N/(4 pi n^2)=%.3e  slope=%.3e(%.1e)  slope/density=%.2f(%.2f)  corr=%.2f  Var N/n^2=%.4f' % (e, N.mean()/(4*np.pi*n*n), b, se, b/(N.mean()/(4*np.pi*n*n)), se/(N.mean()/(4*np.pi*n*n)), np.corrcoef(N, h)[0, 1], N.var()/n**2), flush=True)
