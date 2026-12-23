# Precise comparison of nu_eta(0): grid count (exact border weights, two resolutions, 1200 waves) against the Kac-Rice formula (8.1).
import numpy as np, sys
from scipy.ndimage import label, find_objects
mode, seed, reps = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); etas = (.5, 1., 2.); rng = np.random.default_rng(seed)
if mode == 'kacrice':
    from direct_b import oval_length, chi
    from model_b import weights
    m = 8; w = weights(m); N = 200000; out = []
    for b in range(reps):
        A = np.zeros((m+1, N), complex); A[0] = rng.normal(size=N)
        for k in range(2, m+1): A[k] = (rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2)
        z = A/A[0].real; i = np.nonzero((w[2:, None]*np.abs(z[2:])**2).sum(0) < 7)[0]; z = z[:, i].copy(); z[0] = 1; z[1] = 0
        # 192 rays: with 48 rays narrow necks are missed, which gives +1% at eta = 2
        L = np.nan_to_num(oval_length(z, m, N=192), nan=99.); wt = (A[0, i].real**2-np.abs(A[2, i])**2)/(4*np.pi)
        out.append([(wt*chi(L, e)).sum()/N for e in etas])
    out = np.array(out); print('Kac-Rice  ', ' '.join('eta=%.1f: %.4e(%.1e)' % (e, out[:, q].mean(), out[:, q].std()/np.sqrt(reps)) for q, e in enumerate(etas)), flush=True)
else:
    from grid_plane import domain_lengths, chi
    M, h, N = 1000, .16, 1200; x = h*np.arange(M); out = []
    def count(u, h):
        L, ok = domain_lengths(u, h); lp, npos = label(u > 0); lm, nneg = label(u <= 0)
        ob = find_objects(lp)+find_objects(lm); S = h*(u.shape[0]-1); r = np.zeros(len(etas))
        for l in np.nonzero(ok & (L > 10) & (L < 2*np.pi*2.404825557695773+max(etas)))[0]:
            a, b = ob[l-1]; W1 = (a.stop-a.start)*h; W2 = (b.stop-b.start)*h       # width of the oval (between grid lines): number of points * h on average
            r += np.array([chi(L[l], e) for e in etas])/((S-W1)*(S-W2))
        return r
    for q in range(reps):
        w, f = 2*np.pi*rng.random((2, N)); g = np.real((np.sqrt(2/N)*np.exp(1j*(np.outer(x, np.sin(w))+f)))@np.exp(1j*np.outer(np.cos(w), x)))
        out.append(np.r_[count(g, h), count(g[::2, ::2], 2*h)])
        if (q+1) % 100 == 0 or q+1 == reps:
            t = np.array(out); print('grid n=%d' % (q+1), ' '.join('eta=%.1f: h=.16 %.4e(%.1e), h=.32 minus h=.16 %.1e(%.1e)' % (e, t[:, i].mean(), t[:, i].std()/np.sqrt(q+1), (t[:, 3+i]-t[:, i]).mean(), (t[:, 3+i]-t[:, i]).std()/np.sqrt(q+1)) for i, e in enumerate(etas)), flush=True)
