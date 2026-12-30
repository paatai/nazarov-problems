# Curated by Paata Ivanisvili
# Test 3: Lemma III.4. |a_{x^t}(e^{-i(theta0+t eps)})| -> |a(-2 eps; q_*)|, q_* = kappa_0 g exp(-2iG),
# kappa_0 = i e^{i theta0}/sin(theta0), G' = (1/2)cot(theta0/2) f.  Own transfer matrix and own ODE solver.
import numpy as np

def bump(x, a, b):
    y = np.zeros_like(x)
    m = (x > a) & (x < b)
    u = (x[m] - a) / (b - a)
    y[m] = np.exp(4 - 1 / (u * (1 - u)))
    return y

f = lambda X: 0.9 * bump(X, -1.0, 2.0) * np.cos(3 * X)
g = lambda X: 0.8 * bump(X, -0.7, 1.6) * np.exp(1j * (0.4 + 0.9 * X))

def frak_a(theta0, t, eps):
    phi = theta0 + t * eps
    n = np.arange(int(-2.2 / t), int(3.2 / t))
    def x(j):
        X = t * j / 2.0
        return t * (f(X) + 2 * np.real(g(X) * np.exp(1j * theta0 * j)))
    q = x(2 * n + 1.0); p = 1 + x(2.0 * n) / 2          # q_n, p_n
    E = 2 * np.cos(phi)
    N = len(n)
    u1 = np.exp(-1j * phi * (n[-1] + 1)); u0 = np.exp(-1j * phi * n[-1])
    pn1 = 1.0
    for i in range(N - 1, 0, -1):
        # p_n u_{n-1} = (E-q_n)u_n - p_{n+1}u_{n+1}
        um = ((E - q[i]) * u0 - pn1 * u1) / p[i]
        pn1 = p[i]
        u1, u0 = u0, um
    # now u0=u_{n[0]}, u1=u_{n[0]+1}, free region; u_n = a e^{-i phi n} + b e^{i phi n}
    m = n[0]
    M = np.array([[np.exp(-1j * phi * m), np.exp(1j * phi * m)], [np.exp(-1j * phi * (m + 1)), np.exp(1j * phi * (m + 1))]])
    a, b = np.linalg.solve(M, [u0, u1])
    return abs(a)

def a_zs(theta0, eps, K=20000):
    kap = 1j * np.exp(1j * theta0) / np.sin(theta0)
    X = np.linspace(-1.2, 2.2, 2 * K + 1)
    h = X[1] - X[0]
    ff = f(X)
    G = np.concatenate([[0], np.cumsum((ff[1:] + ff[:-1]) / 2) * h]) * 0.5 / np.tan(theta0 / 2)
    q = kap * g(X) * np.exp(-2j * G)
    xi = -2 * eps
    b, a = 0j, 1 + 0j
    H = -2 * h
    for i in range(2 * K, 0, -2):
        def rhs(k, b, a):
            return -q[k] * np.exp(1j * xi * X[k]) * a, -np.conj(q[k]) * np.exp(-1j * xi * X[k]) * b
        k1 = rhs(i, b, a); k2 = rhs(i - 1, b + H / 2 * k1[0], a + H / 2 * k1[1])
        k3 = rhs(i - 1, b + H / 2 * k2[0], a + H / 2 * k2[1]); k4 = rhs(i - 2, b + H * k3[0], a + H * k3[1])
        b += H / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); a += H / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    return abs(a)

for th in (0.6, np.pi / 3, np.pi / 2, 2 * np.pi / 3, 2.4):
    for eps in (-0.7, 0.0, 0.9):
        lim = a_zs(th, eps, 3000)
        # the same without the gauge factor, to see that f matters
        vals = [frak_a(th, t, eps) for t in (0.02, 0.01, 0.005, 0.0025)]
        print(f"theta0={th:.3f} eps={eps:5.2f} limit={lim:.6f} finite t:", " ".join(f"{v:.6f}" for v in vals),
              " err/t:", " ".join(f"{abs(v-lim)/t:.2f}" for v, t in zip(vals, (0.02, 0.01, 0.005, 0.0025))))
