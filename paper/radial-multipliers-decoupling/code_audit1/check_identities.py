# Curated by Paata Ivanisvili
# Sanity checks (floating point, evidence only) of identities and elementary bounds used in the paper.
#  (1) (2.1) and Lemma 2.1(c): leading constants c_+-, main term of F_P[chi b]
#  (2) (3.1): pi_{omega_theta(v)}(P) = b + <z,v> - a gamma_D(v);  |L P| <= 2|P|, |P| <= 4 D^2 |L P|
#  (3) (4.11): reproducing identity for the masked sums
#  (4) (6.7): rho pi_omega(P-P_*) = <(rho,w),beta> + q ;  Jacobian in (6.5)
#  (5) Lemma 6.2(b): |z| <= C sigma^{-5} max |pi_{omega_i}(z)|, determinant >= sigma^5/8
#  (6) Lemma 6.3, Step 3: four exact contacts determine P up to two points, z = (H/q(z_1)) z_1
#  (7) Section 7.4: subordination formula; exponents in Sections 3, 4, 5, 7
import numpy as np
from math import gamma, pi
from scipy.special import jv
from scipy.integrate import quad
rng = np.random.default_rng(1)
print("Curated by Paata Ivanisvili")
e = lambda t: np.exp(2j * pi * t)

# (1) int_S e(lam <nu,w>) dw = 2 pi lam^{1-d/2} J_{d/2-1}(2 pi lam)
for d in (3, 4, 5, 7):
    s = (d - 1) / 2; lam = 400.3; ex = 2 * pi * lam ** (1 - d / 2) * jv(d / 2 - 1, 2 * pi * lam)
    ap = lam ** (-s) * sum(e(sg * lam) * np.exp(-sg * 1j * pi * (d - 1) / 4) for sg in (1, -1))
    print(f"(1) d={d}: |exact - leading term| * lam^(s+1) = {abs(ex - ap) * lam ** (s + 1):.3f}")

def randsph(d, m=1):
    x = rng.normal(size=(m, d)); return x / np.linalg.norm(x, axis=1)[:, None]

# F_P for d = 3 in closed form (b = 1): F_P(x) = r int chi(rho) rho e(-rho r) 2 sin(2 pi rho t)/(rho t) d rho, t = |x-y|
chi = lambda p: np.exp(-1 / np.clip((p - .5) * (1.5 - p), 1e-12, None)) * ((p > .5) & (p < 1.5))
rho = np.linspace(.5, 1.5, 20001); dr = rho[1] - rho[0]
phi = lambda t: np.sum(chi(rho) * e(rho * t)) * dr
err = 0
for _ in range(20):
    L = 2000.; Z = 3.; r = rng.uniform(L, 2 * L); y0 = rng.normal(size=3) * 5; y = y0 + randsph(3)[0] * rng.uniform(0, Z); nu = randsph(3)[0]
    sig = r + np.dot(y - y0, nu) + rng.uniform(-3, 3); x = y0 + sig * nu; t = np.linalg.norm(x - y)
    F = r * np.sum(chi(rho) * rho * e(-rho * r) * 2 * np.sin(2 * pi * rho * t) / (rho * t)) * dr
    main = np.exp(-1j * pi / 2) * (r / sig) * phi(sig + np.dot(y0, nu) - (r + np.dot(y, nu)))
    err = max(err, abs(F - main) * L)
print(f"(1) Lemma 2.1(c), d=3, b=1: L * max |F_P - main term| = {err:.3f} (bounded)")

# (2)
m = [0, 0, 0]
for _ in range(2000):
    d = int(rng.integers(3, 7)); D = 10 ** rng.uniform(1, 3); th = randsph(d)[0]; y = rng.normal(size=d) * 10 ** rng.uniform(0, 4); r = rng.normal() * 10 ** rng.uniform(0, 4)
    v = rng.normal(size=d); v -= np.dot(v, th) * th; v *= 3 * rng.random() / np.linalg.norm(v)
    om = np.sqrt(1 - v @ v / D ** 2) * th + v / D; b = r + y @ th; z = (y - (y @ th) * th) / D; a = (y @ th) / D ** 2
    g = v @ v / (1 + np.sqrt(1 - v @ v / D ** 2)); P = np.sqrt(y @ y + r * r); LP = np.sqrt(b * b + z @ z + a * a)
    m[0] = max(m[0], abs(r + y @ om - (b + z @ v - a * g)) / P); m[1] = max(m[1], LP / P); m[2] = max(m[2], P / (D ** 2 * LP))
print(f"(2) error {m[0]:.1e}; max |LP|/|P| = {m[1]:.3f} <= 2; max |P|/(D^2|LP|) = {m[2]:.3f} <= 4")

# (3) one variable x on a fine periodic grid; phi^ supported in [1,2], phi#^ = 1 on [0.8,2.2], mask frequencies in [-0.1,0.1]
N = 2 ** 15; Lx = 512.; x = np.arange(N) * Lx / N; fr = np.fft.fftfreq(N, Lx / N)
bump = lambda t: np.where(np.abs(t) < 1, np.exp(1 - 1 / np.clip(1 - t * t, 1e-300, None)), 0)
step = lambda t: 1 / (1 + np.exp(np.clip(1 / np.clip(t, 1e-9, None) - 1 / np.clip(1 - t, 1e-9, None), -700, 700))) * (t > 0) * (t < 1) + (t >= 1)
ph = bump((fr - 1.5) / .5); ps = step((fr - .5) / .3) * step((2.5 - fr) / .3)
shift = lambda hat, w: np.fft.ifft(hat * e(-fr * w)) * N / Lx
cs = [(rng.normal() + 1j * rng.normal(), f) for f in rng.uniform(-.1, .1, 6)]; bth = lambda u: sum(c * e(f * u) for c, f in cs)
lhs = np.zeros(N, complex); Hs = np.zeros(N, complex)
kk = np.round(rng.uniform(-.1, .1, 6) * Lx) / Lx; cs = [(c, k) for (c, _), k in zip(cs, kk)]     # periodic frequencies
for _ in range(8):
    w = rng.uniform(200, 300); a = rng.normal(); u = rng.uniform(-40, 40); delta = u - w               # argument u at x = w
    lhs += a * bth(u) * shift(ph, w); Hs += a * bth(x + delta) * shift(ps, w)
rhs = np.fft.ifft(np.fft.fft(Hs) * ph)
print(f"(3) relative error of (4.11) = {np.max(abs(lhs - rhs)) / np.max(abs(lhs)):.1e}")

# (4)
m1 = m2 = 0
for _ in range(2000):
    A = 10 ** rng.uniform(1, 3); th = randsph(3)[0]; om = th + randsph(3)[0] * 2 / A * rng.random(); om /= np.linalg.norm(om); p = rng.uniform(.5, 2)
    dy = rng.normal(size=3) * A * A; t = rng.normal() * A * A; w = A * p * (om - (om @ th) * th)
    beta = (t + dy @ th, (dy - (dy @ th) * th) / A); q = p * (dy @ th) * (om @ th - 1)
    m1 = max(m1, abs(p * (t + dy @ om) - (p * beta[0] + w @ beta[1] + q)) / (A * A)); m2 = max(m2, np.linalg.norm(w) / p)
print(f"(4) error of (6.7) = {m1:.1e}; max |w|/rho = {m2:.3f} <= 2")

# (5)
r1 = r2 = np.inf
for _ in range(20000):
    sg = 10 ** rng.uniform(-1.5, -.3); c = randsph(3)[0]; W = c + rng.normal(size=(4, 3)) * sg * rng.uniform(.5, 3); W /= np.linalg.norm(W, axis=1)[:, None]
    dd = min(np.linalg.norm(W[i] - W[j]) for i in range(3) for j in range(i)); nn = np.cross(W[1] - W[0], W[2] - W[0]); nn /= np.linalg.norm(nn); a = nn @ W[0]
    q4 = W[3] - (nn @ W[3]) * nn; q4 /= np.linalg.norm(q4); dc = np.linalg.norm(W[3] - (a * nn + np.sqrt(max(0, 1 - a * a)) * q4)); sig = min(dd, dc, 1)
    if sig < 1e-3: continue
    M = np.c_[W, np.ones(4)]; r1 = min(r1, abs(np.linalg.det(M)) / (sig ** 5 / 8)); r2 = min(r2, 1 / (np.linalg.norm(np.linalg.inv(M), 2) * sig ** 5))
print(f"(5) min det/(sigma^5/8) = {r1:.2f} >= 1; min of 1/(|M^-1| sigma^5) = {r2:.3f} > 0")

# (6)
worst = 0
for _ in range(300):
    H = 1.0; P0 = rng.uniform(0, 1, 4); om = randsph(3, 4); t = rng.uniform(.2, 1, 4) * rng.choice([-1, 1], 4)
    Pi = P0 - np.c_[-t[:, None] * om, t]                                  # P0-P_i' = (v_i,t_i), v_i = -t_i om_i
    Q = np.diag([1, 1, 1, -1.]); M = np.c_[om, np.ones(4)]; mu = H / (2 * t); z1 = np.linalg.solve(M, mu); z = H / (z1 @ Q @ z1) * z1
    worst = max(worst, max(abs((P0 + z - p) @ Q @ (P0 + z - p)) for p in Pi) / (1 + z @ z))
print(f"(6) second solution z = (H/q(z_1)) z_1 lies on all four cones: residual {worst:.1e}")

# (7)
B = lambda a, b: gamma(a) * gamma(b) / gamma(a + b); m = 0
for _ in range(20):
    l0 = rng.uniform(.05, 1); l = l0 + rng.uniform(.3, 1); X = rng.random() * .95
    v = quad(lambda t: (t - X) ** l0 * (1 - t) ** (l - l0 - 1), X, 1)[0] / B(l0 + 1, l - l0); m = max(m, abs(v - (1 - X) ** l))
print(f"(7) subordination formula: error {m:.1e}")
from fractions import Fraction as Fr
ok = True
for d in range(3, 40):
    s = Fr(d - 1, 2); pst = Fr(2 * (d + 1), d + 3); pc = Fr(2 * d, d + 1); qst = pst / (pst - 1); qc = pc / (pc - 1)
    ok &= qst == Fr(2 * (d + 1), d - 1) and qc == Fr(2 * d, d - 1) == Fr(d) / s and 1 < pst < pc < 2
    ok &= s * (Fr(1, 2) - 1 / qst) - s + d / qst == 0 and -s + d / qc == 0                                  # Prop. 3.1(a)
    ok &= (d - 1) / pc - s == 1 / qc and (d - 1) / pst - s == 2 / qst and s * (Fr(1, 2) - 1 / qst) == 1 / qst  # Prop. 3.1(b)
    for p in (pst, pc): ok &= 1 / (p / (p - 1) - 2) == (p - 1) / (2 - p)                                       # (4.5)
    for p in (Fr(11, 10), Fr(5, 4)):
        q = p / (p - 1); al = d * (Fr(1, 2) - 1 / q) - Fr(1, 2)
        ok &= al == d / p - Fr(d + 1, 2) == -1 - d / p - s + (d - 1) / p + (d + 1) / p                           # Lemma 7.3
        ok &= 1 - (d + 1) - d / p + 2 * d / p == -d / q                                                         # Step 2 of 7.2
print(f"(7) all exponent identities for d = 3..39: {ok}")
