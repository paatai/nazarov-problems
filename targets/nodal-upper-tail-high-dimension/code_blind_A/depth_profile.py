# Curated by Paata Ivanisvili
# Evidence only. Bargmann-Fock field in the plane (m=2), unit squares: number of peaks per square (local extrema of F at which |F-l| is the maximum over the
# component of {F != l} that contains them) and the depths |F(p)-l| of the peaks, sorted. Tests the depth profile implied by the counting lemma:
# the i-th deepest peak has depth <= C exp(-c i^(1/m)).
import numpy as np, sys
from scipy import ndimage
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(seed)
L, h, deg = 6.0, 0.02, 40                      # square [-L,L]^2, grid step, degree of the truncated series
x = np.arange(-L, L+h/2, h); n = len(x)
from math import lgamma
# F = exp(-|x|^2/2) sum xi_ab x^a y^b / sqrt(a! b!), truncated at a,b <= N_t (enough for |x| <= L)
Nt = 120
a = np.arange(Nt+1); lf = np.array([lgamma(k+1) for k in a])
B = np.exp(-x[:, None]**2/2 + a*np.log(np.abs(x)[:, None]+1e-300) - lf/2)*np.where((x[:, None] < 0) & (a % 2 == 1), -1, 1)
B[np.abs(x) < 1e-12] = 0; B[np.abs(x) < 1e-12, 0] = 1
hist, deep = [], {}
for t in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
    F = B@rng.normal(size=(Nt+1, Nt+1))@B.T
    for l in (0.0, 1.0):
        G = F-l
        for sgn in (1, -1):
            U = sgn*G; lab, q = ndimage.label(U > 0)
            if q == 0: continue
            mx = ndimage.maximum(U, lab, np.arange(1, q+1)); pos = ndimage.maximum_position(U, lab, np.arange(1, q+1))
            bord = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
            for k in range(1, q+1):
                if k in bord: continue
                i, j = pos[k-1]; ci, cj = int(np.floor(x[i])), int(np.floor(x[j]))
                if abs(ci) > L-1.5 or abs(cj) > L-1.5: continue
                deep.setdefault((t, l, ci, cj), []).append(mx[k-1])
cells = (2*int(L-1.5)+1)**2
for l in (0.0, 1.0):
    K = [len(v) for (t, ll, _, _), v in deep.items() if ll == l]
    N = cells*(int(sys.argv[2]) if len(sys.argv) > 2 else 60); c = np.bincount(K, minlength=8)
    print("l=%.1f: peaks per unit square, frequency of k=1..7: %s (of %d squares), mean %.4f" % (l, [int(v) for v in c[1:8]], N, sum(K)/N))
    prof = {}
    for (t, ll, _, _), v in deep.items():
        if ll == l:
            for i, d in enumerate(sorted(v, reverse=True)): prof.setdefault((len(v), i+1), []).append(d)
    for k in sorted({kk for kk, _ in prof}):
        if k >= 2: print("   squares with %d peaks: median depth of the i-th deepest: %s" % (k, ["%.3g" % np.median(prof[(k, i)]) for i in range(1, k+1)]))
