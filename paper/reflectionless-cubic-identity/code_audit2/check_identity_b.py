# Curated by Paata Ivanisvili
# Evidence only. Independent test of Theorem 7(b) in d = 3.
# Density: a signed sum of Gaussians with centres on the x_3-axis, so p and grad p are explicit
# (Kummer's function), only the harmonics with m = 0 occur, and all orders l occur.
#  (A) the multiplier: (1-s') * int e^{-(a+i xi)t} (q_l(t)-|S| 1_{l=0}) dt/(1-s') = C_1 k_l(xi)
#  (B) Q_0(rho) = sum_l int beta_l |M_l|^2 d xi
import numpy as np
from numpy.polynomial.legendre import leggauss, legval
from scipy.special import hyp1f1, gamma, loggamma
d = 3

def k_l(l, xi, s, kap):
    sig = s + kap/2
    return np.exp(loggamma((l+sig+1j*xi)/2) + loggamma((l-1+kap/2-1j*xi)/2)
                  - loggamma((l+d-sig-1j*xi)/2) - loggamma((l+d+1-kap/2+1j*xi)/2))

def beta(l, xi, s, kap):
    sp = s + kap
    c = np.pi**(d/2-1)*gamma((d+1-sp)/2)/(2*(sp-1)*gamma((sp-1)/2))
    return c*xi*k_l(l, xi, s, kap).imag

U, WU = leggauss(400)

def test_A(l, xi, s, kap):
    sp = s + kap; a = 1 - kap/2
    C1 = np.pi**(d/2)*gamma((d+1-sp)/2)/gamma((sp-1)/2)
    # q_l(t) = 2 pi int |e^t w - w'|^{1-s'} P_l(u) du; substitution near u = 1 to resolve the peak
    y, wy = leggauss(200)
    def ql(t):
        # 1-u = 2 v^4, v in (0,1)
        v = (y+1)/2; w = wy/2
        om = 2*v**4; jac = 8*v**3
        r2 = (np.expm1(t))**2 + 2*np.exp(t)*om
        P = legval(1-om, [0]*l+[1])
        return 2*np.pi*np.sum(w*jac*P*r2**((1-sp)/2)) - (4*np.pi if l == 0 else 0)
    # t = +- z^3 near 0
    tot = 0
    z, wz = leggauss(240)
    T = 6.0; e0 = 2 if l == 0 else l          # q_l(t) - |S| 1_{l=0} = c e^{e0 t}(1+O(e^{2t})) for t -> -infinity
    for sg in (1, -1):
        for lo, hi in (((0, 1), (1, 2), (2, 3.2)) if sg == 1 else ((0, 1), (1, T**(1/3)))):
            zz = lo+(hi-lo)*(z+1)/2; ww = wz*(hi-lo)/2
            for zi, wi in zip(zz, ww):
                t = sg*zi**3
                tot += wi*3*zi**2*ql(t)*np.exp(-(a+1j*xi)*t)
    tot += ql(-T)*np.exp(T*(a+1j*xi))/(e0-a-1j*xi)
    return tot, C1*k_l(l, xi, s, kap)

def field(X, Z, s_exp, G):
    """potential V = |.|^{1-s_exp} * rho and its gradient at points (X,0,Z); G = list (coef, centre, width)"""
    al = s_exp - 1
    V = 0; VX = 0; VZ = 0
    for c, z0, tau in G:
        R2 = X**2 + (Z-z0)**2; q = R2/(2*tau**2)
        A = c*(2*tau**2)**(-al/2)*gamma((d-al)/2)/gamma(d/2)
        V = V + A*hyp1f1(al/2, d/2, -q)
        dF = -A*(al/2)/(d/2)*hyp1f1(al/2+1, d/2+1, -q)/(tau**2)   # derivative w.r.t. (R2/2)
        VX = VX + dF*X; VZ = VZ + dF*(Z-z0)
    return V, VX, VZ

def rho(X, Z, G):
    return sum(c*(2*np.pi*tau**2)**(-1.5)*np.exp(-(X**2+(Z-z0)**2)/(2*tau**2)) for c, z0, tau in G)

def Q_at(z, s, kap, G, nt=700, nu=160, X0=0.0):
    """Q_x(rho) at x = (0,0,z)"""
    sp = s + kap
    v = np.linspace(-26, 3.2, nt); h = v[1]-v[0]; r = np.exp(v)
    u, wu = leggauss(nu)
    R, UU = np.meshgrid(r, u, indexing='ij')
    X = R*np.sqrt(1-UU**2); Z = z + R*UU
    V, VX, VZ = field(X, Z, sp, G)
    V0 = field(np.array([0.0]), np.array([z]), sp, G)[0][0]
    p = V/(1-sp); p0 = V0/(1-sp); px = VX/(1-sp); pz = VZ/(1-sp)
    integrand = (X*px + (Z-z)*pz - (1-kap/2)*(p-p0))*rho(X, Z, G)*R**(-s-1)*R**3
    return 2*np.pi*h*np.sum(integrand*wu[None, :])

def rhs_B(s, kap, G, L=14):
    sig = s + kap/2
    v = np.linspace(-60, 3.2, 2600); h = v[1]-v[0]; r = np.exp(v)
    u, wu = leggauss(160)
    R, UU = np.meshgrid(r, u, indexing='ij')
    f = rho(R*np.sqrt(1-UU**2), R*UU, G)
    xi = np.linspace(-60, 60, 6001); dxi = xi[1]-xi[0]
    tot = 0; parts = []
    E = np.exp(-1j*np.outer(xi, v))
    for l in range(L):
        P = legval(u, [0]*l+[1])*np.sqrt((2*l+1)/(4*np.pi))
        hl = 2*np.pi*(f*P[None, :]*wu[None, :]).sum(1)*r**(3-sig)
        M = E @ hl*h
        x2 = np.where(np.abs(xi) < 1e-12, 1e-6, xi)
        val = np.sum(beta(l, x2, s, kap)*np.abs(M)**2)*dxi
        tot += val; parts.append(val)
    return tot, parts

if __name__ == '__main__':
    print('(A) multiplier: numerical integral and C_1 k_l(xi)')
    for (s, kap, l, xi) in ((1.2, 0.5, 0, 0.7), (1.2, 0.5, 1, 1.3), (1.4, 1.1, 0, 2.0), (1.4, 1.1, 2, 0.4), (1.7, 0.4, 3, 1.1), (1.3, 1.35, 1, 0.9)):
        a, b = test_A(l, xi, s, kap)
        print(s, kap, l, xi, np.round(a, 6), np.round(b, 6), 'rel. error %.1e' % (abs(a-b)/abs(b)))
    print('(B) Q_0 and the sum of squares')
    Gs = [[(1.0, 0.3, 0.5), (0.7, -0.8, 0.35), (-0.4, 1.1, 0.6)], [(1.0, 0.0, 1.0)], [(1.0, 0.9, 0.3), (1.3, -0.2, 0.25)]]
    for G in Gs:
        for (s, kap) in ((1.2, 0.5), (1.4, 1.1), (1.3, 1.35)):
            q = Q_at(0.0, s, kap, G); t, parts = rhs_B(s, kap, G)
            print(s, kap, '%.6f %.6f' % (q, t), 'rel. error %.1e' % (abs(q-t)/abs(q)), 'all terms >= 0:', min(parts) >= 0)
