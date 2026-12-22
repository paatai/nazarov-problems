"""d = 3. Test of the auditor's sharper decoupling estimate (Appendix of the audit):
Q(tau,T) = < (Y - Z(tau) Zhat(tau))^2 > <= C T^-2 (1+tau)^{3/2}, hence <= C T^{-1/2} for tau = T/4.
Q = <Y^2> - 2 <Y Z Zhat> + (E_0 exp(G A_{0,tau}))^2, everything from uhat_tau(k), u_tau = exp(tau(Delta+G v)) delta_0,
 uhat_tau(k) = e^{-tau k^2} + G int_0^tau e^{-(tau-s)k^2} (v u_s)^(k) ds."""
import numpy as np, sys
sys.path.insert(0, '.')
R = (3/(4*np.pi))**(1/3)
def v(r): s = r/R; return np.where(s < 2, 1-0.75*s+s**3/16, 0.0)
from scipy.linalg import solve_banded
g3 = 8.64168
class Rad:
    def __init__(s, L, n0=400, hmax=0.25):
        h = 2*R/n0; r = [0.0]
        while r[-1] < L:
            r.append(r[-1]+h)
            if r[-1] > 2*R+0.5: h = min(h*1.01, hmax)
        s.r = np.array(r); hh = np.diff(s.r); s.N = len(r)-2; h1, h2 = hh[:-1], hh[1:]
        s.lo = 2/(h1*(h1+h2)); s.up = 2/(h2*(h1+h2)); s.di = -2/(h1*h2); s.wt = (h1+h2)/2; s.x = s.r[1:-1]; s.V = v(s.x)
    def step(s, w, dt, G, th):
        d = s.di+G*s.V; rhs = w+(1-th)*dt*(d*w); rhs[1:] += (1-th)*dt*s.lo[1:]*w[:-1]; rhs[:-1] += (1-th)*dt*s.up[:-1]*w[1:]
        ab = np.zeros((3, s.N)); ab[1] = 1-th*dt*d; ab[0, 1:] = -th*dt*s.up[:-1]; ab[2, :-1] = -th*dt*s.lo[1:]
        return solve_banded((1, 1), ab, rhs)
t0 = 1e-3
def history(G, tmax):
    S = Rad(8*np.sqrt(2*tmax)+5); m = S.x < 2*R
    w = S.x*(4*np.pi*t0)**-1.5*np.exp(-S.x**2/(4*t0))*np.exp(G*t0); t = t0; k = 0; ts = [t]; F = [4*np.pi*S.wt[m]*S.V[m]*S.x[m]*w[m]]
    while t < tmax-1e-12:
        dt = min(min(2e-4+0.01*(t-t0), 0.01*t), tmax-t); w = S.step(w, dt, G, 1.0 if k < 4 else 0.5); t += dt; k += 1
        ts.append(t); F.append(4*np.pi*S.wt[m]*S.V[m]*S.x[m]*w[m])
    return np.array(ts), np.array(F), S.x[m]
def uhat(k, tau, G, H):      # weights F: sum F*f(x)/... ; (v u_s)^(k) = sum F * sin(kx)/(kx) * 1  (F already has r*w = r^2 u)
    ts, F, x = H; i = ts <= tau+1e-12; t = ts[i]; sinc = np.sinc(np.outer(k, x)/np.pi)
    Fk = F[i]@sinc.T                                   # time x k
    ker = np.exp(-np.clip(tau-t, 0, None)[:, None]*k[None]**2)
    I = np.trapezoid(ker*Fk, t, axis=0) + t0*np.exp(-tau*k**2)*Fk[0]   # [0,t0]: v u_s mass about v(0)=1
    return np.exp(-tau*k**2)+G*I
gx, gw = np.polynomial.legendre.leggauss(400)
for frac in (0.3, 0.8):
    G = frac*g3; H = history(G, 640.0)
    for T in (40., 160., 640., 2560.):
        out = []
        for tau in [t for t in (0.5, 2., 8., 32., 128.) if t < T/4]+[T/4]:
            kmax = 9/np.sqrt(T); k = (gx+1)/2*kmax; w = gw/2*kmax*4*np.pi*k**2/(2*np.pi)**3
            u1 = uhat(k, tau, G, H); u2 = uhat(k/2, tau, G, H); m0 = uhat(np.array([1e-9]), tau, G, H)[0]
            Y2 = np.sum(w*u1**2*np.exp(-(T-2*tau)*k**2))/(4*np.pi*T)**-1.5
            cr = np.sum(w*(u2*np.exp(-tau*k**2/4))**2*np.exp(-(T-2*tau)*k**2/2))/(2*np.pi*T)**-1.5
            Q = Y2-2*cr+m0**2; out.append((tau, Q, Q*T**2/(1+tau)**1.5))
        print(f"G/gamma_3={frac} T={T:.0f}: "+'  '.join(f"tau={a:g} Q={b:.3e} QT^2/(1+tau)^1.5={c:.3f}" for a, b, c in out)+f"  || Q(T/4) T^(1/2)={out[-1][1]*T**0.5:.4f}", flush=True)
