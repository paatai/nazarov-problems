# Illustration only (lattice polymer in d=3, i.i.d. Gaussian environment, small beta): convergence of the Martin kernels.
# R_T(x) = Zn^{y,0}_{x,-T}/Zn^{0,0}_{x,-T} (partition functions divided by the free transition probabilities) should become a function of
# the velocity x/T only; near x = 0 it should become constant in x.
import numpy as np, sys
beta = float(sys.argv[1]); seed = int(sys.argv[2]); N = 141; c = N//2; TM = 128
rng = np.random.default_rng(seed)
def step(u): return sum(np.roll(u, s, a) for a in range(3) for s in (1, -1))/6
def delta(p): u = np.zeros((N, N, N)); u[p] = 1.0; return u
P0, Py = (c, c, c), (c+2, c, c)
U0, Uy, F0, Fy = delta(P0), delta(Py), delta(P0), delta(Py)
g = np.indices((N, N, N))-c; r = np.sqrt((g**2).sum(0))
for k in range(1, TM+1):
    w = np.exp(beta*rng.normal(size=(N, N, N))-beta**2/2)
    U0, Uy, F0, Fy = step(U0)*w, step(Uy)*w, step(F0), step(Fy)
    if k in (8, 16, 32, 64, 128):
        par = (g.sum(0)+k) % 2 == 0
        with np.errstate(divide='ignore', invalid='ignore'): R = np.log((Uy/Fy)/(U0/F0)); Z = U0/F0
        m = par & (r <= 1.5*np.sqrt(k)); a = R[m]; wt = (U0)[m]/U0[m].sum()
        mu = (a*wt).sum()
        out = 'T=%3d  |x|<=1.5 sqrt T: weighted mean of ln R %.4f, weighted sd %.4f, max dev %.4f;  sd of ln Z %.3f' % (k, mu, np.sqrt(((a-mu)**2*wt).sum()), np.abs(a-mu).max(), np.log(Z[m]).std())
        for v in (0.25,):
            x0 = np.array([0, int(round(v*k)), 0]); rr = np.sqrt(((g-x0[:, None, None, None])**2).sum(0)); mm = par & (rr <= 1.0*np.sqrt(k)); b = R[mm]
            out += ' | velocity %.2f: mean %.4f sd %.4f' % (v, b.mean(), b.std())
        print(out, flush=True)
