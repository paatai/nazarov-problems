# Curated by Paata Ivanisvili
# Numerical check (dimension 2, m = 1) of the exact identity for (log F)'' (tensor structure), g_0 = |P_t f|^2+eps^2.
import numpy as np, sys
r = 1.55; c = r-1
rho = np.array([1.3, 2.9]); R0 = np.array([0.33, 0.28]); EPS = 0.4
NQ = int(sys.argv[1]) if len(sys.argv) > 1 else 14
hh = float(sys.argv[2]) if len(sys.argv) > 2 else 4e-3
mode = sys.argv[3] if len(sys.argv) > 3 else 'heat'
def gh(N):
    z, w = np.polynomial.hermite_e.hermegauss(N); w = w/np.sqrt(2*np.pi)
    A, B = np.meshgrid(z, z, indexing='ij'); W = np.outer(w, w)
    return np.stack([A.ravel(), B.ravel()], -1), W.ravel()
Z, WZ = gh(NQ); Zs, Ws = gh(6)
# f = 0.6 + 0.5 x - 0.3 y + 0.4 xy + 0.25 (x^2-1) - 0.2 (y^2-1) x + 0.15 (x^2-1) y
def fall(y, t):
    a, b = y[..., 0], y[..., 1]; q1, q2, q3 = np.exp(-t), np.exp(-2*t), np.exp(-3*t)
    f = 0.6+q1*(0.5*a-0.3*b)+q2*(0.4*a*b+0.25*(a*a-1))+q3*(-0.2*(b*b-1)*a+0.15*(a*a-1)*b)
    fa = q1*0.5+q2*(0.4*b+0.5*a)+q3*(-0.2*(b*b-1)+0.3*a*b)
    fb = -0.3*q1+q2*0.4*a+q3*(-0.4*a*b+0.15*(a*a-1))
    faa = 0.5*q2+0.3*q3*b; fab = 0.4*q2+q3*(-0.4*b+0.3*a); fbb = -0.4*q3*a
    return f, fa, fb, faa, fab, fbb
def g0(y, t): return fall(y, t if mode == 'heat' else 0.0)[0]**2+EPS**2
def K0(x, t, R):
    e = np.exp(-R[0]); q = np.sqrt(1-e*e)
    return g0(e*x[..., None, :]+q*Zs, t) @ Ws
def K1(x, t, R):
    e = np.exp(-R[1]); q = np.sqrt(1-e*e)
    return (K0(e*x[..., None, :]+q*Z, t, R)**r) @ WZ
KK = [K0, K1]
def u(j, x, t=0.0, R=R0): return np.log(KK[j](x, t, R))
def F(s): return (K1(Z, s, R0+rho*s)**r) @ WZ
def d1(f, h=hh): return (8*(f(h)-f(-h))-(f(2*h)-f(-2*h)))/(12*h)
def d2(f, h=hh): return (-f(2*h)+16*f(h)-30*f(0.0)+16*f(-h)-f(-2*h))/(12*h*h)
lhs = d2(lambda s: np.log(F(s)))
E = np.eye(2)
def data(j, x):
    p = np.stack([d1(lambda h: u(j, x+h*E[i])) for i in range(2)], -1)
    S = np.empty(x.shape[:-1]+(2, 2))
    for i in range(2): S[..., i, i] = d2(lambda h: u(j, x+h*E[i]))
    dpp = d2(lambda h: u(j, x+h*(E[0]+E[1])))
    S[..., 0, 1] = S[..., 1, 0] = 0.5*(dpp-S[..., 0, 0]-S[..., 1, 1])
    us = d1(lambda h: u(j, x, h, R0+rho*h))
    return p, S, us, S[..., 0, 0]+S[..., 1, 1]-(x*p).sum(-1)
if mode == 'heat': kap, chi = [0.0], [1.0]
else: kap, chi = [0.0], [0.0]
sig = [rho[0]]
for j in (1, 2):
    k = ((1-c)*sig[j-1]-c*chi[j-1])/r
    kap.append(k); chi.append(sig[j-1]+chi[j-1]-k)
    if j == 1: sig.append(rho[1]+k)
Lam = [2*c*(1-c)*sig[j]**2-4*c*c*sig[j]*chi[j]-c*c*chi[j]**2 for j in range(2)]
e = np.exp(-R0); q = np.sqrt(1-e*e)
x1 = Z; k1 = K1(x1, 0.0, R0); FF = (k1**r) @ WZ; p1 = k1**r*WZ/FF
x0 = e[1]*x1[:, None, :]+q[1]*Z; k0 = K0(x0, 0.0, R0); p0 = k0**r*WZ/k1[:, None]; P0 = p1[:, None]*p0
P_1, S_1, s_1, L_1 = data(1, x1); P_0, S_0, s_0, L_0 = data(0, x0)
om0 = (e[1]*c*P_1)[:, None, :]*np.ones_like(x0); T0 = (e[1]**2*c*S_1)[:, None]*np.ones_like(S_0)
omm = e[0]*(c*P_0+om0); Tm = e[0]**2*(c*S_0+T0)
G1 = (p1*((S_1**2).sum((-1, -2))+(P_1**2).sum(-1))).sum(); G0 = (P0*((S_0**2).sum((-1, -2))+(P_0**2).sum(-1))).sum()
def var(a, p): mm = (a*p).sum(-1); return ((a-mm[..., None])**2*p).sum(-1)
a2 = r*(s_1-kap[2]*(L_1+r*(P_1**2).sum(-1)))
a1 = r*(s_0-kap[1]*(L_0+r*(P_0**2).sum(-1))+chi[1]*(om0*P_0).sum(-1))
V2 = var(a2, p1); V1 = (p1*var(a1, p0)).sum()
err = (chi[1]**2-chi[0]**2)*((P0*r*(S_0*T0).sum((-1, -2))).sum()+(p1*c*(P_1**2).sum(-1)).sum())
D0 = 0.0
if mode == 'heat':
    Y = e[0]*x0[..., None, :]+q[0]*Zs; f, fa, fb, faa, fab, fbb = fall(Y, 0.0)
    LF = faa+fbb-Y[..., 0]*fa-Y[..., 1]*fb
    QF = LF+omm[..., None, 0]*fa+omm[..., None, 1]*fb
    w = Ws/k0[..., None]; A2 = (QF**2*w).sum(-1); A1 = (f*QF*w).sum(-1)
    M = np.empty(Tm.shape)
    M[..., 0, 0] = ((2*fa*fa-2*f*faa)*w).sum(-1); M[..., 1, 1] = ((2*fb*fb-2*f*fbb)*w).sum(-1)
    M[..., 0, 1] = M[..., 1, 0] = ((2*fa*fb-2*f*fab)*w).sum(-1)
    D0 = (P0*(4*(A2-A1**2)+(Tm*M).sum((-1, -2))-((c*P_0+om0)*P_0).sum(-1))).sum()
rhs = V2+r*V1+Lam[1]*G1+r*Lam[0]*G0-r*err+r*r*D0
print(mode, NQ, hh, 'lhs', lhs, 'rhs', rhs, 'diff', lhs-rhs, '| parts', V2, V1, G1, G0, err, D0)
