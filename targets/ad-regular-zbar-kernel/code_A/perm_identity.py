"""Check p_K(z1,z2,z3) = sum_vertices Re[K(zi-zj) conj K(zi-zk)] for K(z)=conj(z)/z^2
against (|u1+u2+u3|^2-2)/(2R^2) = -(c^2/2)(1+8cosA cosB cosC), and the Cauchy identity p=c^2/2."""
import numpy as np

rng = np.random.default_rng(1)
K = lambda w: np.conj(w) / w**2
C = lambda w: 1.0 / w


def perm(k, z1, z2, z3):
    return (np.real(k(z1 - z2) * np.conj(k(z1 - z3))) + np.real(k(z2 - z1) * np.conj(k(z2 - z3)))
            + np.real(k(z3 - z1) * np.conj(k(z3 - z2))))


def circ(z1, z2, z3):
    # circumcentre
    a, b = z2 - z1, z3 - z1
    d = 2 * (a.real * b.imag - a.imag * b.real)
    ux = (b.imag * abs(a)**2 - a.imag * abs(b)**2) / d
    uy = (a.real * abs(b)**2 - b.real * abs(a)**2) / d
    return z1 + ux + 1j * uy


n = 200000
z = rng.normal(size=(3, n)) + 1j * rng.normal(size=(3, n))
z1, z2, z3 = z
O = circ(z1, z2, z3)
R = abs(z1 - O)
u = (z1 - O) / R + (z2 - O) / R + (z3 - O) / R
pK = perm(K, z1, z2, z3)
f1 = (abs(u)**2 - 2) / (2 * R**2)
A = np.angle((z2 - z1) / (z3 - z1)); B = np.angle((z3 - z2) / (z1 - z2)); Cc = np.angle((z1 - z3) / (z2 - z3))
c2 = 1 / R**2
f2 = -(c2 / 2) * (1 + 8 * np.cos(A) * np.cos(B) * np.cos(Cc))
pC = perm(C, z1, z2, z3)
out = []
out.append("max rel err p_K vs (|u|^2-2)/(2R^2): %.3e" % np.max(abs(pK - f1) / (c2)))
out.append("max rel err p_K vs -(c^2/2)(1+8cosAcosBcosC): %.3e" % np.max(abs(pK - f2) / (c2)))
out.append("max rel err p_Cauchy vs c^2/2: %.3e" % np.max(abs(pC - c2 / 2) / c2))
r = pK / c2
out.append("range of p_K/c^2 over random triangles: [%.6f, %.6f] (theory [-1, 3.5])" % (r.min(), r.max()))
# equilateral and nearly flat
w = np.exp(2j * np.pi * np.arange(3) / 3)
out.append("equilateral p_K/c^2 = %.6f" % (perm(K, *w) * abs(w[0])**2))
eps = 1e-3
zf = np.array([0, 1, 2 + 1j * eps])
Of = circ(*zf); Rf = abs(zf[0] - Of)
out.append("nearly flat p_K/(c^2/2) = %.6f (theory -> 7)" % (perm(K, *zf) / (0.5 / Rf**2)))
# real kernel k_{-3/4}: rotation average of p_{Re(e^{i b}K)} equals (1/2) p_K
kr = lambda b: (lambda w: np.real(np.exp(1j * b) * K(w)))
zz = z[:, :10]
avg = np.mean([perm(kr(b), *zz) for b in np.linspace(0, 2 * np.pi, 64, endpoint=False)], axis=0)
out.append("max |avg_beta p_{Re e^{ib}K} - p_K/2| / c^2 = %.3e" % np.max(abs(avg - perm(K, *zz) / 2) * (1 / (1 / R[:10]**2))))
k34 = lambda w: (w.real**3 / abs(w)**4 - 0.75 * w.real / abs(w)**2)
out.append("max |Re K - 4 k_{-3/4}| = %.3e" % np.max(abs(np.real(K(z1)) - 4 * k34(z1))))
open(__file__.replace('.py', '.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
