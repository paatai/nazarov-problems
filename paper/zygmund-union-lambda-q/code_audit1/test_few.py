# Curated by Paata Ivanisvili
# Random test of Proposition 3.1, of its Steps 2-4 and of Lemma 3.2(b) of paper/zygmund-union-lambda-q (audit 1).
import numpy as np, itertools, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def mult(A):
    d = {}
    for a in A:
        for b in A:
            if a != b: d[a-b] = d.get(a-b, 0)+1
    return max(d.values()) if d else 0
def rand_set(size, M, R):
    S = []
    while len(S) < size:
        x = int(rng.integers(0, M))
        if x in S: continue
        if mult(S+[x]) <= R: S.append(x)
        elif rng.random() < 0.02: M += 1
    return sorted(S)
def proper_H(A):          # largest number of unordered proper relations per pair, A a B_2-set
    s2 = {}
    for x, y in itertools.combinations_with_replacement(A, 2): s2.setdefault(x+y, []).append((x, y))
    best = 0
    for a in A:
        for a1 in A:
            if a == a1: continue
            n = 0
            for s, L in s2.items():
                for (z, w) in s2.get(s+a-a1, []):
                    for (x, y) in L:
                        if not ({a, x, y} & {a1, z, w}): n += 1
            best = max(best, n)
    return best
worst = 0; worstT0 = 0; worstmult = 0; worstb = 0
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
    R = int(rng.integers(1, 4)); na = int(rng.integers(3, 8)); nb = int(rng.integers(3, 8))
    A = rand_set(na, int(rng.integers(14, 60)), R)
    B0 = rand_set(nb+3, int(rng.integers(14, 60)), R); B = [b for b in B0 if b not in A][:nb]
    if len(B) < 3: continue
    n = len(A)+len(B); N = int(rng.integers(1, n+1))
    G = rng.normal(size=(n, N))+1j*rng.normal(size=(n, N))
    if rng.random() < .5: G = G*(rng.random((n, 1))**3)     # uneven masses
    if rng.random() < .3: G[:, 0] += 5
    Q, _ = np.linalg.qr(G)                                   # columns = gamma_l
    v = Q                                                    # v_lambda = row lambda
    lam = A+B; idx = {('A', a): i for i, a in enumerate(A)}; idx.update({('B', b): len(A)+i for i, b in enumerate(B)})
    rho = (v @ v.conj().T)/N; r0 = np.real(np.diag(rho))
    Aset, Bset = set(A), set(B)
    ks = sorted({a-b for a in A for b in B})
    s = {k: sum(r0[idx['A', a]] for a in A if a-k in Bset) for k in ks}
    w = {k: sum(rho[idx['A', a], idx['B', a-k]] for a in A if a-k in Bset) for k in ks}
    nA = len(A); nv = np.sqrt(np.maximum(r0[:nA], 0))
    kap = np.where(np.outer(nv, nv) > 1e-14, np.abs(rho[:nA, :nA])**2/np.maximum(np.outer(nv, nv), 1e-300), 0)
    prs = [(i, j) for i in range(nA) for j in range(nA) if i != j]
    dif = {}
    for i, j in prs: dif[A[i]-A[j]] = dif.get(A[i]-A[j], 0)+kap[i, j]
    Theta = sum(dif[d1]*dif[d2]*dif.get(-d1-d2, 0) for d1 in dif for d2 in dif)
    for tau in (0.02, 0.1, 0.3, 0.7):
        K = [k for k in ks if s[k] < tau]; Kset = set(K)
        lhs = sum(abs(w[k])**2 for k in K)
        rhs = 1/N+R**(2/3)*(1/N+3*tau+Theta**.5)**(1/3)
        worst = max(worst, lhs/rhs)
        T0 = 0; terms = {}; Tsum = 0; trW3 = 0
        for b1, b2, b3 in itertools.permutations(B, 3):
            for k1 in K:
                p1, q1 = b1+k1, b2+k1
                if p1 not in Aset or q1 not in Aset: continue
                for k2 in K:
                    p2, q2 = b2+k2, b3+k2
                    if p2 not in Aset or q2 not in Aset: continue
                    for k3 in K:
                        p3, q3 = b3+k3, b1+k3
                        if p3 not in Aset or q3 not in Aset: continue
                        I = [idx['A', x] for x in (p1, q1, p2, q2, p3, q3)]
                        Pi = float(np.prod(np.sqrt(r0[I]))); Tsum += Pi
                        trW3 += rho[I[2], I[1]]*rho[I[4], I[3]]*rho[I[0], I[5]]
                        if len({k1, k2, k3}) < 3: T0 += Pi
                        else:
                            key = (p1, q1, p2, q2, p3, q3); terms[key] = terms.get(key, 0)+1
        assert Tsum <= R**3+1e-9
        worstT0 = max(worstT0, T0/(3*R*R*tau))
        if terms: worstmult = max(worstmult, max(terms.values())/R)
        assert abs(trW3.imag) < 1e-9 and trW3.real <= 3*R*R*tau+R*R*Theta**.5+1e-9
    if mult(A) <= 1:
        H = proper_H(A); worstb = max(worstb, Theta/(2*N**-1.5+4*H*N**-2.0))
print('max lhs/rhs (3.1): %.3f; T0 bound used: %.3f; multiplicity/R: %.2f; Lemma 3.2(b) used: %.3f' % (worst, worstT0, worstmult, worstb))
