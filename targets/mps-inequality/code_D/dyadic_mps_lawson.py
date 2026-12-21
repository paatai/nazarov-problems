"""Global MPS-form dual functions for the dyadic sets of Question q:dyadic.

Lambda = union_{i=1}^m (theta_i + {2^i, ..., 2^{i+1}-2}),  theta_i in {0, 1/2} alternating ('half')
or all 0 ('int').  One analytic multiplier per block (= per run):
    T = sum_i f_i G_i,   f_i = sum_{lambda in block i} u_lambda e_{-lambda} / R(lambda),
    |G_i| <= nu * B_i,   B_i = exp(-eta sum_{l>i} |f_l|)   (the constraint of Lemma 6.4 / q:junction),
and EXACT interpolation R(lambda) int_I e_lambda T = u_lambda for every lambda in Lambda.
nu*(m) = least such nu.  Then T/nu* is an MPS-form dual function with relative errors 1 - 1/nu* on all
of Lambda, so by Lemma 6.1 (with Gamma = Lambda, L = 0) rho(Lambda, a) >= (1 - rho0)/sup|T| for the
signs u of a.  A bounded nu*(m) is what the strategy of Question q:junction needs for q:dyadic.

Targets: 'worst' u = e(lambda/2) i^i on block i (relative phase pi/2 at every junction, the worst case of
constructor_D.md section 2.2); 'alt' u = e(lambda/2); 'one' u = 1.
Lawson's algorithm as in qjunction_lawson.py (certified grid bracket for nu*).

With base b > 2 the blocks are theta_i + {b^i, ..., b^{i+1}-2} (junction ranks grow by the factor b).
With pieces='dyadic' each run is cut at the dyadic rank boundaries 2^j and every piece gets its own multiplier
(the pieces of Question q:junction); pieces='run' uses one multiplier per run.
Usage: python3 dyadic_mps_lawson.py m [half|int] [worst|best|alt|one|randblk<seed>] [iters] [Kf] [eta] [negf] [base] [run|dyadic]
"""
import sys, time
import numpy as np
import scipy.linalg as sl
from qjunction_lawson import toeplitz_from_weights


def build(m, thetas='half', kind='worst', Kf=4.0, eta=0.03, Mf=8, negf=0.0, base=2, pieces='run'):
    """negf > 0 allows non-analytic multipliers: G_i has frequencies in [-negf 2^i, Kf 2^i]."""
    lam, blk = [], []
    for i in range(1, m + 1):
        th = 0.5 * (i % 2 == 0) if thetas == 'half' else 0.0
        n = np.arange(base ** i, base ** (i + 1) - 1, dtype=float)
        lam.append(n + th); blk.append(np.full(len(n), i))
    lam = np.concatenate(lam); blk = np.concatenate(blk)
    R = np.arange(1, len(lam) + 1, dtype=float)
    if kind == 'worst':
        u = np.exp(1j * np.pi * lam) * (1j) ** blk
    elif kind == 'best':
        u = np.exp(1j * np.pi * lam) * (-1j) ** blk
    elif kind.startswith('randblk'):
        rng = np.random.default_rng(int(kind[7:] or 0))
        ph = np.exp(2j * np.pi * rng.random(m + 1))
        u = np.exp(1j * np.pi * lam) * ph[blk]
    elif kind == 'alt':
        u = np.exp(1j * np.pi * lam)
    elif kind == 'one':
        u = np.ones(len(lam), dtype=complex)
    else:
        raise ValueError(kind)
    w = u / R
    # pieces: one per run ('run'), or the runs cut at the dyadic rank boundaries ('dyadic', as in q:junction)
    if pieces == 'dyadic':
        key = blk * 64 + np.floor(np.log2(R)).astype(int)
    else:
        key = blk
    _, pid = np.unique(key, return_inverse=True)       # piece labels in increasing rank order
    blocks = []
    for i in range(pid.max() + 1):
        sel = pid == i
        scale = 2 ** int(np.floor(np.log2(R[sel].min()))) if pieces == 'dyadic' else base ** (i + 1)
        Kn = int(negf * scale)                     # lowest frequency of G_i is -Kn
        K = int(Kf * scale) + 4 + Kn               # G_i = e_{-Kn} * (polynomial of degree K)
        M = int(Mf * (K + 1))
        # sum_{l>i} |f_l| on the grid t = j/M (fold frequencies mod M: exact at grid points)
        S = np.zeros(M)
        for l in range(i + 1, pid.max() + 1):
            sl_ = pid == l
            n = np.round(lam[sl_] - lam[sl_][0]).astype(int)
            v = np.zeros(M, dtype=complex)
            np.add.at(v, n % M, w[sl_])
            S += np.abs(np.fft.fft(v))
        B = np.exp(-eta * S)
        # columns: R(lam) conj(u) F_i(lam + k), F_i(x) = sum_{mu in block i} w_mu sinc(x - mu)
        A = np.zeros((len(lam), K + 1), dtype=complex)
        mu = lam[sel]
        for c in (0.0, 0.5):
            on = np.abs((lam - c) - np.round(lam - c)) < 1e-9
            if not on.any():
                continue
            x0 = lam[on].min() - Kn
            nlat = int(round(lam[on].max() - x0)) + K + 1
            xl = x0 + np.arange(nlat)
            F = np.zeros(nlat, dtype=complex)
            step = max(1, 2_000_000 // len(mu))
            for s in range(0, nlat, step):
                F[s:s + step] = np.sinc(xl[s:s + step, None] - mu[None, :]) @ w[sel]
            # column k <-> frequency k - Kn of G_i, pairing F_i(lambda + k - Kn)
            idx = np.round(lam[on] - x0 - Kn).astype(int)[:, None] + np.arange(K + 1)[None, :]
            A[on] = F[idx]
        A *= (R * np.conj(u))[:, None]
        blocks.append(dict(i=i, K=K, M=M, B=B, A=A))
    return dict(lam=lam, R=R, u=u, blk=blk, blocks=blocks, b=np.ones(len(lam), dtype=complex))


def lawson(S, iters=300, p=1.0, verbose=True, tol=2e-3):
    bl = S['blocks']; b = S['b']
    tot = sum(B['M'] for B in bl)
    W = [np.ones(B['M']) / tot for B in bl]
    best_up, best_low = np.inf, 0.0
    S['per_block'] = None
    for it in range(iters):
        Xs = []
        Gm = np.zeros((len(b), len(b)), dtype=complex)
        for B, wt in zip(bl, W):
            Q = toeplitz_from_weights(wt / B['B'] ** 2, B['K'], B['M'])
            reg = 1e-13 * np.trace(Q).real / (B['K'] + 1)
            L = sl.cho_factor(Q + reg * np.eye(B['K'] + 1), lower=True)
            X = sl.cho_solve(L, B['A'].conj().T)
            Xs.append(X)
            Gm += B['A'] @ X
        lam_ = np.linalg.solve(Gm, b)
        phi = np.real(np.vdot(lam_, b))
        best_low = max(best_low, np.sqrt(max(phi, 0.0)))
        errs = []
        for B, X in zip(bl, Xs):
            g = X @ lam_
            G = np.fft.fft(np.concatenate([g, np.zeros(B['M'] - B['K'] - 1)]).conj()).conj()
            errs.append(np.abs(G) / B['B'])
        up = max(e.max() for e in errs)
        if up < best_up:
            S['per_block'] = [float(e.max()) for e in errs]
        best_up = min(best_up, up)
        if verbose and (it % 50 == 0):
            print(f"   it={it} lower={best_low:.4f} upper={best_up:.4f}", flush=True)
        W = [wt * e ** p for wt, e in zip(W, errs)]
        s = sum(wt.sum() for wt in W)
        W = [wt / s for wt in W]
        if best_up - best_low < tol * best_up:
            break
    return best_low, best_up, it


if __name__ == '__main__':
    m = int(sys.argv[1])
    th = sys.argv[2] if len(sys.argv) > 2 else 'half'
    kind = sys.argv[3] if len(sys.argv) > 3 else 'worst'
    iters = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    Kf = float(sys.argv[5]) if len(sys.argv) > 5 else 4.0
    eta = float(sys.argv[6]) if len(sys.argv) > 6 else 0.03
    negf = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
    base = int(sys.argv[8]) if len(sys.argv) > 8 else 2
    pieces = sys.argv[9] if len(sys.argv) > 9 else 'run'
    t0 = time.time()
    S = build(m, th, kind, Kf, eta, negf=negf, base=base, pieces=pieces)
    low, up, it = lawson(S, iters, verbose=False)
    print(f"m={m} base={base} pieces={pieces}({len(S['blocks'])}) N={len(S['lam'])} thetas={th} targets={kind} Kf={Kf} eta={eta} negf={negf}: nu* in [{low:.4f}, {up:.4f}] "
          f"-> rho0 = 1-1/nu* in [{1-1/low:.4f}, {1-1/up:.4f}]  iters={it+1} time={time.time()-t0:.0f}s", flush=True)
    if S.get('per_block'):
        print('   max|G_i|/B_i per block i=1..m:', ' '.join(f'{v:.2f}' for v in S['per_block']), flush=True)
