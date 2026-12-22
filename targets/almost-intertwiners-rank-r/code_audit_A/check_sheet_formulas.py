# Check of the formulas exactly as printed in Part A of the sheet (finite matrices).  Adjoints on G refer to the Gram inner product.
import numpy as np
rng = np.random.default_rng(5)
cn = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
nrm = lambda M: np.linalg.norm(M, 2)
inv = np.linalg.inv
def orth(M, tol=1e-9):
    U, s, _ = np.linalg.svd(M, full_matrices=True); r = (s > tol).sum(); return U[:, :r], U[:, r:]
err = {k: 0 for k in 'relations rank K pair F_pos necessary iii'.split()}
for trial in range(60):
    r = int(rng.integers(1, 4)); n1, n2 = rng.integers(r, r+5, size=2); N = n1+n2
    t = np.sort(rng.uniform(size=N))
    while np.min(np.diff(t)) < 4e-3: t = np.sort(rng.uniform(size=N))
    w = np.exp(2j*np.pi*rng.permutation(t)); u1, u2 = w[:n1], w[n1:]; U1, U2 = np.diag(u1), np.diag(u2)
    A, B = cn(n1, r), cn(n2, r); X = (B@A.conj().T)/(u1[None, :]-u2[:, None]); f = .3+.69*rng.uniform(); s = nrm(X)/f; X, B = X/s, B/s; K = B@A.conj().T
    assert nrm(X@U1-U2@X-K) < 1e-9
    G = np.block([[np.eye(n1), X.conj().T], [X, np.eye(n2)]]); L = np.linalg.cholesky(G).conj().T; Li = inv(L)      # <g,g'> = g'^* G g = (Lg').(Lg); work in the coordinates x = Lg
    J1, J2 = L[:, :n1], L[:, n1:]; V = L@np.diag(w)@Li
    LL = U2.conj().T@K                                                                                                 # L = U2^* K
    P1, P2 = Li[:n1], Li[n1:]                                                                                          # coordinate maps of x
    _, L1 = orth((LL.conj().T@P2).conj().T); _, L2 = orth((LL@P1).conj().T)                                          # orthonormal bases of the subspaces L_1, L_2
    assert L1.shape[1] == N-r and L2.shape[1] == N-r
    assert nrm((V@L1).conj().T@(V@L1)-np.eye(N-r)) < 1e-7 and nrm((V@L2).conj().T@(V@L2)-np.eye(N-r)) < 1e-7
    _, c1 = orth(L1); _, c2 = orth(V@L1); q = np.linalg.qr(cn(r, r))[0]; V1 = V@L1@L1.conj().T+c2@q@c1.conj().T       # unitary extension of V|L_1
    Q0 = V1.conj().T@V@L2; k0, _ = orth(Q0-L2, 1e-7); assert k0.shape[1] <= r
    a_, b_ = k0.conj().T@L2, k0.conj().T@Q0                                                                            # P g -> P Q0 g, extend to a unitary matrix on K_0
    ua, sa, va = np.linalg.svd(a_); d = (sa > 1e-7).sum(); th = b_@va.conj().T[:, :d]@np.diag(1/sa[:d]); 
    _, r1 = orth(ua[:, :d]) if d else (None, np.eye(k0.shape[1])); _, r2 = orth(th) if d else (None, np.eye(k0.shape[1]))
    th = th@ua[:, :d].conj().T+r2@r1.conj().T; Q = np.eye(N)+k0@(th-np.eye(k0.shape[1]))@k0.conj().T; V2 = V1@Q
    err['relations'] = max(err['relations'], nrm(V1.conj().T@V1-np.eye(N)), nrm(V2.conj().T@V2-np.eye(N)), nrm(V1@J1-J1@U1), nrm(V2@J2-J2@U2), nrm(J2.conj().T@J1-X), nrm(V2@L2-V@L2))
    sv = np.linalg.svd(V1-V2, compute_uv=False); assert (sv > 1e-7).sum() == r; err['rank'] = max(err['rank'], sv[r] if N > r else 0)
    err['K'] = max(err['K'], nrm(J2.conj().T@(V1-V2)@J1-K))
    # V1 - V2 = b a^*, J1^* a = A, J2^* b = B
    b0, _ = orth(V1-V2, 1e-7); a0 = ((V1-V2).conj().T@b0); S = np.linalg.lstsq(J1.conj().T@a0, A, rcond=None)[0]; a = a0@S; b = (V1-V2)@a@inv(a.conj().T@a)
    F0 = (2*inv(np.linalg.lstsq(V1@a, b, rcond=None)[0])).conj().T
    err['pair'] = max(err['pair'], nrm(J1.conj().T@a-A), nrm(J2.conj().T@b-B), nrm(b-2*V1@a@inv(F0.conj().T)), nrm((F0+F0.conj().T)/2-a.conj().T@a), nrm(V1-V2-b@a.conj().T), nrm(V2-V1@(np.eye(N)-2*a@inv(F0.conj().T)@a.conj().T)))
    for _ in range(4):
        z = .95*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform()); I = np.eye(N); R1, R2 = inv(V1-z*I), inv(V2-z*I); p = 1-abs(z)**2
        F = (F0-F0.conj().T)/2+a.conj().T@(V1+z*I)@R1@a; Fi = inv(F); H = lambda M: (M+M.conj().T)/2
        PS = p*a.conj().T@R1.conj().T@R1@a; PS2 = p*b.conj().T@R2.conj().T@R2@b; PA = p*A.conj().T@np.diag(1/abs(u1-z)**2)@A; PB = p*B.conj().T@np.diag(1/abs(u2-z)**2)@B
        err['pair'] = max(err['pair'], nrm(H(F)-PS)/nrm(PS), nrm(4*H(Fi)-PS2)/max(1, nrm(PS2)), nrm(R2@b+2*R1@V1@a@Fi)/max(1, nrm(R2@b)))
        err['F_pos'] = max(err['F_pos'], -np.linalg.eigvalsh(H(F)-PA).min(), -np.linalg.eigvalsh(4*H(Fi)-PB).min())
        C1, C2 = np.diag((1-np.conj(z)*u1)/(u1-z)), np.diag((1-np.conj(z)*u2)/(u2-z)); lhs = p*np.diag(1/(u2-z))@K@np.diag(1/(u1-z))
        rt = lambda M: (lambda e, q: q@np.diag(np.sqrt(np.maximum(e, 0)))@q.conj().T)(*np.linalg.eigh(H(M)))
        err['necessary'] = max(err['necessary'], nrm(lhs-(C2@X-X@C1)), abs(nrm(rt(PA)@rt(PB))-nrm(C2@X-X@C1)))
    # (iii): with P_0 onto span V1^n a C^r (all of G is allowed: Y = 0 then) -- check of the decomposition
    W = np.hstack([np.linalg.matrix_power(V1, k)@a for k in range(N)]); o, _ = orth(W/np.linalg.norm(W, axis=0), 1e-8); P0 = o@o.conj().T; Y = J2.conj().T@(np.eye(N)-P0)@J1
    err['iii'] = max(err['iii'], nrm(X-Y-(P0@J2).conj().T@(P0@J1)), nrm(Y@U1-U2@Y))
print({k: float('%.1e' % v) for k, v in err.items()})
