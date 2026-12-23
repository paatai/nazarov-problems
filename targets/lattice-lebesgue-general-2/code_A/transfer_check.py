# Curated by Paata Ivanisvili
# Numerical check of the two reductions in constructor_B.md (evidence only, no proof uses it).
# (1) Transfer: {m : x0 + A m in N W + b} equals Z^2 cap (lam T W + b2) for most b2, if A is the
#     integer matrix next to H T^{-1}, lam = N/H and x0 is chosen with A^{-1}(b - x0) next to b2.
# (2) Several frequencies: {m : a + A m in R} is close to Z^2 cap lam U^sigma for
#     R = {k : (k/N, k.th1, k.th2) in U}, where a and the columns of A are found by search.
import numpy as np

rng = np.random.default_rng(7)

def in_W(p):
    # disc with a triangular tooth and a square hole: boundary of dimension 1
    x, y = p[..., 0], p[..., 1]
    disc = x**2 + y**2 < 1
    tooth = (y >= 0.8) & (y < 1.6) & (np.abs(x - 0.1) < 0.2 * (1.6 - y))
    hole = (np.abs(x + 0.4) < 0.17) & (np.abs(y + 0.3) < 0.11)
    return (disc | tooth) & ~hole

print("(1) transfer")
for N in (1e6, 1e8, 1e10):
    H = int(N**0.8)
    lam = N / H
    phi = 0.7
    T = np.array([[np.cos(phi), -np.sin(phi)], [np.sin(phi), np.cos(phi)]]) @ np.array([[1.3, 0.4], [0.0, 0.9]])
    Tinv = np.linalg.inv(T)
    A = np.round(H * Tinv)
    Ainv = np.linalg.inv(A)
    r = int(4 * lam) + 2
    m = np.stack(np.meshgrid(np.arange(-r, r + 1), np.arange(-r, r + 1), indexing="ij"), -1).astype(float)
    b = np.array([0.123456, 0.654321])
    same = 0
    worst = 0
    trials = 40
    for _ in range(trials):
        b2 = rng.random(2)
        x0 = np.round(b - A @ b2)
        left = in_W((m @ A.T + x0 - b) / N)
        right = in_W(((m - b2) / lam) @ Tinv.T)
        d = int(np.sum(left != right))
        same += d == 0
        worst = max(worst, d)
    print("N = %.0e, lam = %.1f: sets equal for %d of %d random b2, largest difference %d of %d points"
          % (N, lam, same, trials, worst, int(right.sum())))

print("(2) two frequencies")
th1 = np.array([np.sqrt(2), np.sqrt(3)])
th2 = np.array([np.sqrt(5), np.sqrt(7)])
frac = lambda x: x - np.floor(x)
tor = lambda x: np.abs(x - np.round(x))

def in_U(x, s1, s2):
    # section over x: a disc of radius rho(x) in the torus, rho = 0.8 near 0 (everything), 0 for |x| >= 1.2
    rho = 0.8 * np.clip((1.2 - np.hypot(x[..., 0], 0.8 * x[..., 1])) / 0.7, 0, 1)
    return np.hypot(tor(s1 - 0.5), tor(s2 - 0.5)) < rho

for N in (1e6, 1e8):
    lam = N**0.2
    K = int(N**0.5)
    base = np.stack(np.meshgrid(np.arange(K), np.arange(K), indexing="ij"), -1).reshape(-1, 2) if K <= 2000 else rng.integers(0, K, size=(4000000, 2))
    def near(x, s1, s2):
        k = base + x
        q = np.maximum(tor(k @ th1 - s1), tor(k @ th2 - s2))
        i = np.argmin(q)
        return k[i].astype(float), q[i]
    w1, d1 = near(np.array([int(N / lam), 0]), 0, 0)
    w2, d2 = near(np.array([0, int(N / lam)]), 0, 0)
    A = np.stack([w1, w2], 1)
    r = int(2 * lam) + 1
    m = np.stack(np.meshgrid(np.arange(-r, r + 1), np.arange(-r, r + 1), indexing="ij"), -1).astype(float)
    for s in ((0.62, 0.41), (0.1, 0.45)):
        a, d0 = near(np.array([0, 0]), *s)
        k = m @ A.T + a
        left = in_U(k / N, frac(k @ th1), frac(k @ th2))
        right = in_U(m / lam, np.full(m.shape[:2], s[0]), np.full(m.shape[:2], s[1]))
        print("N = %.0e, lam = %.1f, sigma = %s: |Theta w_i| <= %.1e, |Theta a - sigma| = %.1e, difference %d of %d points"
              % (N, lam, s, max(d1, d2), d0, int(np.sum(left != right)), int(right.sum())))
