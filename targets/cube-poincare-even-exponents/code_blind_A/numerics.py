"""Floating-point sanity checks (evidence only, never used in a proof).
 (1) dual one-variable inequality: maximize ( |m|^q + int|Bg|^q ) / int|g|^q over g, for several q,
     over all g and over odd g (m = 0).  Values <= 1 are expected for q <= 8; for large q the ratio exceeds 1.
 (2) inequality (Q) on small cubes: maximize ( |Eg|^4 + E|Tg|^4 ) / E g^4.
 (3) the bound P2 on small cubes: minimize E|grad f|^p / (E|f|^p-|Ef|^p) and compare with (2/pi)^(4-3p).
The maximizations in (1), (2) use the nonlinear power iteration g -> sgn(h)|h|^(1/(q-1)), h = S*(|Sg|^(q-2)Sg);
the ratio is nondecreasing along it (Hoelder)."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(1)


# ---------- (1) Gauss space, one variable ----------
def gauss_setup(R=8.0, M=1601):
    x = np.linspace(-R, R, M)
    dx = x[1] - x[0]
    w = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi) * dx
    w /= w.sum()
    return x, w


def B_op(g, x, w):
    """(m, u): u at cell interfaces, exact discrete adjoint structure: u_i rho_i dx = sum_{k>i} (g_k-m) w_k"""
    m = (g * w).sum()
    tail = np.cumsum(((g - m) * w)[::-1])[::-1]          # sum_{k>=i}
    return m, tail[1:]


def gauss_ratio(q, odd=False, iters=3000, starts=6):
    x, w = gauss_setup()
    dx = x[1] - x[0]
    xm = (x[1:] + x[:-1]) / 2
    rho = np.exp(-xm**2 / 2) / np.sqrt(2 * np.pi)        # density at interfaces
    wm = rho * dx
    best = 0
    for s in range(starts):
        g = [np.sign(x), x / (1 + np.abs(x)), np.tanh(3 * x) + 0.3, np.sign(x - 0.7), np.sign(x) * np.abs(x)**0.3, rng.normal(size=x.size).cumsum()][s]
        if odd:
            g = (g - g[::-1]) / 2
        g = g / (np.abs(g)**q @ w)**(1 / q)
        r = 0
        for _ in range(iters):
            m, t = B_op(g, x, w)
            u = t / rho                                   # u = Bg at interfaces
            num = abs(m)**q + (np.abs(u)**q * wm).sum()
            if abs(num - r) < 1e-13:
                break
            r = num
            # adjoint applied to (|m|^{q-2}m, |u|^{q-2}u)
            v = np.sign(u) * np.abs(u)**(q - 1)           # weight wm; sum_i v_i u_i wm_i = sum_i v_i t_i dx
            c = np.concatenate([[0], np.cumsum(v * dx)])  # sum over interfaces left of k
            h = c - (c * w).sum() + np.sign(m) * abs(m)**(q - 1)
            if odd:
                h = (h - h[::-1]) / 2
            g = np.sign(h) * np.abs(h)**(1 / (q - 1))
            g = g / (np.abs(g)**q @ w)**(1 / q)
        best = max(best, r)
    return best


# ---------- (2),(3) small cubes ----------
def cube_ops(n):
    N = 1 << n
    X = np.array([[1 - 2 * ((i >> j) & 1) for j in range(n)] for i in range(N)], float)
    W = np.ones((N, N))
    for S in range(N):
        for j in range(n):
            if (S >> j) & 1:
                W[:, S] *= X[:, j]
    size = np.array([bin(S).count("1") for S in range(N)])
    T = []
    Dj = []
    for j in range(n):
        has = np.array([(S >> j) & 1 for S in range(N)], float)
        T.append(W @ np.diag(has / np.maximum(size, 1)) @ W.T / N)
        Dj.append(W @ np.diag(has) @ W.T / N)
    return np.array(T), np.array(Dj)


def Q_ratio(n, q=4, starts=200, iters=2000):
    T, _ = cube_ops(n)
    N = 1 << n
    best, bestnontriv = 0, 0
    for s in range(starts):
        g = rng.normal(size=N) if s % 2 else rng.choice([-1.0, 1.0], size=N) * rng.random(N)**rng.integers(0, 6)
        g /= (np.abs(g)**q).mean()**(1 / q)
        r = 0
        for _ in range(iters):
            m = g.mean()
            G = np.einsum("jab,b->ja", T, g)
            L = np.sqrt((G**2).sum(0))
            num = abs(m)**q + (L**q).mean()
            if abs(num - r) < 1e-14:
                break
            r = num
            h = np.einsum("jba,jb->a", T, L**(q - 2) * G) + abs(m)**(q - 2) * m
            g = np.sign(h) * np.abs(h)**(1 / (q - 1))
            g /= (np.abs(g)**q).mean()**(1 / q)
        best = max(best, r)
    return best


def P2_min(n, p, starts=40):
    _, D = cube_ops(n)
    N = 1 << n

    def ratio(f):
        G = np.einsum("jab,b->ja", D, f)
        den = (np.abs(f)**p).mean() - abs(f.mean())**p
        return ((G**2).sum(0) + 1e-300)**(p / 2) @ np.ones(N) / N / den if den > 1e-14 else 1e9
    best = 1e9
    for s in range(starts):
        r = minimize(ratio, rng.normal(size=N) + rng.normal() * (s % 3), method="L-BFGS-B", options={"maxiter": 500})
        best = min(best, r.fun)
    return best


if __name__ == "__main__":
    print("(1) Gauss space, one variable: sup of (|m|^q+int|Bg|^q)/int|g|^q")
    for q in (4, 6, 8, 9, 9.5, 10, 12):
        print("   q = %-4s  all starts: %.6f   odd g: %.6f" % (q, gauss_ratio(q), gauss_ratio(q, odd=True)), flush=True)
    print("(2) cube, (Q): sup of (|Eg|^4+E|Tg|^4)/E g^4")
    for n in (1, 2, 3, 4, 5):
        print("   n = %d: %.12f" % (n, Q_ratio(n, starts=200 if n < 5 else 60)), flush=True)
    print("(3) cube, P2: min of E|grad f|^p/(E|f|^p-|Ef|^p) against (2/pi)^(4-3p)")
    for p in (1.05, 1.2, 1.3):
        print("   p = %.2f: " % p, ", ".join("n=%d: %.6f" % (n, P2_min(n, p, 40 if n < 4 else 15)) for n in (1, 2, 3, 4)),
              "  bound %.6f" % ((2 / np.pi)**(4 - 3 * p)), flush=True)
