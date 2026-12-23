# Lemma 5.1(b),(c); Fejer formula of Section 1.4; Remark 4.2; C-symmetry after Theorem 2; Proposition A.1(d); Abel means.
import numpy as np
rng = np.random.default_rng(3)
def blk(n):
    s = (np.arange(1, n + 1) - .5) / n
    return -1 / np.tan(np.pi * s), np.exp(-2j * np.pi * s)
print("Lemma 5.1(b): max |F_n - F| on [-6,6];  (c): sup over N and l of mean |F_n(kl)|^2")
for n in (4, 8, 16, 32, 64, 128, 256, 512):
    b, v = blk(n); xs = np.linspace(-6, 6, 1201)
    Fn = np.array([np.mean(v * np.exp(-1j * x * b)) for x in xs]); F = np.where(xs < 0, 2 * xs * np.exp(xs), 0)
    l0 = 1 / (2 * abs(b).max()); best = (0, None)
    dif = b[:, None] - b[None, :]; W = np.conj(v)[:, None] * v[None, :]
    for l in (l0, l0 / 3, l0 / 30):
        w = np.exp(1j * l * dif); np.fill_diagonal(w, 0)
        for N in np.unique(np.round(np.exp(np.linspace(0, np.log(400 / l), 140))).astype(np.int64)):
            g = (np.exp(1j * l * dif * N) - 1) / (w - 1) / N; np.fill_diagonal(g, 1)
            val = (W * g).sum().real / n ** 2
            if val > best[0]: best = (val, (l / l0, N * l))
    # direct double check of the closed form for one N
    N = 37; direct = np.mean([abs(np.mean(v * np.exp(-1j * k * l0 * b))) ** 2 for k in range(N)])
    w = np.exp(1j * l0 * dif); np.fill_diagonal(w, 0); g = (np.exp(1j * l0 * dif * N) - 1) / (w - 1) / N; np.fill_diagonal(g, 1)
    print(n, "%.4f" % abs(Fn - F).max(), " sup %.5f at l/l0=%.3f, Nl=%.1f, n*sup=%.3f, closed form ok %.1e" % (best[0], best[1][0], best[1][1], n * best[0], abs(direct - (W * g).sum().real / n ** 2)))

print("Fejer formula of Section 1.4, random kernel, 7 points")
m = 7; t = np.sort(rng.uniform(0, 6, m)); z = np.exp(1j * t); mu = rng.random(m); mu /= mu.sum()
kap = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)); np.fill_diagonal(kap, 0)   # kap[in,out]
den = z[:, None] - z[None, :] + np.eye(m); x = kap / den; np.fill_diagonal(x, rng.normal(size=m))
r = z[:, None] / z[None, :]
for N in (1, 2, 9, 50):
    d = sum((r ** (-n) - r ** n) for n in range(N)) / N * x
    tt = t[:, None] - t[None, :] + 1e-300; FN = np.where(np.eye(m) > 0, N, (np.sin(N * tt / 2) / np.sin(np.where(np.eye(m) > 0, 1, tt) / 2)) ** 2 / N)
    k2 = -np.conj(z)[:, None] * FN * kap
    op = lambda k: (np.sqrt(mu)[:, None] * k * np.sqrt(mu)[None, :]).T
    print("  N=%d ||difference|| = %.4f <= 2||X||/N = %.4f" % (N, np.linalg.norm(op(d - k2), 2), 2 * np.linalg.norm(op(x), 2) / N))

print("Remark 4.2 on random matrices")
q = 9; U = np.diag(np.exp(1j * rng.uniform(0, 6.28, q)))
X = rng.normal(size=(q, q)) + 1j * rng.normal(size=(q, q))
u, s, vh = np.linalg.svd(X @ U - U @ X); K3 = (u[:, :3] * s[:3]) @ vh[:3]
d = np.diag(U); Xk = K3 - np.diag(np.diag(K3)); 
O = np.zeros((q, q)); V1 = np.block([[U, O], [O, U]]); A = np.block([[O, X], [X.conj().T, O]]); sm = .07
E = np.eye(2 * q); Q = np.linalg.inv(E - 1j * sm * A); W = (E + 1j * sm * A) @ Q; V2 = W @ V1 @ W.conj().T
print("  W unitary", np.linalg.norm(W @ W.conj().T - E), " identity (V2-V1)W=2is Q(AV1-V1A)Q:", np.linalg.norm((V2 - V1) @ W - 2j * sm * Q @ (A @ V1 - V1 @ A) @ Q),
      " X*U-UX*=U(XU-UX)*U:", np.linalg.norm(X.conj().T @ U - U @ X.conj().T - U @ (X @ U - U @ X).conj().T @ U))
mpw = np.linalg.matrix_power
n = 5; L = mpw(V2, n) @ mpw(V1.conj().T, n) - mpw(V2.conj().T, n) @ mpw(V1, n); Wa = W.conj().T
R = W @ (mpw(V1, n) @ Wa @ mpw(V1.conj().T, n) - mpw(V1.conj().T, n) @ Wa @ mpw(V1, n))
print("  conjugation identity", np.linalg.norm(L - R), " ||W*-(I-2isA)||/s^2 =", np.linalg.norm(Wa - (E - 2j * sm * A), 2) / sm ** 2)

print("Time reversal after Theorem 2 (C = complex conjugation)")
N = 6; Ap = lambda X: sum(mpw(U.conj(), n) @ X @ mpw(U, n) for n in range(N)) / N; Am = lambda X: sum(mpw(U, n) @ X @ mpw(U.conj(), n) for n in range(N)) / N
CXC = X.conj()   # C diag(z) C = diag(conj z)
print("  A+(CXC)=C A-(X) C:", np.linalg.norm(Ap(CXC) - Am(X).conj()), " commutator:", np.linalg.norm(CXC @ U - U @ CXC - (U.conj() @ (U @ X - X @ U) @ U.conj()).conj()))

print("h(1), h(2):", 1 - 5 * np.exp(-2), (1 - 13 * np.exp(-4)) / 2)
