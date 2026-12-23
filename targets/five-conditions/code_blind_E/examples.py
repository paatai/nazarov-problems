# Curated by Paata Ivanisvili
# Brute-force checks of the examples of blind_reconstruction_E.md (all dyadic test intervals in [0,1)).
import numpy as np
from five import constants, fmt

def chain_cells(L):
    # cell index c (0 <= c < 2^L) lies in G_k = [2^-k-1, 2^-k) for k = L-1-floor(log2 c); cell 0 is I_L
    k = np.full(2 ** L, L, int)
    c = np.arange(1, 2 ** L)
    k[1:] = L - 1 - np.floor(np.log2(c)).astype(int)
    return k

def on_chain(l, i): return i == 0

print('E1 (1) alone: w = v = 1, one coefficient M')
L = 6
for M in (10.0, 100.0, 1000.0):
    r = constants(np.ones(2 ** L), np.ones(2 ** L), lambda l, i: M if (l, i) == (3, 5) else 1.0)
    print('  M=%g: %s' % (M, fmt(r)))

print('E1/E2 (1) alone with all a_J = 1: w = v = floor(log2(1/x)) on (0,1), bottom cell L+1')
for L in (8, 12, 16, 20):
    k = chain_cells(L); w = k.astype(float); w[0] = L + 1.0
    r = constants(w, w, lambda l, i: 1.0)
    print('  L=%d: %s' % (L, fmt(r)))

print('E1 (2_w) alone: v = 1, w = 2^n on [0,2^-n), a_J^2 = 1/<w>_J')
for n in (4, 8, 12, 16):
    L = n; w = np.zeros(2 ** L); w[0] = 2.0 ** n; v = np.ones(2 ** L)
    mw = {}
    def afun(l, i, n=n):
        avg = 2.0 ** (n - (n - l)) if i == 0 else 0.0  # <w> on [i 2^-l, ..) is 2^l if i == 0
        return 1.0 / np.sqrt(avg) if avg > 0 else 1.0
    r = constants(w, v, afun)
    print('  n=%d: %s' % (n, fmt(r)))

print('E1 (S_w) alone: chain of length N, w = 2^N on I_N, v mass 1/N on each G_j, alpha_k = N^1/2 (N-k)^-3/2')
for N in (8, 12, 16, 20):
    L = N; k = chain_cells(L)
    w = np.zeros(2 ** L); w[0] = 2.0 ** N
    v = np.where(k < N, 2.0 ** (k + 1) / N, 0.0)
    def afun(l, i, N=N):
        if i == 0 and l < N: return 2.0 ** (-l) * np.sqrt(N) * (N - l) ** -1.5
        return 1.0
    r = constants(w, v, afun)
    print('  N=%d: %s   (log N = %.2f)' % (N, fmt(r), np.log(N)))

print('E2 family a_J = |J|^(1/2): v = 1, w = 2^n on [0,2^-n)')
for n in (4, 8, 12, 16):
    L = n; w = np.zeros(2 ** L); w[0] = 2.0 ** n
    r = constants(w, np.ones(2 ** L), lambda l, i: 2.0 ** (-l / 2))
    print('  n=%d: %s' % (n, fmt(r)))
