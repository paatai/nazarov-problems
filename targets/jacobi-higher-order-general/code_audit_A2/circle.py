# Curated by Paata Ivanisvili
# Own tools for the functional H on the circle, written from the definitions in Section 3 of constructor_A2.md.
# H is computed in two independent ways: (i) from the transfer matrices, H = int V 2 log|g_{-oo}| dm (trapezoidal
# rule), (ii) from the local density h (Taylor coefficients of Schur functions).
import numpy as np


def weight_coeffs(points, mult):
    """c_j, j=-M..M (index j+M), of V(th) = prod (1-cos(th-th_k))^{m_k}, th_k = -omega_k."""
    c = np.array([1.0 + 0j])
    for om, m in zip(points, mult):
        th = -om
        f = np.array([-0.5 * np.exp(1j * th), 1.0, -0.5 * np.exp(-1j * th)])   # exponents -1, 0, 1
        for _ in range(m):
            c = np.convolve(c, f)
    return c


def V_of(c, th):
    M = (len(c) - 1) // 2
    return sum(c[j + M] * np.exp(1j * j * th) for j in range(-M, M + 1)).real


def a_of(c, ph, der=0):
    """a(phi) = V(-phi) and its derivatives"""
    M = (len(c) - 1) // 2
    return sum(c[j + M] * (-1j * j)**der * np.exp(-1j * j * ph) for j in range(-M, M + 1)).real


def D_const(c, om, m):
    from math import factorial
    return a_of(c, om, 2 * m) / factorial(2 * m)


def H_transfer(alpha, c, n0=0, pts=None):
    """alpha finitely supported, alpha[i] at the site n0+i"""
    M = (len(c) - 1) // 2
    pts = pts or 64 * (len(alpha) + M)
    th = 2 * np.pi * np.arange(pts) / pts
    ph, g = np.zeros(pts, complex), np.ones(pts, complex)
    for i in range(len(alpha) - 1, -1, -1):
        n, al = n0 + i, alpha[i]
        zn, r = np.exp(1j * n * th), 1 / np.sqrt(1 - abs(al)**2)
        ph, g = r * (ph + al * zn * g), r * (g + np.conj(al) * np.conj(zn) * ph)
    return float((V_of(c, th) * np.log1p(np.abs(ph)**2)).mean())


def density(alpha, c):
    """h(alpha_n,...,alpha_{n+M}) for all n for which at least one entry can be non-zero (vectorized)."""
    M = (len(c) - 1) // 2
    al = np.concatenate([np.zeros(M, complex), np.asarray(alpha, complex), np.zeros(M, complex)])
    L = len(al) - M
    F = np.zeros((M + 1, L), complex)                       # Taylor coefficients of f_{n+1}, orders 0..M

    def zmul(F):
        return np.vstack([np.zeros((1, L), complex), F[:-1]])

    def mul(A, B):
        R = np.zeros_like(A)
        for i in range(M + 1):
            for j in range(M + 1 - i):
                R[i + j] += A[i] * B[j]
        return R

    for i in range(M, 0, -1):                                # f_{n+i} from f_{n+i+1}
        x = al[i:i + L]
        zF = zmul(F)
        num = zF.copy(); num[0] += x
        den = np.conj(x) * zF
        inv = np.zeros_like(zF); inv[0] = 1.0                # 1/(1+den), den has no constant term
        for k in range(1, M + 1):
            inv[k] = -sum(den[j] * inv[k - j] for j in range(1, k + 1))
        F = mul(num, inv)
    x = al[:L]
    u = np.conj(x) * zmul(F)                                 # log(1+u), u = O(z)
    lg = np.zeros_like(u)
    for k in range(1, M + 1):
        lg[k] = u[k] - sum(j * lg[j] * u[k - j] for j in range(1, k)) / k
    h = -c[M].real * np.log1p(-np.abs(x)**2)
    for j in range(1, M + 1):
        h = h + 2 * (np.conj(c[j + M]) * lg[j]).real
    return h


def H_local(alpha, c):
    return float(density(alpha, c).sum())


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for pts, mult in (((0.3, 1.1, 2.0, 2.8), (2, 1, 2, 1)), ((0.7,), (2,)), ((0.0, 2.5), (2, 2))):
        c = weight_coeffs(pts, mult)
        al = 0.3 * (rng.normal(size=12) + 1j * rng.normal(size=12)) / 2
        print(pts, mult, "H by transfer matrices %.12f, by local density %.12f" % (H_transfer(al, c), H_local(al, c)))
