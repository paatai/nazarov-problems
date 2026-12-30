# Curated by Paata Ivanisvili
# Theorems 1.1, 1.2: extremal ratio sup|p(x)|/sup_E|p| by linear programs (lower bounds up to the grid), compared with c_n(r) and with the interval J.
# Lemma 5.1: random complex poles, first inequality.
import numpy as np
from scipy.optimize import linprog
from scipy.special import eval_legendre as P
rng = np.random.default_rng(7); K = 16; ph = np.exp(-2j*np.pi*np.arange(K)/K)
def ext(l, x, E):                                    # max Re p(x), |p| <= 1 on the points E (polygon), times cos(pi/K)
    s = max(np.ptp(E), 1e-3); m = E.mean(); B = np.exp(1j*np.outer(E-m, l)); Q, R = np.linalg.qr(B); v = np.linalg.solve(R.T, np.exp(1j*(x-m)*l))
    A = np.concatenate([np.hstack([(p*Q).real, -(p*Q).imag]) for p in ph]); q = linprog(-np.r_[v.real, -v.imag], A, np.ones(len(A)), bounds=(None, None), method="highs")
    return -q.fun*np.cos(np.pi/K)
c = lambda n, r: np.sqrt(sum((2*k+1)*P(k, 2*r-1)**2 for k in range(n)))
res = {True: [0, 0], False: [0, 0]}
for it in range(260):
    n = int(rng.integers(2, 5)); sym = bool(it % 2); h = np.pi*.999 if sym else 2.19       # |I| = 1
    g = rng.uniform(.3, 1, n-1); g[rng.integers(n-1)] = 1; g = (g+g[::-1])/2/((g+g[::-1])/2).max() if sym else g; l = h*np.r_[0, np.cumsum(g)]; l -= l.mean()
    k = int(rng.integers(1, 4)); r = rng.choice([1.3, 2, 4, 8]); ln = rng.dirichlet(np.ones(k))/r; gp = rng.dirichlet(np.ones(k+1)*.6)*(1-1/r); gp[-1] = max(gp[-1], 0)
    pos, E = 0, []
    for i in range(k): pos += gp[i]; E.append(np.linspace(pos, pos+ln[i], 52)); pos += ln[i]
    E = np.concatenate(E); x = 1.0                    # right end of I
    N = ext(l, x, E); J = ext(l, x, np.linspace(0, 1/r, 52)); res[sym][0] = max(res[sym][0], N/c(n, r)); res[sym][1] = max(res[sym][1], N/J)
print("symmetric, h|I| = 3.14: max N(E)/c_n = %.4f (<= 1), max N(E)/N(J) = %.4f" % tuple(res[True]))
print("general,   h|I| = 2.19: max N(E)/c_n = %.4f (<= n), max N(E)/N(J) = %.4f" % tuple(res[False]))
def side(e, z, N, A, n):                              # left - right of Lemma 5.1, midpoint rule with n points per interval
    t = np.concatenate([a+(b-a)*(np.arange(n)+.5)/n for a, b in e]); wt = np.concatenate([np.full(n, (b-a)/n) for a, b in e]); m = wt.sum(); a = A*m/2/N
    F = sum((1/(t-q) for q in z), 0*t+0j); return (wt*np.log(abs(F)+A)).sum()/m-np.log(2*N/m*(1+a)**(1+1/a))
out = []
for it in range(4000):
    N0 = int(rng.integers(0, 7)); N = max(N0, 1)+rng.choice([0, .5, 3]); A = 10**rng.uniform(-3, 3); k = int(rng.integers(1, 4)); e = np.sort(rng.uniform(0, 1, 2*k)).reshape(-1, 2)
    z = rng.uniform(-.2, 1.2, N0)+1j*rng.choice([0, 1e-3, .1])*rng.normal(size=N0); out.append((side(e, z, N, A, 1500), e, z, N, A))
near = [o for o in out if o[0] > -.01]
print("Lemma 5.1: coarse max(left - right) = %.1e; %d cases above -0.01, with 300000 points per interval: max = %.1e" % (max(o[0] for o in out), len(near), max(side(*o[1:], 300000) for o in near)))
