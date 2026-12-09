"""(a) brute-force check of the telescoping identity J^(L) = 3(Q_L - Q_{L-1}) = split-triple permutation sum;
(b) numerical check that the 60-degree three-line star is reflectionless (and the 2-line / unequal-weight stars are not)."""
import numpy as np
from itertools import product
from ss_energy import points, Q_value, KZ

out = []
# (a)
vs = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]); rho = 0.25
ifs = [(rho + 0j, v * (1 - rho), False) for v in vs]
L = 3
p, w = points(ifs, L, 0.0)
n = len(p); cell = np.repeat(np.arange(4), n // 4)
z1, z2, z3 = np.meshgrid(np.arange(n), np.arange(n), np.arange(n), indexing='ij')
mask = (z1 != z2) & (z1 != z3) & (z2 != z3) & ~((cell[z1] == cell[z2]) & (cell[z2] == cell[z3]))
a, b, c = p[z1[mask]], p[z2[mask]], p[z3[mask]]
pk = (np.real(KZ(a - b) * np.conj(KZ(a - c))) + np.real(KZ(b - a) * np.conj(KZ(b - c))) + np.real(KZ(c - a) * np.conj(KZ(c - b))))
Jbrute = np.sum(pk * w[z1[mask]] * w[z2[mask]] * w[z3[mask]])
pp, ww = points(ifs, L - 1, 0.0)
Jtel = 3 * (Q_value(p, w, KZ)[0] - Q_value(pp, ww, KZ)[0])
out.append("(a) four-corner, L=3: brute-force split-triple sum %.12f vs telescoping 3(Q_L-Q_{L-1}) %.12f" % (Jbrute, Jtel))


# (b) line integral of K(z - xi) over the line e^{i phi} R, symmetric truncation about the foot of the perpendicular
def line_field(z, phi, Rcut=1e6, n=400001):
    e = np.exp(1j * phi)
    foot = e * np.real(np.conj(e) * z)
    t = np.sinh(np.linspace(-np.arcsinh(Rcut), np.arcsinh(Rcut), n))
    xi = foot + e * t
    f = KZ(z - xi)
    dt = np.gradient(t)
    return np.sum(f * dt)


def star_field(z, phis, cs, own):
    return sum(c * line_field(z, ph) for k, (ph, c) in enumerate(zip(phis, cs)) if k != own)


z0 = 0.7
for name, phis, cs in [("3 lines at 0,60,120 deg, equal weights", [0, np.pi / 3, 2 * np.pi / 3], [1, 1, 1]),
                       ("3 lines at 0,60,120 deg, weights 1,1,2", [0, np.pi / 3, 2 * np.pi / 3], [1, 1, 2]),
                       ("2 lines at 0,60 deg", [0, np.pi / 3], [1, 1]),
                       ("3 lines at 0,50,120 deg", [0, np.deg2rad(50), 2 * np.pi / 3], [1, 1, 1])]:
    vals = []
    for j, ph in enumerate(phis):
        for s in (z0, -1.3):
            vals.append(star_field(s * np.exp(1j * ph), phis, cs, j))
    out.append("(b) %-40s max |T mu 1| on support (6 test points) = %.3e" % (name, max(abs(v) for v in vals)))
single = line_field(1j, 0.0)
out.append("(b) single line field at distance 1: %.6f%+.6fi (theory -pi e^{-3i pi/2} = -pi i)" % (single.real, single.imag))
open('checks.txt', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
