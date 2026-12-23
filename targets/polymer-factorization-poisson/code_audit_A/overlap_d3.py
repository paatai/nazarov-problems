"""d = 3. (1) gamma_3 (edge of the L^2 region) for v(z) = |U(0) cap U(z)|, unit-volume balls, generator Delta.
(2) Test of Lemma 5: D(tau,T) = E^br_T[ exp(G A_{0,T}) - exp(G(A_{0,tau}+A_{T-tau,T})) ], expected <= C tau^{-1/2}.
(3) Test of Lemma 4: E_0[ exp(G A_inf) - exp(G A_{0,tau}) ] <= C tau^{-1/2}.
Radial reduction w = r u, w_t = w_rr + G v w, w(0) = 0, Crank-Nicolson (Rannacher start)."""
import numpy as np
from scipy.linalg import solve_banded
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
R = (3/(4*np.pi))**(1/3)
def v(r): s = r/R; return np.where(s < 2, 1-0.75*s+s**3/16, 0.0)
def dw(g): 
    s = solve_ivp(lambda r, y: [y[1], -g*v(r)*y[0]], [0, 2*R], [0, 1], rtol=1e-11, atol=1e-12); return s.y[1, -1]
g3 = brentq(dw, 0.5, 20); print('gamma_3 =', round(g3, 5), ' check int v =', round(4*np.pi*np.trapezoid(v(np.linspace(0, 2*R, 20001))*np.linspace(0, 2*R, 20001)**2, np.linspace(0, 2*R, 20001)), 5))
class Rad:
    def __init__(s, L, n0=400, hmax=0.25):
        h = 2*R/n0; r = [0.0]; 
        while r[-1] < L:
            r.append(r[-1]+h)
            if r[-1] > 2*R+0.5: h = min(h*1.01, hmax)
        s.r = np.array(r); s.h = np.diff(s.r); s.N = len(r)-2; h1, h2 = s.h[:-1], s.h[1:]
        s.lo = 2/(h1*(h1+h2)); s.up = 2/(h2*(h1+h2)); s.di = -2/(h1*h2); s.wt = (h1+h2)/2; s.x = s.r[1:-1]; s.V = v(s.x)
    def step(s, w, dt, G, th):
        d = s.di+G*s.V
        rhs = w+(1-th)*dt*(d*w); rhs[1:] += (1-th)*dt*s.lo[1:]*w[:-1]; rhs[:-1] += (1-th)*dt*s.up[:-1]*w[1:]
        ab = np.zeros((3, s.N)); ab[1] = 1-th*dt*d; ab[0, 1:] = -th*dt*s.up[:-1]; ab[2, :-1] = -th*dt*s.lo[1:]
        return solve_banded((1, 1), ab, rhs)
    def run(s, w, t0, t1, G, marks=()):
        out = {}; t = t0; k = 0; marks = sorted(marks)
        while t < t1-1e-12:
            dt = min(max(2e-4, 0.01*(t-t0)+2e-4), 0.02*max(t, 1e-2)); nxt = min([m for m in marks if m > t+1e-12]+[t1]); dt = min(dt, nxt-t)
            w = s.step(w, dt, G, 1.0 if k < 4 else 0.5); t += dt; k += 1
            for m in marks:
                if abs(t-m) < 1e-10: out[m] = w.copy()
        out[t1] = w; return out
    def n2(s, w): return 4*np.pi*np.sum(s.wt*w*w)
t0 = 1e-3
for frac in (0.3, 0.8):
    G = frac*g3
    for T in (40.0, 160.0, 640.0):
        S = Rad(9*np.sqrt(T)+5); w0 = S.x*(4*np.pi*t0)**-1.5*np.exp(-S.x**2/(4*t0))*np.exp(G*t0)
        taus = [t for t in (0.5, 1, 2, 4, 8, 16, 32, 64, 160) if t <= T/4]
        F = S.run(w0, t0, T/2, G, taus); q = (4*np.pi*T)**-1.5; full = S.n2(F[T/2])/q
        res = []
        for ta in taus:
            g = S.run(F[ta], ta, T/2, 0.0)[T/2] if ta < T/2 else F[ta]; part = S.n2(g)/q
            res.append((ta, (full-part)*ta**0.5))
        print(f"G/gamma_3={frac} T={T:.0f} E^br exp(GA)={full:.4f}  D(tau,T)*tau^(1/2):", '  '.join(f"{a:g}:{b:.4f}" for a, b in res), flush=True)
    # Lemma 4: total mass m(t)=E_0 exp(G A_{0,t}) = int u ; limit = 1/w'(2R)-type value
    y = solve_ivp(lambda r, y: [y[1], -G*v(r)*y[0]], [0, 2*R], [0, 1], rtol=1e-11, atol=1e-12).y[1, -1]; lim = 1/y
    S = Rad(9*np.sqrt(320.)+5); w0 = S.x*(4*np.pi*t0)**-1.5*np.exp(-S.x**2/(4*t0))*np.exp(G*t0)
    M = S.run(w0, t0, 320.0, G, [1, 4, 16, 64]); print(f"G/gamma_3={frac} E_0 exp(GA_inf)={lim:.4f}  (E exp(GA_inf)-E exp(GA_tau))*tau^(1/2):", '  '.join(f"{a:g}:{(lim-4*np.pi*np.sum(S.wt*S.x*M[a]))*a**0.5:.4f}" for a in [1, 4, 16, 64]))
