"""Audit 2 (v3) scratch checks for Section 10 of paper/boundary-doubling-cones/main.tex.

(1) Lemma 10.11 (trigonometric windows): for random distinct frequencies nu_k and random vector coefficients q_k in C^n,
    inf_s int_{s-1}^s ||Q(t)||^2 dt >= g0 * sum ||q_k||^2, g0 = smallest eigenvalue of G_kl = int_0^1 e^{i(nu_k-nu_l)u} du.
    The window integral is computed exactly from the Gram identity sum_{k,l} G_kl <c_k, c_l>, c_k = e^{i nu_k (s-1)} q_k,
    and cross-checked by Gauss-Legendre quadrature of ||Q(t)||^2 on [s-1, s].  Also checks that the bound is attained
    (window s = 1, coefficients along the eigenvector of g0 times a fixed unit vector), i.e. the constant is sharp.
(2) Lemma 10.15: sup over z of log|(1+z) e^{-z+z^2/2}| / |z|^q for q in [2, 3] (paper uses the constant 9).
(3) Lemma 10.13: nu_k >= l(l+1) + 1/4 >= (sqrt k - 1/2)^2 >= k/4 for l^2 < k <= (l+1)^2.
(4) Small constants: 64 e < 174 (Lemma 10.3); (1+|mu|) <= (1+1/gamma1) max(|mu|, gamma1) (Theorem U, Step 1);
    (1+|mu|)^2 <= 8(|mu|^2 + 1/4) (Theorem U'); (1/2pi) int dtau / ((1+sigma)^2 + tau^2)^2 <= 1 (Lemma 10.17).
(5) Lemma 10.2 / Proposition 10.20 thresholds: (1+0.8^2)^{1/2}, (1+0.7^2)^{1/2}, (1+1.3^2)^{1/2}.
(6) Remark 10.28 / Proposition P: oscillation range of N from (a, nu, |c|/||phi||^2) quoted in the paper.
(7) Theorem Y: the closed form of G(s) against direct quadrature, for a random Q.

Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B check_lemma_trig_and_constants.py > check_lemma_trig_and_constants.txt
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

rng = np.random.default_rng(20261209)


def gram(nu):
    d = nu[:, None] - nu[None, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        G = np.where(np.abs(d) < 1e-300, 1.0 + 0j, (np.exp(1j * d) - 1) / (1j * np.where(d == 0, 1, d)))
    return G


def window_exact(nu, q, s):
    c = np.exp(1j * nu * (s - 1))[:, None] * q  # (K, n)
    G = gram(nu)
    M = c.conj() @ c.T  # M[l, k] = <c_k, c_l> = sum_n c_k[n] conj(c_l[n])
    return np.real(np.sum(G * M.T))


def window_quad(nu, q, s, npts=400):
    x, w = np.polynomial.legendre.leggauss(npts)
    t = (s - 1) + (x + 1) / 2
    Qt = np.exp(1j * np.outer(t, nu)) @ q  # (npts, n)
    return 0.5 * np.sum(w * np.sum(np.abs(Qt) ** 2, axis=1))


print("(1) Lemma 10.11: window lower bound g0 * sum ||q_k||^2")
worst_ratio = np.inf
max_quad_err = 0.0
ncases, nskip, g0min = 0, 0, np.inf
for trial in range(400):
    K = int(rng.integers(1, 7))
    n = int(rng.integers(1, 6))
    scale = [0.3, 1.0, 3.0, 20.0][trial % 4]
    nu = np.sort(rng.normal(0, scale, K))
    q = rng.normal(size=(K, n)) + 1j * rng.normal(size=(K, n))
    if trial % 5 == 0 and K > 1:
        q[rng.integers(0, K)] = 0
    G = gram(nu)
    g0 = np.linalg.eigvalsh(G).min()
    if g0 < 1e-6:  # double precision cannot resolve the window bound when G is this close to singular
        nskip += 1
        continue
    ncases += 1
    g0min = min(g0min, g0)
    tot = np.sum(np.abs(q) ** 2)
    s_grid = np.concatenate([np.linspace(-200, 200, 2001), rng.uniform(-1e4, 1e4, 500)])
    vals = np.array([window_exact(nu, q, s) for s in s_grid])
    for s in s_grid[::250]:
        max_quad_err = max(max_quad_err, abs(window_quad(nu, q, s) - window_exact(nu, q, s)) / max(1.0, tot))
    worst_ratio = min(worst_ratio, vals.min() / (g0 * tot))
print(f"   {ncases} random cases with g0 >= 1e-6 ({nskip} near-singular cases skipped; smallest g0 used = {g0min:.2e});")
print(f"   K <= 6 frequencies, coefficients in C^n, n <= 5, windows s in [-200,200] (step 0.2) and 500 random |s| <= 1e4:")
print(f"   min over cases and windows of (window integral) / (g0 * sum||q_k||^2) = {worst_ratio:.6f}  (>= 1 required)")
print(f"   Gram identity vs Gauss-Legendre quadrature: max relative discrepancy = {max_quad_err:.2e}")
try:
    import mpmath as mp

    mp.mp.dps = 60
    nu_c = [mp.mpf(0), mp.mpf("0.01"), mp.mpf("0.025"), mp.mpf("0.04")]
    Gm = mp.matrix(4, 4)
    for k in range(4):
        for l in range(4):
            d = nu_c[k] - nu_c[l]
            Gm[k, l] = mp.mpf(1) if d == 0 else (mp.expj(d) - 1) / (1j * d)
    evs = mp.eighe(Gm, eigvals_only=True)
    g0c = min(mp.re(e) for e in evs)
    worst = mp.inf
    rs = np.random.default_rng(7)
    for _ in range(40):
        qc = [mp.mpc(*rs.normal(size=2)) for _ in range(4)]
        tot = sum(abs(x) ** 2 for x in qc)
        for s in [mp.mpf(x) for x in rs.uniform(-1e3, 1e3, 25)]:
            c = [mp.expj(nu_c[k] * (s - 1)) * qc[k] for k in range(4)]
            val = mp.re(sum(Gm[k, l] * c[k] * mp.conj(c[l]) for k in range(4) for l in range(4)))
            worst = min(worst, val / (g0c * tot))
    print(f"   near-singular case in 60-digit arithmetic (nu = 0, 0.01, 0.025, 0.04): g0 = {mp.nstr(g0c, 5)}; "
          f"min ratio over 40 coefficient draws x 25 windows = {mp.nstr(worst, 8)}  (>= 1 required)")
except ImportError:
    print("   (mpmath not available; near-singular case not checked)")
nu = np.array([0.0, 0.3, 1.1])
G = gram(nu)
ev, V = np.linalg.eigh(G)
e = np.array([1.0, 0.0])
q = np.outer(V[:, 0].conj(), e)  # c_k = q_k at s = 1
print(f"   sharpness (nu = 0, 0.3, 1.1): g0 = {ev[0]:.6e}; window s=1 with q = eigenvector (x) e: "
      f"integral / (g0 sum||q||^2) = {window_exact(nu, q, 1.0) / (ev[0] * np.sum(np.abs(q) ** 2)):.12f}")

print("\n(2) Lemma 10.15: sup_z log|(1+z) exp(-z+z^2/2)| / |z|^q")
r = np.concatenate([np.geomspace(1e-4, 1e3, 3000)])
ph = np.linspace(0, 2 * np.pi, 1441)
Z = r[:, None] * np.exp(1j * ph[None, :])
L = np.log(np.abs(1 + Z)) + np.real(-Z + Z ** 2 / 2)
for qq in [2.0, 2.25, 2.5, 2.75, 3.0]:
    print(f"   q = {qq:4.2f}: sup ratio = {np.max(L / np.abs(Z) ** qq):.4f}  (paper: <= 9)")

print("\n(3) Lemma 10.13: l(l+1) + 1/4 >= (sqrt k - 1/2)^2 >= k/4 for l^2 < k <= (l+1)^2")
ok = True
for k in range(1, 200001):
    l = int(np.ceil(np.sqrt(k))) - 1
    assert l * l < k <= (l + 1) ** 2
    if not (l * (l + 1) + 0.25 >= (np.sqrt(k) - 0.5) ** 2 - 1e-9 and (np.sqrt(k) - 0.5) ** 2 >= k / 4 - 1e-12):
        ok = False
print(f"   holds for k = 1..200000: {ok}")

print("\n(4) small constants")
print(f"   64 e = {64 * np.e:.4f} < 174: {64 * np.e < 174}")
g1 = np.geomspace(0.5, 50, 200)[:, None]
m = np.geomspace(1e-6, 1e6, 2000)[None, :]
print(f"   (1+|mu|) <= (1+1/g1) max(|mu|, g1) on a grid: {bool(np.all(1 + m <= (1 + 1 / g1) * np.maximum(m, g1) * (1 + 1e-15)))}")
print(f"   (1+|mu|)^2 <= 8(|mu|^2+1/4) on a grid: {bool(np.all((1 + m) ** 2 <= 8 * (m ** 2 + 0.25)))}")
for sig in [0.0, 1.0, 10.0]:
    A = 1 + sig
    val = (np.pi / (2 * A ** 3)) / (2 * np.pi)
    print(f"   (1/2pi) int dtau/((1+sigma)^2+tau^2)^2 at sigma={sig}: {val:.4f} <= 1")

print("\n(5) thresholds")
for v in [0.8, 0.7, 1.3]:
    print(f"   (1 + {v}^2)^(1/2) = {np.sqrt(1 + v * v):.4f}")

print("\n(6) Remark 10.28: range of N for a = 3.405, nu = 0.641, |c|/||phi||^2 = 0.615")
a, nuv, cr = 3.405, 0.641, 0.615
mu = a + 1j * nuv
A = 1 / (2 + 2 * a)
Cabs = cr / abs(2 + 2 * mu)
s = np.linspace(0, np.pi / nuv, 200001)
Nv = (2 + 2 * a) * np.log(2) + np.log((A + Cabs * np.cos(2 * nuv * (s + np.log(2)))) / (A + Cabs * np.cos(2 * nuv * s)))
print(f"   N ranges over [{Nv.min():.3f}, {Nv.max():.3f}] (paper: about 5.46 and 6.75); mean level (2+2a)log2 = {(2 + 2 * a) * np.log(2):.3f}")

print("\n(7) Theorem Y: G(s) closed form vs quadrature")
K, n, aa = 3, 4, 2.3
nu = np.array([-0.7, 0.2, 1.9])
q = rng.normal(size=(K, n)) + 1j * rng.normal(size=(K, n))
x, w = np.polynomial.legendre.leggauss(4000)
T = 40.0
tau = (x + 1) / 2 * T
err = 0.0
for s0 in [-3.0, 0.4, 7.7]:
    Qs = np.exp(1j * np.outer(s0 - tau, nu)) @ q
    quad = 0.5 * T * np.sum(w * np.exp(-(2 + 2 * aa) * tau) * np.sum(np.abs(Qs) ** 2, 1))
    d = nu[:, None] - nu[None, :]
    M = q @ q.conj().T  # M[k,l] = <q_k, q_l>
    closed = np.real(np.sum(M * np.exp(1j * d * s0) / (2 + 2 * aa + 1j * d)))
    err = max(err, abs(quad - closed) / abs(closed))
print(f"   max relative difference over three s: {err:.2e}")
