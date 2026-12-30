# Curated by Paata Ivanisvili
"""By-product: nonnegative local terms on the circle for an arbitrary weight W >= 0 of degree L.
V_W(z) = min { -int W log(1-|f|^2) dm : f Schur function whose first L Schur parameters are z }.
The minimizer is f = B/A, deg B <= L-1, A outer, |A|^2 = W + |B|^2, and V_W = int W log(1 + |B|^2/W) dm.
Check: e_W = h(a_0..a_L) + V_W(a_1..a_L) - V_W(a_0..a_{L-1}) >= 0, with e_W ~ |a_L - Psi(a_0..a_{L-1})|^2,
Psi = L-th Schur parameter of B/A. Weights with unequal multiplicities are included."""
import numpy as np
from scipy.optimize import fsolve

G = 4096
TH = 2 * np.pi * np.arange(G) / G
Z = np.exp(1j * TH)


def outer(P):
    """Taylor coefficients of the outer function A with |A|^2 = P > 0 on the grid."""
    c = np.fft.fft(np.log(P)) / G
    c[G // 2:] = 0
    c[0] /= 2
    # log A = c0/2 + sum_{k>0} c_k z^k   (coefficients of e^{ik theta})
    return np.exp(np.fft.ifft(c) * G)


def schur_params(num, den, n):
    """first n Schur parameters of f = num/den given by Taylor coefficients."""
    f = np.zeros(n, dtype=complex)
    for i in range(n):
        s = num[i] if i < len(num) else 0
        for l in range(1, i + 1):
            s = s - den[l] * f[i - l]
        f[i] = s / den[0]
    out = []
    for i in range(n):
        a = f[0]
        out.append(a)
        # f_{next} = (f - a)/(z (1 - conj(a) f))
        num2 = f[1:]
        den2 = -np.conj(a) * f
        den2[0] += 1
        g = np.zeros(len(num2), dtype=complex)
        for j in range(len(num2)):
            s = num2[j]
            for l in range(1, j + 1):
                s = s - den2[l] * g[j - l]
            g[j] = s / den2[0]
        f = g
        if len(f) == 0:
            break
    return np.array(out)


class Weight:
    def __init__(self, zeros):
        """zeros = list of (theta_k, m_k)"""
        self.W = np.ones(G)
        for t, m in zeros:
            self.W = self.W * (1 - np.cos(TH - t)) ** m
        self.L = sum(m for _, m in zeros)
        c = np.fft.fft(self.W) / G
        self.c = c  # W_j

    def from_B(self, b):
        B = sum(b[i] * Z ** i for i in range(self.L))
        P = self.W + np.abs(B) ** 2 + 1e-300
        A = outer(P)
        a = (np.fft.fft(A) / G)[: self.L + 2]
        return schur_params(np.concatenate([b, [0, 0]]), a, self.L + 1), np.mean(self.W * np.log(P / np.maximum(self.W, 1e-300)) * (self.W > 0))

    def V(self, z):
        z = np.asarray(z)
        L = self.L

        def F(v):
            p, _ = self.from_B(v[:L] + 1j * v[L:])
            d = p[:L] - z
            return np.concatenate([d.real, d.imag])

        b0 = z * 0.7
        v, info, ok, msg = fsolve(F, np.concatenate([b0.real, b0.imag]), full_output=True, xtol=1e-12)
        p, val = self.from_B(v[:L] + 1j * v[L:])
        return val, p[L], np.max(np.abs(F(v)))

    def h(self, al):
        """local term from the definition via Taylor coefficients of log(1 + conj(a0) z f_1)"""
        L = self.L
        g = np.zeros(L, dtype=complex)
        g[0] = al[L]
        for i in range(L - 1, 0, -1):
            zg = np.concatenate([[0], g[:-1]])
            num = zg.copy()
            num[0] += al[i]
            den = np.conj(al[i]) * zg
            den[0] += 1
            q = np.zeros(L, dtype=complex)
            for j in range(L):
                s = num[j]
                for l in range(1, j + 1):
                    s = s - den[l] * q[j - l]
                q[j] = s
            g = q
        u = np.concatenate([[0], np.conj(al[0]) * g])
        c = np.zeros(L + 1, dtype=complex)
        for j in range(1, L + 1):
            c[j] = u[j] - sum(i / j * c[i] * u[j - i] for i in range(1, j))
        return -self.c[0].real * np.log1p(-abs(al[0]) ** 2) + 2 * sum((np.conj(self.c[j]) * c[j]).real for j in range(1, L + 1))


if __name__ == "__main__":
    rng = np.random.default_rng(2)
    for name, zeros in [("(1-cos)^2", [(0, 2)]), ("(1-cos)^2(1+cos)", [(0, 2), (np.pi, 1)]), ("(1-cos)^3", [(0, 3)]),
                        ("generic angles 2,1", [(0.4, 2), (2.1, 1)])]:
        w = Weight(zeros)
        L = w.L
        print(name, "L =", L)
        for size in [0.3, 0.05]:
            es, qs = [], []
            for _ in range(12):
                al = size * (rng.normal(size=L + 1) + 1j * rng.normal(size=L + 1)) / 2
                V1, _, r1 = w.V(al[1:])
                V0, psi, r0 = w.V(al[:-1])
                e = w.h(al) + V1 - V0
                es.append(e)
                qs.append(e / abs(al[L] - psi) ** 2)
            # on the minimizing continuation e = 0
            V0, psi, _ = w.V(al[:-1])
            al2 = al.copy()
            al2[L] = psi
            e0 = w.h(al2) + w.V(al2[1:])[0] - V0
            print("  size %.2f: min e = %.3e, e/|a_L-Psi|^2 in [%.3f, %.3f], e on the minimizer %.1e, solver residuals %.0e" % (size, min(es), min(qs), max(qs), e0, max(r0, r1)))
