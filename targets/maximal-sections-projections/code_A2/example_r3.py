# Curated by Paata Ivanisvili
# Numerical example in R^3 (not part of the proof of constructor_A2.md).
# Step 1: solve the limiting problem Var_t g(St) = 1/(1-S^2), S0<=S<=S1, with g constant near 0 (start: g_* = A log z + sum a_k z^{2k}).
# Step 2: body K_eps with p(+-y) = (1 +- eps w(y))^{1/2}, w' = -2 y g'; P_K = pi exactly; compute M_K, and correct g (quasi-Newton)
#         until (pi - M_K)/(pi eps^2) = 1 for all directions with S0 <= sqrt(1-<u,e>^2) <= S1.
import numpy as np, warnings
from numpy.polynomial.legendre import leggauss
from numpy.polynomial import chebyshev as Ch
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq, minimize_scalar
from mpmath import mp, mpf, gamma, psi, sqrt as msqrt
warnings.filterwarnings('ignore')
mp.dps = 50
def coeffs(K):
    h = mpf(1)/2; b = mpf(1)
    m = [gamma(k+h)*gamma(b)/(gamma(h)*gamma(k+b)) for k in range(K+1)]
    A = 1/msqrt((psi(1,h)-psi(1,b))/4)
    C = [m[k]*((psi(0,k+h)-psi(0,h))-(psi(0,k+b)-psi(0,b)))/2 for k in range(K+1)]
    a = [mpf(0)]*(K+1)
    for n in range(1, K+1):
        a[n] = (1-sum(a[j]*a[n-j]*(m[n]-m[j]*m[n-j]) for j in range(1, n)))/(2*A*C[n])
    return float(A), np.array([float(x) for x in a])
A, a = coeffs(200)
S0, S1, sig, r, NC = 0.35, 0.80, 0.20, 0.02, 30
X, Wg = leggauss(24)
def bump(t):
    t = np.clip(t, 1e-12, 1-1e-12); return 1/(1+np.exp(np.clip(1/t-1/(1-t), -700, 700)))
def gs(z):                       # regularized g_*'
    z = np.asarray(z, float); out = np.zeros_like(z); I = z > r; zz = np.minimum(z[I], 0.93); P = np.zeros_like(zz)
    for k in range(len(a)-1, 0, -1): P = P*zz*zz+2*k*a[k]
    out[I] = (A/zz+P*zz)*bump((zz-r)/(3*r)); return out
def basis(z):                    # corrections of g', supported in z > sig
    t = np.clip((z-sig)/(0.9-sig), 0, 1); return Ch.chebvander(2*t-1, NC-1)*(bump(t/0.12)[:, None])*(z > sig)[:, None]
def gp(z, c):                    # g' on [0,1], cut off beyond 0.86
    z = np.asarray(z, float); return (gs(z)+basis(z)@c)*(1-bump((z-0.86)/0.1))
nodes = np.concatenate([np.linspace(0, 8*r, 401)[:-1], np.linspace(8*r, 1, 2001)])
seg = np.diff(nodes); xs = nodes[:-1, None]+seg[:, None]*(X+1)/2
def cum(f): return np.concatenate([[0], np.cumsum((f(xs.ravel()).reshape(xs.shape)*Wg).sum(1)*seg/2)])
coarse = np.concatenate([np.linspace(0, 8*r, 41)[:-1], np.linspace(8*r, 1, 160)])
def E(f, S):                     # E f(St), t = sin(beta)
    zed = np.concatenate([coarse[coarse < 0.999*S], [S]]); be = np.arcsin(zed/S); mid = (be[1:]+be[:-1])/2; hw = (be[1:]-be[:-1])/2
    return 2/np.pi*(f(S*np.sin((mid[:, None]+hw[:, None]*X).ravel()))*(hw[:, None]*Wg).ravel()).sum()
def gspl(c): return CubicHermiteSpline(nodes, cum(lambda z: gp(z, c)), gp(nodes, c))
Sn = np.concatenate([(S0+S1)/2+(S1-S0)/2*np.cos(np.pi*(np.arange(50)+.5)/50), [S0, S1]]); q = 1/(1-Sn**2)
def jac(c):
    g = gspl(c); m = [E(g, S) for S in Sn]; J = np.zeros((len(Sn), NC))
    for j in range(NC):
        d = np.zeros(NC); d[j] = 1; de = CubicHermiteSpline(nodes, cum(lambda z: gp(z, d)-gp(z, 0*d)), gp(nodes, d)-gp(nodes, 0*d))
        for i, S in enumerate(Sn): J[i, j] = 2*E(lambda z: g(z)*de(z), S)-2*m[i]*E(de, S)
    return J
c = np.zeros(NC)
for it in range(6):
    g = gspl(c); V = np.array([E(lambda z: g(z)**2, S)-E(g, S)**2 for S in Sn]); J = jac(c)
    if abs(q-V).max() < 1e-8: break
    c = c+np.linalg.lstsq(J, q-V, rcond=1e-9)[0]
g = gspl(c)
print('limiting problem: max |Var - 1/(1-S^2)| = %.1e, min W = %.4f' % (abs(q-V).max(), min(g(S)-E(g, S) for S in Sn)))
def body(eps, c):
    wn = cum(lambda z: -2*z*gp(z, c)); wsp = CubicHermiteSpline(nodes, wn, -2*nodes*gp(nodes, c)); out = {}
    for sg in (1, -1):
        pf = lambda z, sg=sg: np.sqrt(1+sg*eps*wsp(z)); qf = lambda z, sg=sg, pf=pf: pf(z)+(1-z*z)*sg*eps*gp(z, c)/pf(z)
        out[sg] = (pf, qf, CubicHermiteSpline(nodes, sg*cum(qf), sg*qf(nodes)))
    return out
def section(bd, x, tau):
    tot = 0; ends = []
    for sg in (1, -1):
        pf, qf, Xf = bd[sg]; N = lambda z: x*(1-z*z)*pf(z)**2-(1-x)*(tau-Xf(z))**2; ye = brentq(N, 0.02, 1-1e-12, xtol=1e-15); ends.append(ye)
        zed = np.concatenate([coarse[coarse < ye*0.995], [ye]]); th = np.arcsin(zed/ye); mid = (th[1:]+th[:-1])/2; hw = (th[1:]-th[:-1])/2
        t = (mid[:, None]+hw[:, None]*X).ravel(); z = ye*np.sin(t)
        tot += (np.sqrt(np.maximum(N(z), 0))*qf(z)*ye*np.cos(t)*(hw[:, None]*Wg).ravel()).sum()
    return 2/x*tot, ends
def excess(eps, bd, S):          # (pi - M_K)/(pi eps^2) at the direction with sqrt(1-<u,e>^2) = S
    o = minimize_scalar(lambda t: -section(bd, S*S, t)[0], bounds=(-12*eps, 12*eps), method='bounded', options=dict(xatol=1e-8)); return (np.pi+o.fun)/(np.pi*eps**2)
z = np.linspace(0, 1, 4001)
for eps in (0.02, 0.01):
    bd = body(eps, c); ex = np.array([excess(eps, bd, S) for S in Sn])
    print('eps = %.3f, g from the limiting problem: (pi-M_K)/(pi eps^2) - 1 in [%.1e, %.1e]' % (eps, ex.min()-1, ex.max()-1))
eps = 0.02; cc = c.copy()
for it in range(5):
    bd = body(eps, cc); ex = np.array([excess(eps, bd, S) for S in Sn]); res = ex*q      # excess = (1-S^2) Var to leading order
    print('eps = %.3f, correction step %d: max |(pi-M_K)/(pi eps^2) - 1| = %.1e' % (eps, it, abs(ex-1).max()))
    if abs(ex-1).max() < 2e-7: break
    cc = cc+np.linalg.lstsq(J, q-res, rcond=1e-9)[0]
test = np.linspace(S0, S1, 41); ext = np.array([excess(eps, bd, S) for S in test])
dens = np.concatenate([bd[s][0](z)*bd[s][1](z) for s in (1, -1)])
print('final body, eps = 0.02: density of the area measure in [%.3f, %.3f]; on 41 other directions max |(pi-M_K)/(pi eps^2) - 1| = %.1e' % (dens.min(), dens.max(), abs(ext-1).max()))
print('P_K = pi (exact), M_K = pi (1 - %.1e) for sin(angle(u,e)) in [%.2f, %.2f]; outside, (pi-M_K)/(pi eps^2) at S = 0.25, 0.3, 0.85, 0.9: ' % (eps**2, S0, S1), ' '.join('%.3f' % excess(eps, bd, S) for S in (0.25, 0.3, 0.85, 0.9)))
