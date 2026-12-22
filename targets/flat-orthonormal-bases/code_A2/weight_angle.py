"""Curated by Paata Ivanisvili
Illustration (not used in the proofs) for constructor_A3.md: cosine of the smallest angle between P_{n-1} and e^{iDx}P_{n-1}
in L^2(1_{3I}) and in L^2(w_N), w_N = exp(-2 e^{-2A} cosh(2A(x-1/2))) on 3I, N = 2n, A = log(C0 N) with C0 = 4."""
import numpy as np
from numpy.polynomial.legendre import leggauss
def onb(n, x, w):
    """orthonormal polynomials of degree < n for the discrete weight, by Lanczos/Stieltjes with reorthogonalization"""
    t = (x - .5)/1.5; Q = np.zeros((len(x), n)); sw = np.sqrt(w); q = sw/np.linalg.norm(sw); Q[:, 0] = q
    for k in range(1, n):
        v = t*Q[:, k-1]
        for _ in range(2): v -= Q[:, :k]@(Q[:, :k].T@v)
        Q[:, k] = v/np.linalg.norm(v)
    return Q
for n in (4, 8, 16, 32, 64):
    N = 2*n; A = np.log(4*N); row = []
    for K in (2, 4, 8, 16):
        D = K*N; x, g = leggauss(int(1.5*D + 12*n + 400)); x = .5 + 1.5*x; g = 1.5*g
        out = []
        for w in (np.ones_like(x), np.exp(-2*np.exp(-2*A)*np.cosh(2*A*(x-.5)))):
            Q = onb(n, x, g*w); out.append(np.linalg.norm(Q.T@(np.exp(1j*D*x)[:, None]*Q), 2))
        row.append("K=%d: %.4f | %.1e" % (K, out[0], out[1]))
    print("n=%d (D = K*2n; cos in L2(3I) | in L2(w_N)):  " % n + ";  ".join(row), flush=True)
