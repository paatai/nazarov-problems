# Curated by Paata Ivanisvili
# Exploration (evidence only) for N162, constructor A2: is there a Key Lemma for points on curves of large turning?
# log I_1 (tau = 1) is computed exactly by dynamic programming over all switching sequences.
#  (1) simulated annealing over sequences of q mutually Delta-separated points, for several sets K and a base point x_0;
#  (2) structured sequences: a dense block of far points in the "bad" cone interleaved with points near x_0
#      (L-shape, square boundary), and a non-convex Z-shaped arc with a dense far block.
import numpy as np, sys, time
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def log_I(x):
    """x = (x_0, x_1, ..., x_q); min over switching sequences, tau = 1."""
    q = len(x) - 1; cost = np.full(q + 1, np.inf); cost[q] = 0.0
    with np.errstate(divide='ignore'):
        for j in range(q - 1, -1, -1):
            c = cost[j + 1:] + np.log(np.abs(x[j + 1:] - x[j])); cost[j + 1:] = c; cost[j] = c.min()
        return cost[1:].min() - np.log(np.abs(x[0] - x[1:])).sum()

SETS = {'segment': (lambda s: 2 * s - 1 + 0j, 0.0),
        'circle': (lambda s: np.exp(2j * np.pi * s), 1.0),
        'bent90': (lambda s: np.where(s < .5, (1 - 2 * s) * 1j, 2 * s - 1 + 0j), 0.3),
        'square': (lambda s: np.where(s < .25, 4*s - .5 - .5j, np.where(s < .5, .5 + 1j*(4*s - 1.5),
                             np.where(s < .75, 2.5 - 4*s + .5j, -.5 + 1j*(3.5 - 4*s)))), 0.1 - .5j)}

def anneal(name, q, Delta, T):
    f, x0 = SETS[name]; t0 = time.time()
    def ok(s, i, S):
        y = f(np.array([s]))[0]
        if abs(y - x0) < Delta: return False
        d = np.abs(f(S) - y); d[i] = np.inf; return d.min() >= Delta
    S = np.zeros(0)
    while len(S) < q:
        s = rng.random()
        if abs(f(np.array([s]))[0] - x0) >= Delta and (len(S) == 0 or ok(s, len(S), np.append(S, s))): S = np.append(S, s)
    val = lambda S: log_I(np.concatenate([[x0], f(S)]))
    cur = best = val(S)
    while time.time() - t0 < T:
        temp = max(0.02, 1 - (time.time() - t0) / T); N = S.copy(); r = rng.random(); i = rng.integers(q)
        if r < .5: N[i] = rng.random()
        elif r < .8: N[i] = (S[i] + rng.normal(0, .05 * temp)) % 1
        else: j = rng.integers(q); N[i], N[j] = S[j], S[i]
        if r < .8 and not ok(N[i], i, N): continue
        v = val(N)
        if v >= cur or rng.random() < np.exp((v - cur) / temp): S, cur = N, v; best = max(best, v)
    return best

def structured(shape, Delta):
    if shape == 'L': x0 = 0.5; far = 1j * np.arange(0.5, 1, Delta); side = np.concatenate([x0 - np.arange(Delta, .5, Delta), x0 + np.arange(Delta, .5, Delta)])
    elif shape == 'square': x0 = 0j; far = np.arange(-.4, .4, Delta) + 1j; side = np.concatenate([-np.arange(Delta, .5, Delta), np.arange(Delta, .5, Delta)]) + 0j
    else:
        T = 0.15; Z = lambda t: t + 1j * np.where(t < 0, 0., np.where(t < 1, T * t, T))      # non-convex arc
        x0 = Z(np.array(0.9)); far = Z(np.arange(-2, -.2, Delta)); side = Z(0.9 + np.concatenate([-np.arange(Delta, .1, Delta), np.arange(Delta, .1, Delta)]))
    far = rng.permutation(far); m = int(2 ** rng.uniform(0, np.log2(len(far)))); near = side[np.argsort(-np.abs(side - x0))][:max(1, int(len(side) * rng.uniform(.05, 1)))]
    seq = []; i = j = 0
    while i < len(far) or j < len(near):
        seq += list(far[i:i + m]); i += m
        if j < len(near): seq.append(near[j]); j += 1
    xq = x0 + 0.471 if shape != 'Z' else 1.2 + 0.15j
    x = np.concatenate([[x0], np.array(seq)[::-1], [xq]])
    return x[np.concatenate([[True], np.abs(x[1:-1] - xq) > 1e-9, [True]])]

if __name__ == '__main__':
    print('annealing: best log I_1 found (tau = 1), points mutually Delta-separated')
    for name in SETS:
        for q, Delta in ((20, .02), (40, .005)):
            print('  %-8s q=%3d Delta=%.3f  best log I_1 = %5.2f   log(1/Delta) = %.2f' % (name, q, Delta, anneal(name, q, Delta, 10.0), np.log(1 / Delta)), flush=True)
    print('structured sequences with a dense far block: largest log I_1 over 40 random interleavings')
    for shape in ('L', 'square', 'Z'):
        for Delta in (1/64, 1/256):
            b = max(log_I(structured(shape, Delta)) for _ in range(40))
            print('  %-7s Delta=1/%-4d  max log I_1 = %8.2f   log(1/Delta) = %.2f' % (shape, round(1 / Delta), b, np.log(1 / Delta)), flush=True)
