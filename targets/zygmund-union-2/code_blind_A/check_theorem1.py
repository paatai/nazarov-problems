# Curated by Paata Ivanisvili
# Sanity check of Steps 2-4 in the proof of Theorem 1, on the cyclic group Z_M
# (M large, spectra far below M), where all norms are exact finite sums.
import numpy as np

rng = np.random.default_rng(7)
M = 2**14
x = np.arange(M)


def R_of(S):
    from collections import Counter
    c = Counter(a - b for a in S for b in S if a != b)
    return max(c.values()) if c else 0


def random_set(measure, pieces):
    cuts = np.sort(rng.choice(M, 2 * pieces, replace=False))
    ind = np.zeros(M, bool)
    for a, b in zip(cuts[::2], cuts[1::2]):
        ind[a:b] = True
    # adjust the measure by adding or removing one arc
    target = int(measure * M)
    order = np.roll(x, -int(rng.integers(M)))
    for i in order:
        if ind.sum() == target:
            break
        if ind.sum() < target:
            ind[i] = True
        else:
            ind[i] = False
    return ind


def compression(ind, Lam):
    hat = np.fft.fft(ind.astype(float)) / M      # hat[r] = mean of ind * e(-r x)
    Lam = np.array(Lam)
    return hat[(Lam[:, None] - Lam[None, :]) % M]  # T c in coordinates


def shift_coeff(c, Lam, t):
    return c * np.exp(2j * np.pi * np.array(Lam) * t / M)


def values(c, Lam):
    F = np.zeros(M, complex)
    F[np.array(Lam) % M] = c
    return np.fft.ifft(F) * M


def run(G1, G2, m, meas, N, pieces, label):
    Lam = sorted(set(G1) | set(G2))
    J = 1 if not G2 else 2
    R = max(R_of(G1), R_of(G2) if G2 else 0)
    mp = (m + 1 - 1 / J) / 2
    eta = (1 / J - (1 - mp)) / 2
    c0 = J * eta
    bound = J * R / (4 * eta**2)
    E = random_set(meas, pieces)

    # Step 3 with a chosen N (the discrete g moves in small jumps)
    c = min((m - mp) / N, 0.5 * mp * (1 - meas))
    Ek = E.copy()
    ts = [0]
    gains = []
    Eks = [E.copy()]
    for k in range(1, N + 1):
        corr = np.fft.ifft(np.fft.fft(E.astype(float)) * np.conj(np.fft.fft(Ek.astype(float)))).real / M
        g = Ek.mean() - corr                      # g[t] = mu(E_k \ (E - t))
        assert abs(g[0]) < 1e-9
        assert abs(g.mean() - Ek.mean() * (1 - E.mean())) < 1e-9
        t = int(np.argmin(np.abs(g - c)))
        ts.append(t)
        gains.append(g[t])
        Ek = Ek & np.roll(E, -t)
        Eks.append(Ek.copy())
    last = Eks[-1]

    # Step 2 for E' = E_{N+1}
    T = compression(last, Lam)
    w, V = np.linalg.eigh(T)
    dimW = int((w < c0).sum())
    W = V[:, w < c0]
    for _ in range(200):
        c_ = rng.normal(size=len(Lam)) + 1j * rng.normal(size=len(Lam))
        c_ /= np.linalg.norm(c_)
        lhs = np.linalg.norm(c_ - W @ (W.conj().T @ c_))**2
        rhs = (np.abs(values(c_, Lam))**2 * last).mean() / c0
        assert lhs <= rhs + 1e-9
    assert dimW <= bound

    # Step 4 for the extremal f of E, if dim W <= N
    TE = compression(E, Lam)
    we, Ve = np.linalg.eigh(TE)
    theta = max(we[0], 1e-300)
    f = Ve[:, 0]
    fs = [shift_coeff(f, Lam, t) for t in ts]
    msg = ''
    if dimW <= N:
        P = np.array([W.conj().T @ v for v in fs]).T if dimW else np.zeros((1, N + 1))
        _, s, Vh = np.linalg.svd(P, full_matrices=True)
        a = Vh[-1].conj()
        assert np.linalg.norm(P @ a) < 1e-9
        rel = np.linalg.norm(sum(ai * fi for ai, fi in zip(a, fs)))
        assert rel <= np.sqrt((N + 1) * theta / c0) + 1e-9
        rho = theta**(1 / (2 * (N + 1)))
        good = [i for i in range(N + 1) if abs(a[i]) >= rho**i / np.sqrt(N + 1)]
        k = max(good)
        if rho <= 0.5:
            assert sum(abs(a[k + 1:])) <= 2 * rho * abs(a[k]) + 1e-12
        if k >= 1:
            v = values(fs[k], Lam)
            left = np.sqrt((np.abs(v)**2 * Eks[k - 1]).mean())
            b = a[:k] / a[k]
            h = fs[k] + sum(bi * fi for bi, fi in zip(b, fs[:k]))
            assert left <= sum(abs(b)) * np.sqrt(theta) + np.linalg.norm(h) + 1e-9
            new = np.roll(Eks[k - 1], ts[k])
            gain = (new & ~E).mean()
            assert abs(gain - gains[k - 1]) < 1e-12
            intnew = (np.abs(values(f, Lam))**2 * new).mean()
            assert abs(np.sqrt(intnew) - left) < 1e-9
            msg = f'pivot k={k}, gain={gain:.4f} (target {c:.4f}), int over new part={intnew:.2e}'
        else:
            msg = 'pivot k=0 (theta too large for the step to say anything)'
    print(f'{label}: J={J} R={R} mu(E)={E.mean():.3f} mu(E_N+1)={last.mean():.3f} >= m\'={mp:.3f}; '
          f'dim W={dimW} <= {bound:.1f}; theta=min int_E={theta:.2e}; {msg}')


lac2 = [2**k for k in range(11)]
lac3 = [3**k for k in range(1, 8)]
for trial in range(3):
    run(lac2, lac3, m=0.75, meas=0.8, N=5, pieces=6, label=f'two lacunary sets, trial {trial}')
for trial in range(3):
    run([0, 1, 3, 7, 12, 20], [5, 6, 8, 25, 60, 200], m=0.6, meas=0.62, N=6, pieces=2, label=f'two small Sidon-type sets, trial {trial}')
for trial in range(3):
    run(list(range(5)) + [40, 90, 300], [], m=0.2, meas=0.25, N=6, pieces=1, label=f'J=1, trial {trial}')
print('all assertions passed')
