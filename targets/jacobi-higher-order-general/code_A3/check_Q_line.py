# Curated by Paata Ivanisvili
# Evidence only (Theorem F of constructor_A3.md). One zero x0 = 2cos(w) of multiplicity 6 (m = 3), A = (x-x0)^6.
# (1) R: real Laurent polynomial with R(e^{i phi}) s(phi) = 1 + O((phi -+ w)^3), s(phi) = e^{-i phi} - e^{-3i phi};
#     Q(x) = Gamma_2(R#x, R#x). For x = Gamma(alpha), alpha = 2 Re(eps z(eps n) e^{iwn}): R#x - alpha = O(eps^2)
#     and x - Q(x) - Gamma_1(alpha) = O(eps^3).
# (2) dj = xi (wave of amplitude j^{-s}, s = 0.2, so xi in l^6) against dj = xi + Q(xi): the truncated energies H_A
#     should grow like sum j^{-4s} in the first case and converge in the second.
import numpy as np, sys
from numpy.polynomial import polynomial as P
src = open("../code_A2/check_circle.py").read().split("# ---- (2)")[1]
exec(src.split("def Gamma")[0]); exec("def Gamma" + src.split("def Gamma")[1].split("\nA = ")[0])
def make_R(w, M=3, L=4):
    ks = np.arange(-L, L + 1); rows, rhs = [], []
    for d in range(M):
        c = (1j * (ks - 1)) ** d * np.exp(1j * (ks - 1) * w) - (1j * (ks - 3)) ** d * np.exp(1j * (ks - 3) * w)
        rows += [c.real, c.imag]; rhs += [1.0 if d == 0 else 0.0, 0.0]
    rho = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]; return ks, rho
def Rsharp(x, R):
    ks, rho = R; n = len(x); y = np.zeros(n)
    for k, r in zip(ks, rho):
        idx = np.arange(n) + k; ok = (idx >= 0) & (idx < n); y[ok] += r * x[idx[ok]]
    return y
def G2(u):
    g = lambda k: np.concatenate([np.zeros(k), u[:-k]]) if k else u
    e = -g(2) ** 2 - 0.25 * (g(1) + g(3)) ** 2; o = -g(2) * (g(1) + g(3))
    return np.where(np.arange(len(u)) % 2 == 0, e, o)
Q = lambda x, R: G2(Rsharp(x, R))
if __name__ == "__main__":
    x0 = 1.1; w = np.arccos(x0 / 2); R = make_R(w)
    bump = lambda t: np.where(np.abs(t) < 1, np.exp(1 - 1 / np.maximum(1e-300, 1 - np.minimum(t ** 2, 1 - 1e-12))), 0.0)
    for eps in (0.08, 0.04, 0.02, 0.01):
        n = np.arange(-int(1 / eps) - 20, int(1 / eps) + 20); al = 2 * (eps * bump(eps * n) * (0.8 + 0.4j) * np.exp(1j * w * n)).real
        x = Gamma(al)[:len(al)]; g1 = np.concatenate([[0], al[:-1]]) - np.concatenate([np.zeros(3), al[:-3]])
        c = slice(20, len(al) - 20)
        print(f"  eps={eps}: |R#x - alpha|/eps^2 = {np.abs(Rsharp(x, R) - al)[c].max()/eps**2:.4f},  |x - Q(x) - Gamma_1 alpha|/eps^3 = {np.abs(x - Q(x, R) - g1)[c].max()/eps**3:.4f}", flush=True)
    # (2) dj = xi and dj = xi + Q(xi) for a wave xi with a smooth cut on [N/2, N]; the difference of the energies is
    #     compared with (1/2)<A(J_0) q, q>, q = Q(xi) (the part of dj that the condition of Theorem F removes).
    A = P.polypow([-x0, 1], 6); s_ = 0.2; h = 0.25
    def AJ0(q):                                       # A(J_0) q, J_0 = S + S^{-1} on Z (q padded by zeros)
        z = np.pad(q, 20); out = np.zeros_like(z); pw = z.copy()
        for c in A: out += c * pw; pw = np.concatenate([pw[1:], [0]]) + np.concatenate([[0], pw[:-1]])
        return out[20:-20]
    vals = {}
    for N in (400, 800, 1600, 3200):
        j = np.arange(N); t = np.clip((j - N / 2) / (N / 2), 0, 1); tap = np.where(t < 1, np.exp(1 - 1 / np.maximum(1e-300, 1 - t ** 2 * (1 - 1e-12))), 0.0)
        xi = np.where(j >= 1, h * (j + 1.0) ** (-s_) * 2 * np.cos(w * j + 0.4), 0.0) * tap; q = Q(xi, R)
        a, b = H_A(xi, A, pad=12), H_A(xi + q, A, pad=12); pred = 0.5 * np.sum(AJ0(q) * q)
        vals[N] = (a, b)
        print(f"  N={N}: H_A(xi) = {a:.5f}, H_A(xi+Q(xi)) = {b:.5f}, difference {a-b:.5f}, predicted {pred:.5f}, sum j^(-0.8) up to N: {np.sum((j[1:]+1.0)**(-0.8)):.2f}", flush=True)
