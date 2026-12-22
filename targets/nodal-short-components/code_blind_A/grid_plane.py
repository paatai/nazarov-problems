# Independent check of the definition: count short nodal components of g + T cos(y_1+phi) on a grid (no local expansion used).
# g = sum of N random plane waves.  Each nodal domain (connected component of {u>0} or {u<0}) that is small and does not meet the
# border gets the length of its boundary by marching squares; annular domains are not nearly minimal, so they do not matter.
import numpy as np, sys, time
from scipy.ndimage import label
j = 2.404825557695773
def domain_lengths(u, hx, hy=None, wy=None):
    """lengths of the boundaries of all nodal domains not touching the border; hx: step in axis 1 (array broadcastable to cells), hy: step in axis 0."""
    hy = hx if hy is None else hy
    lp, npos = label(u > 0); lm, nneg = label(u <= 0); lab = np.where(u > 0, lp, npos+lm); nl = npos+nneg+1
    a, b, c, d = u[:-1, :-1], u[:-1, 1:], u[1:, 1:], u[1:, :-1]                   # corners: top-left, top-right, bottom-right, bottom-left
    s = (a > 0)*1+(b > 0)*2+(c > 0)*4+(d > 0)*8; cells = np.nonzero((s > 0) & (s < 15)); s = s[cells]
    a, b, c, d = (v[cells] for v in (a, b, c, d)); I, J = cells
    hx = np.broadcast_to(hx, u[:-1, :-1].shape)[cells]; hy = np.broadcast_to(hy, u[:-1, :-1].shape)[cells]
    with np.errstate(divide='ignore', invalid='ignore'):
        T = np.c_[a/(a-b), 0*a]; R = np.c_[0*a+1, b/(b-c)]; B = np.c_[d/(d-c), 0*a+1]; Lf = np.c_[0*a, a/(a-d)]
    H = np.c_[hx, hy]; seg = np.zeros(len(s)); L = np.zeros(nl)
    def add(mask, P, Q, corners):
        l = np.sqrt((((P-Q)*H)[mask]**2).sum(1))
        for (di, dj) in corners: np.add.at(L, lab[I[mask]+di, J[mask]+dj], l)
    TL, TR, BR, BL = (0, 0), (0, 1), (1, 1), (1, 0)
    add(np.isin(s, (1, 14)), Lf, T, (TL, TR)); add(np.isin(s, (2, 13)), T, R, (TR, TL)); add(np.isin(s, (4, 11)), R, B, (BR, TR))
    add(np.isin(s, (8, 7)), B, Lf, (BL, TL)); add(np.isin(s, (3, 12)), Lf, R, (TL, BL)); add(np.isin(s, (6, 9)), T, B, (TL, TR))
    bad = np.zeros(nl, bool); bad[np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])] = True; bad[0] = True
    return L, ~bad                                                              # saddle cells (5,10) are ignored: no small oval has them
def chi(L, eta): return np.clip((2*np.pi*j+eta-L)/(eta/2), 0, 1)
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); reps = int(sys.argv[2]); M, h, N = 1000, .16, 300
    Ts, etas = (0., .7, 1.), (.5, 1., 2.); x = h*np.arange(M); tot = []
    for rep in range(reps):
        w, f = 2*np.pi*rng.random((2, N)); amp = np.sqrt(2/N)
        g = np.real((amp*np.exp(1j*(np.outer(x, np.sin(w))+f)))@np.exp(1j*np.outer(np.cos(w), x)))
        row = []
        ph = 2*np.pi*rng.random()
        for T in Ts:
            L, ok = domain_lengths(g+T*np.cos(x+ph)[None, :], h); L = L[ok]
            row += [chi(L[L > 10], e).sum()/(h*(M-1)-5.5)**2 for e in etas]       # an oval of diameter ~5 must lie inside
        tot.append(row)
        if rep+1 in (20, 50, 100, 200, 300, 400, 600, 800) or rep+1 == reps:
            t = np.array(tot).reshape(-1, len(Ts), len(etas)); m = t.mean(0); n = len(t)
            print('fields=%d' % n)
            for ie, e in enumerate(etas):
                r = [(m[i, ie]/m[0, ie], (t[:, i, ie]-m[i, ie]/m[0, ie]*t[:, 0, ie]).std()/np.sqrt(n)/m[0, ie]) for i in range(1, len(Ts))]
                print('  eta=%.1f nu(0)=%.3e(%.1e)' % (e, m[0, ie], t[:, 0, ie].std()/np.sqrt(n)), ' '.join('nu(%.1f)/nu(0)=%.3f(%.3f)' % ((Ts[i+1],)+r[i]) for i in range(len(r))), flush=True)
