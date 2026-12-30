# Curated by Paata Ivanisvili
# Test of the cost of one step for large spread (Lemma 2.3(b) of paper/turan-constant-four-sets).
# For Q = sum_{j<=m} c_j e^{i mu_j t}, 0 = mu_0 < ... < mu_m = S: the mean of the largest values of log|2Q'/(SQ)| on a part of [0,1]
# of measure delta must be at most c(delta) + small, c(delta) = (1/delta) int_0^delta log(1/sin(pi v/2)) dv <= log(2/delta).
# Evidence only; no proof uses it.
import numpy as np
from scipy.integrate import quad
def c(d): return quad(lambda v: -np.log(np.sin(np.pi*v/2)), 0, d, limit=200)[0]/d
ds = [.02, .1, .25, .5, .75, 1.]
print('delta     ', ds); print('c(delta)  ', [round(c(d), 4) for d in ds]); print('log(2/d)  ', [round(np.log(2/d), 4) for d in ds])
grid = np.linspace(1e-4, 1, 5000); print('min of log(2/d) - c(d) on (0,1]: %.2e' % min(np.log(2/d)-c(d) for d in grid[::25]))
rng = np.random.default_rng(5); M = 40000; t = (np.arange(M)+.5)/M; best = {}
def topmean(mu, co):
    E = np.exp(1j*np.outer(t, mu)); Q = E @ co; dQ = E @ (1j*mu*co); h = np.sort(np.log(2*np.abs(dQ)/(mu[-1]*np.abs(Q)+1e-300)))[::-1]
    s = np.cumsum(h)/M; return np.array([s[int(round(d*M))-1]/d for d in ds])
for R in (100, 1000):                          # R = S/m
    b = np.full(len(ds), -9.)
    for trial in range(3000):
        m = int(rng.integers(1, 9)); S = R*m*rng.uniform(1, 1.5); kind = rng.integers(0, 4)
        inner = np.sort(rng.uniform(0, S, m-1)) if kind < 2 else (np.arange(1, m)*S/m if kind == 2 else np.sort(S*rng.integers(0, 2, m-1)+rng.uniform(-.02, .02, m-1)*S).clip(1e-3, S-1e-3))
        mu = np.concatenate([[0], np.sort(inner), [S]]); co = (rng.normal(size=m+1)+1j*rng.normal(size=m+1))*np.exp(rng.normal(size=m+1)*rng.choice([0, 1, 3]))
        v = topmean(mu, co); cur = v-np.array([c(d) for d in ds]) if trial == 0 else v-cc
        if trial == 0: cc = np.array([c(d) for d in ds])
        b = np.maximum(b, cur)
    print('S/m >= %d: largest (mean of the top part) - c(delta):' % R, np.round(b, 4))
for d in (.05, .25, .5, .55, .75): print('delta %.2f: growth for a comb with small period cot(pi d/4) = %.3f, e^c(d) = %.3f, 2/d = %.3f, 4/d = %.3f' % (d, 1/np.tan(np.pi*d/4), np.exp(c(d)), 2/d, 4/d))
