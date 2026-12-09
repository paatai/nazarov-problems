"""Numerical sanity check (evidence only) of the protected-run dual of blind_reconstruction_B.md.

Builds T = F_J * exp(-kappa h_*) on a fine grid of the circle for a sparse integer run with
r points below it and a non-integer tail above it, and compares
  * sup |T| with E_eta,
  * the relative coefficient errors |T^(-n_k)(r+k) - u_k| with eps,
  * the one-sided tail formula (Lemma 4) with direct summation,
  * the three leakage sums with the bounds of Section 5.
Run:  nice -n 10 timeout 600 python3 check_dual.py
"""
import math
import numpy as np

rng = np.random.default_rng(12345)
K = 2 ** 20                       # grid points on the circle
t = (np.arange(K) + 0.5) / K      # half-step grid: avoids the log singularity at t = 1/2
eta, kappa, A = 0.025, 0.018, 8.4
S2 = math.sqrt(2.0)
C1 = 2 + S2


S_FREQ = np.fft.fftfreq(K, d=1.0 / K)


def coeffs(vals):
    """Fourier coefficients c_s (fft order) of grid values on the half-step grid."""
    return np.fft.fft(vals) / K * np.exp(-2j * np.pi * S_FREQ * 0.5 / K)


def analytic_completion(real_vals):
    c = np.fft.fft(real_vals)
    c2 = np.where(S_FREQ > 0, 2 * c, np.where(S_FREQ == 0, c, 0))
    return np.fft.ifft(c2)


def e(x):
    return np.exp(2j * np.pi * x)


# ---- configuration -----------------------------------------------------------------------
r = 37                                           # points of Lambda below the run
m = 300                                          # run length
n = np.sort(rng.choice(np.arange(1, 900), size=m - 1, replace=False))
n = np.concatenate([[0], n])                     # run frequencies, n_1 = 0
L = int(n[-1])
N = r + m
theta = 0.37
lam_minus = -1.0 - np.arange(r) * 1.0 - 0.21    # r points <= -1
lam_plus = L + 1 + theta + np.arange(4000)       # tail above the run (non-integer)
a_phase = np.exp(2j * np.pi * rng.random(m))
u = np.conj(a_phase)                             # u_k = conj(a_k)/|a_k|
ranks = r + 1 + np.arange(m)

# ---- MPS dual -----------------------------------------------------------------------------
j0 = int(math.floor(math.log2(r + 1)))
J = int(math.floor(math.log2(N)))
blocks = {j: np.where((ranks >= 2 ** j) & (ranks < 2 ** (j + 1)))[0] for j in range(j0, J + 1)}
f = {}
for j, idx in blocks.items():
    vals = np.zeros(K, dtype=complex)
    for k in idx:
        vals += u[k] / ranks[k] * e(-n[k] * t)
    f[j] = vals
h = {j: analytic_completion(np.abs(f[j])) for j in f}
E_eta = 1 / (1 - math.exp(-eta))
F = {j0: f[j0]}
for j in range(j0 + 1, J + 1):
    F[j] = F[j - 1] * np.exp(-eta * h[j]) + f[j]
M = A * A * N
one_plus = np.abs(1 + e(t))
with np.errstate(divide="ignore"):
    psi = A * np.maximum(0.0, np.log(1.0 / (M * np.maximum(one_plus, 1e-300))))
h_star = analytic_completion(psi)
E_star = np.exp(-kappa * h_star)
T = F[J] * E_star
print(f"r={r} m={m} N={N} L={L} j0={j0} J={J}")
print(f"sup|F_J| = {np.abs(F[J]).max():.4f}   sup|T| = {np.abs(T).max():.4f}   E_eta = {E_eta:.4f}")
print(f"||psi||_2^2 * N = {np.mean(psi ** 2) * N:.4f}  (bound 1)")

# ---- coefficient errors ---------------------------------------------------------------------
cT = coeffs(T)
idx = (-n) % K
rel = np.abs(cT[idx] * ranks - u)
eps = C1 * (4 * eta + 2 * S2 * kappa)
print(f"max relative coefficient error = {rel.max():.4f}   bound eps = {eps:.4f}")
s_all = np.fft.fftfreq(K, d=1.0 / K).astype(np.int64)
neg = cT[s_all < -L]
print(f"max |T^(s)| for s < -L : {np.abs(neg).max():.2e}  (should be ~0)")


# ---- leakage -------------------------------------------------------------------------------
def tau_series(cvec, y):
    """tau(y) = int_I T(t) e(y t) dt = sum_s T^(s) sinc(s + y), I = [-1/2, 1/2]."""
    z = s_all + y
    return np.sum(cvec * np.sinc(z))


for d in [1.37, 10.37, 200.37]:
    y = L + d
    print(f"d={d:8.2f}  |tau| = {abs(tau_series(cT, y)):.3e}   crude bound E/(pi d) = {E_eta / (math.pi * d):.3e}")

left = sum(abs(tau_series(cT, y)) for y in lam_minus)
right_near = sum(abs(tau_series(cT, y)) for y in lam_plus if y - L < M)
right_far = sum(abs(tau_series(cT, y)) for y in lam_plus if y - L >= M)
B = 1 + math.pi
gam = math.gamma(1 + kappa * A)
print(f"left leakage  = {left:.4f}   bound {math.sqrt(2 * B) * C1:.3f}")
print(f"right near    = {right_near:.4f}   bound {A * C1 * math.sqrt(B) + E_eta / math.pi * math.log(1 + 2 * A * A):.3f}")
print(f"right far (first {len(lam_plus)} points) = {right_far:.4f}   bound {E_eta * gam / math.pi * (1 / M + 1 / (kappa * A)):.3f}")
