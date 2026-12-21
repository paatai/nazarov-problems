# Curated by Paata Ivanisvili
# Hostile audit A of targets/u-large-bang/constructor_A.md: independent numerical checks (evidence only).
# Run: nice -n 10 python3 check_audit.py        (one core, below one minute)
import numpy as np
from fractions import Fraction

rng = np.random.default_rng(20261221)
two_pi = 2 * np.pi


# ---------------------------------------------------------------- E3, E1: exact norms and the claimed bounds
def fejer_sq(M):  # ||F_M||_2^2 exactly
    return 1 + 2 * sum(Fraction(M + 1 - k, M + 1) ** 2 for k in range(1, M + 1))


print("(1) ||F_M||_2^2 = 1 + M(2M+1)/(3(M+1)), >= 1 + M/3, <= 1 + 2M/3:",
      all(fejer_sq(M) == 1 + Fraction(M * (2 * M + 1), 3 * (M + 1))
          and 1 + Fraction(M, 3) <= fejer_sq(M) <= 1 + Fraction(2 * M, 3) for M in range(1, 200)))
print("    2/pi - 11^(-1/2) = %.5f > 1/3" % (2 / np.pi - 11 ** -0.5))

Ng = 1 << 17
th = two_pi * np.arange(Ng) / Ng


def fejer(M):
    c = np.zeros(Ng, complex)
    for k in range(-M, M + 1):
        c[k % Ng] = 1 - abs(k) / (M + 1)
    return np.fft.ifft(c).real * Ng


def e3_system(L, sep):
    """L blocks of E3; sep = True: lacunary (separated) blocks, sep = False: blocks as tight as E3 allows."""
    out, lo = [], 1
    for i in range(1, L + 1):
        M = 30 + 5 * i
        a = max(lo, 8 * lo if sep else lo)          # left end point Q - M of the interval
        Q = a + M
        P = Q + M + 1
        u = np.sqrt(2) * np.cos(P * th)
        w = fejer(M) * np.cos(Q * th)
        w /= np.sqrt(np.mean(w ** 2))
        out += [(u + w) / np.sqrt(2), (u - w) / np.sqrt(2)]
        lo = P + 1
    return np.array(out)


for L, sep in ((12, False), (4, True)):
    psi = e3_system(L, sep)
    gram = psi @ psi.T / Ng
    d15 = [np.mean(np.abs(psi[2 * i] - psi[2 * i + 1]) ** 1.5) ** (1 / 1.5) for i in range(L)]
    print("(2) E3, %d blocks, separated=%s: |Gram - I| = %.1e, min int|psi| = %.4f, ||psi_+ - psi_-||_1.5: %.3f -> %.3f"
          % (L, sep, np.abs(gram - np.eye(2 * L)).max(), np.mean(np.abs(psi), axis=1).min(), d15[0], d15[-1]))

# ---------------------------------------------------------------- example E1' of the audit (Rudin--Shapiro plus a spike)
def rudin_shapiro(l):
    p, q = np.array([1.0]), np.array([1.0])
    for _ in range(l):
        p, q = np.concatenate([p, q]), np.concatenate([p, -q])
    return p


print("(2') E1': psi_i = (4 u_i + w_i)/5, blocks +-[2^(i+1), 3*2^i]; int|psi| > 1/7, max|Fourier coeff| -> 0, ||psi||_p -> infinity")
for i in (1, 4, 8, 12, 14):
    M, N, K = 2 ** i, 2 ** (i + 1), 2 ** (i - 1)
    c = np.zeros(Ng, complex)
    c[N:N + M] = rudin_shapiro(i)
    u = np.sqrt(2 / M) * (np.fft.ifft(c) * Ng).real
    w = fejer(K) * np.cos((N + K) * th)
    w /= np.sqrt(np.mean(w ** 2))
    psi = (4 * u + w) / 5
    fc = np.abs(np.fft.fft(psi) / Ng)
    out = np.ones(Ng, bool)
    out[N:N + M + 1] = False
    out[-N - M:-N + 1] = False
    print("    i = %2d: ||u||_2 = %.4f, max|u| = %.3f, ||psi||_2 = %.3f, int|psi| = %.3f, max coeff = %.4f, outside block %.0e, ||psi||_3 = %.2f, ||psi||_6 = %.2f"
          % (i, np.sqrt(np.mean(u ** 2)), np.abs(u).max(), np.sqrt(np.mean(psi ** 2)), np.mean(np.abs(psi)), fc.max(), fc[out].max(),
             np.mean(np.abs(psi) ** 3) ** (1 / 3), np.mean(psi ** 6) ** (1 / 6)))

# ---------------------------------------------------------------- growth in n when (B) is not assumed
print("(3) psi_j = sqrt2 cos(N theta - pi j/n), a_j = n^(-1/2): least ||F||_2 of a real F, divided by sqrt(n)")
for n in (4, 16, 64, 256, 1024):
    # (F,psi_j) = r cos(pi j/n + phi), r = sqrt2 |Fhat(N)| <= ||F||_2; the best phi maximizes min_j |cos(pi j/n + phi)|
    phi = np.linspace(0, np.pi / n, 4001)
    m = np.min(np.abs(np.cos(np.pi * np.arange(1, n + 1)[:, None] / n + phi)), axis=0).max()
    print("    n = %4d: %.4f   (claimed lower bound 2/pi = %.4f)" % (n, n ** -0.5 / m / n ** 0.5, 2 / np.pi))

# ---------------------------------------------------------------- one amplitude for a group (simplification S1)
bad = 0
for _ in range(20000):
    n = rng.integers(1, 9)
    kappa = rng.uniform(0.05, 1)
    gam = rng.uniform(kappa, 1.5, n) * rng.choice([-1, 1], n)
    x = rng.normal(size=n) * rng.choice([0.1, 1, 10])
    # intervals {s >= 0 : | |x_j| - s |gam_j| | < 1}; B_i = 1; look for s in [0, tau], tau = 4 n / kappa
    iv = sorted((max(0, (abs(a) - 1) / abs(g)), (abs(a) + 1) / abs(g)) for a, g in zip(x, gam))
    s = 0.0
    for lo, hi in iv:
        if lo < s or (lo == s == 0):
            s = max(s, hi)
    ok = s <= 2 * n / kappa + 1e-12 and all(min(abs(a + s * g), abs(a - s * g)) >= 1 - 1e-9 for a, g in zip(x, gam))
    bad += not ok
print("(4) S1: some s in [0, 2n/kappa] repairs the whole group for both signs; failures in 20000 random tests:", bad)


# ---------------------------------------------------------------- coefficient model of the simplified iteration
def run(n, groups, kappa, steps=45):
    tau = 4 * n / kappa
    gam = rng.uniform(kappa, 1, (groups, n)) * rng.choice([-1, 1], (groups, n))
    B = rng.exponential(1, groups) ** 2
    B /= np.sqrt(np.sum(B ** 2))
    x = np.zeros((groups, n))
    worst = 0.0
    for k in range(steps):
        bk, ck = 2.0 ** -k, 0.5 * 2.0 ** (-k / 4)
        fail = (np.abs(x) < B[:, None]).any(axis=1)
        assert np.sum(B[fail] ** 2) <= bk ** 2 * (1 + 1e-9)
        for i in np.where(fail)[0]:
            s = 0.0
            for lo, hi in sorted((max(0, (abs(a) - B[i]) / abs(g)), (abs(a) + B[i]) / abs(g)) for a, g in zip(x[i], gam[i])):
                if lo < s or (lo == s == 0):
                    s = max(s, hi)
            assert s <= tau * B[i]
            x[i] += rng.choice([-1, 1]) * s * gam[i]
        assert (np.abs(x) >= B[:, None] * (1 - 1e-9)).all()
        margin = np.abs(x) - (1 - ck) * B[:, None]          # adversarial l2 error of size c_k b_k / 2
        cheap = np.min(margin, axis=1)
        order = np.argsort(cheap / B)
        budget, e = (ck * bk / 2) ** 2, np.zeros_like(x)
        for i in order:
            j = np.argmin(margin[i])
            if cheap[i] ** 2 > budget:
                break
            budget -= cheap[i] ** 2
            e[i, j] = np.sign(x[i, j]) * cheap[i] * (1 + 1e-12)
        x = (x - e) / (1 - ck)
        nf = (np.abs(x) < B[:, None] * (1 - 1e-12)).any(axis=1)
        worst = max(worst, np.sum(B[nf] ** 2) / bk ** 2)
    return worst


print("(5) simplified iteration, coefficient model: max failing mass / b_k^2 (claimed <= 1/4):",
      [round(run(*q), 4) for q in ((1, 2000, 1.0), (3, 800, 0.2), (6, 400, 0.05))])
