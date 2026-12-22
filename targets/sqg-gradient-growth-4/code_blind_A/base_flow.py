# Curated by Paata Ivanisvili
# Sanity check of Lemmas 1 and 2 (illustration, not part of the proof).
# (1) fixed point Lambda psi = G(psi), G(s) = g1*s*(1-phi0(s/s0)), G = 0 for |s| <= s0;
# (2) eigenvalues of Lambda^{-1/2} G'(psi) Lambda^{-1/2} on the class X (odd in x1, invariant under (pi,pi)):
#     expected: one eigenvalue > 1 (direction of S), one = 1 (translation in x2), the rest < 1.
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
def run(N, s0):
    x = 2*np.pi*np.arange(N)/N
    X1, X2 = np.meshgrid(x, x, indexing='ij')
    k = np.fft.fftfreq(N, 1.0/N); K1, K2 = np.meshgrid(k, k, indexing='ij'); K = np.hypot(K1, K2)
    S = np.sin(X1)*np.sin(X2); r2 = np.sqrt(2.0); nS = np.sum(S*S)
    def e(t): return np.where(t > 0, np.exp(-1/np.where(t > 0, t, 1)), 0.0)
    def phi0(s):
        s = np.abs(s); return e(2-s)/(e(2-s)+e(s-1))
    m = lambda s: s*(1-phi0(s/s0))
    inv = np.zeros_like(K); ok = np.abs(K-r2) > 1e-9; inv[ok] = 1/(K[ok]-r2)
    psi = S.copy()
    for it in range(400):
        g1 = r2*nS/np.sum(m(psi)*S)
        h = g1*m(psi)-r2*psi
        new = S+np.real(np.fft.ifft2(inv*np.fft.fft2(h)))
        d = np.max(np.abs(new-psi)); psi = new
        if d < 1e-12: break
    ph = np.fft.fft2(psi)
    sigma = np.real(np.fft.ifft2(-K1*K2*ph))[0, 0]
    ds = 1e-5; Gp = g1*(m(psi+ds)-m(psi-ds))/(2*ds)
    ihalf = np.zeros_like(K); ihalf[K > 0] = K[K > 0]**-0.5
    def PX(f):
        f = 0.5*(f-np.roll(f[::-1, :], 1, axis=0)); return 0.5*(f+np.roll(np.roll(f, N//2, 0), N//2, 1))
    L = lambda f: np.real(np.fft.ifft2(ihalf*np.fft.fft2(f)))
    A = LinearOperator((N*N, N*N), matvec=lambda v: PX(L(Gp*L(PX(v.reshape(N, N))))).ravel(), dtype=float)
    ev = np.sort(eigsh(A, k=5, which='LA', return_eigenvectors=False, tol=1e-8))[::-1]
    print(f"N={N} s0={s0}: iterations {it}, last step {d:.1e}, g1={g1:.5f}, sup|psi-S|={np.max(np.abs(psi-S)):.4f}, sigma={sigma:.4f}, maxG'={Gp.max():.3f}, top eigenvalues {np.round(ev,4)}")
for N, s0 in ((128, 0.2), (128, 0.1), (256, 0.1), (256, 0.05)):
    run(N, s0)
