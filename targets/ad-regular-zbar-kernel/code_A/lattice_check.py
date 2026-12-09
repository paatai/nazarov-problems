"""Triangular line lattice (three families of parallel lines at 0, 60, 120 degrees through the triangular lattice).
Field of one full line at z (not on it): -pi*exp(-3i*theta0), theta0 = direction of the normal from the line to z
(closed form, see checks.txt for the numerical check).  We verify T1(x) - T1(x') = 0 for random non-vertex points
x, x' on the network, summing over the finitely many lines that separate the two points (all others cancel)."""
import numpy as np
rng = np.random.default_rng(1)
dirs = np.exp(1j * np.deg2rad([0.0, 60.0, 120.0]))
def line_field_diff(x, xp, N=40):
    tot = 0j
    for d in dirs:
        n = 1j * d                                   # unit normal of this family
        hx, hxp = np.real(x * np.conj(n)), np.real(xp * np.conj(n))   # signed heights; lines at heights k*sqrt(3)/2
        h = np.sqrt(3) / 2
        for k in range(-N, N + 1):
            c = k * h
            fx = 0j if abs(hx - c) < 1e-12 else -np.pi * np.exp(-3j * np.angle(n * np.sign(hx - c)))
            fxp = 0j if abs(hxp - c) < 1e-12 else -np.pi * np.exp(-3j * np.angle(n * np.sign(hxp - c)))
            tot += fx - fxp
    return tot
def random_network_point():
    fam = rng.integers(3); d = dirs[fam]; n = 1j * d
    k = rng.integers(-5, 6); t = rng.uniform(-5, 5)
    return k * np.sqrt(3) / 2 * n + t * d
worst = 0.0
for _ in range(2000):
    x, xp = random_network_point(), random_network_point()
    worst = max(worst, abs(line_field_diff(x, xp)))
s = "triangular line lattice: max |T1(x)-T1(x')| over 2000 random pairs of network points = %.2e" % worst
# control: square lattice (two families at 90 degrees) is NOT reflectionless
dirs = np.exp(1j * np.deg2rad([0.0, 90.0]))
worst2 = 0.0
for _ in range(500):
    fam = rng.integers(2); d = dirs[fam]; n = 1j * d
    x = rng.integers(-5, 6) * np.sqrt(3) / 2 * n + rng.uniform(-5, 5) * d
    fam = rng.integers(2); d = dirs[fam]; n = 1j * d
    xp = rng.integers(-5, 6) * np.sqrt(3) / 2 * n + rng.uniform(-5, 5) * d
    worst2 = max(worst2, abs(line_field_diff(x, xp)))
s2 = "control, square line lattice: max |T1(x)-T1(x')| = %.3f (nonzero: not reflectionless)" % worst2
open('lattice_check.txt', 'w').write(s + '\n' + s2 + '\n'); print(s); print(s2)
