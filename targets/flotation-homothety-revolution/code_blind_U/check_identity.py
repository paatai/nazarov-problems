# Curated by Paata Ivanisvili
"""Sanity checks for blind_reconstruction_U.md (evidence only, not part of the proof).

Test body in R^3 (unconditional, not an ellipsoid, not of revolution):
    G(x) = |x1|^3 + 1.7|x2|^2.5 + 0.8 x3^2 + 0.6 x1^2 x3^2 + 0.5 |x2|^3 <= 1   (convexity is tested below on random chords)

(a) folded divergence identity behind (2.1), valid for every unconditional K, every level t and i != j:
      u_j * int_{K, <y,u> >= t} y_i dy = int_{dK, y_i,y_j>0} N(y,u) y_i nu_j dS
    with N from (2.2).  The right side is computed on the graph y_j = G_j(y_i,w), where nu_j dS = dy_i dw.
(b) kernel: the closed form (2.2) against the alternating sum of four positive parts.
(c) limit in (1.3): x_k(u)/u_k as u_k -> 0 against (1/(delta |u0|)) int_{K cap H(u0)} y_k^2 dS.
(d) ball in R^3: 1 is an eigenfunction of the operator with the eigenvalue lambda*delta.
"""
import numpy as np

rng = np.random.default_rng(7)


def Gf(x1, x2, x3):
    a, b, c = np.abs(x1), np.abs(x2), np.abs(x3)
    return a**3 + 1.7 * b**2.5 + 0.8 * c**2 + 0.6 * a**2 * c**2 + 0.5 * b**3


def ball(x1, x2, x3):
    return x1**2 + x2**2 + x3**2


def exit_coord(F, k, others, hi=2.0, it=36):
    """largest s with F(.., x_k = s, ..) <= 1 (0 if the point with x_k = 0 is outside)"""
    lo = np.zeros_like(others[0])
    up = np.full_like(others[0], hi)

    def ev(s):
        p = list(others)
        p.insert(k, s)
        return F(*p)

    inside = ev(np.zeros_like(lo)) <= 1
    for _ in range(it):
        mid = 0.5 * (lo + up)
        ok = ev(mid) <= 1
        lo = np.where(ok, mid, lo)
        up = np.where(ok, up, mid)
    return np.where(inside, lo, 0.0), inside


def N_kernel(al, be, s):
    return np.minimum(np.minimum(2 * al, 2 * be), np.maximum(al + be - np.abs(s), 0))


def pos(a):
    return np.maximum(a, 0)


def lhs(F, i, j, u, t, m=360, R=1.3):
    """u_j * int_{K cap {<y,u> >= t}} y_i dy by (1.5): integrate over the two coordinates different from i"""
    g = (np.arange(m) + 0.5) / m * 2 * R - R
    P, Q = np.meshgrid(g, g, indexing="ij")
    ell, _ = exit_coord(F, i, [P, Q])
    rest = [k for k in range(3) if k != i]
    c = (t - P * u[rest[0]] - Q * u[rest[1]]) / u[i]
    return u[j] * 0.5 * np.sum(pos(ell**2 - c**2)) * (2 * R / m) ** 2


def rhs(F, i, j, u, t, m=360, R=1.3):
    """int N y_i nu_j dS over dK cap {y_i,y_j>0} as a graph over (y_i, w)"""
    k = 3 - i - j
    gi = (np.arange(m) + 0.5) / m * R
    gw = (np.arange(2 * m) + 0.5) / (2 * m) * 2 * R - R
    Yi, W = np.meshgrid(gi, gw, indexing="ij")
    rest = [r for r in range(3) if r != j]
    vals = {i: Yi, k: W}
    Yj, ins = exit_coord(F, j, [vals[r] for r in rest])
    s = W * u[k] - t
    integrand = N_kernel(Yi * u[i], Yj * u[j], s) * Yi * ins
    return np.sum(integrand) * (R / m) * (2 * R / (2 * m))


print("convexity test of the body on random chords:", end=" ")
A = rng.uniform(-1.2, 1.2, (3, 400000))
B = rng.uniform(-1.2, 1.2, (3, 400000))
ok = (Gf(*A) <= 1) & (Gf(*B) <= 1)
print("violations:", int(np.sum(Gf(*((A + B) / 2)[:, ok]) > 1 + 1e-12)), "of", int(ok.sum()))

print("(b) kernel, max deviation:", end=" ")
al, be = rng.uniform(0, 1, (2, 100000))
s = rng.uniform(-2.5, 2.5, 100000)
alt = pos(al + be + s) - pos(al - be + s) - pos(-al + be + s) + pos(-al - be + s)
print(np.max(np.abs(alt - N_kernel(al, be, s))))

print("(a) identity for the test body: i, j, t, left, right, relative difference")
for (i, j) in [(0, 1), (1, 0), (0, 2), (2, 1)]:
    for t in (0.0, 0.25, 0.5, -0.2):
        u = np.abs(rng.normal(size=3)) + 0.05
        u /= np.linalg.norm(u)
        L, Rr = lhs(Gf, i, j, u, t), rhs(Gf, i, j, u, t)
        print(f"   {i+1}{j+1}  t={t:5.2f}  u=({u[0]:.3f},{u[1]:.3f},{u[2]:.3f})  {L:.7f}  {Rr:.7f}  {abs(L-Rr)/abs(L):.1e}")

print("(c) limit of x_1(u)/u_1 * delta as u_1 -> 0, level t fixed = 0.3, u' = (0.6, 0.8)")
m, R = 4000, 1.3
g = (np.arange(m) + 0.5) / m * 2 * R - R
d0 = np.array([0.6, 0.8])
p = 0.3 * d0[0] - g * d0[1]
q = 0.3 * d0[1] + g * d0[0]
ell, _ = exit_coord(Gf, 0, [p, q])
lim = np.sum(2 * ell**3 / 3) * 2 * R / m
for eps in (0.2, 0.1, 0.05, 0.02):
    val = lhs(Gf, 0, 1, np.array([eps, 0.6, 0.8]), 0.3, m=900) / 0.6 / eps
    print(f"   u_1={eps:5.2f}: {val:.6f}   limit {lim:.6f}")

print("(d) unit ball in R^3: int N nu_i nu_j dS / (u_i u_j) against int_{C(u)} <y,u> dy = pi(1-t^2)^2/4")
for t in (0.0, 0.3, 0.6):
    for _ in range(2):
        u = np.abs(rng.normal(size=3)) + 0.05
        u /= np.linalg.norm(u)
        v = rhs(ball, 0, 1, u, t) / (u[0] * u[1])
        print(f"   t={t:.1f}  {v:.6f}  {np.pi*(1-t*t)**2/4:.6f}")
