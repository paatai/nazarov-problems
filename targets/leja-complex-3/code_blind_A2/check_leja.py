# Sanity check for Theorem B and the examples (evidence only): tau-Leja sequences on a fine discretisation of
# [e^{i beta},0] u [0,1] (and of C u e^{i beta}C, C the middle-third Cantor set), Lebesgue constants Lambda_n, and log Lambda_n / log n.
# beta = pi - arctan(1/6) (example (a), (b) of the Corollary) and beta = 3 pi/4 (turning pi/4, Remark 1 of the report).
import numpy as np
rng = np.random.default_rng(7)


def cantor(k):
    x = np.array([0.0])
    for i in range(1, k + 1): x = np.concatenate([x, x + 2 * 3.0 ** -i])
    return np.sort(np.concatenate([x, x + 3.0 ** -k]))


seg = np.sort(np.concatenate([(1 - np.cos(np.linspace(0, np.pi, 6001))) / 2, np.linspace(0, 1, 3001)]))
sets = {'segments': seg, 'Cantor': cantor(12)}
NS = (10, 20, 40, 80, 160)
for name, s in sets.items():
    for beta in (np.pi - np.arctan(1 / 6), 3 * np.pi / 4):
        K = np.unique(np.concatenate([s.astype(complex), s * np.exp(1j * beta)]))
        for tau in (1.0, .5, .1):
            w = np.zeros(len(K)); idx = [int(rng.integers(len(K)))]; out = []
            with np.errstate(divide='ignore', invalid='ignore'):
                for n in range(1, max(NS) + 1):
                    w = w + np.log(np.abs(K - K[idx[-1]]))
                    if n in NS:
                        X = K[idx]; lw = np.array([np.sum(np.log(np.abs(np.delete(X, k) - X[k]))) for k in range(n)])
                        S = np.zeros(len(K))
                        for k in range(n): S += np.nan_to_num(np.exp(w - np.log(np.abs(K - X[k])) - lw[k]), nan=0.0, posinf=0.0)
                        out.append(S.max())
                    c = np.where(w >= w.max() + np.log(tau))[0]
                    idx.append(int(np.argmax(w)) if tau == 1 else int(rng.choice(c)))
            print('%-9s beta/pi=%.4f tau=%.1f  Lambda_n: %s   exponents log Lambda_n/log n: %s'
                  % (name, beta / np.pi, tau, ' '.join('%.3g' % v for v in out), ' '.join('%.2f' % (np.log(v) / np.log(n)) for v, n in zip(out, NS))), flush=True)
