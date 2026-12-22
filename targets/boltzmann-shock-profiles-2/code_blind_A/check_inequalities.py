# Curated by Paata Ivanisvili
# Numerical checks (evidence only) of the pointwise inequalities used in blind_reconstruction_A.md.
# Units a = P = j = 1; by scaling the level N is 1 in (B), (C), (D).
import numpy as np

rng = np.random.default_rng(11)
gx, gw = np.polynomial.legendre.leggauss(400)  # nodes on [-1,1], weights sum to 2


def random_pairs(m, lo=-4.0, hi=4.0):
    z = 10 ** rng.uniform(lo, hi, m)
    ratio = np.where(rng.random(m) < 0.5, rng.random(m), 10 ** rng.uniform(-6, 0, m))
    zs = z * ratio
    cosang = rng.uniform(-1, 1, m)
    dot = np.sqrt(z * zs) * cosang
    A = (z + zs) / 2
    B = 0.5 * np.sqrt(np.maximum(z + zs + 2 * dot, 0) * np.maximum(z + zs - 2 * dot, 0))
    return z, zs, A, B


print("(A) 3.1: min over pairs of [mean(Psi'+Psi'_*) - (8/7)Psi(S)]/Psi(S), Psi truncated at N (must be >= 0)")
for N in (1.0, 30.0):
    psi = lambda y: np.where(y <= N, y**0.75, N**0.25 * np.sqrt(y))
    z, zs, A, B = random_pairs(20000)
    mean = (gw * psi(np.maximum(A[:, None] + B[:, None] * gx, 0))).sum(1)
    print(f"    N={N:5.1f}: {((mean - 8 / 7 * psi(z + zs)) / psi(z + zs)).min():+.2e}")

print("(B) (3.2): min of J - [Lam/3 - 4 z z_*/(1+z)] relative to Lam + 4 z z_*/(1+z) (must be >= 0)")
z, zs, A, B = random_pairs(2_000_000)
theta = lambda y: y / (1 + y)
b = np.maximum(B, 1e-300)
small = B < 1e-3 * (1 + A)
meanlog = np.where(small, 2 * theta(A), 2 - np.log1p(2 * B / (1 + A - B)) / b)
J = meanlog - theta(z) - theta(zs)
Lam = z**2 / (1 + z) ** 2
err = 4 * z * zs / (1 + z)
ok = ~small | True
print(f"    min {((J - Lam / 3 + err) / (Lam + err))[ok].min():+.3e}")
near = zs <= np.minimum(z, 1) / 100
print(f"    min of J/Lam for z_* <= min(z,1)/100: {(J / Lam)[near].min():.4f}  (claimed >= 1/6 = 0.1667)")

print("(C) (3.5): max relative error of chi - (2/z^2) int_0^z y chi = z^{3/2}/(1+z); chi and z|chi'| over z^{3/2}/(1+z)")
chi = lambda y: y**1.5 / (1 + y) + 4 * (np.sqrt(y) - np.arctan(np.sqrt(y)))
zz = 10 ** np.linspace(-4, 6, 60)
t = (gx + 1) / 2
integral = np.array([(gw / 2 * (y * t**2) * chi(y * t**2) * 2 * t * y).sum() for y in zz])
h = zz**1.5 / (1 + zz)
print(f"    {np.abs((chi(zz) - 2 / zz**2 * integral) / h - 1).max():.1e}")
d = 1e-5
print(f"    max chi/h {np.max(chi(zz) / h):.3f},  max z|chi'|/h {np.max(np.abs(chi(zz * (1 + d)) - chi(zz * (1 - d))) / (2 * d) / h):.3f}")

print("(D) (3.6): |w|E[psi'+psi'_*-psi-psi_*] + xi phi(z), psi = xi chi(|v|^2):")
nx, nphi = 60, 64
ux, uw = np.polynomial.legendre.leggauss(nx)
ph = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
sig = np.stack([np.repeat(ux, nphi), np.repeat(np.sqrt(1 - ux**2), nphi) * np.tile(np.cos(ph), nx),
                np.repeat(np.sqrt(1 - ux**2), nphi) * np.tile(np.sin(ph), nx)], axis=1)
sw = np.repeat(uw / 2, nphi) / nphi


def psi_v(v):
    return v[..., 0] * chi((v**2).sum(-1))


worst0, worst = 0.0, 0.0
for _ in range(6000):
    v = rng.normal(size=3)
    v *= 10 ** rng.uniform(-2, 3) / np.linalg.norm(v)
    vs = rng.normal(size=3)
    vs *= np.linalg.norm(v) * (rng.random() if rng.random() < 0.5 else 10 ** rng.uniform(-5, 0)) / np.linalg.norm(vs)
    for k, u in enumerate((0 * vs, vs)):
        w = np.linalg.norm(v - u)
        c = (v + u) / 2
        mean = (sw * (psi_v(c + w / 2 * sig) + psi_v(c - w / 2 * sig))).sum() - psi_v(v) - psi_v(u)
        zv = v @ v
        phi = zv**2 / (1 + zv)
        res = w * mean + v[0] * phi / 1.0
        if k == 0:
            worst0 = max(worst0, abs(res) / (np.sqrt(zv) * phi))
        else:
            worst = max(worst, abs(res) / (np.linalg.norm(u) * phi))
print(f"    v_*=0: max |sum|/(|v| phi) = {worst0:.1e} (must be 0);  general: max |R|/(|v_*| phi) = {worst:.2f} (bounded)")

print("(E) sharp Povzner: max of mean(|v'|^2k+|v'_*|^2k)(k+1)/(2 S^k) (must be <= 1)")
z, zs, A, B = random_pairs(20000)
for k in (2, 3, 5, 10, 20):
    mean = (gw * ((A[:, None] + B[:, None] * gx) / (z + zs)[:, None]) ** k).sum(1)
    print(f"    k={k:2d}: {(mean * (k + 1) / 2).max():.6f}", end="")
print()

print("(F) 5.2 for random axisymmetric discrete densities, scaled to j = P = 1")
worst_id, worst_in, worst_nu, cmin, count = 0.0, 9.0, 9.0, 9.0, 0
for _ in range(20000):
    n = rng.integers(2, 6)
    xi = rng.normal(size=n) * 10 ** rng.uniform(-1, 1, n) + rng.uniform(0, 3)
    perp = np.abs(rng.normal(size=n)) * 10 ** rng.uniform(-3, 1, n)
    m = rng.random(n) * 10 ** rng.uniform(-3, 0, n)
    j0, P0 = (m * xi).sum(), (m * xi**2).sum()
    if j0 <= 0:
        continue
    a = P0 / j0
    xi, perp, m = xi / a, perp / a, m * a / j0
    rho = m.sum()
    E = (m * xi * (xi**2 + perp**2)).sum()
    u = 1 / rho
    V1 = xi - u
    V = np.sqrt(V1**2 + perp**2)
    q = lambda p: (m * V**p).sum()
    ident = u**2 + u * q(2) + 2 * u * (m * V1**2).sum() + (m * V1 * V**2).sum()
    worst_id = max(worst_id, abs(ident - E) / (1 + abs(E) + q(3)))
    if E > 1:
        count += 1
        worst_in = min(worst_in, (q(2) + q(3)) / (E - 1))
        phi = 2 * np.pi * (np.arange(32) + 0.5) / 32
        for _ in range(3):
            pt = np.array([u + rng.normal() * 0.3, rng.normal() * 0.3])
            dist = np.sqrt((pt[0] - xi[:, None]) ** 2 + (pt[1] - perp[:, None] * np.cos(phi)) ** 2 + (perp[:, None] * np.sin(phi)) ** 2)
            worst_nu = min(worst_nu, (m * dist.mean(1)).sum() / (q(1) / 2))
print(f"    identity for E: max rel. error {worst_id:.1e};  {count} densities with E>1: min (q2+q3)/(E-1) = {worst_in:.3f} (>=1), min nu/(q1/2) = {worst_nu:.3f} (>=1)")

print("(G) ranges over all Mach numbers (th = T_-/u_-^2 in (0,3/5)), units a=P=j=1")
th = np.linspace(1e-6, 0.6 - 1e-6, 2001)
um = 1 / (1 + th)
up = 1.25 - um
Em, Ep = um**2 + 5 * um * (1 - um), up**2 + 5 * up * (1 - up)
print(f"    E in ({Em.min():.4f},{Em.max():.4f}), max|E_- - E_+| {np.abs(Em-Ep).max():.1e}, u_- in ({um.min():.4f},{um.max():.4f}), u_+ in ({up.min():.4f},{up.max():.4f}), max T {max((um*(1-um)).max(), (up*(1-up)).max()):.4f}")
