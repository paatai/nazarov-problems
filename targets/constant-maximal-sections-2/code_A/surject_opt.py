# Curated by Paata Ivanisvili
# Look for low degree phi whose linearization has a right inverse in H^s with large s:
# maximise sigma_min (source norm H^s, target H^{s+1/2}, even degrees <= L2) over phi of degree <= Lphi.
import numpy as np, sys, time
from sphere_lm import Sph
L = int(sys.argv[1]); cls = sys.argv[2]; Lphi = int(sys.argv[3]); s = float(sys.argv[4]); L2 = int(sys.argv[5]); T = float(sys.argv[6]); seed = int(sys.argv[7])
F = Sph(L, cls, 0.0); idx = np.nonzero(F.deg <= Lphi)[0]; I = F.dv <= L2; B = F.B[I]
wt = (F.dv[I]*(F.dv[I]+1.0))[:, None]**((s+0.5)/2); ws = (F.dk[None, :])**(-s/2)
# precomputed trilinear tensor: V-coefficient of B(b_p, b_q), p low
A = F.A; T3 = np.zeros((len(idx), B.shape[0], F.n))
for p, i in enumerate(idx): T3[p] = wt*(B @ np.einsum('ij,ijk->ik', A[:, :, i], A))*ws
mean3 = np.array([[F.Wu @ np.sum(A[:, :, i]*A[:, :, j], 1) for j in idx] for i in idx])
dv = F.dv[I]
def smin(x, L2b=None):
    x = x/np.sqrt(x @ mean3 @ x); M = np.tensordot(x, T3, 1)
    if L2b is not None: M = M[dv <= L2b]
    G = M @ M.T
    return np.sqrt(max(np.linalg.eigvalsh(G)[0], 1e-30))
rng = np.random.default_rng(seed); best = []
t0 = time.time(); print("setup", len(idx), "parameters", B.shape, flush=True)
def expo(x): return np.log(smin(x, 10)/smin(x))/np.log(L2/10)
while time.time()-t0 < T:
    x = rng.normal(size=len(idx))/F.deg[idx]; f = smin(x); step = 0.3
    fails = 0
    while fails < 60 and time.time()-t0 < T:
        y = x+step*np.linalg.norm(x)*rng.normal(size=len(x))/np.sqrt(len(x))/F.deg[idx]*3; g = smin(y)
        if g > f: x, f = y, g; fails = 0; step = min(step*1.3, 0.5)
        else: fails += 1; step *= 0.93
    x = x/np.sqrt(x @ mean3 @ x); best.append((f, expo(x), x)); print("sigma_min %.4f exponent %.2f" % (f, expo(x)), "deg3 share %.2f" % np.sqrt(np.sum((F.dk[idx]*x**2)[F.deg[idx] == 3])/np.sum(F.dk[idx]*x**2)), "%.0fs" % (time.time()-t0), flush=True)
best.sort(key=lambda t: -t[0]); np.save('/tmp/n110/best_%s_%d_%.1f.npy' % (cls, Lphi, s), best[0][2]); print("best", best[0][:2])
