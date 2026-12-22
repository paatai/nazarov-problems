# Curated by Paata Ivanisvili
"""(1) Lambda_A(J(n)) computed from the spectral measure (definition (5) of NPVY) versus the coefficient series (half-line), random A;
(2) minimisation of H_A/(Q+|x|_4^4) for two-sided small perturbations, resonant and generic double zeros (Prop. 8.1), and with zeros at +-2 (Prop. 11.3);
(3) maximisation of |H_A-Q|/(Q^{1/2}|x|_4^2+|x|_4^4) for zeros of high multiplicity (Prop. 6.1)."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.optimize import minimize, brentq
from scipy.integrate import quad
from audit_theorem3 import density, H, pz, svec

def spectral(A, p, q):
    """p[1..m], q[0..m-1]; free beyond. returns Lambda_A"""
    m = len(q)
    def jost(z, ze):                                    # D(z) ~ (p_n P_n - zeta P_{n-1}) zeta^n with n=m+1 (p_n=1)
        Pm1, P0 = 0 * z, 0 * z + 1.0
        for k in range(m + 1):
            pk = p[k] if k >= 1 else 0.0; qk = q[k] if k < m else 0.0; pk1 = p[k + 1] if k + 1 <= m else 1.0
            Pm1, P0 = P0, ((z - qk) * P0 - pk * Pm1) / pk1
        return P0 - ze * Pm1                            # n=m+1
    f = (np.arange(40000) + 0.5) * np.pi / 40000; x = 2 * np.cos(f); ze = np.exp(-1j * f)
    D2 = abs(jost(x, ze)) ** 2                          # = sqrt(4-x^2)/(2 pi sigma')
    I = np.mean(np.log(D2) * P.polyval(x, A) * 4 * np.sin(f) ** 2) * np.pi / (2 * np.pi)
    S = 0
    for sg in (1, -1):
        g = lambda e: (lambda z: float(np.real(jost(z, np.exp(-e) * sg))))(sg * 2 * np.cosh(e))
        es = np.linspace(1e-6, 2.5, 20001); v = np.array([g(e) for e in es])
        for i in np.where(v[:-1] * v[1:] < 0)[0]:
            e0 = brentq(g, es[i], es[i + 1]); S += quad(lambda s: 4 * np.sinh(s) ** 2 * P.polyval(sg * 2 * np.cosh(s), A), 0, e0)[0]
    return I + S

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for t in range(5):
        A = np.convolve(rng.normal(size=2), [0, 1.0]); A = np.convolve(rng.normal(size=3), rng.normal(size=1)); A = np.convolve(A, A)     # square: nonnegative, degree 4
        m = 4; p = np.concatenate([[0], 1 + rng.uniform(-0.5, 0.7, m)]); q = rng.uniform(-1.2, 1.2, m)
        x = np.zeros(200); x[2:2 * m + 2:2] = 2 * (p[1:] - 1); x[1:2 * m:2] = q
        print("Lambda (spectral) %.8f   series %.8f" % (spectral(A, p, q), H(A, x, 40)))
    print("--- min of H/(Q+|x|_4^4)")
    off = 24; n = 22
    def forms(A, v):
        x = np.zeros(2 * off + n + 60); x[2 * off:2 * off + n] = v
        h = H(A, x, len(x) // 2 - 6); Af = np.real(np.fft.fft(x, 1024)); xh = np.fft.fft(x, 1024); f = 2 * np.pi * np.arange(1024) / 1024
        return h, 0.5 * np.mean(P.polyval(2 * np.cos(f), A) * abs(xh) ** 2), np.sum(x ** 4)
    for zs, name in (([(2 * np.cos(np.pi / 3), 2)], "pi/3"), ([(2 * np.cos(np.pi / 4), 2)], "pi/4"), ([(0.0, 2)], "pi/2"), ([(2 * np.cos(1.0), 2)], "1.0"), ([(1.0, 2), (-1.0, 2)], "pi/3,2pi/3"),
                     ([(2 * np.cos(np.pi / 4), 2), (0.0, 2)], "pi/4,pi/2"), ([(2.0, 2)], "0"), ([(2.0, 2), (0.0, 2), (-2.0, 2)], "0,pi/2,pi"), ([(2.0, 2), (1.0, 2)], "0,pi/3")):
        A = pz(zs); res = []
        for amp in (0.3, 0.1):
            best = 9
            for tr in range(3):
                def obj(w):
                    h, Q, l4 = forms(A, amp * np.tanh(w)); return h / (Q + l4)
                r = minimize(obj, rng.normal(size=n), method="L-BFGS-B", options=dict(maxiter=40)); best = min(best, r.fun)
            res.append(best)
        print("double zeros at angles %-12s min ratio amp .3: %.4f  amp .1: %.4f" % (name, res[0], res[1]))
    print("--- max of |H-Q|/(sqrt(Q)|x|_4^2+|x|_4^4) (Prop 6.1), higher multiplicities")
    for zs, name in (([(1.0, 4)], "pi/3 x4"), ([(0.0, 4)], "pi/2 x4"), ([(2.0, 4), (-2.0, 4)], "+-2 x4"), ([(2 * np.cos(1.0), 6)], "1.0 x6")):
        A = pz(zs); A = A / np.max(abs(P.polyval(np.linspace(-2, 2, 99), A))); best = 0
        for tr in range(3):
            def obj(w):
                h, Q, l4 = forms(A, 0.5 * np.tanh(w)); return -abs(h - Q) / (np.sqrt(Q * l4) + l4)
            r = minimize(obj, rng.normal(size=n), method="L-BFGS-B", options=dict(maxiter=40)); best = max(best, -r.fun)
        print("%-10s max ratio %.4f" % (name, best))
