"""Independent spot checks for paper audit 2 (almost-periodic-centre).

Run: OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 spot_checks.py > spot_checks.txt
Evidence only.
"""
import math
import numpy as np

np.set_printoptions(precision=4)


def hdr(s):
    print("\n" + "=" * 72 + "\n" + s + "\n" + "=" * 72)


# 1. Remark 3.5: mu_zeta = N^{-1} sum_{xi^N = zeta} delta_{arg xi}.
#    zeta -> hat mu_zeta(n) has vanishing negative Fourier coefficients for n < N, not for n = N.
hdr("1. Remark 3.5: analyticity in zeta of hat mu_zeta(n)")
M = 2048
th = 2 * np.pi * (np.arange(M) + 0.37) / M  # avoid the branch point of zeta^{1/N}
for N in [1, 2, 3, 5]:
    j = np.arange(N)
    xi = np.exp(1j * (th[:, None] + 2 * np.pi * j[None, :]) / N)  # all N-th roots of zeta
    out = []
    for n in range(-3, N + 2):
        fn = np.mean(np.conj(xi) ** n, axis=1)            # hat mu_zeta(n) as a function of zeta
        z = np.exp(1j * th)
        neg = max(abs(np.mean(fn * z ** p)) for p in range(1, 6))  # coefficients at -p, p=1..5
        out.append(f"n={n:2d}: max_(p=1..5)|coef at -p| = {neg:.1e}")
    print(f"N = {N}: " + "; ".join(out))

# 2. Remark 4.3: M_k(a_k a_{k+h}) = sum_l c_l(a) c_{-l}(a) e^{ihl}.
hdr("2. Remark 4.3: one-sided product identity")
rng = np.random.default_rng(7)
lam = np.array([0.4, -0.4, 1.3, 2.2, -2.2, math.sqrt(3)])
c = rng.normal(size=6) + 1j * rng.normal(size=6)
K = 400000
k = np.arange(-K, K + 1)


def P(kk):
    return (c[None, :] * np.exp(1j * np.outer(kk, lam))).sum(axis=1)


a = P(k)
for h in [0, 1, 3]:
    lhs = np.mean(a * P(k + h))
    rhs = sum(c[i] * c[j] * np.exp(1j * h * lam[i]) for i in range(6) for j in range(6)
              if abs(((lam[i] + lam[j]) + np.pi) % (2 * np.pi) - np.pi) < 1e-12)
    print(f"h={h}: mean = {lhs:.5f}, sum c_l c_(-l) e^(ihl) = {rhs:.5f}, diff = {abs(lhs - rhs):.1e}")
zeta_args = [0.0, np.pi, 1.0]
for t in zeta_args:
    s = np.mean(np.exp(1j * k * t) * np.exp(1j * (k + 1) * t))
    print(f"a=(zeta^k), arg zeta={t:.4f}: M_k(a_k a_(k+1)) ~ {s:.4f}  (nonzero only for zeta = +-1)")

# 3. Theorem B counting bound, exact closed form, all K <= 2^22.
hdr("3. Theorem B: sum_{k=1}^K 2^(nu(k)+1) >= (log2 K - 3) K, all 2 <= K <= 2^22")
Kmax = 2 ** 22
KK = np.arange(2, Kmax + 1, dtype=np.int64)
S = np.zeros_like(KK)
for jj in range(0, 23):
    S += (2 ** (jj + 1)) * (KK // 2 ** jj - KK // 2 ** (jj + 1))
viol = np.count_nonzero(S < (np.log2(KK) - 3) * KK)
print(f"violations: {viol};  S(K)/K at K=2^22: {S[-1] / Kmax:.3f} (log2 K = 22)")
# closed form for K = 2^m: S = (m+2) 2^m
for m in [5, 10, 20]:
    print(f"K=2^{m}: S = {S[2 ** m - 2]}, (m+2)2^m = {(m + 2) * 2 ** m}")

# 4. Remark 5.1 inequalities.
hdr("4. Remark 5.1: cos t <= exp(-t^2/2) on [0, pi/2]; angular bound")
t = np.linspace(0, np.pi / 2, 200001)
print(f"max(cos t - exp(-t^2/2)) on [0,pi/2] = {np.max(np.cos(t) - np.exp(-t ** 2 / 2)):.3e} (<= 0)")
worst = float("inf")
for theta in np.linspace(-np.pi, np.pi, 2001):
    if theta == 0:
        continue
    l0 = math.ceil(2 / abs(theta))
    for l in range(max(l0, 1), l0 + 50):
        d = abs((theta - 1 / l + np.pi) % (2 * np.pi) - np.pi)
        worst = min(worst, d - abs(theta) / 2)
print(f"min over theta, l >= 2/|theta| of d_l - |theta|/2 = {worst:.3e} (>= 0)")
# boundary sequence at zeta = e^{0.3 i}: limit-periodic bound sup_{l>M} |psi_l(zeta)|
z0 = np.exp(0.3j)
vals = [abs(((1 + np.exp(-1j / l) * z0) / 2) ** (l ** 4)) for l in range(1, 40)]
print("sup_{l>M}|psi_l(e^{0.3i})| for M=1..8:", " ".join(f"{max(vals[M:]):.2e}" for M in range(1, 9)))

# 5. Theorem B instance with Phi(t) = t^(3/4), s = log 2, l = 1, 2 (grid 2^22).
hdr("5. Theorem B instance: Phi(t) = t^0.75, s = log 2")
s = math.log(2.0)
beta = 1 + s
Phi = lambda u: u ** 0.75
Ng = 2 ** 22
thg = 2 * np.pi * np.arange(Ng) / Ng
logsup = np.full(Ng, -1.0)
bound = 0.0
for l in [1, 2]:
    mu = min(4.0 ** (-l), (2.0 ** (-l) / (2 * beta * l) ** 0.75) ** 4)  # mu*Phi(2 beta l/mu) <= 2^-l
    assert mu * Phi(2 * beta * l / mu) <= 2.0 ** (-l) * (1 + 1e-12)
    assert 2.0 ** (-l) + mu < 2.0 ** (-l + 1)
    a0, a1 = 2 * np.pi * 2.0 ** (-l), 2 * np.pi * (2.0 ** (-l) + mu)
    x = (thg - a0) / (a1 - a0)
    bump = np.where((x > 0) & (x < 1), np.exp(-1 / np.clip(x * (1 - x) * 4, 1e-300, None)), 0.0)
    bump /= bump.max()
    cl = beta * l / bump.mean()
    hl = -l + cl * bump
    hh = np.fft.fft(hl) / Ng
    an = hh.copy(); an[Ng // 2:] = 0; an[1:Ng // 2] *= 2
    F = np.fft.ifft(an) * Ng
    off = (x <= 0) | (x >= 1)
    print(f"l={l}: mu_l={mu:.3e}, grid pts on J_l={np.count_nonzero(~off)}, "
          f"max| |phi_l|-e^-l | off J_l = {np.max(np.abs(np.exp(F[off].real) - math.exp(-l))):.1e}, "
          f"phi_l(0) = {math.exp(hh[0].real):.6f} (2^l = {2 ** l}), max h_l = {hl.max():.1f} <= {2 * beta * l / mu:.1f}")
    logsup = np.maximum(logsup, F.real)
    bound += mu * Phi(2 * beta * l / mu)
print(f"int Phi(log+ max_(l<=2)|phi_l|) dm = {np.mean(Phi(np.maximum(logsup, 0))):.4f} <= sum_l mu_l Phi(2 beta l/mu_l) = {bound:.4f}")
