"""k_t-field of the uniform area measure on the ellipse x^2/a^2 + y^2/b^2 < 1 at interior points.
For a kernel k homogeneous of degree -1:  int_E k(z-w) dm2(w) = int_0^{2pi} k(-e^{i phi}) rho_z(phi) dphi,
rho_z(phi) = distance from z to the boundary in direction phi (exact reduction, polar coordinates at z).
k_t = Re(K)/4 + (t+3/4) Re(1/z).  Field is alpha*x inside (checked); reflectionless iff alpha = 0."""
import numpy as np
phi = (np.arange(200000) + 0.5) * 2 * np.pi / 200000
e = np.exp(1j * phi)
ReK = lambda w: np.real(np.conj(w) / w**2)
ReC = lambda w: np.real(1 / w)
def rho(z, a, b):
    A = (e.real / a)**2 + (e.imag / b)**2
    B = 2 * (z.real * e.real / a**2 + z.imag * e.imag / b**2)
    C = (z.real / a)**2 + (z.imag / b)**2 - 1
    return (-B + np.sqrt(B * B - 4 * A * C)) / (2 * A)
def field(z, a, b, k):
    return np.sum(k(-e) * rho(z, a, b)) * 2 * np.pi / len(phi)
out = []
for bb in [0.2, 0.5, 0.8, 1.0, 1.25, 2.0, 5.0]:
    a, b = 1.0, bb
    pts = [0.3 * a + 0.0j, 0.3 * a + 0.4j * b, -0.5 * a + 0.2j * b, 0.1 * a - 0.6j * b]
    aK = [field(z, a, b, ReK) / z.real for z in pts]
    aC = [field(z, a, b, ReC) / z.real for z in pts]
    alphaK, alphaC = np.mean(aK), np.mean(aC)
    lin = max(np.ptp(aK), np.ptp(aC))
    t_star = -0.75 - alphaK / (4 * alphaC)
    out.append("b/a=%.2f  alpha_ReK=%+.6f  alpha_ReC=%.6f (2pi b/(a+b)=%.6f)  linearity spread %.1e  ->  reflectionless for k_t at t=%.5f"
               % (bb, alphaK, alphaC, 2 * np.pi * b / (a + b), lin, t_star))
open('ellipse_template.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
