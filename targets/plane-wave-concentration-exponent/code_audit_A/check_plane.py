"""Own numerical checks of the steps that are new in the plane (evidence only).

1. Lemma 3.1: R * max_m avg_{D(R)} J_m^2 (the best constant C_1, uniform in k).
2. Prop. 3.4, Hessian at time 0: H = avg_x Pi_x^* A Pi_x, A = alpha_{|k|} on the modes |k| <= K.  H is diagonal in e^{i m t} with
   eigenvalues sum_k alpha_|k| mu_{m-k}, mu_m = avg J_m^2.  Compared with varpi^2/R + K^6 M^2/R^3, for random alpha and for trace 0.
3. Section 6, Step 2: Var B(x) for the wave packets with the parameters of the text (R = 10^4), inside, in the transition zone and outside.
"""
import numpy as np
from scipy.special import jv
rng = np.random.default_rng(1)

def mu(R, mmax):
    r = np.linspace(0, R, int(24*R) + 1); return np.array([2*np.trapezoid(jv(m, r)**2*r, r)/R**2 for m in range(mmax + 1)])

print('1. / 2.')
for R in (20, 60, 180):
    M_ = int(1.3*R) + 40; m1 = mu(R, M_); full = np.concatenate([m1[:0:-1], m1])
    print(f"R={R}: C_1 >= {R*m1.max():.4f}")
    for K in (3, 6, 12):
        worst0 = worst1 = 0
        for _ in range(300):
            al = rng.choice([-1., 1.], K + 1)*rng.random(K + 1)**rng.choice([.1, 1.]); sym = np.concatenate([al[:0:-1], al])
            hs = (np.convolve(full, sym)**2).sum(); tr = sym.sum(); worst1 = max(worst1, hs/(tr**2/R + K**6/R**3))
            al0 = sym - sym.mean(); hs0 = (np.convolve(full, al0)**2).sum(); worst0 = max(worst0, hs0*R**3/(K**6*np.abs(al0).max()**2))
        print(f"   K={K:2d}: max HS^2/(tr^2/R + K^6/R^3) = {worst1:.3f};  trace 0: max HS^2 R^3/(K^6 max|alpha|^2) = {worst0:.4f}")

print('3.')
chi = lambda s: np.where(np.abs(s) < 1, np.exp(-1/np.maximum(1 - s*s, 1e-12)), 0.)
s = np.linspace(-1, 1, 20001); nrm = np.sqrt(np.trapezoid(chi(s)**2, s))
R, W, A, C0 = 1e4, 3000., 10., 1.
th0 = W/(A*R); mf = C0/th0; q = A*A*R/W**2; b0 = 2*C0/np.pi
t = np.linspace(-th0, th0, 6001); dt = t[1] - t[0]; amp = 2*np.sqrt(np.pi)*th0**-.5*chi(t/th0)/nrm
ls = np.arange(-int(W*th0/np.pi), int(W*th0/np.pi) + 1); c = ls*np.pi/th0
print(f"R={R:.0f} W={W:.0f} A={A} theta0={th0:.4f} theta0*W={th0*W:.0f} q={q:.3f} packets {len(ls)}, relative entropy bound C_0(2W/pi + AR/W) = {C0*(2*W/np.pi + A*R/W):.0f} = {C0*(2*W/np.pi + A*R/W)/W:.3f} W")
def VarB(x1, x2):
    ph = np.exp(1j*(x1*np.cos(t) + x2*np.sin(t))); E = np.exp(-1j*np.outer(c, t))
    out = []
    for w in (np.ones_like(t), 1j*np.cos(t), 1j*np.sin(t), np.sin(t)**2): out.append(mf*(np.abs((E*(amp*ph*w)[None]).sum(1)*dt/(2*np.pi))**2).sum())
    v0 = ((E*(amp*ph)[None]).sum(1)*dt/(2*np.pi)); v1 = ((E*(amp*ph*1j*np.cos(t))[None]).sum(1)*dt/(2*np.pi)); return out + [mf*(v0*v1.conj()).sum().real]
for x1 in (0., .5*R, .95*R):
    for f in (0., .5, 1 - 4/A, 1 - 2/A, 1., 1 + 2/A, 1 + 4/A, 1.8):
        x2 = f*W
        if x1**2 + x2**2 > R*R: continue
        v = VarB(x1, x2); print(f"   x=({x1/R:.2f}R,{f:.2f}W): Var B/b0={v[0]/b0:.6f} Var d1B/b0={v[1]/b0:.6f} Var d2B/(b0 th0^2)={v[2]/b0/th0**2:.4f} E|d11B+B|^2/(b0 th0^4)={v[3]/b0/th0**4:.4f} Cov(B,d1B)={v[4]:.1e}")
