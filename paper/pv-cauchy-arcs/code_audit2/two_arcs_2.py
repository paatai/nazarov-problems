# Curated by Paata Ivanisvili
# Second part of two_arcs.py: high accuracy parametrization by v (d nu = dv/pi), rays, dim V(E), dim N(E).
import numpy as np, pickle
from scipy.integrate import solve_ivp
c, z0, E, D = pickle.load(open('arcs.pkl', 'rb'))
c = np.array(c)
P = np.poly(c)                                       # prod (z-c)
def G(z): return -np.prod(z-c)/(z-z0)**2             # (dz/dv)^2 = -1/F^2
def dG(z): return -np.polyval(np.polyder(P), z)/(z-z0)**2+2*np.prod(z-c)/(z-z0)**3
def f(v, y): z = y[0]+1j*y[1]; w = dG(z)/2; return [y[2], y[3], w.real, w.imag]
sol, L = [], []
for a, b in ((0, 1), (2, 3)):
    ev = lambda v, y, b=b: (y[2]**2+y[3]**2)-1e-30
    s = solve_ivp(f, (0, 4), [c[a].real, c[a].imag, 0, 0], method='DOP853', rtol=1e-13, atol=1e-14, dense_output=True)
    # length: first v>0 with z'(v)=0
    vs = np.linspace(0.05, 4, 4000); sp = np.array([abs(s.sol(v)[2]+1j*s.sol(v)[3]) for v in vs])
    i = [j for j in range(1, len(vs)-1) if sp[j] < sp[j-1] and sp[j] < sp[j+1]][0]
    lo, hi = vs[i-1], vs[i+1]
    for _ in range(200):
        m1, m2 = lo+(hi-lo)/3, hi-(hi-lo)/3
        q = lambda v: abs(s.sol(v)[2]+1j*s.sol(v)[3])
        if q(m1) < q(m2): hi = m2
        else: lo = m1
    l = (lo+hi)/2; L.append(l); sol.append(s.sol)
    print('arc', a+1, ': pi*nu =', l, ' end point error', abs(s.sol(l)[0]+1j*s.sol(l)[1]-c[b]))
print('sum of pi*nu over the arcs minus pi:', sum(L)-np.pi)
def nodes(n):
    z, d, arc = [], [], []
    for j in range(2):
        v = (np.arange(n)+.5)*L[j]/n; y = sol[j](v); z.append(y[0]+1j*y[1]); d.append(y[2]+1j*y[3]); arc += [j]*n
    return np.concatenate(z), np.concatenate(d), np.array(arc)
z, d, arc = nodes(60)
tau = d/abs(d)
# F_+ on the left side: density of nu is (i/pi) F_+ tau >= 0, so F_+ = -i |F|/tau; rho_+ = (z-z0)/F_+
Fp = -1j*np.sqrt(abs(1/np.array([G(x) for x in z])))/tau; rhop = (z-z0)/Fp
t = (z0-z)/(1j*rhop/tau)
print('rays of Theorem 1.2(f): max |Im t|, min Re t =', abs(t.imag).max(), t.real.min())
print('rho_+^2 = prod(z-c): error', max(abs(rhop**2-np.array([np.prod(x-c) for x in z]))))
h = [1j/np.pi*z**j*tau/rhop for j in (0, 1)]
ph = np.array([h[0].imag, h[1].imag, h[0].real, h[1].real]).T; w = abs(d)*np.array([L[a]/60 for a in arc])*abs(rhop)
sv = np.linalg.svd(np.sqrt(w)[:, None]*ph, compute_uv=False); print('dim V(E): singular values of (|rho|^(1/2) phi):', sv)
for n in (6, 9, 12, 16):
    z, d, arc = nodes(n); tau = d/abs(d)
    kap = -np.array([(1/(x-z0)-.5*np.sum(1/(x-c))) for x in z]); kap = (kap*tau).imag
    K = np.array([[kap[i]/2 if i == j else (tau[i]/(z[i]-z[j])).imag for j in range(2*n)] for i in range(2*n)])*np.array([L[a]/n for a in arc])
    sv = np.linalg.svd(K, compute_uv=False); print('N(E), n =', n, ' |K 1| =', np.linalg.norm(K @ np.ones(2*n)), ' log10 singular values', np.round(np.log10(sv), 1))
# lengths of the edges of the tree, by Newton's method for U(z0)-U(x), x on the arc: Re int_{x}^{z0} F dz is constant on the arc,
# and Im int_{x}^{z0} F dz = 0 at the end x of the descent
from scipy.integrate import quad
from scipy.optimize import brentq
des = [Q for br, sg, Q, hh in D if min(hh) < 1e-2]
for Q in des:
    j = int(np.argmin([np.min(abs(X-Q[-1])) for X in E]))
    vv = np.linspace(1e-3, L[j]-1e-3, 4001); zz = sol[j](vv); zz = zz[0]+1j*zz[1]; v0 = vv[np.argmin(abs(zz-Q[-1]))]
    def I(v):
        y = sol[j](v); x = y[0]+1j*y[1]
        # F continued along the segment from z0 to x: F = (z-z0) g(z), g = continuous branch of prod(z-c)^(-1/2)
        def g(s):
            z = z0+s*(x-z0); r = 1
            for cc in c: r = r/(np.sqrt(z0-cc)*np.sqrt((z-cc)/(z0-cc)))
            return s*(x-z0)**2*r
        return quad(lambda s: g(s).real, 0, 1, epsabs=1e-13)[0]+1j*quad(lambda s: g(s).imag, 0, 1, epsabs=1e-13)[0]
    vs = brentq(lambda v: I(v).imag, v0-.05, v0+.05, xtol=1e-13)
    print('arc', 2*j+1, ': horizontal edges', vs, L[j]-vs, ' vertical edge', abs(I(vs).real))
