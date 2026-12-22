# Curated by Paata Ivanisvili
# Profile of the finite system (5.5) (exact discrete Gaussians, delta=2) on [-L,L]: source iteration with exact integration
# along characteristics (piecewise linear M), Anderson acceleration in (rho,T).  Checks: fluxes, bounds (c), entropy production.
# usage: python3 bgk_profile.py Mach L nx nodes_per_unit
import numpy as np, sys
Mach, L, nx, npu = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
de = 2.; um = Mach*np.sqrt(5/3); rm = Tm = 1.; j = um; P = um**2+1; E = um*(um**2+5); a = P/j; us = 5*a/8; up = 2*us-um; rp = j/up; Tp = up*(a-up)
eps = 1/npu; Nm = int(np.ceil(max(um+8, up+7.5*np.sqrt(Tp)))); X = (np.arange(-Nm*npu, Nm*npu)+.5)*eps; x = np.linspace(-L, L, nx); h = x[1]-x[0]
def gauss(u, T):                                   # exact discrete Gaussian with mean u (vectorized Newton in w)
    w = u.copy()
    for _ in range(40):
        e = -(X[None]-w[:, None])**2/(2*T[:, None]); p = np.exp(e-e.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
        m = p@X; v = p@X**2-m*m; d = (u-m)*T/np.maximum(v, 1e-300); w += np.clip(d, -.5*eps-.2*np.sqrt(T), .5*eps+.2*np.sqrt(T))
        if np.abs(u-m).max() < 1e-12: break
    return p/eps
def VT(u, e, T0):                                  # T with V_N(u,T)+de*T=e
    T = T0.copy()
    for _ in range(60):
        g = gauss(u, T)*eps; V = g@X**2-(g@X)**2; r = V+de*T-e; T = np.maximum(T-r/(1+de), .3*T)
        if np.abs(r).max() < 1e-12: break
    return T
c = h/np.abs(X); A0 = np.exp(-c); w1 = 1-(1-A0)/c; w0 = (1-A0)/c-A0      # int over a cell, linear interpolation of the source
def sweep(S, left, right):
    H = np.empty_like(S); pos = X > 0; H[0, pos] = left[pos]; H[-1, ~pos] = right[~pos]
    for i in range(1, nx): H[i, pos] = A0[pos]*H[i-1, pos]+w1[pos]*S[i, pos]+w0[pos]*S[i-1, pos]
    for i in range(nx-2, -1, -1): H[i, ~pos] = A0[~pos]*H[i+1, ~pos]+w1[~pos]*S[i, ~pos]+w0[~pos]*S[i+1, ~pos]
    return H
gm = rm*gauss(np.array([um]), np.array([Tm]))[0]; gp = rp*gauss(np.array([up]), np.array([Tp]))[0]
def macro(r, T, full=False):
    M = r[:, None]*gauss(j/r, T); F = sweep(M, gm, gp); G = sweep(de*T[:, None]*M, de*Tm*gm, de*Tp*gp)
    rn = F.sum(1)*eps; u = (F@X)*eps/rn; e = ((F*(X[None]-u[:, None])**2+G).sum(1))*eps/rn
    return (rn, u, e, F, G, M) if full else (rn, u, e)
s = .5*(1+np.tanh(x/3)); r = rm+(rp-rm)*s; T = Tm+(Tp-Tm)*s; hist = []
z = np.r_[np.log(r), np.log(T)]
for it in range(3000):
    r, T = np.exp(z[:nx]), np.exp(z[nx:]); rn, u, e = macro(r, T); Tn = VT(j/rn, e+0*u, T); zn = np.r_[np.log(rn), np.log(Tn)]
    f = zn-z; err = np.abs(f).max(); hist.append((z.copy(), f.copy())); hist = hist[-12:]
    if err < 1e-9: break
    if len(hist) > 2:
        dF = np.array([hist[k+1][1]-hist[k][1] for k in range(len(hist)-1)]).T; dZ = np.array([hist[k+1][0]-hist[k][0] for k in range(len(hist)-1)]).T
        g = np.linalg.lstsq(dF, f, rcond=1e-10)[0]; st = f-(dZ+dF)@g; n = np.abs(st).max(); z = z+st*min(1, .15/n)
    else: z = zn
r, T = np.exp(z[:nx]), np.exp(z[nx:]); rn, u, e, F, G, M = macro(r, T, True)
fj, fP, fE = (F@X)*eps, (F@X**2)*eps, ((F*X[None]**2+G)@X)*eps
eta = F*np.log(F)-de/2*F*np.log(G/F); ent = (eta@X)*eps; in_ = np.abs(x) < .8*L
print(f"Mach {Mach}: iterations {it+1}, last change {err:.1e}; relative variation of the fluxes {np.ptp(fj)/j:.1e} {np.ptp(fP)/P:.1e} {np.ptp(fE)/E:.1e}")
print(f"  rho in [{r.min():.4f},{r.max():.4f}] (rho_-=1, rho_+={rp:.4f}, lower bound j^2/P={j*j/P:.4f}); u in [{(j/r).min():.4f},{(j/r).max():.4f}], a={a:.4f}")
print(f"  max T = {T.max():.4f}, T_+ = {Tp:.4f}, bound a^2/4 = {a*a/4:.4f}; T(x_max)-T_+ = {T.max()-Tp:.4f}; rho monotone: {bool((np.diff(r)>-1e-9).all())}")
print(f"  entropy flux nonincreasing: {bool((np.diff(ent)<1e-9*abs(ent).max()).all())}, total drop {ent[0]-ent[-1]:.5f}, exact {j*((np.log(rm)-1.5*np.log(Tm))-(np.log(rp)-1.5*np.log(Tp))):.5f}")
k = np.linspace(0, nx-1, 17).astype(int); print("  x, rho, u, T:", *[f"({x[i]:.1f},{r[i]:.3f},{j/r[i]:.3f},{T[i]:.3f})" for i in k])
