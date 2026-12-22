# Curated by Paata Ivanisvili
# Checks (evidence only). (1) Lemma 1: quartic part of H(alpha) = int V log(1+|phi|^2) dm against the kernel
#   conj(c_D) * [ (1/8) #(three equal) - (1/8)(s12+s34)(s14+s32) ], and the closed formula for its symbol.
# (2) Lemma 5: H_A(Gamma(alpha)) = H(alpha)/2 for V = 4 sin^2(t) A(2 cos t), real alpha.
import numpy as np, itertools
from numpy.polynomial import polynomial as P
rng = np.random.default_rng(1)
def H_circle(alpha, V, M=4096):                       # alpha on 0..L-1, V = callable on angles
    t = 2 * np.pi * np.arange(M) / M; z = np.exp(1j * t)
    F, G = np.zeros(M, complex), np.ones(M, complex)
    for n in reversed(range(len(alpha))):
        a = alpha[n]; r = np.sqrt(1 - abs(a) ** 2)
        F, G = (z * F + a * G) / r, (np.conj(a) * z * F + G) / r
    return np.mean(V(t) * 2 * np.log(np.abs(G)))
# ---- (1)
c = {0: 2.0, 1: 0.3 - 0.4j, 2: -0.5 + 0.2j}; c.update({-j: np.conj(v) for j, v in list(c.items()) if j})
V = lambda t: sum(v * np.exp(1j * j * t) for j, v in c.items()).real
L = 6; al = rng.normal(size=L) + 1j * rng.normal(size=L); al /= np.abs(al).max()
def T4kernel(al):
    s = 0
    for n in itertools.product(range(L), repeat=4):
        D = n[0] - n[1] + n[2] - n[3]
        if abs(D) > 2: continue
        sg = lambda i, j: np.sign(n[i - 1] - n[j - 1])
        eq = sum(len({n[i] for i in range(4) if i != j}) == 1 for j in range(4))
        s += np.conj(c[D]) * (eq / 8 - (sg(1, 2) + sg(3, 4)) * (sg(1, 4) + sg(3, 2)) / 8) * al[n[0]] * np.conj(al[n[1]]) * al[n[2]] * np.conj(al[n[3]])
    return s
e = [0.05, 0.1, 0.15, 0.2]; vals = [H_circle(x * al, V) / x ** 2 for x in e]
coef = np.linalg.solve(np.vander(np.array(e) ** 2, 4, increasing=True), vals)
print("quartic part of H: extrapolated", coef[1], " kernel", T4kernel(al))
a = lambda f: V(-f)
def tau_formula(f1, f2, f4):
    f3 = -f1 + f2 + f4; u, v = f1 - f2, f1 - f4
    return (a(f1) + a(f2) + a(f3) + a(f4) + (a(f1) - a(f2) + a(f3) - a(f4)) / np.tan(u / 2) / np.tan(v / 2)) / 8
def tau_kernel(f1, f2, f4):
    f3 = -f1 + f2 + f4; s = 0
    for D in range(-2, 3):
        for p in range(-3, 4):
            for q in range(-3, 4):
                n = (0, -p, D - p - q, -q); sg = lambda i, j: np.sign(n[i - 1] - n[j - 1])
                eq = sum(len({n[i] for i in range(4) if i != j}) == 1 for j in range(4))
                s += np.conj(c[D]) * (eq / 8 - (sg(1, 2) + sg(3, 4)) * (sg(1, 4) + sg(3, 2)) / 8) * np.exp(1j * (f1 * n[0] - f2 * n[1] + f3 * n[2] - f4 * n[3]))
    return s
f = rng.uniform(0, 6, 3); print("symbol: formula", tau_formula(*f), " kernel", tau_kernel(*f))
# ---- (2)
def Tk(k): c_ = np.zeros(k + 1); c_[k] = 1; return c_
def H_A(x, A, pad=30):                                # x indexed so that x[0] = x_{0} (even index), length even
    N = len(x) // 2 + 2 * pad; p, q = np.ones(N), np.zeros(N)
    p[pad:pad + len(x) // 2] = 1 + x[0::2] / 2; q[pad:pad + len(x) // 2] = x[1::2]
    J = np.diag(q) + np.diag(p[1:], 1) + np.diag(p[1:], -1); J0 = np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    K = len(A) + 1; M = 256; t = 2 * np.pi * np.arange(M) / M
    w = 4 * np.sin(t) ** 2 * P.polyval(2 * np.cos(t), A); s = [np.mean(w)] + [2 * np.mean(w * np.cos(k * t)) for k in range(1, K + 1)]
    def Tj(J):
        T = [2 * np.eye(N), J]
        for k in range(2, K + 1): T.append(J @ T[-1] - T[-2])
        return T
    a_, b_ = Tj(J), Tj(J0)
    return -s[0] * np.sum(np.log(p)) - 0.5 * sum(s[k] / k * np.trace(a_[k] - b_[k]) for k in range(1, K + 1))
def Gamma(al):                                        # al on 0..L-1 -> x on 0..L+3 (x_j, j even: 2(p-1))
    g = lambda n: al[n] if 0 <= n < len(al) else 0.0
    X = np.zeros(len(al) + 4 + len(al) % 2)
    for j in range(len(X)):
        if j % 2 == 0: X[j] = 2 * (np.sqrt((1 - g(j - 3)) * (1 - g(j - 2) ** 2) * (1 + g(j - 1))) - 1)
        else: X[j] = (1 - g(j - 2)) * g(j - 1) - (1 + g(j - 2)) * g(j - 3)
    return X
A = P.polymul(P.polypow([-0.7, 1], 4), P.polypow([0.4, 1], 2)); al = 0.4 * rng.uniform(-1, 1, 9)
print("H_A(Gamma(alpha)) =", H_A(Gamma(al), A), "  H(alpha)/2 =", 0.5 * H_circle(al, lambda t: 4 * np.sin(t) ** 2 * P.polyval(2 * np.cos(t), A)))
