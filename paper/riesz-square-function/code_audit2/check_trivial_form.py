# Curated by Paata Ivanisvili
"""Section 1.8 of the paper: the last question has a trivial answer.
N_x(y,z) = 2(s-1) K(x-y).K(x-z) - B_x(y,z) is a sum of four kernels, each of which changes sign when x is
exchanged with y or with z.  So the kernel 2(s-1) K(x-y).K(x-z), whose form is 2(s-1)|K*mu(x)|^2 >= 0, arises from B_x
by adding kernels whose integrals over all triples vanish by antisymmetry.  It violates (2.2)."""
import numpy as np
rng = np.random.default_rng(1)
n = np.linalg.norm
K = lambda u, s: u / n(u) ** (s + 1)
def B(x, y, z, s):
    p, q, r = n(x - y), n(x - z), n(y - z)
    return ((r**(1-s) - q**(1-s)) / p**(s+1) + (r**(1-s) - p**(1-s)) / q**(s+1)
            + (s-1) * (K(y-x, s) @ K(y-z, s) + K(z-x, s) @ K(z-y, s)))
N1 = lambda x, y, z, s: -(n(y-z)**(1-s) - n(x-z)**(1-s)) / n(x-y)**(s+1) + (s-1) * (K(x-y, s) @ K(x-z, s) - K(y-x, s) @ K(y-z, s))
N2 = lambda x, y, z, s: N1(x, z, y, s)
m = [0, 0, 0]
for _ in range(300):
    d = rng.integers(2, 14); s = 1 + rng.random() * (d - 1); x, y, z = rng.normal(size=(3, d))
    t = 2 * (s-1) * K(x-y, s) @ K(x-z, s)
    c = abs(t) + abs(B(x, y, z, s)) + abs(N1(x, y, z, s)) + abs(N2(x, y, z, s))
    m[0] = max(m[0], abs(t - B(x, y, z, s) - N1(x, y, z, s) - N2(x, y, z, s)) / c)
    m[1] = max(m[1], abs(N1(x, y, z, s) + N1(y, x, z, s)) / c)
    m[2] = max(m[2], abs(N2(x, y, z, s) + N2(z, y, x, s)) / c)
print('2(s-1)K.K = B + N1 + N2; N1 odd under x<->y; N2 odd under x<->z: largest relative defects', m)
s, e = 6.0, np.eye(12)[0]
for h in (1e-1, 1e-2, 1e-3):
    p, q = h, 1.0
    print('p/q = %g: (pq)^s |2(s-1)K.K| = %.3f, (pq)^s |B| = %.5f' % (h, (p*q)**s * 2*(s-1)*K(-h*e, s) @ K(-e, s), (p*q)**s * abs(B(0*e, h*e, e, s))))
