# Curated by Paata Ivanisvili
"""Numerical tests for blind_reconstruction_B.md (evidence only, no proof uses them).

Part 1 (Theorem B1, n = 2).  For random b' the construction of Section 1 gives a class x0 + A Z^2; it is tested how often
   {m : x0 + A m in N W + b}  and  Z^2 cap (lambda T W + b')
are different.  By (F4) the proportion of the b' for which this can happen is at most lambda^2 |(boundary of TW)_eta| = O(lambda^3/N).
Part 2 (Proposition 5.2, n = 1 and n = 2, d = 1).  The same for R(N,b,sigma0) and Z^n cap (lambda U^{sigma'} + b').
Part 3 (F2).  L^1 norms on a grid: the norm of R is at least the norm of its coset sections.
Part 4 (example 7.1).  Norms of Z^2 cap pW for a disc with a dense null set, against translates of the disc.
usage: python3 check_transfer.py"""
import numpy as np

rng = np.random.default_rng(223)


def W(x):                                                  # disc with one outward and one inward cusp; boundary of finite length
    a, b = x[..., 0], x[..., 1]
    disc = a * a + b * b < 1
    t = np.clip(1.5 - a, 1e-9, None)
    out = (a > .9) & (a < 1.5) & (np.abs(b) < np.exp(-1 / t))
    u = np.clip(b - .3, 1e-9, None)
    inn = (b > .3) & (np.abs(a) < np.exp(-1 / u))
    return (disc & ~inn) | out


def grid(L):
    g = np.arange(-L, L + 1)
    return np.stack(np.meshgrid(g, g, indexing="ij"), -1).reshape(-1, 2)


def norm(points):                                          # L^1 norm by the mean value on a grid that is fine compared with 1/diameter
    p = np.asarray(points) - np.min(points, axis=0)
    M = 1
    while M < 4 * (p.max() + 1):
        M *= 2
    f = np.zeros((M, M))
    f[p[:, 0], p[:, 1]] = 1
    return np.abs(np.fft.fft2(f)).mean()


print("Curated by Paata Ivanisvili")
print("Part 1: Theorem B1, kappa = 0.2, T = [[0.8,-0.7],[0.5,1.1]]")
T = np.array([[.8, -.7], [.5, 1.1]])
Ti = np.linalg.inv(T)
for N in (1e3, 1e4, 1e5, 1e6, 1e7):
    lam = N ** .2
    A = np.rint(N / lam * Ti)
    b = rng.uniform(-5, 5, 2) * N
    m = grid(int(2.2 * lam) + 3)
    bad = 0
    J = 3000
    for _ in range(J):
        bp = rng.random(2)
        x0 = -np.floor(A @ bp - b)
        s1 = W((x0 + m @ A.T - b) / N)
        s2 = W(((m - bp) / lam) @ Ti.T)
        bad += np.any(s1 != s2)
    print("N = %.0e: lambda = %5.2f, det A = %.3g, different sets for %.4f of the b'; lambda^3/N = %.4f" % (N, lam, np.linalg.det(A), bad / J, lam ** 3 / N))

print("Part 2: Proposition 5.2")


def F1(x):
    return np.where(np.abs(x) < 1, .5 + .4 * np.cos(5 * x), 0)


th = np.sqrt(2)
for N in (1e4, 1e6, 1e8):                                  # n = 1, d = 1, s = 1: kappa < 1/6
    lam = N ** .13
    K1 = int(.05 * N ** (1 - .13 - .18)) + 2
    k = int(N / lam) + np.arange(K1)
    r = (k * th + .5) % 1 - .5
    w = k[np.argmin(np.abs(r))]
    dw = r[np.argmin(np.abs(r))]
    K3 = int(.05 * N ** (1 - .18)) + 2
    b, s0 = rng.uniform(-3, 3) * N, rng.random()
    m = np.arange(-int(2 * lam) - 3, int(2 * lam) + 4)
    bad = 0
    J = 1000
    for _ in range(J):
        bp, sp = rng.random(2)
        base = np.ceil(b - w * bp)
        n3 = min(K3, 200000)
        q = base + np.arange(n3)
        x0 = q[np.argmin(np.abs((q * th + s0 - sp + .5) % 1 - .5))]
        kk = x0 + w * m
        s1 = (kk * th + s0) % 1 < F1((kk - b) / N)
        s2 = sp < F1((m - bp) / lam)
        bad += np.any(s1 != s2)
    print("n = 1: N = %.0e, lambda = %5.2f, |Theta w| = %.1e, different sets for %.4f of the (b',sigma')" % (N, lam, abs(dw), bad / J))


def F2(x):
    r2 = (x ** 2).sum(-1)
    return np.where(r2 < 1, .5 + .3 * x[..., 0] - .15 * x[..., 1], 0)


th2 = np.array([np.sqrt(2), np.sqrt(3)])
for N in (1e4, 1e5, 1e6):                                  # n = 2, d = 1
    lam = N ** .1
    K1 = int(.15 * N ** (1 - .1 - .22)) + 2
    cols = []
    for i in range(2):
        q = grid(K1 // 2)
        q = q[:4000000]
        q = q + np.rint(N / lam) * np.eye(2)[i]
        cols.append(q[np.argmin(np.abs((q @ th2 + .5) % 1 - .5))])
    A = np.array(cols).T
    b, s0 = rng.uniform(-3, 3, 2) * N, rng.random()
    m = grid(int(1.5 * lam) + 3)
    K3 = min(int(.05 * N ** (1 - .22)) + 2, 300)
    v = np.stack(np.meshgrid(np.arange(K3), np.arange(K3), indexing="ij"), -1).reshape(-1, 2)
    bad = 0
    J = 400
    for _ in range(J):
        bp, sp = rng.random(2), rng.random()
        q = np.ceil(b - A @ bp) + v
        x0 = q[np.argmin(np.abs((q @ th2 + s0 - sp + .5) % 1 - .5))]
        kk = x0 + m @ A.T
        s1 = (kk @ th2 + s0) % 1 < F2((kk - b) / N)
        s2 = sp < F2((m - bp) / lam)
        bad += np.any(s1 != s2)
    print("n = 2: N = %.0e, lambda = %5.2f, |A lambda/N - I| = %.1e, |Theta w| = %.1e, different sets for %.4f of the (b',sigma')"
          % (N, lam, np.abs(A * lam / N - np.eye(2)).max(), max(abs((c @ th2 + .5) % 1 - .5) for c in cols), bad / J))

print("Part 3: norms of coset sections, N = 150, A = round((N/lambda) T^-1), lambda = 15")
N, lam = 150., 15.
b = rng.uniform(-1, 1, 2)
k = grid(320)
R = k[W((k - b) / N)]
nR = norm(R)
A = np.rint(N / lam * Ti)
m = grid(60)
vals = []
for _ in range(40):
    x0 = np.floor(rng.uniform(-50, 50, 2))
    S = m[W((x0 + m @ A.T - b) / N)]
    if len(S):
        vals.append(norm(S))
print("norm of R (%d points): %.3f; norms of 40 sections: between %.3f and %.3f" % (len(R), nR, min(vals), max(vals)))

print("Part 4: example 7.1")
for p in (31, 61, 127, 251):
    k = grid(2 * p)
    keep = ~np.all(k % p == 0, axis=1) | ((k ** 2).sum(1) < p * p)
    a = norm(k[keep])
    q = grid(p + 1)
    d = [norm(q[((q - rng.random(2)) ** 2).sum(1) < p * p]) for _ in range(5)]
    print("p = %3d: norm of Z^2 cap pW = %6.2f (ln p)^2 = %5.2f;  5 random translates of the disc: %.2f to %.2f, p^(1/2) = %.2f" % (p, a, np.log(p) ** 2, min(d), max(d), p ** .5))
