# Curated by Paata Ivanisvili
# Sanity check of Claim 5 (random plane wave, m = 2, K = J_0): the projection of N_R(l) to the second chaos should be
# (1/2) l c(l) int_{Lambda_R} (F^2 - 1) dx (1 + o(1)),  c = -nu'.  We regress N_R on T = int (F^2 - 1) and compare the slope with
# -(1/2) l nu'(l), nu' from symmetric differences of the mean count.  Excursion sets {F >= l}, 4-neighbour components.
import numpy as np, sys
from scipy.ndimage import label
R = float(sys.argv[1]); samples = int(sys.argv[2]); h = float(sys.argv[3]); seed = int(sys.argv[4])
levels = [float(a) for a in sys.argv[5].split(',')]; d = 0.1
rng = np.random.default_rng(seed)
n = int(round(R/h)) + 1; x = np.arange(n)*h
Nh = int(1.42*R/2) + 30                       # half circle, aliasing term J_{2 Nh} negligible on the window
th = np.pi*(np.arange(Nh) + 0.5)/Nh
A = np.exp(1j*np.outer(x, np.cos(th))).astype(np.complex64); B = np.exp(1j*np.outer(x, np.sin(th))).astype(np.complex64)
def count(mask):
    lab, k = label(mask)
    if k == 0: return 0
    e = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return k - np.count_nonzero(e)
L = sorted({round(l + s*d, 6) for l in levels for s in (-1, 0, 1)})
cnt = {l: np.zeros(samples) for l in L}; T = np.zeros(samples)
for i in range(samples):
    c = (rng.normal(size=Nh) - 1j*rng.normal(size=Nh)).astype(np.complex64)/np.sqrt(Nh)
    F = ((A*c) @ B.T).real
    T[i] = (np.mean(F**2) - 1)*R*R
    for l in L: cnt[l][i] = count(F >= l)
for l in levels:
    N = cnt[round(l, 6)]
    nup = (cnt[round(l + d, 6)].mean() - cnt[round(l - d, 6)].mean())/(2*d*R*R)
    slope = np.cov(N, T)[0, 1]/T.var(ddof=1)
    res = N - N.mean() - slope*(T - T.mean())
    print("R=%5.0f l=%4.1f samples=%d  mean/R^2=%.5f  slope=%.5f +- %.5f   -(1/2) l nu'=%.5f   Var N/R^2=%.4f  residual/R^2=%.4f  VarT/R^3=%.3f"
          % (R, l, samples, N.mean()/R**2, slope, res.std()/T.std()/np.sqrt(samples), -0.5*l*nup, N.var()/R**2, res.var()/R**2, T.var()/R**3), flush=True)
