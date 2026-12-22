# Curated by Paata Ivanisvili.  Independent checks (evidence only):
# (A) volume formula (4.1)/(4.2) from the geometric definition, no Fourier transform;
# (B) the ellipsoid (Gaussian) form of the product formula; (C) the bilinear identity (6.4);
# (D) the case k=1 of (4.2) against the determinant formula |IK| = (2/n) int_{K^n} delta(det).
import numpy as np, math
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma, kv
rng = np.random.default_rng(12345)
lam = lambda n, z: math.pi**(n/2-z)*gamma(z/2)/gamma((n-z)/2)
kap = lambda d: math.pi**(d/2)/gamma(1+d/2)

# (A) n=3, k=1, l=3.  K = body of revolution, not convex. |I_1K| directly from sections (|I_1K cap line| = |K cap perp|),
# against (1/n) int_S f (F*F) dtheta * (k/(n-k))^3 with f = rho^2, F = |x|^{-2} f(x/|x|) (this is (4.1) with l=3).
rho = lambda c: 1+0.45*np.cos(3*np.pi*c**2)            # function of c = cos(angle to e_3), even
g, w = leggauss(400)
ph = (np.arange(400)+.5)*2*np.pi/400
def rhoL(c):                                           # 2 rho_L(theta) = area of K cap theta^perp
    s = np.sqrt(1-c*c)
    return 0.5*np.mean(0.5*rho(s*np.cos(ph))**2)*2*np.pi
vL = 2*np.pi/3*np.sum(w*np.array([rhoL(c)**3 for c in g]))
vK = 2*np.pi/3*np.sum(w*rho(g)**3)
# F*F(theta) = int |theta-y|^{-2} f |y|^{-2} f dy: spherical coordinates around the segment [0,theta] (bipolar angles) remove both
# singularities: in the half-planes through the axis theta, with a = angle at 0 and b = angle at theta, dy/(r1^2 r2^2) = da db dphi.
def conv(c, na=160, npn=160):
    th = np.array([math.sqrt(1-c*c), 0, c]); e1 = np.array([c, 0, -math.sqrt(1-c*c)]); e2 = np.array([0, 1., 0])
    x, wx = leggauss(na); a = (x+1)*np.pi/2; wa = wx*np.pi/2
    p = (np.arange(npn)+.5)*2*np.pi/npn; tot = 0.0
    for ai, wi in zip(a, wa):
        b = (x+1)*(np.pi-ai)/2; wb = wx*(np.pi-ai)/2   # triangle with angles ai at 0, b at theta
        # direction of y from 0: cos ai th + sin ai u ; direction of theta-y : cos b th - sin b u
        cp = np.cos(p)
        d1 = math.cos(ai)*th[2]+math.sin(ai)*(cp*e1[2])            # third coordinate of direction of y
        d2 = np.cos(b)[:, None]*th[2]-np.sin(b)[:, None]*(cp*e1[2])
        tot += wi*np.sum(wb[:, None]*(rho(d1)**2)[None, :]*rho(d2)**2)*2*np.pi/npn
    return tot
gg, ww = leggauss(60)
I = 2*np.pi*np.sum(ww*rho(gg)**2*np.array([conv(c) for c in gg]))
print("(A) n=3,k=1: |I_1K| from sections %.8f, from the multilinear formula %.8f; |I_1B_K| = %.8f" % (vL, I/3/8, kap(3)*(kap(2)*(vK/kap(3))**(2/3)/2)**3))

# (B) ellipsoids: int_S prod q_{B_i}^{-k_i/2} as a determinant integral, n=6, k=(2,1,3)
def spd(n, s=1.0):
    X = rng.normal(size=(n, n)); Q, _ = np.linalg.qr(X); return Q@np.diag(np.exp(s*rng.uniform(-1, 1, n)))@Q.T
n = 6; ks = (2, 1, 3); Bs = [spd(n) for _ in ks]
x, wx = leggauss(260); u = 22*x; wu = 22*wx            # u_i = exp(2 u)
tot = 0
for a, wa in zip(u, wu):
    M = Bs[0]+math.exp(2*a)*Bs[1]
    D = np.linalg.eigvals(np.linalg.solve(M, Bs[2])).real; d0 = np.linalg.det(M)
    val = np.exp(2*u*ks[2]/2)*2*(d0*np.prod(1+np.exp(2*u)[:, None]*D[None, :], axis=1))**-.5
    tot += wa*2*math.exp(2*a*ks[1]/2)*np.sum(wu*val)
lhs = 2*np.prod([math.pi**(k/2)/gamma(k/2) for k in ks])*tot
N = 4000000; Z = rng.normal(size=(N, n)); q = np.ones(N)
for k, B in zip(ks, Bs): q *= np.einsum('ij,jk,ik->i', Z, B, Z)**(-k/2)
q *= np.sum(Z*Z, axis=1)**(n/2)
print("(B) n=6, k=(2,1,3): determinant integral %.6f, Monte Carlo on the sphere %.6f +- %.6f" % (lhs, n*kap(n)*q.mean(), n*kap(n)*q.std()/math.sqrt(N)))

# (C) identity (6.4) for F = q_A^{-(n-k)/2}, Gamma = q_C^{-(n-k)/2}, n=2N, N=2, k=1.3 (non-integer)
def rhs64(N, k, A, C, m=48, nr=120):
    n = 2*N; be = (n-k)/2
    t = (np.arange(m)+.5)*2*np.pi/m; E = np.stack([np.cos(t), np.sin(t)], 1)
    nu = (N-k)/2; c0 = 2*math.pi**be/gamma(be)
    def ft(P, Qm, R):      # w -> (P+2Q.w+w.Rw)^{-be}: centre, c^2, inverse matrix, det^{-1/2}
        Ri = np.linalg.inv(R); a = -Ri@Qm; c2 = P-Qm@Ri@Qm; return a, c2, Ri, abs(np.linalg.det(R))**-.5
    x, wx = leggauss(nr); r = np.exp(11*x-8.5); wr = 11*wx*r
    tot = 0
    A11, A12, A22 = A[:N, :N], A[:N, N:], A[N:, N:]; C11, C12, C22 = C[:N, :N], C[:N, N:], C[N:, N:]
    def hat(a, c2, Ri, dt, xi, r):
        # FT of (c2 + (w-a).R(w-a))^{-be} at r*xi : 2 pi^be/Gamma(be) dt * (|.|/c)^{be-N/2} K_{N/2-be}(2 pi c |.|), |.|^2 = r^2 xi.Ri xi
        s = r*math.sqrt(xi@Ri@xi); c = math.sqrt(c2)
        return c0*dt*(s/c)**nu*kv(nu, 2*np.pi*c*s)*np.exp(-2j*np.pi*r*(a@xi))
    # Bessel: int_0^inf t^{be-1-N/2} exp(-pi t c^2 - pi s^2/t) dt = 2 (s/c)^{be-N/2} K_{be-N/2}(2 pi c s)
    for e in E:
        d1 = ft(e@A11@e, A12.T@e, A22)
        for z in E:
            d2 = ft(z@C22@z, C12@z, C11)
            tot += np.sum(wr*r**(k-1)*hat(*d1, z, r)*hat(*d2, e, r))
    return tot*(2*np.pi/m)**2
A, C = spd(4, .6), spd(4, .6); k = 1.3
rhs = rhs64(2, k, A, C); N = 4000000; Z = rng.normal(size=(N, 4)); r2 = np.sum(Z*Z, 1)
Ai = np.linalg.inv(A)
v = lam(4, k)*np.linalg.det(A)**-.5*np.einsum('ij,jk,ik->i', Z, Ai, Z)**(-k/2)*np.einsum('ij,jk,ik->i', Z, C, Z)**(-(4-k)/2)*r2**2
print("(C) N=2, k=1.3: right side of (6.4) %.6f %+.1ei, left side (Monte Carlo) %.6f +- %.6f" % (rhs.real, rhs.imag, 4*kap(4)*v.mean(), 4*kap(4)*v.std()/math.sqrt(N)))

# (D) unit ball, n=3: int_{B^3} delta(det(x,y,z)) = |B_2^2| int int_{B^2} dy dz/|y x z| = pi |B|^2 (E 1/|y|)^2 E(1/sin) = pi |B|^2 (3/2)^2 pi/2
print("(D) n=3, unit ball: int delta(det) = %.8f, (n/2)|IB| = %.8f" % (math.pi*kap(3)**2*2.25*math.pi/2, 1.5*kap(3)*math.pi**3))
