# Curated by Paata Ivanisvili
# Hostile audit of N234, Theorem P: search for large quotients sup_I|P| / sup_{I\E}|P| with |E| = x for
# given frequency sets (cluster = polynomials, quadratic, Cantor type, lacunary, random) and arbitrary measurable E.
# Alternating descent: (1) for fixed E and t_0 minimise sup_{I\E}|P| subject to P(t_0)=1 (Lawson iteration),
# (2) replace E by the set of measure x on which |P| is largest.  Both steps never decrease the quotient.
# Only lower bounds for the true supremum are obtained (local optima).
import numpy as np

rng = np.random.default_rng(1)


def basis(freqs, N):
    t = (np.arange(N) + 0.5) / N
    if freqs is None:
        return None
    Phi = np.exp(1j * np.outer(t, freqs))
    Q, _ = np.linalg.qr(Phi)
    return Q * np.sqrt(N)


def poly_basis(n, N):
    t = (np.arange(N) + 0.5) / N
    Phi = np.polynomial.legendre.legvander(2 * t - 1, n - 1).astype(complex)
    Q, _ = np.linalg.qr(Phi)
    return Q * np.sqrt(N)


def lawson(Q, mask, i0, w, iters):
    """minimise max_{mask}|P| subject to P(t_{i0}) = 1"""
    A = Q[mask]
    phi0 = Q[i0]
    best, bestP = np.inf, None
    for _ in range(iters):
        G = (A.conj().T * w) @ A
        G += 1e-13 * np.trace(G).real / len(G) * np.eye(len(G))
        v = np.linalg.solve(G, phi0.conj())
        c = v / (phi0 @ v)
        p = np.abs(A @ c)
        m = p.max()
        if m < best:
            best, bestP = m, c
        w = w * p
        w = w / w.sum()
    return best, bestP, w


def search(Q, x, starts, outer=25, iters=60):
    N, n = Q.shape
    k = int(round(x * N))
    best = 0.0
    for (i0, kind) in starts:
        if kind == 'near':
            order = np.argsort(np.abs(np.arange(N) - i0))
            E = np.zeros(N, bool)
            E[order[:k]] = True
        elif kind == 'multi':
            # density profile decreasing like 1/sqrt(distance) around t_0
            d = np.abs(np.arange(N) - i0) + 1.0
            pr = rng.random(N) * np.sqrt(d)
            E = np.zeros(N, bool)
            E[np.argsort(pr)[:k]] = True
        else:
            E = np.zeros(N, bool)
            E[rng.permutation(N)[:k]] = True
        last = 0.0
        for _ in range(outer):
            mask = ~E
            w = np.ones(mask.sum()) / mask.sum()
            m, c, _ = lawson(Q, mask, i0, w, iters)
            P = np.abs(Q @ c)
            i0 = int(np.argmax(P))
            top = np.argpartition(-P, k)[:k]
            E = np.zeros(N, bool)
            E[top] = True
            q = np.log(P.max() / P[~E].max())
            if q < last + 1e-4:
                break
            last = q
        best = max(best, last)
    return best


def families(n):
    k = np.arange(n)
    fam = {}
    fam['quadratic k^2'] = k.astype(float) ** 2
    fam['quadratic 5 k^2'] = 5.0 * k.astype(float) ** 2
    d = int(np.round(np.log2(n)))
    if 2 ** d == n:
        for base in (3, 4):
            c = np.zeros(1)
            for i in range(d):
                c = np.concatenate([c, c + base ** i])
            fam['Cantor base %d, scale 1' % base] = c
            fam['Cantor base %d, scale 7' % base] = 7 * c
    h = n // 4
    fam['4 clusters (polynomial), gaps 40,1600'] = None
    fam['geometric 1.5^k'] = 1.5 ** k.astype(float)
    fam['random in [0,30n]'] = np.sort(rng.random(n) * 30 * n)
    fam['progression step 1'] = k.astype(float)
    fam['progression step 6.5'] = 6.5 * k
    return fam


if __name__ == '__main__':
    xs = [0.2, 0.1, 0.05, 0.02, 0.01]
    print('entries: log(quotient found)/(n-1); last lines: L(x) = log((1+sqrt x)/(1-sqrt x)), Chebyshev value for polynomials')
    for n in (8, 16):
        N = 6000
        print('n = %d, grid %d' % (n, N))
        print('%-42s' % 'x' + ''.join('%9.3f' % x for x in xs))
        rows = [('polynomials (cluster)', poly_basis(n, N))]
        for name, fr in families(n).items():
            if fr is None:
                t = (np.arange(N) + 0.5) / N
                h = n // 4
                blocks = []
                for om in (0.0, 40.0, 1600.0, 1640.0):
                    blocks.append(np.polynomial.legendre.legvander(2 * t - 1, h - 1) * np.exp(1j * om * t)[:, None])
                Phi = np.concatenate(blocks, axis=1)
                Q, _ = np.linalg.qr(Phi)
                Q = Q * np.sqrt(N)
            else:
                Q = basis(fr, N)
            rows.append((name, Q))
        for name, Q in rows:
            out = []
            for x in xs:
                st = [(N - 1, 'near'), (0, 'near'), (N // 2, 'near'), (N // 2, 'multi'), (N - 1, 'multi'),
                      (int(rng.integers(N)), 'near'), (int(rng.integers(N)), 'random')]
                out.append(search(Q, x, st) / (n - 1))
            print('%-42s' % name + ''.join('%9.4f' % v for v in out), flush=True)
        print('%-42s' % 'L(x)' + ''.join('%9.4f' % np.log((1 + np.sqrt(x)) / (1 - np.sqrt(x))) for x in xs))
        cheb = [np.arccosh((1 + x) / (1 - x)) for x in xs]
        print('%-42s' % 'log T_{n-1}((1+x)/(1-x))/(n-1)' + ''.join('%9.4f' % (np.log(np.cosh((n - 1) * c)) / (n - 1)) for c in cheb), flush=True)
