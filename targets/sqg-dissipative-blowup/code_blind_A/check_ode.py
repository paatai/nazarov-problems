"""Lemma 3 for toy exponents (the true ones need log N_1 ~ 10^7).  Level j: p' = K_j p in the frame of xi_j,
K_j = [[g_j, h_j-n_j],[h_j c_j, -g_j]], h_j = H_j theta_j |xi_j|/N_j.  Unknowns: w = (p_2/p_1)/sqrt(cbar_j), l = log p_1; time in units of tau_j.
Frame change (rotation by delta=arctan(p_2/p_1)): g_{j+1} = e.K_j e, -n_{j+1} = e.K_j e' + e'.K_j e, e=(cos,sin), e'=(-sin,cos).
Checks: w in [~0,3]; 0.35A-b <= log(N_{j+1}/P_{j+1})/log N_j <= 4A; |xi_{j+1}| almost constant after t_{j+1}; |g_{j+1}| <= 8 gamma_j; log|Phi|/log N_j <= b+2.6A."""
import numpy as np
from scipy.integrate import solve_ivp
b, y, A, lN1 = 0.4, 0.1, 1.5, 120.0
lN = [lN1*2**i for i in range(5)]; tau = [np.exp(-y*l) for l in lN]
gam = [A*l*np.exp(y*l) for l in lN]; sc = [A*l*np.exp((y-b)*l) for l in lN]          # gamma_j, sqrt(cbar_j)
def rho(s): return 0.0 if s <= 0 else (1.0 if s >= 1 else np.exp(-1/s)/(np.exp(-1/s)+np.exp(-1/(1-s))))
lev = []                                                                             # lev[i](s): (w, l-l1) of xi_{i+2} driven by structure i+1
def K(i, s):
    """entries (g, h-n, h*c/cbar) of structure i (0-based) at local time s (units tau_i, origin t_i), divided by suitable scales: returns g, (h-n)/H, h/H*c/cbar"""
    c = rho(4*s-1)
    if i == 0: return 0.0, 1.0, c
    sp = 1+s*tau[i]/tau[i-1]                                                         # local time of the previous level
    w, l = lev[i-1](sp); gp, a, k = K(i-1, sp); H, q = gam[i-1]/sc[i-1], sc[i-1]
    th = np.arctan(w*q); C, S = np.cos(th), np.sin(th)
    K12, K21 = a*H, k*H*q*q
    g = gp*(C*C-S*S)+(K12+K21)*S*C; mn = -4*gp*S*C+(K12+K21)*(C*C-S*S)               # e.Ke, and e.Ke'+e'.Ke = -n
    h = np.exp(l+np.log(1/C)); Hi = gam[i]/sc[i]                                     # |xi| = p_1/cos
    return g, h+mn/Hi, h*c
print("A=%.2f b=%.2f y=%.2f log N_1=%.0f" % (A, b, y, lN1))
for j in range(4):
    G = gam[j]*tau[j]; send = 1+2*tau[j+1]/tau[j]
    def rhs(s, z):
        g, a, k = K(j, s); return [G*(k-a*z[0]**2)-2*g*tau[j]*z[0], g*tau[j]+G*a*z[0]]
    r = solve_ivp(rhs, (0, send), [0.0, 0.0], method="LSODA", rtol=1e-9, atol=1e-12, dense_output=True, max_step=1/400)
    l1 = r.sol(1.0)[1]; lev.append(lambda s, f=r.sol, l=l1: (f(s)[0], f(s)[1]-l))
    s = np.linspace(0, send, 4001); w = r.sol(s)[0]
    aft = abs(np.array([lev[-1](x)[1] for x in np.linspace(1, send, 50)])).max()
    gn = max(abs(K(j+1, x)[0]) for x in np.linspace(0, 1.0, 50))/gam[j]
    def rp(s, z):                                                                    # both columns; z = (sqrt(cbar) p_1, p_2) with a common log factor removed
        g, a, k = K(j, s); M = np.array([[g*tau[j], G*a], [G*k, -g*tau[j]]]); Z = z[:4].reshape(2, 2); m = G*1.3
        return np.append((M@Z-m*Z).ravel(), m)
    f = solve_ivp(rp, (0, send), [sc[j], 0, 0, 1.0, 0.0], method="LSODA", rtol=1e-9, atol=1e-30, max_step=1/400).y
    lphi = max(np.log(max(abs(f[0, i])/sc[j], abs(f[1, i])/sc[j], abs(f[2, i]), abs(f[3, i]), 1e-300))+f[4, i] for i in range(f.shape[1]))
    print("j=%d: slope/sqrt(cbar) in [%.1e, %.3f];  log(N'/P')/log N = %.3f in [%.3f, %.1f];  |log(|xi|/N')| after t_{j+1}: %.1e;  |g_{j+1}|/gamma_j = %.3f;  log|Phi|/log N = %.3f <= %.2f"
          % (j+1, w.min(), w.max(), l1/lN[j], 0.35*A-b, 4*A, aft, gn, lphi/lN[j], b+2.6*A))
