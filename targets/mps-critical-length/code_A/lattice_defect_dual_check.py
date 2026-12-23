# Curated by Paata Ivanisvili
"""Check of the dual function of Theorem 13 (constructor_A4.md): one coset of Z plus short defect blocks. Floating point, evidence only.

Lambda = R u S, R = integers of Lambda, S = the others, in blocks of at most K0 consecutive elements.  Phases u arbitrary.
F_R   : MPS dual of the integer set R with weights 1/rank (ranks in Lambda), damping eps.
t_k   : leakage int_I F_R e(lambda_k t) dt, k in S.
Psi_j : integer-frequency functions orthogonal to R, biorthogonal to S, vanishing at t = +-1/2 (explicit product formula).
F_S'  : damped MPS sum of Psi_j with targets t_j (damping eps1 after normalization);  F_S'': same with targets conj(u_j)/r_j (damping eps2).
F = F_R - F_S' + F_S''.  Printed: sup|F|, max_R r|F^ - target|, max_S r|F^ - target| and the same without the correction F_S'.
"""
import sys
import numpy as np


def completion(x):
    c = np.fft.fft(x) / len(x); M = len(x); c[1:M // 2] *= 2; c[M // 2:] = 0
    return np.fft.ifft(c) * M


def damped(blocks_p, eps, A0):
    M = len(blocks_p[0]); F = np.zeros(M, complex); tail = np.zeros(M, complex)
    for p in reversed(blocks_p):
        F += p * np.exp(-eps * tail); tail += completion(np.abs(p) / A0)
    return F


def matching(lam, isR):
    """m_i in {floor, ceil}, one switch per block, running sum of m_i - lam_i in [-1/2, 1/2] at block ends; spares per block."""
    N = len(lam); m = np.full(N, np.nan); s = 0.0; spare = {}
    i = 0
    while i < N:
        if isR[i]:
            i += 1; continue
        e = i
        while e < N and not isR[e]:
            e += 1
        idx = np.arange(i, e); fl = np.floor(lam[idx]); f = lam[idx] - fl; L = len(idx)
        best = min(range(L + 1), key=lambda p: abs(s + (L - p) - f.sum()))   # switch position: ceil from index p on
        m[idx] = fl + (np.arange(L) >= best); s += (L - best) - f.sum()
        used = set(m[idx].astype(int)); hull = range(int(fl[0]), int(fl[-1]) + 2)
        spare_ints = [n for n in hull if n not in used]
        for j in idx:
            nj = int(np.round(lam[j])); spare[j] = nj if nj not in used else min(spare_ints, key=lambda n: abs(n - lam[j]))
        i = e
    return m, spare


def psi_coeffs(lam, S, m, spare):
    """coefficients x_n of Psi_j = sum x_n e(-n t), n in {m_i} u {spare_j}; log-space products."""
    mi = m[S]; lS = lam[S]; out = []
    for a, j in enumerate(S):
        ms = spare[j]; poles = np.append(mi, ms)
        logc = (np.log(abs(lam[j] - ms)) + np.log(abs(lam[j] - mi[a])) - np.log(abs(np.sin(np.pi * lam[j])))
                - sum(np.log(abs(lam[j] - lS[b])) - np.log(abs(lam[j] - mi[b])) for b in range(len(S)) if b != a))
        sgn_c = np.sign(lam[j] - ms) * np.sign(lam[j] - mi[a]) * np.sign(np.sin(np.pi * lam[j])) * np.prod(
            [np.sign(lam[j] - lS[b]) * np.sign(lam[j] - mi[b]) for b in range(len(S)) if b != a])
        coef = {}
        for q, p in enumerate(poles):
            num = [p - lS[b] for b in range(len(S)) if b != a]
            den = [p - r for q2, r in enumerate(poles) if q2 != q]
            logr = sum(np.log(abs(v)) for v in num) - sum(np.log(abs(v)) for v in den)
            sr = np.prod(np.sign(num)) * np.prod(np.sign(den)) if len(den) else 1.0
            coef[int(p)] = coef.get(int(p), 0.0) + sgn_c * sr * np.pi * (-1) ** (int(p) % 2) * np.exp(logc + logr)
        out.append(coef)
    return out


def run(lam, name, phases, eps=0.05, eta=0.3, eps2=0.05, Mg=2 ** 15, rng=None):
    lam = np.sort(lam); assert np.diff(lam).min() >= 1 - 1e-12, 'not 1-separated'
    N = len(lam); isR = np.abs(lam - np.round(lam)) < 1e-12
    R = np.where(isR)[0]; S = np.where(~isR)[0]; r = np.arange(1, N + 1)
    m, spare = matching(lam, isR)
    t = (np.arange(Mg) - Mg // 2) / Mg; dt = 1.0 / Mg
    E = lambda x: np.exp(2j * np.pi * np.outer(t, x))
    blk = np.floor(np.log2(r)).astype(int); nb = blk.max() + 1
    Psi = np.zeros((Mg, len(S)), complex)
    for a, co in enumerate(psi_coeffs(lam, S, m, spare)):
        for n, x in co.items():
            Psi[:, a] += x * np.exp(-2j * np.pi * n * t)
    ES = E(lam[S]); ER = E(lam[R])
    bi = np.abs((ES.T @ Psi) * dt - np.eye(len(S))).max(); orthR = np.abs((ER.T @ Psi) * dt).max(initial=0)
    supPsi = np.abs(Psi).max(); endval = np.abs(Psi[0]).max()
    print(f"{name}: N={N}, |S|={len(S)}, biorth err={bi:.1e}, orth to R={orthR:.1e}, max|Psi|={supPsi:.2f}, |Psi(+-1/2)|={endval:.1e}", flush=True)
    for kind in phases:
        u = {'random': np.exp(2j * np.pi * rng.random(N)), 'alternating': np.exp(1j * np.pi * lam), 'constant': np.ones(N, complex),
             'end point, sign by block': np.exp(1j * np.pi * lam) * (-1.0) ** blk}[kind]
        fR = [(np.exp(-2j * np.pi * np.outer(t, lam[R[blk[R] == q]])) @ (np.conj(u[R[blk[R] == q]]) / r[R[blk[R] == q]])
               if np.any(blk[R] == q) else np.zeros(Mg, complex)) for q in range(nb)]
        FR = damped(fR, eps, 1.0)
        tk = (ES.T @ FR) * dt
        pS = [Psi[:, blk[S] == q] @ tk[blk[S] == q] for q in range(nb)]
        M1 = max(max(np.abs(p).max() for p in pS), 1e-300)
        FS1 = damped(pS, eta * eps, M1)
        pS2 = [Psi[:, blk[S] == q] @ (np.conj(u[S][blk[S] == q]) / r[S][blk[S] == q]) for q in range(nb)]
        A2 = max(np.abs(p).max() for p in pS2)
        FS2 = damped(pS2, eps2, A2)
        F = FR - FS1 + FS2; tgt = np.conj(u) / r
        def errs(G):
            P = np.concatenate([(ER.T @ G) * dt, (ES.T @ G) * dt]); T = np.concatenate([tgt[R], tgt[S]])
            rr = np.concatenate([r[R], r[S]]); e = rr * np.abs(P - T)
            return e[:len(R)].max(initial=0), e[len(R):].max(initial=0)
        e1, e2 = errs(F); g1, g2 = errs(FR + FS2)
        print(f"  {kind:26s} sup|F|={np.abs(F).max():7.2f}  err R={e1:.3f} err S={e2:.3f} | without F_S': err R={g1:.3f} err S={g2:.3f}", flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(3)
    ph = ['random', 'alternating', 'constant', 'end point, sign by block']
    # integer runs [2^i+2, 2^(i+1)-1] separated by single half-integers 2^(i+1)+1/2 (one defect per dyadic block)
    L = [1.0, 2.0, 3.0, 4.5]
    for i in range(2, 7):
        L += list(np.arange(2 ** i + 2, 2 ** (i + 1))) + [2 ** (i + 1) + 0.5]
    run(np.array(L), 'one half-integer defect per dyadic block', ph, rng=rng)
    # integers with random defect blocks (1 or 2 elements, random fractional parts), about every 6 elements
    x = 1.0; L = []
    while len(L) < 130:
        run_len = rng.integers(1, 10); L += list(x + np.arange(run_len)); x = L[-1] + 1
        k = rng.integers(1, 3); f0 = rng.uniform(0.05, 0.95)
        for _ in range(k):
            L.append(np.floor(L[-1]) + 1 + f0 if f0 > 0 else L[-1] + 1); f0 = rng.uniform(f0, 0.95) if rng.random() < 0.5 else f0
        x = np.ceil(L[-1]) + 1
    run(np.array(L), 'random defect blocks of size 1-2', ph, rng=rng)
    # integer runs of length 2^i separated by half-integer runs of length 4
    L = []; x = 1.0
    for i in range(1, 7):
        L += list(x + np.arange(2 ** i)); L += list(L[-1] + 1.5 + np.arange(4)); x = L[-1] + 1.5
    run(np.array(L), 'integer runs 2^i, half-integer blocks of 4', ph, rng=rng)
    # random integer runs and random defect blocks of size 1-5, random fractional parts non-decreasing inside a block
    L = []; x = 1.0
    while len(L) < 250:
        L += list(x + np.arange(rng.integers(1, 20))); f = np.sort(rng.uniform(0.02, 0.98, rng.integers(1, 6)))
        L += list(L[-1] + 1 + np.arange(len(f)) + f); x = np.ceil(L[-1]) + 1
    run(np.array(L), 'random defect blocks of size 1-5', ph, rng=rng)
