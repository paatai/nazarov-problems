# Curated by Paata Ivanisvili
# Proposition 4, direct test: r(E) = number of eigenvalues of A_E = (hat 1_E(n-m)) below |E|/2,
# compared with L = log(2/|E|).  E is a union of dyadic arcs of length 2^-J; hat 1_E is exact.
# Adversarial search: for fixed |E| and r, alternate
#   W := span of the r lowest eigenvectors of A_E,  E := set of measure |E| where K_W = sum_{i<=r}|g_i|^2 is smallest
# (each half-step decreases sum_{i<=r} lambda_i(A_E)).
# usage: prop4_count.py [J [q1,q2,...]]; runs used in the report: (13), (17 2.0), (16 1.5); output in prop4_count.txt
import sys
import numpy as np

J = int(sys.argv[1]) if len(sys.argv) > 1 else 13
N = 2 ** J
x = (np.arange(N) + 0.5) / N
rng = np.random.default_rng(3)


def spectrum(q, top):
    pos, n = [], 1
    while n < top:
        pos.append(n)
        n = max(n + 1, int(np.ceil(q * n)))
    return np.array([-p for p in pos[::-1]] + [0] + pos)


def gram(mask, freqs):
    F = np.fft.fft(mask.astype(float)) / N
    d = freqs[None, :] - freqs[:, None]
    return F[d % N] * np.exp(-1j * np.pi * d / N) * np.sinc(d / N)


def count(mask, freqs):
    A = gram(mask, freqs)
    w, U = np.linalg.eigh((A + A.conj().T) / 2)
    return int(np.sum(w < mask.mean() / 2)), U


def sublevel(K, k):
    m = np.zeros(N, bool)
    m[np.argpartition(K, k)[:k]] = True
    return m


def search(freqs, EXP, m, starts):
    k, best, kind = N >> m, -1, ""
    for name, mask in starts(k, m):
        r, U = count(mask, freqs)
        if r > best:
            best, kind = r, name
        for _ in range(25):
            r_try = max(best, r) + 1
            if r_try > len(freqs):
                break
            K = np.sum(np.abs(EXP.T @ U[:, :r_try].conj()) ** 2, axis=1)
            mask2 = sublevel(K, k)
            r, U = count(mask2, freqs)
            if r > best:
                best, kind = r, name + "+search"
            if np.array_equal(mask2, mask):
                break
            mask = mask2
    return best, kind


def starts(k, m):
    a = np.zeros(N, bool)
    a[:k] = True
    yield "arc", a
    for s in (1, 2, 4, 6):
        if k >> s:
            p = np.zeros(N, bool)
            for j in range(2 ** s):
                p[j * (N >> s): j * (N >> s) + (k >> s)] = True
            yield f"periodic{2**s}", p
    for _ in range(6):
        yield "random", sublevel(rng.random(N), k)


QS = [float(s) for s in sys.argv[2].split(',')] if len(sys.argv) > 2 else [2.0, 1.5, 1.2]
for q in QS:
    freqs = spectrum(q, 2 ** (J - 2))
    EXP = np.exp(2j * np.pi * np.outer(freqs, x))
    print(f"J={J} q={q}  |Lambda_0|={len(freqs)}")
    for m in range(1, 9):
        L = np.log(2.0 ** (m + 1))
        arc = np.zeros(N, bool)
        arc[: N >> m] = True
        r_arc = count(arc, freqs)[0]
        r_best, kind = search(freqs, EXP, m, starts)
        print(f"  |E|=2^-{m}  L={L:5.2f}  arc: r={r_arc:3d} r/L={r_arc/L:5.2f}   largest found: r={r_best:3d} r/L={r_best/L:5.2f} ({kind})")
        sys.stdout.flush()
