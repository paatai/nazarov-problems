# Curated by Paata Ivanisvili
"""(A) Lemma 3 in the plane: E = {0 < frac(|w|^2/eps) < f(w)} on random segments of the
unit disc and in area.  (B) Section 7.3: for psi = 0 in (E0) a slanted family is
sufficient although it contains no vertical needle over |v| < 1.
"""
import numpy as np

rng = np.random.default_rng(4)


def f(w):
    r = np.hypot(w[..., 0], w[..., 1])
    ang = np.arctan2(w[..., 1], w[..., 0])
    cut = np.clip((r - 0.55) / 0.1, 0, 1) * np.clip((1.0 - r) / 0.1, 0, 1)
    return cut * (0.5 + 0.4 * np.sin(3 * ang))


def disc(n):
    r, t = np.sqrt(rng.random(n)), rng.uniform(0, 2 * np.pi, n)
    return np.stack([r * np.cos(t), r * np.sin(t)], -1)


print("(A) sup over 300 random segments of |mes(E n J) - int_J f|, and |area difference|")
P, Q = disc(300), disc(300)
W = disc(2_000_000)
fW, r2 = f(W), (W**2).sum(1)
for eps in (1e-2, 1e-3, 1e-4):
    err = 0.0
    q = (np.arange(200_000) + 0.5) / 200_000
    for a, b in zip(P, Q):
        w = a + q[:, None] * (b - a)
        s = np.mod((w**2).sum(1) / eps, 1.0)
        v = f(w)
        err = max(err, abs(((s > 0) & (s < v)).mean() - v.mean()) * np.hypot(*(b - a)))
    s = np.mod(r2 / eps, 1.0)
    area = abs(((s > 0) & (s < fW)).mean() - fW.mean())
    print(f"    eps={eps:g}: segments {err:.5f} (= {err / np.sqrt(eps):.2f} sqrt(eps)),"
          f" area {area:.5f}", flush=True)

print("(B) psi = 0, D = [-1,1], a = 1, delta = 0.4, slanted family")
a, d, e = 1.0, 0.4, 0.2            # 2 e (a+1) = 0.8 < a
v = np.linspace(-1, 1, 2001)
tau = (np.arange(4000) + 0.5) / 4000
T, V = np.meshgrid(tau, v, indexing="ij")
sh = T - 1 + d
jac = 1 + sh * e * (-2 * V)
g = np.exp(a * sh) * jac
low, up = T < 1 - d, T > 1 - d
print("    max g below height 1-delta:", g[low].max(), " min g above:", g[up].min())
c = 1 / 2                           # density c e^t on [-1,1] x (-inf,0]
lam = c * a * np.exp(-d * a)        # density of lambda_m in (v,tau)
mu = c * a * np.exp(-a * (1 - T)) * jac
nu0 = np.where(up, mu - lam, 0.0)
wt = np.ones_like(v); wt[0] = wt[-1] = 0.5
cell = (v[1] - v[0]) / len(tau)
value = (nu0 * wt).sum() * cell + d * lam * 2
print(f"    value of the slanted decomposition {value:.6f},  1-phi(mu(C)) = {1 - np.exp(-d * a):.6f}")
print("    x_v, z_v for v=0:", (0 - (1 - d) * e, -a), (0 + d * e, 0.0), "(not vertical)")
