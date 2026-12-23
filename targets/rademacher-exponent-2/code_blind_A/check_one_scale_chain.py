"""Toy run of the one-scale argument (Lemmas 1, 4, 5 of the report) on an explicit example.

Omega = {+1,-1}^K (all patterns), T = grid with G points, frequencies 0..K-1.
E = union of {pattern omega} x arc, f = a bad direction of the form g -> int_E |g|^2,
b = a random constant.  Checked:
 (S3) for shifts t with mu(E'_t) > 0: G_t has at least N - n_t eigenvalues <= (2N/mu(E'_t)) int_E |f-b|^2,
      n_t = (number of eigenvalues of g -> int_{E'_t}|g|^2 below mu(E'_t)/2) + 1;
 (S5) max_j rho(m_j)/dist_j >= avg_T[sigma_min]/(n+1) for every (n+1)-tuple of frequencies;
 (S6) for the minimiser Lambda of prod rho / Gram^{1/2}: rho(m) >= c_n dist(e_m, span Lambda), all m;
 (S7) for every omega: int_T dist^2( f(omega,x+.), Exp(Lambda) ) dx = sum |a_m|^2 dist^2(e_m, span Lambda).
"""
import itertools
import numpy as np

rng = np.random.default_rng(7)


def gram(freqs, delta):
    d = np.subtract.outer(freqs, freqs).astype(float)
    x = d * delta
    out = np.ones_like(x, dtype=complex)
    nz = x != 0
    out[nz] = (np.exp(2j * np.pi * x[nz]) - 1) / (2j * np.pi * x[nz])
    return out  # <e_m, e_l> in L^2((0,delta), ds/delta), entry [m,l]


def dist2(m, Lam, Gr):
    """squared distance in H_delta of e_m to span{e_l : l in Lam}"""
    Lam = list(Lam)
    A = Gr[np.ix_(Lam, Lam)]
    v = Gr[m, Lam]                        # <e_m, e_l>
    c = np.linalg.solve(A.T, v)           # sum_j c_j <e_j, e_l> = <e_m, e_l>
    return max((Gr[m, m] - np.sum(c * v.conj())).real, 0.0)


def main(K=8, G=400, delta=0.30, n_target=3, trials=400):
    patt = np.array(list(itertools.product([1, -1], repeat=K)), dtype=float)
    P = len(patt)
    theta = np.arange(G) / G
    ex = np.exp(2j * np.pi * np.outer(np.arange(K), theta))      # K x G
    E = np.zeros((P, G), dtype=bool)
    for i in range(P):                                            # patterns with four signs fixed
        if patt[i, 0] == 1 and patt[i, 1] == -1 and patt[i, 2] == 1:
            s = rng.integers(0, G)
            ln = int(G * (0.45 + 0.1 * rng.random()))
            E[i, (s % 5 + np.arange(ln)) % G] = True
    w = 1.0 / (P * G)
    muE = E.sum() * w

    def form(ind):
        prof = np.einsum('pk,pl,pg->klg', patt, patt, ind.astype(float)) * w
        M = np.empty((K, K), dtype=complex)
        for k in range(K):
            for l in range(K):
                M[k, l] = np.sum(prof[k, l] * ex[k] * ex[l].conj())   # int 1_E phi_k conj(phi_l)
        return M   # int_E |sum a_k phi_k|^2 = sum a_k conj(a_l) M[k,l]

    ME = form(E)
    ev, U = np.linalg.eigh(ME.T)
    a = U[:, 0] / np.linalg.norm(U[:, 0])
    b = 0.01 * rng.standard_normal(P)
    f = np.einsum('pk,k,kg->pg', patt, a, ex)
    intE = np.sum(np.abs(f - b[:, None]) ** 2 * E) * w
    print(f"mu(E)={muE:.4f}  int_E|f-b|^2/mu(E)={intE/muE:.3e}  (norm of f = 1)")
    D = int(delta * G)
    n = n_target
    N = 4 * n
    Gr = gram(np.arange(K), delta)
    acc = np.zeros(K)
    sig = {tup: 0.0 for tup in itertools.combinations(range(K), n + 1)}
    good, s3_ok, nmax = 0, True, 0
    for _ in range(trials):
        tk = rng.integers(0, D, size=N)
        Et = np.ones_like(E)
        for t in tk:
            Et &= np.roll(E, -t, axis=1)
        m_ = Et.sum() * w
        if m_ <= 0:
            continue
        Mt = form(Et)
        nt = int(np.sum(np.linalg.eigvalsh(Mt.T) < m_ / 2)) + 1
        if nt > n:
            continue
        nmax = max(nmax, nt)
        good += 1
        V = np.exp(-2j * np.pi * np.outer(tk, np.arange(K)) / G)     # columns v_t(m)
        Gt = (V * np.abs(a) ** 2) @ V.conj().T
        lam, W = np.linalg.eigh(Gt)
        kap = 2 * N / m_ * intE
        s3_ok &= bool(np.sum(lam <= kap * (1 + 1e-9)) >= N - nt)
        Pi = W[:, :N - n] @ W[:, :N - n].conj().T
        acc += np.sum(np.abs(Pi @ V) ** 2, axis=0)
        for tup in sig:
            L = np.linalg.cholesky(Gr[np.ix_(tup, tup)].T + 1e-15 * np.eye(n + 1))
            A = V[:, tup].conj() @ np.linalg.inv(L.conj().T)
            sig[tup] += np.linalg.svd(A, compute_uv=False)[-1]
    rho = np.sqrt(acc / good)
    print(f"admissible shift vectors: {good}/{trials}, max n_t={nmax}, (S3) {'ok' if s3_ok else 'FAILS'}")
    s5_ok, cn = True, np.inf
    for tup in sig:
        r = [rho[m] / np.sqrt(max(dist2(m, [q for q in tup if q != m], Gr), 1e-300)) for m in tup]
        s5_ok &= max(r) >= sig[tup] / good / (n + 1) * (1 - 1e-6)
        cn = min(cn, max(r))
    print(f"(S5) {'ok' if s5_ok else 'FAILS'};  c_n = min over tuples = {cn:.3e}")
    best, Lam = np.inf, None
    for S in itertools.combinations(range(K), n):
        H = np.prod(rho[list(S)]) / np.sqrt(np.linalg.det(Gr[np.ix_(S, S)]).real)
        if H < best:
            best, Lam = H, S
    s6 = [rho[m] / np.sqrt(dist2(m, Lam, Gr)) for m in range(K) if m not in Lam]
    print(f"Lambda={Lam}; (S6) min rho/dist = {min(s6):.3e} >= c_n: {'ok' if min(s6) >= cn*(1-1e-6) else 'FAILS'}")
    rhs = sum(abs(a[m]) ** 2 * dist2(m, Lam, Gr) for m in range(K) if m not in Lam)
    x, wq = np.polynomial.legendre.leggauss(40)
    s = (x + 1) / 2 * delta
    wq = wq / 2
    B = np.exp(2j * np.pi * np.outer(s, Lam)) * np.sqrt(wq)[:, None]
    Qm, _ = np.linalg.qr(B)
    errs = []
    for p in rng.integers(0, P, size=4):
        tot = 0.0
        for x0 in theta:
            v = np.exp(2j * np.pi * np.outer(x0 + s, np.arange(K))) @ (patt[p] * a) * np.sqrt(wq)
            r = v - Qm @ (Qm.conj().T @ v)
            tot += np.vdot(r, r).real / G
        errs.append(abs(tot - rhs) / rhs)
    print(f"(S7) relative error of the Parseval identity over 4 random patterns: {max(errs):.1e};"
          f"  sum |a_m|^2 dist^2 = {rhs:.3e}")


if __name__ == "__main__":
    main()
    main(K=8, G=400, delta=0.2, n_target=4, trials=300)
