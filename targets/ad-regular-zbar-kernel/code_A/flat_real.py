"""min over nearly flat triangles (all angles of sides with a direction theta, height eps) of p/c^2 for
 the complex kernel K and for the real kernel k_{-3/4} = Re K / 4 (CMT normalisation p_{k_t})."""
import numpy as np
K = lambda w: np.conj(w) / w**2
k34 = lambda w: w.real**3 / abs(w)**4 - 0.75 * w.real / abs(w)**2
def perm_c(z1, z2, z3, k):
    return np.real(k(z1-z2)*np.conj(k(z1-z3)) + k(z2-z1)*np.conj(k(z2-z3)) + k(z3-z1)*np.conj(k(z3-z2)))
def perm_r(z1, z2, z3, k):
    return k(z1-z2)*k(z1-z3) + k(z2-z1)*k(z2-z3) + k(z3-z1)*k(z3-z2)
def curv2(z1, z2, z3):
    a, b, c = abs(z2-z3), abs(z1-z3), abs(z1-z2)
    area2 = abs(np.imag((z2-z1)*np.conj(z3-z1)))
    return (2*area2/(a*b*c))**2
out = []
for eps in [1e-2, 1e-3]:
    th = np.linspace(0, np.pi, 3601)[:, None]; s = np.linspace(0.05, 0.95, 91)[None, :]
    e = np.exp(1j*th)
    z1, z2, z3 = 0*e*s, e*1.0 + 0*s, e*(s + 1j*eps)
    c2 = curv2(z1, z2, z3)
    rc = perm_c(z1, z2, z3, K)/c2; rr = perm_r(z1, z2, z3, k34)/c2
    out.append("eps=%g: complex K: p_K/c^2 in [%.4f, %.4f];  real k_{-3/4}: p/c^2 in [%.4f, %.4f] (argmin direction %.1f deg)"
               % (eps, rc.min(), rc.max(), rr.min(), rr.max(), np.rad2deg(th[np.unravel_index(rr.argmin(), rr.shape)[0], 0])))
open('flat_real.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
