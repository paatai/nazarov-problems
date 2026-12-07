"""Direct computation of L_lambda(E_{a,b}) and tilde L_lambda(E_{a,b}) (evidence only).

D(xi) = sum_{|k2|<=lam b} e(k2 xi2) D_{N(k2)}(xi1),  N(k2) = floor(lam a sqrt(1-(k2/(lam b))^2)),
D_N(x) = sin((2N+1) pi x)/sin(pi x).  L = int_Q |D| by midpoint rule with oversampling q.
tilde L = int_{[-A,A]x[-B,B]} |J1(2 pi |eta|)|/|eta| d eta, A = lam a/2, B = lam b/2 (exact substitution).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from scipy import special, integrate

def L_discrete(a, b, lam, q=4, chunk=128):
    K = int(np.floor(lam * b))
    k2 = np.arange(-K, K + 1)
    X = lam * a * np.sqrt(np.maximum(1 - (k2 / (lam * b)) ** 2, 0.0))
    N = np.floor(X).astype(np.int64)
    P2 = int(2 ** np.ceil(np.log2(q * (2 * K + 1))))
    Nmax = N.max()
    P1 = int(q * (2 * Nmax + 1))
    # xi1 midpoints in (0, 1/2): (i+1/2)/P1, i=0..P1/2-1 (D even in xi1)
    x1 = (np.arange(P1 // 2) + 0.5) / P1
    # shift factor for xi2 midpoints (j+1/2)/P2 - 1/2
    ph = np.exp(2j * np.pi * k2 * (0.5 / P2 - 0.5))
    idx = np.mod(k2, P2)
    tot = 0.0
    for s in range(0, len(x1), chunk):
        xx = x1[s:s + chunk]
        c = np.sin((2 * N[None, :] + 1) * np.pi * xx[:, None]) / np.sin(np.pi * xx[:, None])
        arr = np.zeros((len(xx), P2), complex)
        arr[:, idx] = c * ph[None, :]
        # fft gives D at the reflected midpoint set; D is even in xi2, so the sum of |D| is unchanged
        D = np.fft.fft(arr, axis=1)
        tot += np.abs(D.real).sum()
    return 2 * tot / (P1 * P2)

def L_cont(a, b, lam):
    A, B = lam * a / 2, lam * b / 2
    R = np.hypot(A, B)
    def theta(r):
        r = np.asarray(r, float)
        th = np.full(r.shape, 2 * np.pi)
        m1 = (r > B) & (r <= A)
        th[m1] = 4 * np.arcsin(B / r[m1])
        m2 = r > A
        th[m2] = np.maximum(4 * (np.arcsin(np.minimum(B / r[m2], 1)) - np.arccos(np.minimum(A / r[m2], 1))), 0)
        return th
    # integrate |J1(2 pi r)| theta(r) dr between zeros of J1(2 pi r)
    zs = special.jn_zeros(1, int(2 * R) + 10) / (2 * np.pi)
    zs = np.concatenate([[0.0], zs[zs < R], [R]])
    brk = sorted(set(list(zs) + [B, A]))
    brk = [x for x in brk if x <= R]
    xg, wg = np.polynomial.legendre.leggauss(12)
    tot = 0.0
    lo = np.array(brk[:-1]); hi = np.array(brk[1:])
    r = 0.5 * (hi - lo)[:, None] * xg[None, :] + 0.5 * (hi + lo)[:, None]
    w = 0.5 * (hi - lo)[:, None] * wg[None, :]
    tot = np.sum(w * np.abs(special.j1(2 * np.pi * r)) * theta(r))
    return tot

if __name__ == "__main__":
    import sys, time
    a = float(sys.argv[1]); b = float(sys.argv[2])
    lams = [float(s) for s in sys.argv[3:]]
    for lam in lams:
        t0 = time.time()
        Ld = L_discrete(a, b, lam)
        Lc = L_cont(a, b, lam)
        print(f"a={a} b={b} lam={lam:.4f}  L={Ld:.5f}  Lt={Lc:.5f}  ratio={Ld/Lc:.5f}  L/sqrt(lam)={Ld/np.sqrt(lam):.5f} Lt/sqrt(lam)={Lc/np.sqrt(lam):.5f}  [{time.time()-t0:.1f}s]", flush=True)
