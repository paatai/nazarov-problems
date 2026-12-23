# Curated by Paata Ivanisvili
# Paper audit 1 of paper/leja-plane, test 3: Lebesgue constants and norms for simulated tau-Leja sequences. Evidence only.
# (1) closed disc, tau = 0.5 and 0.1, points chosen at random among all admissible points of a grid (circle and interior), random start;
# (2) boundary of a square, tau = 1, 0.5: beta_n = log(||w_n||/c^n) against log^2 n, and log Lambda_n / log n.
import numpy as np, math
rng = np.random.default_rng(3)
def run(cand, evalp, c, n, tau, inside=False):
    lw = np.zeros(len(cand)); le = np.zeros(len(evalp)); X = []; out = []
    x = cand[rng.integers(len(cand))]
    for m in range(n):
        if m:
            mx = max(lw.max(), le.max()); ok = np.nonzero(lw >= mx+math.log(tau))[0]
            i = ok[rng.integers(len(ok))] if tau < 1 or inside else int(np.argmax(lw)); x = cand[i]
        X.append(x); 
        with np.errstate(divide='ignore'):
            lw += np.log(abs(cand-x)); le += np.log(abs(evalp-x))
        if (m+1) & m == 0 and m >= 7:
            N = m+1; Y = np.array(X); d = abs(Y[:, None]-Y[None]); np.fill_diagonal(d, 1); wp = np.log(d).sum(1)
            z = evalp[np.min(abs(evalp[:, None]-Y[None]), 1) > 0]; L = np.log(abs(z[:, None]-Y[None])); s = L.sum(1)
            Lam = np.exp(s[:, None]-L-wp[None]).sum(1).max(); out.append((N, math.log(Lam)/math.log(N), max(lw.max(), le.max())-N*math.log(c)))
    return out
print('Curated by Paata Ivanisvili')
T = np.exp(2j*np.pi*np.arange(4096)/4096); R = np.sqrt(rng.random(6000))*np.exp(2j*np.pi*rng.random(6000)); D = np.concatenate([T, R])
for tau in (.5, .1):
    A = [run(D, np.exp(2j*np.pi*(np.arange(8192)+.5)/8192), 1., 256, tau) for _ in range(12)]
    for j in range(len(A[0])): print('disc, tau = %.1f, n = %4d: max over 12 sequences of log Lambda_n/log n = %.2f, of log ||w_n|| = %.2f' % (tau, A[0][j][0], max(a[j][1] for a in A), max(a[j][2] for a in A)))
c = 0.5901702995*2     # capacity of a square of side 2: Gamma(1/4)^2/(4 pi^(3/2)) * side
t = np.linspace(-1, 1, 4001); S = np.concatenate([t+1j, t-1j, 1+1j*t, -1+1j*t]); E = np.concatenate([t[:-1]+.00025+1j, t[:-1]+.00025-1j, 1+1j*(t[:-1]+.00025), -1+1j*(t[:-1]+.00025)])
for tau in (1., .5):
    for N, lam, be in run(S, E, c, 512, tau): print('square, tau = %.1f, n = %4d: log Lambda_n/log n = %.2f, beta_n = %.2f, beta_n/log^2 n = %.3f' % (tau, N, lam, be, be/math.log(N)**2))
