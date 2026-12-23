# Curated by Paata Ivanisvili
# (a) Chain model for the (S_w)-alone example at large N (off-chain intervals contribute 0; checked by
#     brute force in examples.py for N <= 20).  (b) E3: full square-function testing (all dyadic J in [0,1),
#     inside I and containing I) versus the norm of T_sigma(. w): L^p(w) -> L^p(v) with sigma = +1.
import numpy as np

def chain_model(N):
    s = N - np.arange(N)                       # s = N - k, k = 0..N-1
    alpha2 = N * s ** -3.0
    W = np.ones(N + 1); V = np.append(s / N, 0.0)
    Aw = -np.ones(N); Av = (2.0 - s) / s
    t = np.sqrt(alpha2) * np.abs(Aw * Av)
    h = np.append(np.full(N, 1.0 / N), 0.0); g = np.append(np.zeros(N), 1.0)
    c = {}
    c['1'] = np.max(alpha2 * W[:N] * V[:N])
    c['2_w'] = max(np.sum((alpha2 * Aw ** 2 * W[:N] ** 2 * V[:N])[m:]) / W[m] for m in range(N))
    c['2_v'] = max(np.sum((alpha2 * Av ** 2 * V[:N] ** 2 * W[:N])[m:]) / V[m] for m in range(N))
    Sw = 0.0; Sv = 0.0
    for m in range(N):
        cw = np.cumsum((t * W[:N])[m:]); cv = np.cumsum((t * V[:N])[m:])
        inner_w = np.append(cw, cw[-1]); inner_v = np.append(cv, cv[-1])   # j = m..N-1, then the bottom
        Sw = max(Sw, np.sum(h[m:] * inner_w ** 2) / W[m]); Sv = max(Sv, np.sum(g[m:] * inner_v ** 2) / V[m])
    c['S_w'] = Sw; c['S_v'] = Sv
    return c

print('(a) chain model of the (S_w)-alone example')
for N in (20, 2 ** 8, 2 ** 11, 2 ** 13):
    c = chain_model(N)
    print('  N=%5d: ' % N + '  '.join('%s=%.4g' % (k, c[k]) for k in ('1', '2_w', '2_v', 'S_w', 'S_v'))
          + '   S_w/log N = %.3f' % (c['S_w'] / np.log(N)))

def means(F, L):
    m = [None] * (L + 1); m[L] = F.copy()
    for l in range(L - 1, -1, -1): m[l] = 0.5 * (m[l + 1][0::2] + m[l + 1][1::2])
    return m

def sq2(F, L, a):
    m = means(F, L); out = np.zeros(2 ** L)
    for l in range(L):
        D = 0.5 * (m[l + 1][1::2] - m[l + 1][0::2])
        out += np.repeat(a[l] ** 2 * D ** 2, 2 ** (L - l))
    return out

def e3(N, p):
    L = N; n = 2 ** L
    w = np.zeros(n); w[0] = 2.0 ** N          # I_N = cell 0
    v = np.zeros(n); v[1] = 2.0 ** N          # G_{N-1} = cell 1
    a = [np.ones(2 ** l) for l in range(L + 1)]
    for l in range(L): a[l][0] = 2.0 ** (-l) / np.sqrt(N)   # chain I_l
    pp = p / (p - 1.0); cell = 2.0 ** (-L)
    best_p = 0.0; best_d = 0.0
    for l in range(L + 1):
        for i in range(2 ** l):
            chi = np.zeros(n); chi[i * 2 ** (L - l):(i + 1) * 2 ** (L - l)] = 1.0
            wI = np.sum(w * chi) * cell; vI = np.sum(v * chi) * cell
            if wI > 0: best_p = max(best_p, np.sum(sq2(w * chi, L, a) ** (p / 2) * v) * cell / wI)
            if vI > 0: best_d = max(best_d, np.sum(sq2(v * chi, L, a) ** (pp / 2) * w) * cell / vI)
    # T_sigma(w) with sigma = +1 and f = 1: sum_J a_J D_J(w) h_J, h_J = chi_{J+} - chi_{J-}
    m = means(w, L); T = np.zeros(n)
    for l in range(L):
        D = 0.5 * (m[l + 1][1::2] - m[l + 1][0::2])
        hpat = np.tile(np.repeat([-1.0, 1.0], 2 ** (L - l - 1)), 2 ** l)
        T += np.repeat(a[l] * D, 2 ** (L - l)) * hpat
    ratio = (np.sum(np.abs(T) ** p * v) * cell / (np.sum(w) * cell)) ** (1 / p)
    return best_p, best_d, ratio

print('(b) E3 example: w = 2^N on [0,2^-N), v = 2^N on [2^-N,2^-N+1), a_{I_k} = 2^-k N^-1/2 on the chain')
for p in (3.0, 4.0):
    for N in (4, 8, 12):
        bp, bd, r = e3(N, p)
        print('  p=%g N=%2d: primal testing const = %.4f, dual testing const = %.4f, '
              '||T_+(w)||_{L^p(v)}/||1||_{L^p(w)} = %.4f  ((N-2)/sqrt N = %.4f)' % (p, N, bp, bd, r, (N - 2) / np.sqrt(N)))
