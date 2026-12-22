# Curated by Paata Ivanisvili
# Paper audit 2 of version 2, Section 8, line.
# For a sequence alpha of slowly varying waves (type m >= 2: amplitude t, shift t^(2/m); type 1: amplitude and shift t^(3/2)) put
# y = Gamma_1(alpha), solve x = y + B_R(x), and compute the mean of the local terms of H_A(x) for the periodic Jacobi matrix with dj = x
# (exact traces of banded matrices, extended precision).  The proof of Theorem 6 bounds it by C t^6.
# The shifts must be multiples of 2 pi / P; P is so large that they are within 2.5 per cent of t^(2/m), t^(3/2) (mostly within 0.5 per cent).
# For comparison B_R is replaced by an expression that uses only the values of the symbols at the zeros (R of order 1 instead of >= m/2);
# then the mean is expected to be larger by a negative power of t if some multiplicity is at least 6.
import numpy as np

np.set_printoptions(linewidth=160)
np.seterr(all="ignore")  # for large t the iteration for x can diverge if R has large coefficients; then the result is nan


def phi_poly(A):
    """Coefficients (ascending) of Phi' = polynomial part of A sqrt(z^2-4), and c_A."""
    A = np.array(A, dtype=float)
    # sqrt(1-4/z^2) = sum b_k z^{-2k}
    K = 40
    b = [1.0]
    for k in range(1, K):
        b.append(b[-1] * (-(0.5 - (k - 1)) / k) * 4.0)
    out = {}
    for i, a in enumerate(A):
        for k in range(K):
            out[i + 1 - 2 * k] = out.get(i + 1 - 2 * k, 0.0) + a * b[k]
    deg = len(A)
    d = np.array([out.get(j, 0.0) for j in range(deg + 1)])
    cA = -out.get(-1, 0.0)
    Phi = np.concatenate([[0.0], d / np.arange(1, deg + 2)])
    return Phi, cA


def mean_H(x, Phi, cA):
    """x has even period 2N; p_n = 1 + x_{2n}/2, q_n = x_{2n+1}; sum of the local terms over the N sites / 2N.
    Banded periodic matrices are stored by diagonals M[k][n] = M_{n,n+k}; extended precision."""
    x = np.asarray(x, dtype=np.longdouble)
    p, q = 1 + x[0::2] / 2, x[1::2]

    def diag_poly(p, q):
        L = len(Phi) - 1
        Z = np.zeros(len(p), dtype=np.longdouble)
        M = {0: Z + Phi[-1]}
        for step, c in enumerate(Phi[-2::-1]):
            N = {}
            for k in range(-step - 1, step + 2):
                # (M J)_{n,n+k} = M_{n,n+k-1} p_{n+k} + M_{n,n+k} q_{n+k} + M_{n,n+k+1} p_{n+k+1}
                N[k] = M.get(k - 1, Z) * np.roll(p, -k) + M.get(k, Z) * np.roll(q, -k) + M.get(k + 1, Z) * np.roll(p, -k - 1)
            N[0] = N[0] + c
            M = N
        return M[0]

    d = diag_poly(p, q) - diag_poly(np.ones_like(p), np.zeros_like(q)) - cA * np.log(p)
    return float(d.sum() / (2 * len(p)))


def shift(x, k):
    return np.roll(x, -k)


def BR(x, R):
    u = sum(r * shift(x, k) for k, r in R.items())
    a, s = shift(u, -2), shift(u, -1) + shift(u, -3)
    j = np.arange(len(x))
    return np.where(j % 2 == 0, -a ** 2 - s ** 2 / 4, -a * s)


def solve(y, R):
    x = y.copy()
    for _ in range(200):
        xn = y + BR(x, R)
        if np.max(np.abs(xn - x)) < 1e-19:
            break
        x = xn
    return xn


def hermite(omegas, orders):
    """Real polynomial R with (1/z - 1/z^3) R - 1 = O((z-e^{i w})^order) at all w in +-omegas."""
    pts = []
    for w, o in zip(omegas, orders):
        pts += [(np.exp(1j * w), o), (np.exp(-1j * w), o)]
    n = sum(o for _, o in pts)
    M = np.zeros((n, n), complex)
    rhs = np.zeros(n, complex)
    row = 0
    from math import factorial
    for z0, o in pts:
        # Taylor coefficients at z0 of z^{k-1} - z^{k-3}
        for d in range(o):
            for k in range(n):
                def binom(e, d):
                    r = 1.0
                    for i in range(d):
                        r *= (e - i)
                    return r / factorial(d)
                M[row, k] = binom(k - 1, d) * z0 ** (k - 1 - d) - binom(k - 3, d) * z0 ** (k - 3 - d)
            rhs[row] = 1.0 if d == 0 else 0.0
            row += 1
    sol = np.linalg.solve(M, rhs)
    assert np.max(np.abs(sol.imag)) < 1e-9
    return {k: float(v) for k, v in enumerate(sol.real)}


def poly_from_zeros(z):
    A = np.array([1.0])
    for x0, mult in z:
        for _ in range(mult):
            A = np.convolve(A, [-x0, 1.0])
    return A


def run(name, thetas, mults, Rs, ts, unit=24):
    """thetas = 2 pi k / unit; the period P in j is chosen such that the smallest shift is about 20 units 2 pi / P (one unit if there is a type 1)."""
    A = poly_from_zeros([(2 * np.cos(2 * np.pi * k / unit), 2 * m) for k, m in zip(thetas, mults)])
    Phi, cA = phi_poly(A)
    print(name)
    for t in ts:
        want = [t ** 1.5 if m == 1 else t ** (2 / m) for m in mults]
        P = unit * int(np.ceil((1 if 1 in mults else 20) * 2 * np.pi / min(want) / unit))
        j = np.arange(P, dtype=np.longdouble)
        two_pi = 2 * np.arccos(np.longdouble(-1))
        al, err = np.zeros(P, dtype=np.longdouble), 0.0
        for i, (k, m, x) in enumerate(zip(thetas, mults, want)):
            amp = t ** 1.5 if m == 1 else t
            sh = round(x * P / (2 * np.pi))
            al += 2 * amp * np.cos(two_pi * ((k * (P // unit) + sh) * np.arange(P) % P) / P + np.longdouble(4) / 10 * i)
            err = max(err, abs(2 * np.pi * sh / P / x - 1))
        y = shift(al, -1) - shift(al, -3)
        res = [mean_H(solve(y, R), Phi, cA) / t ** 6 for R in Rs]
        print("   t = %.4f  P = %6d  error of the shifts %.1e   H/t^6: " % (t, P, err), "  ".join("%12.5g" % r for r in res))


w = np.pi / 2
R_cor = {1: 0.25, 3: -0.25}
print("order 1 at +-i:", hermite([w], [1]), " order 2:", hermite([w], [2]))
T1 = [0.04, 0.02, 0.01, 0.005, 0.0025, 0.001]
T2 = [0.04, 0.02, 0.01, 0.005, 0.0025]
run("A = x^6.  columns: R of Corollary 8.2; order 2; order 3; order 1 (values only)", [6], [3],
    [R_cor, hermite([w], [2]), hermite([w], [3]), hermite([w], [1])], T1)
print()


def multi(th, mults, ts):
    om = [2 * np.pi * k / 24 for k in th]
    half = [(m + 1) // 2 for m in mults]
    run("types %s at %s pi/12.  columns: orders %s (= smallest allowed); orders %s; orders 1" % (mults, th, half, mults),
        th, mults, [hermite(om, half), hermite(om, mults), hermite(om, [1] * len(th))], ts)


multi([4, 8], [1, 3], T2)          # pi/3 + 2pi/3 = pi, multiplicities 2 and 6
multi([4, 8], [2, 3], T2)          # multiplicities 4 and 6
multi([3, 6, 9], [3, 2, 3], T2)    # pi/4+pi/4 = pi/2, pi/4+3pi/4 = pi
multi([3, 9], [3, 5], T2)          # multiplicities 6 and 10
multi([4, 9], [4, 1], T2)
