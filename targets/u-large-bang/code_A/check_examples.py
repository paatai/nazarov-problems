# Curated by Paata Ivanisvili
# Numerical sanity checks (evidence only) for the examples E1, E2, E3 and Lemma 3.1
# of targets/u-large-bang/constructor_A.md. Run: nice -n 10 python3 check_examples.py
import numpy as np

rng = np.random.default_rng(1)
Ngrid = 1 << 16
theta = 2 * np.pi * np.arange(Ngrid) / Ngrid
mean = lambda f: float(np.mean(f))


def fejer(M):
    k = np.arange(1, M + 1)
    return 1 + 2 * np.sum((1 - k / (M + 1))[:, None] * np.cos(np.outer(k, theta)), axis=0)


print("E1: ||v_M||_2^2 <= 5, int|psi| >= 2/(pi sqrt5), L^p growth")
for M in (1, 5, 30, 200):
    F = fejer(M)
    v = 1 + F / np.sqrt(M)
    N = 4 * M + 7
    psi = v * np.cos(N * theta) / np.sqrt(5)
    print(M, "||v||2^2=%.4f" % mean(v ** 2), "||psi||2=%.4f" % np.sqrt(mean(psi ** 2)),
          "int|psi|=%.4f (>= %.4f)" % (mean(np.abs(psi)), 2 / np.pi / np.sqrt(5)),
          "||psi||_3=%.3f ||psi||_6=%.3f" % (mean(np.abs(psi) ** 3) ** (1 / 3), mean(np.abs(psi) ** 6) ** (1 / 6)))

print("E3: orthonormal pairs (u +- w)/sqrt2, int|psi| >= 1/3, ||psi_+ - psi_-||_q -> 0")
for M in (30, 200, 2000):
    Q, P = M + 5, 2 * M + 20
    F = fejer(M)
    w = F * np.cos(Q * theta)
    w /= np.sqrt(mean(w ** 2))
    u = np.sqrt(2) * np.cos(P * theta)
    pp, pm = (u + w) / np.sqrt(2), (u - w) / np.sqrt(2)
    print(M, "gram", np.round([mean(pp * pp), mean(pm * pm), mean(pp * pm)], 6),
          "int|psi|", np.round([mean(np.abs(pp)), mean(np.abs(pm))], 4),
          "||psi_+-psi_-||_1.5 = %.4f, _1.9 = %.4f" % (mean(np.abs(pp - pm) ** 1.5) ** (1 / 1.5), mean(np.abs(pp - pm) ** 1.9) ** (1 / 1.9)))

print("E2: biorthogonality for phi_j = sqrt2 cos(j theta), t = 0.6")
t, J = 0.6, 12
phi = [None] + [np.sqrt(2) * np.cos(j * theta) for j in range(1, J + 2)]
psi = [None] + [(phi[j] + t * phi[j + 1]) / (1 + t) for j in range(1, J + 1)]
G = [None] + [(1 + t) * sum((-t) ** i * phi[j - i] for i in range(j)) for j in range(1, J + 1)]
B = np.array([[mean(G[j] * psi[k]) for k in range(1, J + 1)] for j in range(1, J + 1)])
print("max |(G_j,psi_k) - delta| =", np.abs(B - np.eye(J)).max(),
      " max ||G_j||_inf = %.3f (bound %.3f)" % (max(np.abs(g).max() for g in G[1:]), (1 + t) * np.sqrt(2) / (1 - t)))
S = np.array([[mean(psi[j] * psi[k]) for k in range(1, J + 1)] for j in range(1, J + 1)])
print("Bessel constant (largest eigenvalue of Gram) = %.6f (<= 1)" % np.linalg.eigvalsh(S).max())

print("Lemma 3.1: random h = (1/m) sum u_l sgn psi_l, min_l |(h,psi_l)| vs beta0/(2m^2)")
for m in (2, 4, 8):
    # nearly parallel spiky functions: a common factor plus small different spikes
    base = np.sqrt(2) * np.cos(37 * theta)
    fs = [base + 0.3 * np.roll(fejer(40), 977 * l) / np.sqrt(27) for l in range(m)]
    fs = [f / np.sqrt(mean(f ** 2)) for f in fs]
    beta0 = min(mean(np.abs(f)) for f in fs)
    trials = 2000
    A = np.array([[mean(np.sign(fs[r]) * fs[l]) for r in range(m)] for l in range(m)])
    U = rng.uniform(-1, 1, (trials, m))
    vals = np.abs(U @ A.T) / m
    frac_ok = np.mean(vals.min(axis=1) >= beta0 / (2 * m ** 2))
    print(m, "beta0=%.3f" % beta0, "fraction of random choices that work: %.3f (Lemma: >= 0.5)" % frac_ok)
