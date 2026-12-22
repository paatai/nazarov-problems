"""Curated by Paata Ivanisvili
Statement 2.1 for bodies of revolution in R^n that are not smooth (evidence only): D(IK)/D(K) and <G>/E(a), G = log(h_K/rho_K).
The meridian is given by log rho as a function of the angle from the axis; suprema on a fine grid (vectorized, window for the maximizer).
Each body is first put into the position with <rho^{n+2} P_2> = 0 (isotropic), so that nothing hides in the second harmonics."""
import numpy as np
from scipy.optimize import brentq
M = 6001; S = np.linspace(0, np.pi, M); H = S[1]-S[0]; CS = np.cos(S)
def mean(f, n): w = np.sin(S)**(n-2); return (w@f)/w.sum()
def logh(r, width):
    k = int(width/H)+1; ext = np.r_[r[k:0:-1], r, r[-2:-k-2:-1]]; best = np.full(M, -np.inf)
    for j in range(-k, k+1): np.maximum(best, ext[k+j:k+j+M]+np.log(np.cos(j*H)), out=best)
    # parabola through the best three points is not used: the error of the grid is at most H^2/8
    return best
def stretch(r, t):
    """log rho of diag(1,...,1,t)K on the grid (axis = last coordinate)."""
    # x = rho(cos s e + sin s f) -> angle s' with tan s' = tan(s)/t;  s = angle in K for the new angle s'
    s_old = np.arctan2(t*np.sin(S), np.cos(S)); base = np.interp(s_old, S, r)
    return base-0.5*np.log(np.sin(S)**2+(np.cos(S)/t)**2)-0.0 if False else base+np.log(1/np.sqrt(np.sin(S)**2+(np.cos(S)/t)**2))
def isotropic(r, n):
    f = lambda t: mean(np.exp((n+2)*stretch(r, t))*(n*CS**2-1), n)
    t = brentq(f, 0.3, 3.0, xtol=1e-13); return stretch(r, t)
def section(r, n, m=1500):
    t = (np.arange(m)+0.5)*np.pi/m; w = np.sin(t)**(n-3); w /= w.sum(); out = np.empty(M); F = np.exp((n-1)*r)
    for i in range(0, M, 200): out[i:i+200] = np.interp(np.arccos(np.sin(S[i:i+200])[:, None]*np.cos(t)[None, :]), S, F)@w
    return np.log(out)
def D(r, n, width):
    b = logh(r, width); return -np.log(mean(np.exp(n*r), n))-np.log(mean(np.exp(-n*b), n)), mean(b-r, n)/mean(np.gradient(r, S)**2, n)
def polygon(angles, radii):
    """Meridian polygon with vertices (angle, radius) on [0, pi/2], reflected; log rho."""
    x = np.array([[R*np.sin(a), R*np.cos(a)] for a, R in zip(angles, radii)]); u = np.c_[np.sin(S), np.abs(np.cos(S))]
    rho = np.zeros(M); d = np.minimum(S, np.pi-S)
    for p, q, a0, a1 in zip(x[:-1], x[1:], angles[:-1], angles[1:]):
        nu = np.array([q[1]-p[1], p[0]-q[0]]); I = (d >= a0-1e-12) & (d <= a1+1e-12); rho[I] = (nu@p)/(u[I]@nu)
    return np.log(rho)
if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for n in (3, 4, 5):
        c = (3/(n+1))**2; print(f"n={n}: constant (3/(n+1))^2 = {c:.4f}")
        rows = []
        for N in (2, 3, 4, 6, 10, 20):
            ang = np.linspace(0, np.pi/2, N+1); rows.append((f"inscribed regular meridian, {N} pieces", polygon(ang, np.ones(N+1)), 1.2*np.pi/(2*N)+0.3))
        for N in (4, 8, 16):
            ang = np.r_[0, np.sort(rng.uniform(0.05, np.pi/2-0.05, N-1)), np.pi/2]; rows.append((f"inscribed random meridian, {N} pieces", polygon(ang, np.ones(N+1)), 0.9))
        d = np.minimum(S, np.pi-S); e = np.abs(np.pi/2-S)
        for t in (0.5, 0.25, 0.1):
            rows.append((f"ball with two cones, t={t}", np.where(d < t, -np.log(np.cos(np.minimum(t-d, t))*1.0), 0.0) if t < 1 else None, 0.9))
            rows.append((f"ball without two caps, t={t}", np.where(d < t, np.log(np.cos(t)/np.cos(d)), 0.0), 0.9))
            rows.append((f"ball with a cylindrical belt cut, t={t}", np.where(e < t, np.log(np.cos(t)/np.cos(e)), 0.0), 0.9))
        for name, r, width in rows:
            r = isotropic(r, n); a1 = section(r, n); DK, q = D(r, n, width); DI, q1 = D(a1, n, width)
            print(f"  {name:42s} osc(a) = {np.ptp(r):.4f}  D(K) = {DK:.3e}  D(IK)/D(K) = {DI/DK:.4f}   <G>/E: K {q:.3f}, IK {q1:.3f}")
