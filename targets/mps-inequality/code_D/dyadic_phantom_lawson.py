"""MPS-form dual functions with phantom continuations, for the dyadic sets of Question q:dyadic.

As dyadic_mps_lawson.py (one analytic multiplier per run), but every run except the top one also gets a
"phantom" piece: the continuation of the run, with the same alternating targets, on the free positions of
its own coset above the junction, i.e. the points of theta_i + Z inside the span of the next run (these are
not in Lambda).  So
    T = sum_i f_i G_i + sum_{i<m} ft_i H_i,   ft_i = sum_{x phantom} u_x e_{-x} / Rt(x),
where Rt(x) is the rank the point x would have, and all multipliers are analytic polynomials with
    |multiplier of piece p| <= nu * exp(-eta sum_{q above p} |piece q|)
in the order run i < phantom i < run i+1 < ...  This keeps the telescoping bound |T| <= nu E_eta of
Lemma 6.4(iii).  Pairings are required to be exact on Lambda only.  nu* bounded in m would mean that the
"reflected" pieces repair the MPS form at junctions of jump 1/2.

Usage: python3 dyadic_phantom_lawson.py m [worst|best|alt|one|randblk<seed>] [iters] [Kf] [eta] [phantom_fraction] [base]
"""
import sys, time
import numpy as np
from dyadic_mps_lawson import lawson


def targets_for(x, blkid, kind, m):
    if kind == 'worst':
        return np.exp(1j * np.pi * x) * (1j) ** blkid
    if kind == 'best':
        return np.exp(1j * np.pi * x) * (-1j) ** blkid
    if kind.startswith('randblk'):
        rng = np.random.default_rng(int(kind[7:] or 0))
        ph = np.exp(2j * np.pi * rng.random(m + 1))
        return np.exp(1j * np.pi * x) * ph[blkid]
    if kind == 'alt':
        return np.exp(1j * np.pi * x)
    if kind == 'one':
        return np.ones(len(x), dtype=complex)
    raise ValueError(kind)


def build(m, kind='worst', Kf=4.0, eta=0.03, Mf=8, pfrac=1.0, base=2, phantoms=True):
    lam, blk = [], []
    for i in range(1, m + 1):
        th = 0.5 * (i % 2 == 0)
        n = np.arange(base ** i, base ** (i + 1) - 1, dtype=float)
        lam.append(n + th); blk.append(np.full(len(n), i))
    lam = np.concatenate(lam); blk = np.concatenate(blk)
    R = np.arange(1, len(lam) + 1, dtype=float)
    u = targets_for(lam, blk, kind, m)
    # pieces in increasing order: (frequencies, weights w = u/R, scale)
    pieces = []
    for i in range(1, m + 1):
        sel = blk == i
        pieces.append(dict(mu=lam[sel], w=u[sel] / R[sel], scale=base ** i, real=True))
        if phantoms and i < m:
            top = lam[sel].max(); rtop = R[sel].max()
            nxt = lam[blk == i + 1]
            npts = int(pfrac * (nxt.max() - top))
            x = top + np.arange(1, npts + 1, dtype=float)          # same coset as run i
            Rt = rtop + (x - top)
            ux = targets_for(x, np.full(len(x), i), kind, m)
            pieces.append(dict(mu=x, w=ux / Rt, scale=base ** (i + 1), real=False))
    blocks = []
    P = len(pieces)
    for p, pc in enumerate(pieces):
        K = int(Kf * pc['scale']) + 4
        M = int(Mf * (K + 1))
        S = np.zeros(M)
        for q in range(p + 1, P):
            n = np.round(pieces[q]['mu'] - pieces[q]['mu'][0]).astype(int)
            v = np.zeros(M, dtype=complex)
            np.add.at(v, n % M, pieces[q]['w'])
            S += np.abs(np.fft.fft(v))
        B = np.exp(-eta * S)
        A = np.zeros((len(lam), K + 1), dtype=complex)
        mu, wv = pc['mu'], pc['w']
        for c in (0.0, 0.5):
            on = np.abs((lam - c) - np.round(lam - c)) < 1e-9
            if not on.any():
                continue
            x0 = lam[on].min()
            nlat = int(round(lam[on].max() - x0)) + K + 1
            xl = x0 + np.arange(nlat)
            F = np.zeros(nlat, dtype=complex)
            step = max(1, 2_000_000 // len(mu))
            for s in range(0, nlat, step):
                F[s:s + step] = np.sinc(xl[s:s + step, None] - mu[None, :]) @ wv
            idx = np.round(lam[on] - x0).astype(int)[:, None] + np.arange(K + 1)[None, :]
            A[on] = F[idx]
        A *= (R * np.conj(u))[:, None]
        blocks.append(dict(K=K, M=M, B=B, A=A, real=pc['real']))
    return dict(lam=lam, R=R, u=u, blocks=blocks, b=np.ones(len(lam), dtype=complex))


if __name__ == '__main__':
    m = int(sys.argv[1])
    kind = sys.argv[2] if len(sys.argv) > 2 else 'worst'
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    Kf = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
    eta = float(sys.argv[5]) if len(sys.argv) > 5 else 0.03
    pfrac = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
    base = int(sys.argv[7]) if len(sys.argv) > 7 else 2
    t0 = time.time()
    S = build(m, kind, Kf, eta, pfrac=pfrac, base=base, phantoms=pfrac > 0)
    low, up, it = lawson(S, iters, verbose=False)
    print(f"m={m} base={base} phantom_fraction={pfrac} N={len(S['lam'])} pieces={len(S['blocks'])} targets={kind} "
          f"Kf={Kf} eta={eta}: nu* in [{low:.4f}, {up:.4f}] -> rho0 = 1-1/nu* in [{1-1/low:.4f}, {1-1/up:.4f}] "
          f"iters={it+1} time={time.time()-t0:.0f}s", flush=True)
    if S.get('per_block'):
        tags = ['r' if b['real'] else 'p' for b in S['blocks']]
        print('   max|mult|/bound per piece:', ' '.join(f'{t}{v:.2f}' for t, v in zip(tags, S['per_block'])), flush=True)
