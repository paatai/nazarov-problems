"""Statement D and the symmetry used for D2, tested on finite atomic (hence singular) measures; double precision."""
import numpy as np
rng = np.random.default_rng(20261222)

def setup(n):
    x = np.sort(rng.uniform(0, 2*np.pi, n)); w = rng.uniform(.2, 1, n); w /= w.sum(); s = np.sqrt(w)
    # orthonormal basis delta_i/sqrt(w_i): a function f has the coordinates f(x_i) s_i
    U = np.diag(np.exp(1j*x)); one = s.astype(complex)
    V = (np.eye(n)-2*np.outer(one, one.conj()))@U
    lam, Q = np.linalg.eig(V); Q, _ = np.linalg.qr(Q) if np.linalg.cond(Q) > 1e6 else (Q/np.linalg.norm(Q, axis=0), 0)
    nu = abs(Q.conj().T@one)**2
    Phi1 = lambda g: Q@(g*(Q.conj().T@one))                 # Phi g = sum g(w_k) Q_k 1
    Phistar = lambda f: (Q.conj().T@f)/(Q.conj().T@one)      # (Phi* f)(w_k)
    fun = lambda al: Q@np.diag(al)@Q.conj().T                # alpha(V)
    return x, s, U, one, V, lam, nu, Phi1, Phistar, fun

worst = dict(formula=0, diagonal=0, PhiAlpha=0, transpose=0, commutator=0)
for trial in range(200):
    n = rng.integers(2, 9)
    x, s, U, one, V, lam, nu, Phi1, Phistar, fun = setup(n)
    assert abs(nu.sum()-1) < 1e-9 and nu.min() > 1e-9
    r = rng.integers(1, n+1)
    # an operator X whose commutator with U has small rank: X_ij = K_ij/(e^{i x_j}-e^{i x_i}) with K of rank r and zero diagonal
    X = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
    C = X@U-U@X
    u, sv, vh = np.linalg.svd(C); k = int((sv > 1e-10).sum())
    b = [u[:, j]*sv[j] for j in range(k)]; a = [vh[j].conj() for j in range(k)]
    al = [0.5*Phistar(V@aj).conj() for aj in a]
    # multiplication of functions: (b*g)(x_i) = b(x_i) g(x_i); in coordinates diag(b/s)
    mul = lambda f: np.diag(f/s)
    Xr = mul(X@one)+sum(mul(bj)@fun(alj) for bj, alj in zip(b, al))
    worst['formula'] = max(worst['formula'], np.abs(X-Xr).max())
    worst['diagonal'] = max(worst['diagonal'], np.abs(sum(bj/s*(aj/s).conj() for aj, bj in zip(a, b))).max())
    worst['PhiAlpha'] = max(worst['PhiAlpha'], max(np.abs(Phi1(alj)/s+0.5*(np.exp(1j*x)*aj/s).conj()).max() for aj, alj in zip(a, al)))
    be = rng.normal(size=n)+1j*rng.normal(size=n); B = fun(be)
    worst['transpose'] = max(worst['transpose'], np.abs(B.T-U@B@U.conj()).max())
    q = rng.normal(size=n)+1j*rng.normal(size=n); eb = np.exp(-1j*x)*s
    lhs = B@U@q-U@B@q; rhs = 2*np.vdot(V.conj().T@Phi1(be.conj()), q)*one+2*np.vdot(eb, q)*Phi1(be)
    worst['commutator'] = max(worst['commutator'], np.abs(lhs-rhs).max())
for k, v in worst.items(): print('%-12s largest error %.1e' % (k, v))
