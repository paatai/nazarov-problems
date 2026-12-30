# Curated by Paata Ivanisvili
# Audit of the example in F_q^2: f(a,b) = q^{-1/2} sum_{x != 0} (x/q) e_q(ax + b/x).
# Checks: R(Lambda) for Lambda = {(x,1/x)}, the norm, the measure of the zero set, and a lower bound for
# ||H_phi||_4 for every phi that is close in L^2 to the indicator of the zero set (so the set is in no fixed class E(A)).
import numpy as np
from collections import Counter
def legendre(q):
    s = np.zeros(q, int); s[0] = 0
    sq = set((x*x) % q for x in range(1, q))
    for x in range(1, q): s[x] = 1 if x in sq else -1
    return s
for q in (7, 11, 13, 31, 101, 103, 211):
    chi = legendre(q)
    inv = [0]+[pow(x, -1, q) for x in range(1, q)]
    # f as an inverse DFT
    F = np.zeros((q, q), complex)
    for x in range(1, q): F[x, inv[x]] = chi[x]/np.sqrt(q)
    f = np.fft.ifft2(F)*q*q
    pts = [(x, inv[x]) for x in range(1, q)]
    if q <= 103:
        c = Counter(((u[0]-v[0]) % q, (u[1]-v[1]) % q) for u in pts for v in pts if u != v)
        R = max(c.values())
    else: R = None
    zero = np.abs(f) < 1e-8
    exact = (q-1)**2/2/q**2
    # Fourier coefficients of the indicator of the zero set Z
    Zh = np.fft.fft2(zero.astype(float))/q**2
    mx = np.abs(Zh).copy(); mx[0, 0] = 0
    # sharp lower bound: if ||1_Z - phi||_2 <= eta, then sum_{r notin axes} |phi^| >= (|| g ||^2 - eta ||g||)/max|g^|, H_phi(0) = sum |phi^|,
    # ||H_phi||_4^4 >= q^{-2} H_phi(0)^4.
    print(f"q={q:4d} R={R} ||f||_2^2={np.mean(np.abs(f)**2):.6f} (1-1/q={1-1/q:.6f}) mu(Z)={zero.mean():.5f} ((q-1)^2/2q^2={exact:.5f})"
          f" max_(r!=0)|1_Z^(r)|*q off axes={np.max(np.abs(Zh[1:,1:]))*q:.3f}  sum|1_Z^|={np.abs(Zh).sum():.2f}"
          f"  lower bound for ||H_phi||_4 at eta=0.1: {(q**-2*((0.25-0.1*0.5)/(np.max(np.abs(Zh[1:,1:]))))**4)**0.25:.2f}")
