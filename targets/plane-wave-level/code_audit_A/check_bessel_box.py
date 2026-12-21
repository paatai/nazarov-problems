"""Audit checks (evidence only) for constructor_A.md of plane-wave-level.

1. Proposition O: Bessel values and margins used in its proof.
2. Remark C.2 / Lemma K: the circle integral of |FT of 1_box|^2 grows like R (and the disc analogue).
3. Lemma U_0: sup_v E[|det H| | F=v] phi(v) <= 1/(2 sqrt(2 pi)) ~ 0.1995 (Monte Carlo).
Run: OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_bessel_box.py > check_bessel_box.out
"""
import math
import numpy as np
from scipy import special

out = []
p = out.append

# 1. Proposition O
r0 = special.jn_zeros(1, 2)[1]
J0 = lambda r: special.j0(r)
p(f"[O] j_(1,2) = {r0:.6f};  J0(r0) = {J0(r0):.6f};  1/J0(r0) = {1/J0(r0):.4f} (claimed < 3.34)")
p(f"[O] J0(r0-1/2) = {J0(r0-0.5):.6f}, J0(r0+1/2) = {J0(r0+0.5):.6f}, J0(r0)-0.035 = {J0(r0)-0.035:.6f}")
p(f"[O] margins: J0(r0)-0.035-J0(r0-1/2) = {J0(r0)-0.035-J0(r0-0.5):.6f}, "
  f"J0(r0)-0.035-J0(r0+1/2) = {J0(r0)-0.035-J0(r0+0.5):.6f} (must be > 0)")
rr = np.linspace(r0 - 0.5, r0 + 0.5, 20001)
p(f"[O] max_[r0-1/2,r0+1/2] J0 - J0(r0) = {np.max(J0(rr)) - J0(r0):.2e} (must be <= 0)")
p(f"[O] J0(r0-2.5) = {J0(r0-2.5):.6f};  J0(r0) - J0(r0-2.5) = {J0(r0)-J0(r0-2.5):.6f} (claimed >= 0.61)")
p(f"[O] 3.76^20/20! = {3.76**20/math.factorial(20):.3e} (claimed < 2e-7);  "
  f"2.26^20/20! = {2.26**20/math.factorial(20):.3e} (claimed < 1e-11 after factor 1/10)")
ok_le, ok_pos = True, True
for n in (20, 21, 30, 50, 100):
    r = np.linspace(0.5, 7.52, 4001)  # below 0.5 J_n underflows in double precision
    jn = special.jv(n, r)
    bound = np.exp(n * np.log(r / 2) - special.gammaln(n + 1))
    ok_le &= bool(np.all(jn <= bound * (1 + 1e-12)))
    ok_pos &= bool(np.all(jn[bound > 1e-290] > 0))
p(f"[O] J_n(r) <= (r/2)^n/n! on [0.5,7.52] for n in 20,21,30,50,100: {ok_le}; "
  f"J_n > 0 wherever representable: {ok_pos}; j_(20,1) = {special.jn_zeros(20, 1)[0]:.3f} (> 7.52)")
cnt_ok = all(2 * math.floor((0.19 * n / math.pi - 1) / 2) + 1 >= n / 17 - 2 for n in range(20, 5001))
p(f"[O] #k with (2|k|+1)pi/n <= 0.19 is >= n/17 - 2 for 20 <= n <= 5000: {cnt_ok}")
rho = np.linspace(r0 - 0.5, r0 + 0.5, 801)[:, None]
phi = np.linspace(-0.19, 0.19, 801)[None, :]
p(f"[O] max over sector |rho e^(i phi) - r0| = {np.max(np.abs(rho*np.exp(1j*phi) - r0)):.4f} (must be < 2)")

# 2. Fourier transform of the box / disc on the unit circle
def box_circle_integral(R, N):
    psi = (np.arange(N) + 0.5) * (2 * np.pi / N)
    l1, l2 = np.cos(psi), np.sin(psi)
    def f(l):
        return np.where(np.abs(l) < 1e-14, R, 2 * np.sin(R * l / 2) / np.where(np.abs(l) < 1e-14, 1, l))
    return float(np.mean((f(l1) * f(l2)) ** 2))

for R in (10, 30, 100, 300, 1000, 3000):
    N = int(max(200000, 400 * R))
    I = box_circle_integral(R, N)
    Id = (2 * np.pi * R * special.j1(R)) ** 2
    p(f"[C.2] R={R:5d}: int_S1 |1hat_box|^2 dsigma / R = {I/R:.4f};   disc: (2 pi R J1(R))^2 / R = {Id/R:.4f}")

# 3. Lemma U_0 constant
rng = np.random.default_rng(1)
S = np.array([[3/8, 0, 1/8], [0, 1/8, 0], [1/8, 0, 3/8]])
L = np.linalg.cholesky(S)
H = rng.standard_normal((4_000_000, 3)) @ L.T
F = -(H[:, 0] + H[:, 2])
det = np.abs(H[:, 0] * H[:, 2] - H[:, 1] ** 2)
p(f"[U0] Var F from Hessian covariance = {F.var():.4f} (must be 1)")
edges = np.linspace(-4, 4, 81)
idx = np.digitize(F, edges) - 1
dens = []
for b in range(80):
    m = idx == b
    dens.append(det[m].sum() / len(F) / (edges[1] - edges[0]))
p(f"[U0] max_v E[|det H| 1(F in dv)]/dv = {max(dens):.4f} (claimed bound 1/(2 sqrt(2pi)) = {1/(2*math.sqrt(2*math.pi)):.4f})")

print("\n".join(out))
