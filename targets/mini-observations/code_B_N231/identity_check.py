"""Sanity checks (numerical evidence only) for constructor_B_N231.md.

(1) For an AP sequence a_k = sum_l alpha_l e^{i k lambda_l}, the mean
    M_k(a_{k+n} a_{-k}) equals sum_l alpha_l^2 e^{i n lambda_l}   (squares, not |.|^2).
(2) Harmonic family a_k(zeta) = zeta^k: c_n(zeta) = M_k(a_{k+n} a_{-k}) = zeta^n, so c_{-1} = conj(zeta)
    has a nonzero Fourier coefficient at index -1 (the analytic-measure property fails, as it must).
(3) Orlicz bound of Theorem B for Phi(t) = t / log(e + t): with mu_l chosen as in the proof,
    sum_l mu_l Phi(2 l / mu_l) <= sum_l 2^{-l}.
"""
import numpy as np

rng = np.random.default_rng(231)


def mean_symmetric(seq_fn, K):
    k = np.arange(-K, K + 1)
    return seq_fn(k).mean()


# (1)
L = 6
lam = rng.uniform(0, 2 * np.pi, L)
alpha = rng.normal(size=L) + 1j * rng.normal(size=L)


def a(k):
    k = np.asarray(k)
    return (alpha[None, :] * np.exp(1j * np.outer(k, lam))).sum(axis=1)


out = []
out.append("(1) product-mean identity, K = 200000")
for n in [0, 1, -3, 7]:
    lhs = mean_symmetric(lambda k: a(k + n) * a(-k), 200000)
    rhs = (alpha ** 2 * np.exp(1j * n * lam)).sum()
    rhs_abs = (np.abs(alpha) ** 2 * np.exp(1j * n * lam)).sum()
    out.append(f"  n={n:3d}  lhs={lhs:.6f}  sum alpha^2 e^(in lam)={rhs:.6f}  |lhs-rhs|={abs(lhs-rhs):.2e}"
               f"  (vs sum |alpha|^2 e^(in lam): diff {abs(lhs-rhs_abs):.2e})")

# (2)
out.append("(2) harmonic family zeta^k: Fourier coefficients of c_{-1}(zeta) = M_k(zeta^{k-1} zeta^{-k})")
N = 4096
theta = 2 * np.pi * np.arange(N) / N
zeta = np.exp(1j * theta)
K = 50
k = np.arange(-K, K + 1)
c_m1 = np.array([np.mean(z ** (k - 1) * z ** (-k)) for z in zeta])
coef = np.fft.fft(c_m1) / N  # coef[j] = int c * zeta^{-j} dm
out.append(f"  hat c_{{-1}}(-1) = {coef[-1]:.6f}  (nonzero => not in H^infty, consistent with harmonic counterexample)")
out.append(f"  hat c_{{-1}}(+1) = {coef[1]:.2e}")

# (3)  exact arithmetic in mpmath (mu_l is astronomically small)
import mpmath as mp

mp.mp.dps = 30


def Phi(t):
    return t / mp.log(mp.e + t)


total = mp.mpf(0)
rows = []
for l in range(1, 13):
    # mu Phi(2l/mu) = 2l / log(e + 2l/mu) <= 2^{-l}  iff  mu <= 2l / (exp(2l 2^l) - e)
    mu = min(mp.mpf(4) ** (-l), 2 * l / (mp.exp(2 * l * mp.mpf(2) ** l) - mp.e))
    term = mu * Phi(2 * l / mu)
    total += term
    rows.append((l, mu, term))
out.append("(3) Theorem B, Phi(t)=t/log(e+t): l, mu_l, mu_l*Phi(2l/mu_l) (must be <= 2^-l)")
for l, mu, v in rows:
    out.append(f"  l={l:2d}  mu_l={mp.nstr(mu, 4)}  term={mp.nstr(v, 4)}  2^-l={2.0**(-l):.3e}")
out.append(f"  sum over l<=12 of terms = {mp.nstr(total, 6)} (<= 1)")

text = "\n".join(out)
print(text)
with open(__file__.replace(".py", "_out.txt"), "w") as fh:
    fh.write(text + "\n")
