# Curated by Paata Ivanisvili
# Numerical check (dimension 1) of the exact identity for (log F)'' along the chain K_0 -> K_1 -> ... -> K_m.
import numpy as np
from numpy.polynomial import hermite_e as He

r = 1.6; c = r-1
m = 2
rho = np.array([1.0, 2.3, 4.1])      # slopes rho_j, any positive numbers are allowed in the identity
R0 = np.array([0.31, 0.27, 0.22])    # R_j(s) = R0_j + rho_j s
z, wz = np.polynomial.hermite_e.hermegauss(44)
wz = wz/np.sqrt(2*np.pi)
mode = 'heat'                        # 'fixed': g_0 fixed ; 'heat': g_0 = |P_t f|^2
fcoef = np.array([0.7, 0.5, -0.35, 0.2])  # Hermite coefficients of f

def Pf(t):                            # Hermite coefficients of P_t f
    return fcoef*np.exp(-t*np.arange(len(fcoef)))
EPS = 0.3
def g0coef(t):
    a = Pf(t) if mode == 'heat' else Pf(0.0)
    h = He.hermemul(a, a); h[0] += EPS**2
    return h
def K0(y, t, R):
    h = g0coef(t)
    return He.hermeval(y, h*np.exp(-R*np.arange(len(h))))
def K(j, x, t, R):                    # K_j at the points x, "t" = explicit time of g_0, R = array of times
    if j == 0: return K0(x, t, R[0])
    e = np.exp(-R[j]); q = np.sqrt(1-e*e)
    Y = e*x[..., None]+q*z
    return (K(j-1, Y, t, R)**r) @ wz
def u(j, x, t, R): return np.log(K(j, x, t, R))
def F(s):
    R = R0+rho*s
    return (K(m, z, s, R)**r) @ wz
def d1(f, h):  return (8*(f(h)-f(-h))-(f(2*h)-f(-2*h)))/(12*h)
def d2(f, h):  return (-f(2*h)+16*f(h)-30*f(0.0)+16*f(-h)-f(-2*h))/(12*h*h)
hh = 2e-3
lhs = d2(lambda s: np.log(F(s)), hh)

R = R0.copy()
def up(j, x):  return d1(lambda h: u(j, x+h, 0.0, R), hh)
def upp(j, x): return d2(lambda h: u(j, x+h, 0.0, R), hh)
def us(j, x):  return d1(lambda h: u(j, x, h, R0+rho*h), hh)

# parameters
if mode == 'fixed': kap = [0.0]; chi = [0.0]
else: kap = [0.0]; chi = [1.0]
sig = [rho[0]+kap[0]]
for j in range(1, m+2):
    k = ((1-c)*sig[j-1]-c*chi[j-1])/r
    kap.append(k); chi.append(sig[j-1]+chi[j-1]-k)
    if j <= m: sig.append(rho[j]+k)
Lam = [2*c*(1-c)*sig[j]**2-4*c*c*sig[j]*chi[j]-c*c*chi[j]**2 for j in range(m+1)]
e = np.exp(-R); q = np.sqrt(1-e*e)

# chain: x_2 ~ K_2^r gamma/F ; x_1 | x_2 ; x_0 | x_1 ; y | x_0
x2 = z; K2 = K(2, x2, 0.0, R); FF = (K2**r) @ wz; p2 = K2**r*wz/FF
x1 = e[2]*x2[:, None]+q[2]*z; K1 = K(1, x1, 0.0, R); p1 = K1**r*wz/K2[:, None]
x0 = e[1]*x1[..., None]+q[1]*z; K_0 = K0(x0, 0.0, R[0]); p0 = K_0**r*wz/K1[..., None]
P2 = p2; P1 = p2[:, None]*p1; P0 = P1[..., None]*p0
def L(j, x): return upp(j, x)-x*up(j, x)
D = {}
for j, x in ((2, x2), (1, x1), (0, x0)):
    D[j] = dict(x=x, p=up(j, x), S=upp(j, x), s=us(j, x)); D[j]['L'] = D[j]['S']-x*D[j]['p']
om2 = np.zeros_like(x2); T2 = np.zeros_like(x2)
om1 = (e[2]*(c*D[2]['p']+om2))[:, None]*np.ones_like(x1); T1 = (e[2]**2*(c*D[2]['S']+T2))[:, None]*np.ones_like(x1)
om0 = (e[1]*(c*D[1]['p']+om1))[..., None]*np.ones_like(x0); T0 = (e[1]**2*(c*D[1]['S']+T1))[..., None]*np.ones_like(x0)
omm = e[0]*(c*D[0]['p']+om0); Tm = e[0]**2*(c*D[0]['S']+T0)
G2 = [ (P0*(D[0]['S']**2+D[0]['p']**2)).sum(), (P1*(D[1]['S']**2+D[1]['p']**2)).sum(), (P2*(D[2]['S']**2+D[2]['p']**2)).sum()]
def var(a, p):
    mm = (a*p).sum(-1); return ((a-mm[..., None])**2*p).sum(-1)
def acoef(j, om):   # a_j as a function of x_{j-1}
    d = D[j-1]
    return r*(d['s']-kap[j]*(d['L']+r*d['p']**2)+chi[j]*om*d['p'])
V3 = var(acoef(3, om2), p2)
V2 = (P2*var(acoef(2, om1), p1)).sum()
V1 = (P1*var(acoef(1, om0), p0)).sum()
err1 = (chi[1]**2-chi[0]**2)*((P0*r*D[0]['S']*T0).sum()+(P1*(c*D[1]['p']+om1)*D[1]['p']).sum())
err2 = (chi[2]**2-chi[1]**2)*((P1*r*D[1]['S']*T1).sum()+(P2*(c*D[2]['p']+om2)*D[2]['p']).sum())
if mode == 'fixed':
    D0 = 0.0
else:
    e0, q0 = e[0], q[0]
    Y = e0*x0[..., None]+q0*z
    a = Pf(0.0)
    fv = He.hermeval(Y, a); f1 = He.hermeval(Y, He.hermeder(a)); f2 = He.hermeval(Y, He.hermeder(a, 2))
    LF = f2-Y*f1; h = fv**2+EPS**2
    QF = LF+omm[..., None]*f1
    py = wz/K_0[..., None]            # integration against h dy-kernel / K_0
    A2 = ((QF**2)*py).sum(-1); A1 = ((fv*QF)*py).sum(-1)
    gg = ((f1**2)*py).sum(-1); hhs = ((2*f1**2+2*fv*f2)*py).sum(-1)
    D0 = (P0*(4*(A2-A1**2)+Tm*(4*gg-hhs)-(c*D[0]['p']+om0)*D[0]['p'])).sum()
rhs = V3+r*V2+r*r*V1+Lam[2]*G2[2]+r*Lam[1]*G2[1]+r*r*Lam[0]*G2[0]-r*err2-r*r*err1+r**3*D0
print(mode, 'lhs', lhs, 'rhs', rhs, 'diff', lhs-rhs)
print('parts', V3, V2, V1, G2, err1, err2, D0)
