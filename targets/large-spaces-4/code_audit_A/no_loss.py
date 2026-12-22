# Curated by Paata Ivanisvili
# Test of the iteration of the audit (Theorem S) in a model of an infinite system.  Coordinates j = 1..m are ordered by a^2-mass, a_j^2 = c/(j ln^2(ej)).
# The oracle returns |w| with | |w| - b/|b| | <= eta_i at stage i and arbitrary signs; an adversary places the error.
#  (S2) eta_i = eta fixed: final |v_j|/a_j is at least (1 - 6 eta)^(number of stages used by j), up to the start;
#  (S3) eta_i = eta 2^(-i): final |v_j| >= (1 - 3 tau) a_j for all j, no loss.
import numpy as np
rng = np.random.default_rng(4)
def phi(mu, r, th): return np.minimum(1.0, (np.maximum(r - mu, 0) / th) ** 2)
def oracle(B, v, a, rl, T, eta):
    b = np.where(B, a, 0) / np.sqrt((a[B] ** 2).sum()); e = np.zeros(len(a)); off = np.where(~B)[0]
    u = rng.choice([-1.0, 1.0], size=len(a))
    if len(off):
        need = np.maximum(np.abs(v[off]) - rl * a[off], 0) * 1.0001 / T + 1e-15
        o = np.argsort(need / a[off]); k = np.searchsorted(np.cumsum(need[o] ** 2), 0.98 * eta ** 2)
        ch = off[o[:k]]; e[ch] = need[o[:k]]; u[ch] = -np.sign(v[ch]) * rng.choice([-1.0, 1.0], size=k)
    on = rng.permutation(np.where(B)[0]); k = np.searchsorted(np.cumsum(b[on] ** 2), eta ** 2 - (e ** 2).sum())
    w = b + e; w[on[:k]] = 0; return w * u
def run(m, tau, mode, eta):
    j = np.arange(1, m + 1); a = 1 / (np.sqrt(j) * np.log(np.e * j)); a /= np.linalg.norm(a)
    v = oracle(np.ones(m, bool), np.zeros(m), a, 0, 1, tau ** 3 if mode == 'S3' else eta)
    rho = 1 - tau; M = (a[np.abs(v) < rho * a] ** 2).sum(); cost = 1.0; i = 0
    while M > 0 and i < 60:
        et = eta if mode == 'S2' else min(eta, tau * 2.0 ** (-i - 4))
        rl = (1 - 6 * et) * rho; th = rho - rl; V = max(M, 1e-300)
        while True:
            S = np.abs(v) < rl * a; d = (a[S] ** 2).sum()
            if d <= V ** 1.5: break
            T = 3 * rho * np.sqrt(d); w = oracle(S, v, a, rl, T, et)
            old = (a ** 2 * phi(np.abs(v) / a, rho, th)).sum()
            c = [v + s * T * w for s in (1, -1)]; val = [(a ** 2 * phi(np.abs(x) / a, rho, th)).sum() for x in c]
            assert 0.5 * sum(val) <= old - d / 2 + 1e-13
            v = c[int(np.argmin(val))]; cost += T
        rho = rl; M = (a[np.abs(v) < rho * a] ** 2).sum(); i += 1
    return cost, np.min(np.abs(v) / a), i
for m in (10 ** 4, 10 ** 6):
    for tau in (0.1, 0.03, 0.01):
        c, r, i = run(m, tau, 'S3', 1 / 12)
        print('S3 m=%d tau=%.2f: norm %.4f, min |v_j|/a_j %.4f (>= 1 - 3 tau = %.2f), quotient %.4f, stages %d' % (m, tau, c, r, 1 - 3 * tau, c / r, i))
    for eta in (1 / 12, 1 / 144):
        c, r, i = run(m, eta ** 0.5, 'S2', eta)
        print('S2 m=%d eta=%.4f: norm %.4f, min |v_j|/a_j %.4f, quotient %.4f, stages %d' % (m, eta, c, r, c / r, i))
