"""Curated by Paata Ivanisvili
Numerical check of the formulas of Part C (vi) exactly as they are printed on the sheet N013
(random discrete probability measures on the circle; evidence only)."""
import numpy as np
rng = np.random.default_rng(13)
worst = {}
def upd(k, v): worst[k] = max(worst.get(k, 0.0), float(v))
for trial in range(300):
    n = int(rng.integers(2, 13))
    x = np.sort(rng.uniform(0, 2*np.pi, n)); z = np.exp(1j*x)
    if n > 1 and np.min(np.diff(x)) < 1e-2: continue
    mu = rng.dirichlet(np.ones(n)) * 0.9 + 0.1/n
    # orthonormal coordinates: function f <-> vector f*sqrt(mu); (f,g) = sum f conj(g) mu
    s = np.sqrt(mu); one = s.astype(complex); zb = np.conj(z)*s
    U = np.diag(z)
    r1 = lambda a, b: np.outer(b, np.conj(a))          # (., a) b
    V = U - 2*r1(zb, one)
    upd('V unitary', np.abs(V@V.conj().T-np.eye(n)).max())
    w, Q = np.linalg.eig(V)
    # orthonormal eigenvectors q_k; nu({w_k}) = |(1,q_k)|^2; Phi: delta-coordinates -> sum
    Q, _ = np.linalg.qr(Q); w = np.diag(Q.conj().T@V@Q)
    c = Q.conj().T@one; nu = np.abs(c)**2
    if nu.min() < 1e-9: continue
    # Phi g = sum_k g(w_k) c_k q_k  (maps 1 to 1 and multiplication by the variable to V)
    Phi = lambda g: Q@(g*c)
    PhiS = lambda f: (Q.conj().T@f)/c
    aV = lambda g: Q@np.diag(g)@Q.conj().T
    X = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
    K = X@U - U@X
    uu, ss, vh = np.linalg.svd(K)
    a = [vh[j].conj()*ss[j] for j in range(n)]; b = [uu[:, j] for j in range(n)]
    upd('K=sum(.,a_j)b_j', np.abs(K-sum(r1(a[j], b[j]) for j in range(n))).max())
    alph = [0.5*np.conj(PhiS(V@a[j])) for j in range(n)]
    X1 = (X@one)/s
    R = np.diag(X1) + sum(np.diag(b[j]/s)@aV(alph[j]) for j in range(n))
    upd('formula (vi)', np.abs(R-X).max())
    for j in range(n):
        lhs = aV(alph[j])@U - U@aV(alph[j])
        rhs = r1(a[j], one) - r1(zb, np.conj(z*a[j]/s)*s)
        upd('commutator of alpha_j(V)', np.abs(lhs-rhs).max())
    upd('sum conj(a_j) b_j = 0', np.abs(sum(np.conj(a[j]/s)*(b[j]/s) for j in range(n))).max())
    # symmetry: C f = conj(z) conj(f);  C T* C = T for T = alpha(V), and C U* C = U
    g = rng.normal(size=n)+1j*rng.normal(size=n); T = aV(g)
    C = lambda M: np.diag(np.conj(z))@np.conj(M)@np.diag(z)      # C M C as a linear map
    upd('C alpha(V)* C = alpha(V)', np.abs(C(T.conj().T)-T).max())
    upd('C U* C = U', np.abs(C(U.conj().T)-U).max())
    # converse: rank <= r+1
    r = int(rng.integers(1, 4))
    if n > r+2:
        m = rng.normal(size=n)+1j*rng.normal(size=n)
        Y = np.diag(m)+sum(np.diag(rng.normal(size=n)+1j*rng.normal(size=n))@aV(rng.normal(size=n)+1j*rng.normal(size=n)) for _ in range(r))
        sv = np.linalg.svd(Y@U-U@Y, compute_uv=False); upd('converse: singular value r+2', sv[r+1])
    # outline of (i): TV-VT of rank one => TU-UT of rank <= 3
    al = rng.normal(size=n)+1j*rng.normal(size=n); be = rng.normal(size=n)+1j*rng.normal(size=n)
    M = np.array([[0 if i == k else be[i]*np.conj(al[k])/(w[k]-w[i]) for k in range(n)] for i in range(n)])
    half = n//2
    if n >= 5:
        al[:half] = 0; be[half:] = 0
        M = np.array([[0 if i == k else be[i]*np.conj(al[k])/(w[k]-w[i]) for k in range(n)] for i in range(n)])
        T = Q@M@Q.conj().T
        s1 = np.linalg.svd(T@V-V@T, compute_uv=False); s3 = np.linalg.svd(T@U-U@T, compute_uv=False)
        upd('rank(TV-VT)<=1 (sv2)', s1[1]); upd('rank(TU-UT)<=3 (sv4)', s3[3])
for k, v in worst.items(): print(f'{k:34s} largest error {v:.1e}')
