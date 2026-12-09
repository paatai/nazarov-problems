"""Numerical sanity checks of conventions used in blind_reconstruction_B2.md (test IFS: see ifs_common.py).

 1. twist identity  K(S_w a - S_w b) = r_w^{-1} eps_w(K(a-b)) for random words, eps_w as in the statements file
    (multiplication by omega^{-3}, composed with conjugation for reflections).
 2. spiral cone identity (L3 / M3): for q in E and k >= 1,
       r_J^{-k} int_{E\\E_J} [K(q - S_J^{-k} y) - K(v_J - S_J^{-k} y)] dmu(y) = chi_J^{-k} [F_J(S_J^k q) - F_J(v_J)],
    chi_J = omega_J^{-3}; checked with a discretised mu (the identity is exact for any measure, so agreement is
    to rounding).
 3. commutator S_J S_J' S_J^{-1} S_J'^{-1} = translation by (1-a)(1-a')(v-v') (a, a' complex multipliers),
    and S_J^n T S_J^{-n} = translation by a^n tau.
"""
import numpy as np
from ifs_common import word_map, eps, fixed_point, discretise, maps_fin, maps_irr

rng = np.random.default_rng(1)
K = lambda z: np.conj(z) / z ** 2

# 1. twist identity
worst = 0.0
for _ in range(200):
    w = tuple(rng.integers(0, 3, size=rng.integers(1, 7)))
    m = word_map(maps_fin, w)
    a, c = rng.normal(size=2) + 1j * rng.normal(size=2)
    lhs = K(m(a) - m(c))
    rhs = eps(m, K(a - c)) / m.r
    worst = max(worst, abs(lhs - rhs) / abs(rhs))
print(f"1. twist identity, 200 random words (finite dihedral IFS): max rel. error {worst:.2e}")

# 2. spiral cone identity
for name, maps, J in [("finite IFS, J = 22 (L_J = rotation by pi, chi_J = -1)", maps_fin, (2, 2)),
                      ("finite IFS, J = 11 (reflection^2 = id, chi_J = 1)", maps_fin, (1, 1)),
                      ("irrational IFS, J = 00 (rotation by 2 rad)", maps_irr, (0, 0))]:
    SJ = word_map(maps, J)
    assert not SJ.refl
    vJ = fixed_point(SJ)
    a = SJ.r * SJ.omega
    SJinv = lambda z, k: vJ + (z - vJ) / a ** k
    SJpow = lambda z, k: vJ + a ** k * (z - vJ)
    chi = SJ.omega ** (-3)
    pts, wts, words = discretise(maps, 7, fixed_point(maps[0]))
    outside = np.array([w[:len(J)] != J for w in words])
    y, wy = pts[outside], wts[outside]
    FJ = lambda q: np.sum(wy * K(q - y))
    q = pts[rng.integers(len(pts))]
    worst = 0.0
    for k in range(1, 8):
        lhs = SJ.r ** (-k) * np.sum(wy * (K(q - SJinv(y, k)) - K(vJ - SJinv(y, k))))
        rhs = chi ** (-k) * (FJ(SJpow(q, k)) - FJ(vJ))
        worst = max(worst, abs(lhs - rhs) / max(abs(rhs), 1e-300))
    print(f"2. cone identity [{name}]: chi_J = {complex(np.round(chi, 12))}, max rel. error over k<=7: {worst:.2e}")

# 3. commutator
for _ in range(5):
    v, vp = rng.normal(size=2) + 1j * rng.normal(size=2)
    a, ap = (0.3 * np.exp(1j * rng.uniform(0, 2 * np.pi)), 0.4 * np.exp(1j * rng.uniform(0, 2 * np.pi)))
    S = lambda z: v + a * (z - v)
    Si = lambda z: v + (z - v) / a
    Sp = lambda z: vp + ap * (z - vp)
    Spi = lambda z: vp + (z - vp) / ap
    T = lambda z: S(Sp(Si(Spi(z))))
    tau = (1 - a) * (1 - ap) * (v - vp)
    zs = rng.normal(size=4) + 1j * rng.normal(size=4)
    err1 = np.max(np.abs(T(zs) - zs - tau))
    n = 3
    conj_n = lambda z: v + a ** n * (T(v + (z - v) / a ** n) - v)
    err2 = np.max(np.abs(conj_n(zs) - zs - a ** n * tau))
    print(f"3. commutator: |T z - z - tau| = {err1:.1e}, |S^3 T S^-3 z - z - a^3 tau| = {err2:.1e}")
