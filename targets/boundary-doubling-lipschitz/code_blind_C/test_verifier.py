"""Tests of verify_gauge2.py: (1) u, v at box centres agree with the basis of design_gauge.py; (2) on random boxes,
the enclosure bound Fup dominates F at random interior points (catches sign or formula errors); (3) F < 2 on random
points of the closure of S for beta in [0.99, 1.15], evaluated with the independent basis code of design_gauge.py."""
import sys
import importlib.util
import numpy as np

COEF, ZT, LZ, K = "gauge_coeffs_ZT0.8_L8_K5_d0.015.txt", "0.8", "8", "5"
sys.argv = ["verify_gauge2.py", COEF, ZT, LZ, K, "0.99", "1.15", "1"]
exec(open("verify_gauge2.py").read().split("if __name__")[0])
sys.argv = ["design_gauge.py", ZT, LZ, K, "1.15", "0"]
spec = importlib.util.spec_from_file_location("dg", "design_gauge.py")
dg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dg)
cc = np.loadtxt(COEF)
rng = np.random.default_rng(1)

# (1) consistency
n = 20000
z = rng.uniform(ZMIN, ZT, n)
x = rng.uniform(0, np.pi, n)
W, Q = W_ders(z), Q_ders(x)
u1, v1 = (W[0] * Q[1]).sum(1), (W[1] * Q[0]).sum(1)
_, Bx, Bz = dg.basis(z, x)
u2, v2 = Bx @ cc, Bz @ cc
print("(1) max |u_verifier - u_design| =", np.abs(u1 - u2).max(), "  max |v_verifier - v_design| =", np.abs(v1 - v2).max())

# (2) soundness of the box bound on random boxes (any position, sizes from coarse to fine)
worst = np.inf
nbox = 4000
for scale in (1e-2, 3e-3, 1e-3):
    zc = rng.uniform(ZMIN + scale, ZT - scale, nbox)
    xc = rng.uniform(0, np.pi, nbox)
    bc = rng.uniform(0.99, 1.15, nbox)
    hz = rng.uniform(0.1, 1, nbox) * scale
    hx = rng.uniform(0.1, 1, nbox) * 2 * scale
    hb = rng.uniform(0.1, 1, nbox) * 5 * scale
    Fup, exc, Fm, _ = enclose(zc, hz, xc, hx, bc, hb)
    for _ in range(30):
        tz, tx, tb = (rng.uniform(-1, 1, nbox) for _ in range(3))
        zp, xp, bp = zc + tz * hz, xc + tx * hx, bc + tb * hb
        _, Bx, Bz = dg.basis(zp, xp)
        u, v = Bx @ cc, Bz @ cc
        r2 = 1 - zp ** 2
        Fp = (1 + bp ** 2 * r2) * (1 + u * u * (1 + bp ** 2) / r2 + r2 * v * v - 2 * bp * u + 2 * bp * zp * u * v)
        worst = min(worst, float((Fup - Fp).min()))
        # exclusion soundness: an excluded box contains no point of S
        inS = zp > np.sqrt(r2) * dg.psi(xp)
        assert not np.any(exc & inS), "exclusion test unsound"
print("(2) min over random boxes and points of (Fup - F) =", worst, " (must be >= 0)")

# (3) random points of the closure of S
m = 2_000_000
z = rng.uniform(ZMIN, ZT, m)
x = rng.uniform(0, np.pi, m)
keep = z >= np.sqrt(1 - z ** 2) * dg.psi(x)
z, x = z[keep], x[keep]
mx = 0.0
for b in np.linspace(0.99, 1.15, 5):
    mx = max(mx, float(dg.F_values(cc, z, x, b).max()))
print("(3) points in closure(S):", z.size, " max F over beta in {0.99,...,1.15} =", mx)
