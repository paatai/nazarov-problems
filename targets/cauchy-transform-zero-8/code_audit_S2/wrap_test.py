# Curated by Paata Ivanisvili
# One-sided box on a circle in a stream (N054, constructor_2, 3.1 (5), (6); bundles in [1], 3.3).
# nu = del_{3i} + 0.1 del_0 - 1.1 del_{-3i} (atoms only, nu(C) = 0), small disc B_1 about 0, box Q_b on the top cap of c_1.
# All lines that start on the cap end on c_3 (one class if Q_b is the only box on c_1), but those from the right half run around B_1 on the right,
# those from the left half on the left: in the order of the class the exit point jumps from the right end of s^+ to the left end, past both vertical sides
# and the lower side, where no line leaves.  The exit SIDE never changes.
import numpy as np
xs = np.array([0, 3j, -3j]); ms = np.array([0.1, 1.0, -1.1]); r1, r3 = 0.03, 0.2
F = lambda z: (ms / (z[:, None] - xs)).sum(1)
be = np.deg2rad(np.array([60, 70, 80, 88, 89.9, 90.1, 92, 100, 110, 120])); z = r1 * np.exp(1j * be); s = np.zeros(len(z))
side = np.zeros(len(z)); done = np.zeros(len(z), bool); top = z.imag.copy()
for it in range(400000):
    if done.all(): break
    f = lambda q: 1 / F(q); h = 0.02 * np.minimum(np.abs(z), 1.0) * np.abs(F(z)); h = np.where(done, 0, h)
    k1 = f(z); k2 = f(z + h * k1 / 2); k3 = f(z + h * k2 / 2); k4 = f(z + h * k3); zn = z + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    c = (z.imag > 0) & (zn.imag <= 0); side = np.where(c, np.sign(zn.real), side); top = np.maximum(top, zn.imag); s += h; z = zn
    done |= np.abs(z + 3j) < r3
for i in range(len(be)):
    print('start angle %5.1f: passes the height of the atom on the %s, highest point %.4f i, ends on c_3 at angle %6.1f, length %.3f' % (np.rad2deg(be[i]), 'right' if side[i] > 0 else 'left ', top[i], np.rad2deg(np.angle(z[i] + 3j)), s[i]))
