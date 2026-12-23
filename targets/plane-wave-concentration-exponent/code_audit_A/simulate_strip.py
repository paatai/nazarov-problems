"""Simulation of the change of the law in Section 6 (evidence only).

(i) density of closed nodal curves of F + sqrt(b0) (g cos x_1 + g' sin x_1): the local limit of F' inside the strip, b0 = 2 C_0/pi.
(ii) disc of radius R: N(R) for F and for F' = F + B, B the sum of the wave packets of the text; exact relative entropy
     H = (1/2) sum (lam - log(1+lam)), lam = eigenvalues of the covariance of B on the Cameron-Martin space.
A closed nodal curve inside the domain corresponds to one component of {F != 0} that does not touch the boundary of the domain.
"""
import numpy as np, sys, time
from scipy import ndimage

def count(F, mask):
    n = 0
    for s in (F > 0, F < 0):
        lab, k = ndimage.label(s & mask); edge = mask & ~ndimage.binary_erosion(mask, border_value=0)
        n += k - len(np.setdiff1d(np.unique(lab[edge]), [0]))
    return n

class Wave:
    """F = Re sum_j z_j e^{i x.xi_j}, M equidistributed directions, E F(x)F(y) = J_0 up to exponentially small errors for |x-y| < M/1.3"""
    def __init__(self, xs, ys, M):
        t = (np.arange(M) + .5)*2*np.pi/M; self.M = M
        self.A = np.exp(1j*np.outer(ys, np.sin(t))).astype(np.complex64); self.B = np.exp(1j*np.outer(np.cos(t), xs)).astype(np.complex64)
    def sample(self, rng):
        z = (rng.standard_normal(self.M) + 1j*rng.standard_normal(self.M))/np.sqrt(self.M)
        return ((self.A*z.astype(np.complex64)[None])@self.B).real

if __name__ == '__main__':
    rng = np.random.default_rng(11); mode = sys.argv[1]
    if mode == 'local':
        L, h, n = 120., .3, 30; xs = np.arange(0, L, h); W = Wave(xs, xs, 360); mask = np.ones((len(xs), len(xs)), bool); ref = None
        fields = [W.sample(rng) for _ in range(n)]; gs = rng.standard_normal((n, 2))
        for b0 in (0, .5, 1, 2, 4, 8, 16, 32, 64):
            c = []
            for F, g in zip(fields, gs): c.append(count(F + np.sqrt(b0)*(g[0]*np.cos(xs) + g[1]*np.sin(xs))[None], mask)/L**2)
            m = np.mean(c); ref = ref or m
            print(f"b0={b0:5.1f} (C_0={b0*np.pi/2:6.1f}): density {m:.5f} +- {np.std(c)/np.sqrt(n):.5f}, ratio to b0=0: {m/ref:.3f}, ratio*C_0 = {m/ref*b0*np.pi/2:.2f}", flush=True)
    else:
        R, Wd, A = 360., 90., 2.5; h = .45; th0 = Wd/(A*R); xs = np.arange(-R, R + h, h); X2 = xs[None]**2 + xs[:, None]**2; mask = X2 < R*R
        W = Wave(xs, xs, 1100); nt = 801; t = np.linspace(-th0, th0, nt); dt = t[1] - t[0]
        chi = np.where(np.abs(t) < th0, np.exp(-1/np.maximum(1 - (t/th0)**2, 1e-9)), 0); chi /= np.sqrt((chi**2).sum()*dt/th0)
        ls = np.arange(-int(Wd*th0/np.pi), int(Wd*th0/np.pi) + 1); c = ls*np.pi/th0
        psi = 2*np.sqrt(np.pi)*th0**-.5*chi[None]*np.exp(-1j*np.outer(c, t))                      # packets x directions
        Pa = np.exp(1j*np.outer(xs, np.sin(t))).astype(np.complex64); Pb = np.exp(1j*np.outer(np.cos(t), xs)).astype(np.complex64)
        G = (psi@psi.conj().T)*dt/(2*np.pi)/2                                                     # <Re V, Re V'> etc.
        gram = np.block([[G.real, G.imag], [-G.imag, G.real]])
        base = [W.sample(rng) for _ in range(6)]; n0 = [count(F, mask) for F in base]; kap = np.mean(n0)/(np.pi*R*R)
        print(f"R={R} W={Wd} A={A} theta0={th0:.3f} theta0 W={th0*Wd:.1f} packets {len(ls)}; N(R)/(pi R^2) = {kap:.5f} (sample s.d. of N {np.std(n0):.0f})", flush=True)
        for C0 in (2., 6., 18.):
            mf = C0/th0; lam = np.linalg.eigvalsh(mf*gram); H = .5*(lam - np.log1p(np.maximum(lam, 0))).sum(); n1 = []
            for F in base:
                g = rng.standard_normal((2, len(ls))); b = np.sqrt(mf)*((g[0] - 1j*g[1])[None]@psi)[0]*dt/(2*np.pi)          # Re sum (g - i g') V = g Re V + g' Im V
                n1.append(count(F + ((Pa*b.astype(np.complex64)[None])@Pb).real, mask))
            dn = np.mean(n0) - np.mean(n1)
            print(f"C_0={C0:5.1f}: H = {H:.1f} = {H/R:.3f} R (bound C_0(2W/pi+AR/W) = {C0*(2*Wd/np.pi + A*R/Wd):.0f}); mean N = {np.mean(n1):.0f} against {np.mean(n0):.0f}: loss {dn:.0f} = {dn/(kap*4*Wd*R):.2f} * kappa*4WR = {dn/(np.pi*R*R):.5f} pi R^2; loss/(eta pi R^2), eta=H/R: {dn/(np.pi*R*R)/(H/R):.4f}", flush=True)
