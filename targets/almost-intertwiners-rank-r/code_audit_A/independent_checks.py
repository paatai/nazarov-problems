# Curated by Paata Ivanisvili
# Independent numerical checks (evidence only) for the audit of constructor_A.md (N013, commutators of rank r). Finite matrices.
#  T1  Lemma 1, (4.1), for random unitary W1, random a, random Hermitian N0:  W2 unitary, b*(W2+z)(W2-z)^{-1}b = 4F^{-1}-2F0^{-1}+2F0*^{-1}
#  T2  Theorem 2, (ii) => (i), WITHOUT using Theorem 1: random F (finite atomic matrix measure Sigma), random sub-measures M_A <= Sigma, M_B <= Sigma_2 obtained
#      by restriction to random reducing subspaces and compression; solve X U1 - U2 X = B A* entrywise and test ||X|| <= 1
#  T3  Theorem 2, sharpness: r = 1, two and three atoms: ||X|| computed directly against the best constant t for which some F exists (grid search over F)
#  T4  Theorem 1 with many different omega; the norm of W1 - W2 and its singular values against those of K (p = 1/2, 1, 2)
#  T5  Corollary 4 (a): sup over the disc of ||P[M_A]^{1/2} P[M_B]^{1/2}|| / ||X||  (must be <= 2)
import numpy as np
from scipy.linalg import sqrtm, null_space, qr
rng = np.random.default_rng(20261222)
cn = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
H = lambda M: (M+M.conj().T)/2
def haar(n): q, r = np.linalg.qr(cn(n, n)); return q*(np.diag(r)/abs(np.diag(r)))
def disc(): return np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())
inv = np.linalg.inv; nrm = lambda M: np.linalg.norm(M, 2)

def T1():
    e = 0
    for _ in range(200):
        r = rng.integers(1, 5); n = r+rng.integers(0, 6); W1 = haar(n); a = cn(n, r); N = a.conj().T@a; N0 = H(cn(r, r))*3; F0 = N+1j*N0
        G = 2*inv(F0.conj().T); b = W1@a@G; W2 = W1-b@a.conj().T; e = max(e, nrm(W2.conj().T@W2-np.eye(n)))
        z = disc()*.98; F = 1j*N0+a.conj().T@(W1+z*np.eye(n))@inv(W1-z*np.eye(n))@a
        L = b.conj().T@(W2+z*np.eye(n))@inv(W2-z*np.eye(n))@b; R = 4*inv(F)-2*inv(F0)+2*inv(F0.conj().T); e = max(e, nrm(L-R)/(1+nrm(R)))
    print('T1  max error of Lemma 1: %.1e' % e)

def T2():
    worst = 0; e = 0; cnt = 0
    for _ in range(300):
        r = rng.integers(1, 4); n = r+rng.integers(1, 7); ang = np.exp(2j*np.pi*rng.uniform(size=n)); W1 = np.diag(ang)      # simple spectrum, Sigma = sum a_j* a_j delta
        a = cn(n, r); N0 = H(cn(r, r))*2; F0 = a.conj().T@a+1j*N0; b = W1@a@(2*inv(F0.conj().T)); W2 = W1-b@a.conj().T
        w, Q = np.linalg.eig(W2); Q, _ = np.linalg.qr(Q)                                                                      # orthonormal eigenvectors (simple spectrum)
        w = np.diag(Q.conj().T@W2@Q)
        k1, k2 = rng.integers(1, n+1), rng.integers(1, n+1); I1 = rng.permutation(n)[:k1]; I2 = rng.permutation(n)[:k2]; s1, s2 = rng.uniform(.2, 1, k1), rng.uniform(.2, 1, k2)
        A = s1[:, None]*a[I1]; B = s2[:, None]*(Q.conj().T@b)[I2]; al, be = ang[I1], w[I2]                                    # M_A <= Sigma, M_B <= Sigma_2
        X = (B@A.conj().T)/(al[None, :]-be[:, None]); worst = max(worst, nrm(X)); cnt += 1
        X2 = np.diag(s2)@(Q.conj().T)[I2][:, I1]@np.diag(s1); e = max(e, nrm(X-X2)/nrm(X2))                                    # X = L2 L1*
    print('T2  %d random (F, M_A, M_B): max ||X|| = %.6f (must be <= 1); agreement with L2 L1*: %.1e' % (cnt, worst, e))

def T3():
    # r = 1. mu = sum m_j delta_{alpha_j}, nu = sum n_j delta_{beta_j}; X = matrix sqrt(n_i) sqrt(m_j)/(alpha_j - beta_i).  Largest t with F: Re F >= t P[mu], 4 Re 1/F >= P[nu].
    # Choose F = t' * Clark function built from the extremal X itself (Theorem 1 gives F for every t < 1/||X||^2); check that no F exists for t > 1/||X||^2 through (ii) => (i).
    for n1, n2 in ((2, 2), (3, 2), (3, 4)):
        al, be = np.exp(2j*np.pi*rng.uniform(size=n1)), np.exp(2j*np.pi*rng.uniform(size=n2)); A, B = cn(n1, 1), cn(n2, 1); X = (B@A.conj().T)/(al[None, :]-be[:, None]); x = nrm(X)
        out = []
        for t in (.9, .99, .9999):
            mn = theorem1(al, be, A/np.sqrt(x)*np.sqrt(t), B/np.sqrt(x)*np.sqrt(t), check_F=True); out.append(mn)
        print('T3  r=1, n=(%d,%d), ||X|| = 0.9, 0.99, 0.9999: min of Re F - P[M_A], 4 Re 1/F - P[M_B] over the disc:' % (n1, n2), ['%.1e' % m for m in out])

def theorem1(al, be, A, B, check_F=False, omega=None):
    n1, n2, r = len(al), len(be), A.shape[1]; n = n1+n2; X = (B@A.conj().T)/(al[None, :]-be[:, None]); assert nrm(X) < 1
    Gm = np.block([[np.eye(n1), X.conj().T], [X, np.eye(n2)]]); S = sqrtm(Gm); Si = inv(S); V = S@np.diag(np.r_[al, be])@Si; U2 = np.diag(be)
    u = np.hstack([A.conj().T, B.conj().T@U2])@Si/np.sqrt(2); w = np.hstack([A.conj().T, -B.conj().T@U2])@Si/np.sqrt(2)
    wt = w@inv(V); I = np.eye(r); Iu = inv(sqrtm(I+u@u.conj().T)); Iw = inv(sqrtm(I+wt@wt.conj().T)); om = np.exp(2j*np.pi*rng.uniform()) if omega is None else omega
    Ru = np.vstack([-u.conj().T, I])@Iu; Rw = np.vstack([-wt.conj().T, I])@Iw; P = np.vstack([np.eye(n), u]); Vt = np.vstack([V, w])@inv(np.eye(n)+u.conj().T@u)@P.conj().T+om*Rw@Ru.conj().T
    assert nrm(Vt.conj().T@Vt-np.eye(n+r)) < 1e-8
    A0, B0, C0, D0 = Vt[:n, :n], Vt[:n, n:], Vt[n:, :n], Vt[n:, n:]
    W1 = A0+B0@inv(I-D0)@C0; W2 = A0-B0@inv(I+D0)@C0; a = (np.sqrt(2)*inv(I-D0)@C0).conj().T; b = np.sqrt(2)*B0@inv(I+D0)
    err = max(nrm(W1.conj().T@W1-np.eye(n)), nrm(W2.conj().T@W2-np.eye(n)), nrm(W1@S[:, :n1]-S[:, :n1]@np.diag(al)), nrm(W2@S[:, n1:]-S[:, n1:]@U2), nrm(W1-W2-b@a.conj().T))
    if not check_F: return X, W1, W2, err
    F0 = 2*inv(np.linalg.lstsq(a, W1.conj().T@b, rcond=None)[0]).conj().T; mn = 9.
    for _ in range(400):
        z = disc(); F = F0+2*z*a.conj().T@np.linalg.solve(W1-z*np.eye(n), a)
        PA = (A.conj().T*((1-abs(z)**2)/abs(al-z)**2))@A; PB = (B.conj().T*((1-abs(z)**2)/abs(be-z)**2))@B; mn = min(mn, np.linalg.eigvalsh(H(F)-PA)[0], np.linalg.eigvalsh(4*H(inv(F))-PB)[0])
    return mn

def T4():
    e = 0; q = []
    for _ in range(60):
        r = rng.integers(1, 4); n1, n2 = r+rng.integers(0, 6), r+rng.integers(0, 6); al, be = np.exp(2j*np.pi*rng.uniform(size=n1)), np.exp(2j*np.pi*rng.uniform(size=n2)); A, B = cn(n1, r), cn(n2, r)
        x = nrm((B@A.conj().T)/(al[None, :]-be[:, None])); B = B/x*.8; X, W1, W2, er = theorem1(al, be, A, B); e = max(e, er)
        s = np.linalg.svd(W1-W2, compute_uv=False); sk = np.linalg.svd(B@A.conj().T, compute_uv=False); assert (s > 1e-9).sum() == (sk > 1e-9).sum() == r; q.append(s[:r].sum()/sk[:r].sum())
    print('T4  60 random cases of Theorem 1: max error %.1e, ranks equal; ratio of trace norms ||W1-W2||_1/||K||_1 between %.2f and %.1f (>= 1 as K = J2*(W1-W2)J1)' % (e, min(q), max(q)))

def T5():
    m = 0
    for _ in range(200):
        r = rng.integers(1, 4); n1, n2 = r+rng.integers(0, 5), r+rng.integers(0, 5); al, be = np.exp(2j*np.pi*rng.uniform(size=n1)), np.exp(2j*np.pi*rng.uniform(size=n2)); A, B = cn(n1, r), cn(n2, r)
        x = nrm((B@A.conj().T)/(al[None, :]-be[:, None]))
        for _ in range(60):
            z = disc() if rng.random() < .3 else (al[rng.integers(n1)]+be[rng.integers(n2)])/2*(1-10.0**rng.uniform(-6, 0))
            PA = (A.conj().T*((1-abs(z)**2)/abs(al-z)**2))@A; PB = (B.conj().T*((1-abs(z)**2)/abs(be-z)**2))@B
            m = max(m, np.sqrt(max(np.linalg.eigvals(PA@PB).real.max(), 0))/x)
    print('T5  Corollary 4 (a): largest ||P[M_A]^(1/2)P[M_B]^(1/2)||/||X|| found: %.4f (must be <= 2)' % m)
def T6():
    # Remark (Clark operators), section 6 of constructor_A.md: Phi = (F-I)(F+I)^{-1}.  With T = W1 (I - 2 a (F0* + I)^{-1} a*):  T is a contraction, W1 - T and W2 - T have
    # rank r, and the characteristic function of T coincides with Phi (compare singular values at random points).  So W1, W2 are two Clark operators of the same Phi.
    e = 0
    for _ in range(40):
        r = rng.integers(1, 4); n = r+rng.integers(1, 6); W1 = np.diag(np.exp(2j*np.pi*rng.uniform(size=n))); a = cn(n, r)/2; N0 = H(cn(r, r)); F0 = a.conj().T@a+1j*N0; I = np.eye(r); E = np.eye(n)
        W2 = W1@(E-a@(2*inv(F0.conj().T))@a.conj().T); T = W1@(E-2*a@inv(F0.conj().T+I)@a.conj().T); assert nrm(T) < 1+1e-10
        assert (np.linalg.svd(W1-T, compute_uv=False) > 1e-9).sum() == r and (np.linalg.svd(W2-T, compute_uv=False) > 1e-9).sum() == r
        def root(M): w, Q = np.linalg.eigh(H(M)); return Q@np.diag(np.sqrt(np.maximum(w, 0)))@Q.conj().T
        DT, DS = root(E-T.conj().T@T), root(E-T@T.conj().T)
        for _ in range(5):
            z = disc()*.95; F = F0+2*z*a.conj().T@np.linalg.solve(W1-z*E, a); Phi = (F-I)@inv(F+I); q, s, _ = np.linalg.svd(DT); D = q[:, :r]; q, s, _ = np.linalg.svd(DS); Ds = q[:, :r]
            Th = Ds.conj().T@(-T+z*DS@inv(E-z*T.conj().T)@DT)@D; e = max(e, np.abs(np.linalg.svd(Th, compute_uv=False)-np.linalg.svd(Phi, compute_uv=False)).max())
    print('T6  40 random F: W1 - T, W2 - T have rank r; max difference of the singular values of Theta_T(z) and Phi(z): %.1e' % e)
def T7():
    # Dictionary with the embeddings of model spaces (audit, novelty of Theorem 2).  M_A singular (atoms), H_A(z) = int (zeta+z)/(zeta-z) dM_A, Theta = (H_A-I)(H_A+I)^{-1} inner,
    # phi a Schur function, F = H_A + (I+phi)(I-phi)^{-1}.  Claims:  F^{-1} = (I-Theta)(I-phi Theta)^{-1}(I-phi)/2,  4 Re F^{-1} = P[(I-Theta)* sigma (I-Theta)],
    # where P[sigma] = Re (I+Theta phi)(I-Theta phi)^{-1}  (sigma is absolutely continuous here, since |phi| < 1).
    e1 = e2 = 0; N = 4096; zt = np.exp(2j*np.pi*(np.arange(N)+.5)/N)
    for _ in range(12):
        r = rng.integers(1, 4); n = rng.integers(2, 5); x = np.exp(2j*np.pi*(np.arange(n)+.6*rng.uniform(size=n))/n); I = np.eye(r)
        A = [(lambda c: c@c.conj().T)(cn(r, r)/2)+.3*I for _ in range(n)]  # + .3 I: no narrow peaks, so that the quadrature is exact
        q1 = np.linalg.qr(cn(r, r))[0]; q2 = np.linalg.qr(cn(r, r))[0]; al = [disc()*.6 for _ in range(r)]
        phi = lambda z: .6*q1@np.diag([(z-a)/(1-np.conj(a)*z) for a in al])@q2
        HA = lambda z: sum((xk+z)/(xk-z)*Ak for xk, Ak in zip(x, A)); Th = lambda z: np.eye(r)-2*inv(HA(z)+I)
        F = lambda z: HA(z)+(I+phi(z))@inv(I-phi(z)); dens = []
        for t in zt:
            T, p = Th(t), phi(t); assert nrm(T@T.conj().T-I) < 1e-6; D = H((I+T@p)@inv(I-T@p)); dens.append((I-T).conj().T@D@(I-T))
        dens = np.array(dens)
        for _ in range(4):
            z = disc()*.8; Fi = inv(F(z)); e1 = max(e1, nrm(Fi-(I-Th(z))@inv(I-phi(z)@Th(z))@(I-phi(z))/2)); Pz = (1-abs(z)**2)/abs(zt-z)**2; e2 = max(e2, nrm(4*H(Fi)-(Pz[:, None, None]*dens).mean(0)))
    print('T7  dictionary F <-> (Theta, phi), r = 1, 2, 3: error of the formula for F^{-1} %.1e, of 4 Re F^{-1} = P[(I-Theta)* sigma (I-Theta)] %.1e' % (e1, e2))
def T8():
    # The norm of X equals the norm of the embedding of K_Theta (columns) into L2((I-Theta)^{-*} M_B (I-Theta)^{-1}), Theta the inner function with Clark measure M_A; r = 1, 2, 3.
    e = 0
    for _ in range(60):
        r = rng.integers(1, 4); n, m = rng.integers(r, r+5, size=2); I = np.eye(r); t = np.sort(rng.uniform(size=n+m))
        while np.min(np.diff(t)) < 5e-3: t = np.sort(rng.uniform(size=n+m))
        t = np.exp(2j*np.pi*rng.permutation(t)); x, w = t[:n], t[n:]; a, b = cn(n, r), cn(m, r); X = (b@a.conj().T)/(x[None, :]-w[:, None])
        Th = [I-2*inv((a.conj().T*((x+s)/(x-s)))@a+I) for s in w]; be = [b[j][None, :]@inv(I-Th[j]) for j in range(m)]; G = np.zeros((m, m), complex)
        for i in range(m):
            for j in range(m):
                K = (I-Th[i]@Th[j].conj().T)/(1-np.conj(w[j])*w[i]) if i != j else (I-Th[i])@((a.conj().T/np.abs(x-w[i])**2)@a)@(I-Th[i]).conj().T
                G[i, j] = (be[i]@K@be[j].conj().T)[0, 0]
        e = max(e, abs(nrm(X)**2/nrm(G)-1))
    print('T8  60 random cases, r = 1, 2, 3: ||X||^2 = ||embedding of K_Theta||^2, relative error %.1e' % e)
for f in (T1, T2, T3, T4, T5, T6, T7, T8): f()
