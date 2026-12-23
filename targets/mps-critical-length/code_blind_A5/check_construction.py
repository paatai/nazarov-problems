# Sanity check of Sections 2 and 3 of blind_reconstruction_A5.md: the two dual functions F are computed on a grid.
# Evidence only, not a proof.  Everything is a function on the circle; transforms at non-integers are sinc series.
import numpy as np
rng = np.random.default_rng(5)
G = 2 ** 15
FR = np.fft.fftfreq(G, 1 / G)                       # integer frequencies of the grid


def make_set(N, K, eta, nruns):
    """1-separated Lambda = A u B u R' (theta = 0): list of (value, kind), kind 0 = A, 1 = B, 2.. = lattice runs of R'"""
    L, kind, x, runs = [], [], 0.0, 0
    where = set(np.sort(rng.choice(np.arange(3, N - 3), nruns, replace=False)).tolist()) if nruns else set()
    hist = []                                       # last elements of Lambda_0 outside Z
    while len(L) < N:
        if any(w <= len(L) for w in where):         # lattice run in another coset
            where = {w for w in where if w > len(L)}
            th = rng.choice([.5, rng.random(), .02, .98]); y = np.ceil(x + 1 - th) + th
            for _ in range(int(2 ** (rng.random() * np.log2(N / 2)))):
                L.append(y); kind.append(2 + runs); x = y; y += 1
            runs += 1
        elif rng.random() < .5:
            x = np.ceil(x + 1)
            for _ in range(int(2 ** (rng.random() * 6))):
                L.append(x); kind.append(0); x += 1
            x -= 1; hist = []
        else:
            y = x + 1 + rng.random() * rng.choice([1, .01])
            for _ in range(rng.integers(1, 5 * K)):
                if len(hist) >= K: y = max(y, hist[-K] + K + eta)
                if abs(y - round(y)) < 1e-7: y += 1e-6
                L.append(y); kind.append(1); hist.append(y); x = y; y += 1 + (0 if rng.random() < .6 else .3 * rng.random())
    L, kind = np.array(L[:N]), np.array(kind[:N])
    assert np.diff(L).min() >= 1 - 1e-9
    return L, kind


def dual_functions(B):
    """Fourier coefficients of g_mu, mu in B: they are supported on the union of the sets J_s"""
    fl = np.floor(B).astype(int); cl, cur = [], []
    for i in range(len(B)):
        if cur and fl[i] != fl[cur[-1]] + 1: cl.append(cur); cur = []
        cur.append(i)
    if cur: cl.append(cur)
    zc, zeros, poles = np.empty(len(B), complex), [], []
    for c in cl:
        J = np.append(fl[c], fl[c[-1]] + 1); z = J.sum() - B[c].sum() + 1j
        zc[c] = z; zeros += list(B[c]) + [z]; poles += list(J)
    zeros, poles = np.array(zeros, complex), np.array(poles, float)

    def prod(x, zs, ps):                            # prod (x-z) / prod (x-p), ordered to avoid overflow
        a, b = x - zs, x - ps
        return np.exp(np.sum(np.log(a.astype(complex))) - np.sum(np.log(b.astype(complex))))
    Sn = np.array([np.pi * (-1) ** int(p) * prod(p, zeros, np.delete(poles, i)) for i, p in enumerate(poles)])
    C = np.empty((len(B), len(poles)), complex)
    for i, m in enumerate(B):
        dS = np.sin(np.pi * m) * prod(m, np.delete(zeros, np.argmin(np.abs(zeros - m))), poles)
        C[i] = (m - zc[i]) / dS * Sn / ((poles - m) * (poles - zc[i]))
    return poles.astype(int), C


def to_grid(freq, coef):
    a = np.zeros(G, complex); np.add.at(a, np.asarray(freq, int) % G, coef)
    return np.fft.ifft(a) * G


def transform(F, xs):
    c = np.fft.fft(F) / G
    return np.array([np.sum(c * np.sinc(x - FR)) for x in xs])


def damped_sum(fs, ws, kap):
    F = np.zeros(G, complex)
    for f, w in zip(fs, ws):                        # F_r = F_{r-1} e^{-kappa h_r} + f_r
        c = np.fft.fft(w) / G; c[FR > 0] = 0; c[FR < 0] *= 2
        F = F * np.exp(-kap * np.fft.ifft(c) * G) + f
    return F


def run(L, kind, u, kapB, kapA):
    N = len(L); r = np.floor(np.log2(np.arange(1, N + 1))).astype(int); R = r.max()
    A, B, Rp = np.where(kind == 0)[0], np.where(kind == 1)[0], np.where(kind > 1)[0]
    J, C = dual_functions(L[B]) if len(B) else (np.array([0]), np.zeros((0, 1)))
    w8 = 2.0 ** r
    # Section 2
    fs = [to_grid(J, (u[B] * (r[B] == q) / 2.0 ** q) @ C) if len(B) else np.zeros(G, complex) for q in range(R + 1)]
    F = damped_sum(fs, [np.abs(f) for f in fs], kapB); T = transform(F, L) * w8
    s2 = (np.abs(F).max(), max(np.abs(f).max() for f in fs), np.abs(T[B] - u[B]).max(initial=0), np.abs(T[A]).max(initial=0), np.abs(T[Rp]).max(initial=0))
    # Section 3
    fs, ws, sumb = [], [], 0
    for q in range(R + 1):
        a = A[r[A] == q]; fA = to_grid(np.round(L[a]), u[a] / 2.0 ** q); fB = np.zeros(G, complex)
        b = np.where(np.abs(r[B] - q) <= 1)[0]
        if len(a) and len(b):
            val = np.array([np.sum(u[a] / 2.0 ** q * np.sinc(x - L[a])) for x in L[B][b]])
            fB = to_grid(J, -val @ C[b]); sumb = max(sumb, np.abs(val).sum())
        fs.append(fA + fB); ws.append(np.abs(fA) + np.abs(fB))
    F = damped_sum(fs, ws, kapA); T = transform(F, L) * w8
    q3 = 0.0
    for i in Rp:                                    # quotient of |F^(rho)| and the right side of (3.5)
        run_ = L[kind == kind[i]]; D = 1 + min(L[i] - run_[0], run_[-1] - L[i]); s = 2.0 ** r[i]
        q3 = max(q3, np.abs(T[i]) / (1 + max(np.log(s / D), 0) + s ** .5 * D ** -1.5))
    s3 = (np.abs(F).max(), max(w.max() for w in ws), np.abs(T[A] - u[A]).max(initial=0), np.abs(T[B]).max(initial=0), q3, sumb)
    return s2, s3


print('Section 2:  sup|F|  sup|f_r| | errors times 2^r: on B, on A | values times 2^r on R\'')
print('Section 3:  sup|F|  sup w_r  | error times 2^r on A | values times 2^r on B | quotient in (3.5) | largest sum |b_{r,mu}|')
for N in (63, 255, 1023):
    for kap in (.1, .02):
        a2, a3 = [], []
        for trial in range(6):
            K, eta = [(1, .5), (2, .5), (3, 1)][trial % 3]
            L, kind = make_set(N, K, eta, 3)
            u = [np.exp(2j * np.pi * rng.random(N)), np.exp(1j * np.pi * L)][trial // 3]   # random phases; peak at t = 1/2
            s2, s3 = run(L, kind, u, kap, kap); a2.append(s2); a3.append(s3)
        print('N=%4d kappa=%.2f  Sec.2: ' % (N, kap) + ' '.join('%.3g' % v for v in np.max(a2, axis=0)) + '   Sec.3: ' + ' '.join('%.3g' % v for v in np.max(a3, axis=0)), flush=True)
