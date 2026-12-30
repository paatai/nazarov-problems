# Curated by Paata Ivanisvili
# Part A, Proposition 2 (dimension bound): checks the algebra of the proof (index conventions, matrix bounds, components)
# on random examples.  The matrix part of the proof holds in every abelian group, so Gamma = Z_P (P prime) is used here.
# Lambda = L1 u L2 with R(L1), R(L2) <= R and many popular differences between L1 and L2.
import numpy as np
rng = np.random.default_rng(3)
P = 4001

def greedy(cands, R, nmax):
    S, cnt = [], {}
    for c in cands:
        if c in S:
            continue
        new = {}
        for s in S:
            for d in ((c - s) % P, (s - c) % P):
                new[d] = new.get(d, 0) + 1
        if all(cnt.get(d, 0) + m <= R for d, m in new.items()):
            for d, m in new.items():
                cnt[d] = cnt.get(d, 0) + m
            S.append(c)
        if len(S) == nmax:
            break
    return S, (max(cnt.values()) if cnt else 0)

def four4(p):            # ||sum p_r e_r||_4^4
    f = np.fft.ifft(p) * P
    return np.mean(np.abs(f) ** 4)

for trial in range(6):
    L1, R1 = greedy([int(x) for x in rng.integers(0, P, 400)], 1, 24)
    Q0 = [int(x) for x in rng.integers(1, P, 14)]
    c2 = [(v + r) % P for v in L1 for r in Q0]
    rng.shuffle(c2)
    L2, R2 = greedy([c for c in c2 if c not in L1], 2, 30)
    R = max(R1, R2, 1)
    Lam = np.array(L1 + L2)
    n1, n = len(L1), len(Lam)
    block = np.array([0] * n1 + [1] * len(L2))
    # real phi: large coefficients at a few r, small ones on many differences u - v
    ph = np.zeros(P, dtype=complex)
    big = Q0[:3]
    for r in big:
        ph[r] += 0.2 * np.exp(2j * np.pi * rng.uniform())
    diffs = [(int(u) - int(v)) % P for u in Lam for v in Lam if u != v]
    for r in rng.choice(diffs, 500, replace=False):
        ph[r] += 0.01 * (rng.normal() + 1j * rng.normal())
    ph[0] = 0
    ph = (ph + np.conj(ph[(-np.arange(P)) % P])) / 2
    ph[0] = 0.5
    A4 = four4(np.abs(ph))
    eps = 0.05
    Q = [r for r in range(1, P) if abs(ph[r]) >= eps]
    inQ0 = np.zeros(P, dtype=bool)
    inQ0[Q] = True
    inQ0[0] = True
    D = (Lam[None, :] - Lam[:, None]) % P           # D[v,u] = u - v
    full, small = ph[D], np.where(inQ0[D], 0, ph[D])
    # identity int phi |f|^2 = sum f^(v) conj f^(u) phi^(u-v)
    a = rng.normal(size=n) + 1j * rng.normal(size=n)
    coef = np.zeros(P, dtype=complex)
    coef[Lam] = a
    f, phx = np.fft.ifft(coef) * P, np.fft.ifft(ph) * P
    err = abs(np.mean(phx * np.abs(f) ** 2) - a @ full @ np.conj(a))
    l4 = np.mean(np.abs(f) ** 4) / np.sum(np.abs(a) ** 2) ** 2
    # block estimates
    delta = [0.02, 0.02, 0.002, 0.002, 0.0012, 0.0012][trial]
    ok, conds, nexc = True, [], 0
    for j in range(2):
        for l in range(2):
            M = small[np.ix_(block == j, block == l)]
            T = M @ np.conj(M.T)
            O = T - np.diag(np.diag(T))
            ok &= np.sum(np.abs(O) ** 2) <= R * A4 + 1e-12
            exc = np.where(np.real(np.diag(T)) >= delta)[0]
            nexc += len(exc)
            idx = np.where(block == j)[0]
            for i in exc:
                w = np.zeros(n, dtype=complex)
                w[idx[i]] = 1
                conds.append(w)
            lam, U = np.linalg.eigh(O.T)
            for s in np.where(lam > delta)[0]:
                w = np.zeros(n, dtype=complex)
                w[idx] = np.conj(U[:, s])
                conds.append(w)
    # components of the graph {v ~ u : u - v in Q} after removal of B (k = 2: Q^[2] = Q u (Q+Q))
    Q2 = set(Q) | {(x + y) % P for x in Q for y in Q}
    Q2.discard(0)
    B = [i for i in range(n) if any(j != i and block[i] == block[j] and int(Lam[j] - Lam[i]) % P in Q2 for j in range(n))]
    keep = [i for i in range(n) if i not in B]
    adj = {i: [j for j in keep if j != i and inQ0[D[i, j]]] for i in keep}
    seen, comps = set(), []
    for i in keep:
        if i not in seen:
            st, c = [i], []
            seen.add(i)
            while st:
                x = st.pop()
                c.append(x)
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y)
                        st.append(y)
            comps.append(c)
    for i in B:
        w = np.zeros(n, dtype=complex)
        w[i] = 1
        conds.append(w)
    # f in the subspace: |I_small(f)| <= k sqrt(2 delta) ||f||^2 and I_main = sum over components
    if conds:
        C = np.array(conds)
        _, s, Vh = np.linalg.svd(C)
        rank = int((s > 1e-10).sum())
        N0 = np.conj(Vh[rank:].T)
    else:
        rank, N0 = 0, np.eye(n)
    worst, errm = 0, 0
    if N0.shape[1] > 0:
        Hs = np.conj(N0.T) @ (small.conj()) @ N0
        Hs = (Hs + np.conj(Hs.T)) / 2
        worst = np.abs(np.linalg.eigvalsh(Hs)).max()
        a = N0 @ (rng.normal(size=N0.shape[1]) + 1j * rng.normal(size=N0.shape[1]))
        main = a @ (full - small) @ np.conj(a)
        errm = abs(main - sum(a[c] @ (full - small)[np.ix_(c, c)] @ np.conj(a[c]) for c in comps))
    print("n=%d R=%d |Q|=%d |B|=%d exceptional=%d codim=%d dim=%d | identity err %.0e | L4 ratio %.2f <= %.2f | HS ok %s | largest comp %d | sup|I_small| %.3f <= %.3f | main err %.0e"
          % (n, R, len(Q), len(B), nexc, rank, n - rank, err, l4, 4 * (1 + R), ok, max(len(c) for c in comps), worst, 2 * np.sqrt(2 * delta), errm))
