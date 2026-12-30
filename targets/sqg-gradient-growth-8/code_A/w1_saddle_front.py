# Curated by Paata Ivanisvili
# Test W1 (Theorem D, conditions (i),(ii)): velocity of  Theta = background (strain S at O) + front of height m on the wall x=0.
# (i) asks u_2 sgn(y) >= sigma S|y| for ALL 0<=x<=x1 and r0<=|y|<=rho. Computed: the smallest |y| for which this is true (sigma=1/2),
# against the prediction (2m/pi)log(x1/h)/S; and the same condition measured from the curve y=eta(x) (repair).
import numpy as np
from scipy import fft as sf
n = 4096; g = (np.arange(n)-n//2)*2*np.pi/n
k = np.fft.fftfreq(n, 1/n); kr = np.fft.rfftfreq(n, 1/n); K = np.sqrt(k[:, None]**2+kr[None]**2); K[0, 0] = 1
X, Y = g[:, None], g[None, :]
def vel(T):
    h = sf.rfft2(T, workers=2)/K; h[0, 0] = 0
    return sf.irfft2(-1j*kr[None]*h, s=(n, n), workers=2), sf.irfft2(1j*k[:, None]*h, s=(n, n), workers=2)
o = n//2; x1 = 0.2; i1 = o+int(round(x1/(g[1]-g[0])))
S = 1.0; bg = np.sqrt(2)*S*np.sin(X)*np.sin(Y)
for m, h in ((0.1, 0.004), (0.1, 0.008), (0.05, 0.004), (0.02, 0.004)):
    hy = h*(1+0.4*np.sin(Y+0.7))                                  # width depends on y (no symmetry in y)
    T = bg+m*(2/np.pi)*np.arctan(np.sin(X)/hy)*2/2
    u1, u2 = vel(T)
    c = u2[o+int(round(x1/2/(g[1]-g[0]))), o]                      # move with the saddle: subtract u_2 at (x1/2,0)
    w = u2[o:i1+1, :]-c
    ok = lambda j: (w[:, o+j].min() >= .5*S*g[o+j]) and ((-w[:, o-j]).min() >= .5*S*g[o+j])
    js = [j for j in range(1, 900) if not ok(j)]; ymin = g[o+max(js)+1] if js else 0.
    pred = 2*m/np.pi*np.log(x1/h)/S
    # curve eta: zero of u_2-c-u_1*eta_x, solved for the frozen field by the fixed point (S x eta)'-type ODE: integrate from x=0
    xs = g[o:i1+1]; E = w[:, o]; eta = -np.concatenate([[E[0]], np.cumsum(.5*(E[1:]+E[:-1])*np.diff(xs))/xs[1:]])/S
    ex = np.gradient(eta, xs)
    from scipy.interpolate import RectBivariateSpline
    J = slice(o-900, o+901); s2 = RectBivariateSpline(xs, g[J], w[:, J], kx=1, ky=3); s1 = RectBivariateSpline(xs, g[J], u1[o:i1+1, J], kx=1, ky=3)
    f = lambda s: s2.ev(xs, eta+s)-s1.ev(xs, eta+s)*ex
    f0 = f(0.0); r = [min(((f(s)-f0)/(S*s))[1:].min(), ((f0-f(-s))/(S*s))[1:].min()) for s in (0.003, 0.01, 0.03, 0.1, 0.3)]
    print("m=%.2f h=%.3f: (i) with sigma=1/2 holds only for |y| >= %.3f ; (m/pi)log(x1/h)/S = %.3f ; (2m/pi)log(x1/h)/S = %.3f | measured from the curve eta: min (difference)/(S s) for s=.003,.01,.03,.1,.3: %s ; Var(eta)=%.3f"
          % (m, h, ymin, pred/2, pred, " ".join("%.2f" % v for v in r), np.abs(np.diff(eta)).sum()))
