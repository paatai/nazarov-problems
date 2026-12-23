# Experiment (evidence only): local minima of  int_I |f| / sum_j |a_j|/j  for sets covered by R10 and R11.
# For fixed phases u the problem  min int|f|,  Re sum conj(u_j) a_j / j = 1  is convex (solved by reweighted least squares);
# then u is replaced by the phases of a, which can only lower the quotient.
import numpy as np
rng = np.random.default_rng(11)


def quotient(L, starts=4, outer=12, inner=25):
    N = len(L); j = np.arange(1, N + 1); L = L - L[N // 2]
    M = 6 * int(np.ceil(L[-1] - L[0] + 4)); t = (np.arange(M) + .5) / M - .5
    E = np.exp(2j * np.pi * np.outer(t, L)); best = 9
    for s in range(starts):
        u = [np.ones(N), np.exp(1j * np.pi * L), np.exp(2j * np.pi * rng.random(N)), np.sign(rng.random(N) - .5)][s % 4].astype(complex)
        old = 9
        for _ in range(outer):
            c = u / j; w = np.ones(M)
            for k in range(inner):
                H = (E.conj().T * (w / M)) @ E; H += 1e-12 * np.trace(H).real / N * np.eye(N)
                a = np.linalg.solve(H, c); a /= np.real(np.vdot(c, a)); f = np.abs(E @ a)
                w = 1 / np.maximum(f, 10 ** (-1 - 4 * k / inner) * f.mean())
            q = f.mean() / np.sum(np.abs(a) / j); best = min(best, q); u = np.where(np.abs(a) > 0, a / np.abs(a), 1)
            if old - q < 1e-4: break
            old = q
    return best


def fam(name, N):
    n = np.arange(1, N + 1)
    if name == 'integers': return n.astype(float)
    if name == 'integers, then half-integers from N/4 (R11, one run)': return n + .5 * (n > N // 4)
    if name == 'integers, then half-integers from sqrt N (R11, one run)': return n + .5 * (n > int(N ** .5))
    if name == '3k and 3k+3/2 (R10, K=1, eta=1)': return np.sort(np.concatenate([3. * n, 3. * n + 1.5]))[:N]
    if name == 'integers with a pair k+.25, k+1.25 in gaps at 2^i (R10, K=2, eta=1)':
        L, x = [], 0
        while len(L) < N:
            x += 1; L.append(float(x))
            if len(L) & (len(L) - 1) == 0: L += [x + 1.25, x + 2.25]; x += 3
        return np.array(L[:N])
    if name == 'random R10 set, K=2, eta=.5':
        L, x = [], 0.
        while len(L) < N:
            if rng.random() < .5:
                x = np.ceil(x + 1)
                for _ in range(rng.integers(1, 9)): L.append(x); x += 1
                x -= 1
            else:
                y, h = x + 1 + rng.random(), []
                for _ in range(rng.integers(1, 9)):
                    if len(h) >= 2: y = max(y, h[-2] + 2.5)
                    L.append(y); h.append(y); x = y; y += 1
                x = np.ceil(x + 1) - 1 + 0.
        return np.array(L[:N])


for name in ('integers', 'integers, then half-integers from N/4 (R11, one run)', 'integers, then half-integers from sqrt N (R11, one run)',
             '3k and 3k+3/2 (R10, K=1, eta=1)', 'integers with a pair k+.25, k+1.25 in gaps at 2^i (R10, K=2, eta=1)', 'random R10 set, K=2, eta=.5'):
    out = []
    for N in (16, 32, 64, 128):
        L = fam(name, N); assert np.diff(L).min() >= 1 - 1e-9
        out.append('N=%d: %.3f' % (N, quotient(L)))
    print('%-75s %s' % (name, '  '.join(out)), flush=True)
