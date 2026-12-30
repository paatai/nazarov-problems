# Curated by Paata Ivanisvili
# Numerical checks for Part C.
# (1) the half-line density u_+^{s'/2} has renormalised field 0 on t>0 and C|t|^{alpha/2} (C>0) on t<0;
# (2) weighted spherical gap (d=2): Rayleigh quotients of random even mean-zero polynomials are >= d+a, equality for x_1;
# (3) eigenvalues of the weighted hemisphere (d=2) with Dirichlet condition on a sector of the equator:
#     the first one has degree < 1 possible, the second one has degree >= 1 (Step 2 of C3); half-plane: first degree alpha/2.
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
from scipy.integrate import quad

def field(t, sp):
    # int_0^oo [k(t-u)-k(-u)] u^{sp/2} du,  k(t)=sgn(t)|t|^{-sp}
    f = lambda u: ((np.sign(t-u)*abs(t-u)**(-sp)) + u**(-sp))*u**(sp/2)
    if t > 0:
        # singularities at u=0 and u=t; substitution u=t(1-+w^{1/(1-sp)}) near u=t
        g = 1/(1-sp)
        I1 = quad(lambda w: (t*w**g)**(-sp)*(t-t*w**g)**(sp/2)*t*g*w**(g-1), 0, 0.5**(1/g), limit=400)[0]      # u in (t/2,t)
        I1b = quad(lambda u: (t-u)**(-sp)*u**(sp/2), 0, t/2, limit=400)[0]
        I2 = quad(lambda w: (t*w**g)**(-sp)*(t+t*w**g)**(sp/2)*t*g*w**(g-1), 0, 1, limit=400)[0]               # u in (t,2t)
        I3 = quad(lambda z: z**(2/(2-sp)-1)*(2/(2-sp))*(z**(2/(2-sp)))**(-sp/2), 0, (2*t)**((2-sp)/2), limit=400)[0]
        # u>2t: cancellation, use u=1/z
        h = lambda z: (-(1/z-t)**(-sp)+(1/z)**(-sp))*(1/z)**(sp/2)/z**2
        I4 = quad(h, 0, 1/(2*t), limit=800)[0]
        return I1+I1b-I2+I3+I4
    a = quad(f, 0, 1, limit=400)[0]
    b = quad(lambda z: f(1/z)/z**2, 0, 1, limit=800)[0]
    return a+b
print("(1) field of u_+^{s'/2}")
for sp in (0.3, 0.5, 0.8):
    al = 2-sp
    r = [field(t, sp) for t in (0.5, 2.0)]
    c = [field(-t, sp)/t**(al/2) for t in (0.5, 1.0, 3.0)]
    print("  s'=%.1f: t>0 values"%sp, ["%.1e"%x for x in r], " t<0: field/|t|^{alpha/2} =", ["%.6f"%x for x in c])

print("(2) Rayleigh quotients on S^2 with weight |y|^a")
rng = np.random.default_rng(1)
gx, gw = np.polynomial.legendre.leggauss(60)
def rayleigh(a, nmax=5):
    # w = sum c_ijk x1^i x2^j y^{2k};  y=r^{p} substitution for the weight
    phi = np.arange(64)*2*np.pi/64
    p = 1/(1+a)
    v = (gx+1)/2; Y = v**p; WY = gw/2*p*v**(p-1)*Y**a            # y in (0,1), weight y^a dy  (dsigma = dy dphi on S^2)
    Yg, Pg = np.meshgrid(Y, phi, indexing='ij'); W = np.repeat(WY[:,None], 64, 1)*2*np.pi/64
    s_ = np.sqrt(1-Yg**2); X1, X2 = s_*np.cos(Pg), s_*np.sin(Pg)
    f = np.zeros_like(X1); g1 = f*0; g2 = f*0; g3 = f*0
    for i in range(nmax):
        for j in range(nmax-i):
            for k in range(3):
                c = rng.normal()/(1+i+j+2*k)**rng.uniform(0, 3)
                f += c*X1**i*X2**j*Yg**(2*k)
                g1 += c*(i*X1**max(i-1, 0))*X2**j*Yg**(2*k); g2 += c*X1**i*(j*X2**max(j-1, 0))*Yg**(2*k)
                if k: g3 += c*X1**i*X2**j*2*k*Yg**(2*k-1)
    m = (f*W).sum()/W.sum(); rad = g1*X1+g2*X2+g3*Yg
    return ((g1**2+g2**2+g3**2-rad**2)*W).sum()/(((f-m)**2)*W).sum()
for a in (-0.2, -0.5, -0.8):
    print("  a=%.1f: d+a=%.2f, min over 300 random functions = %.4f"%(a, 2+a, min(rayleigh(a) for _ in range(300))))

print("(3) hemisphere eigenvalues, Dirichlet on the sector |angle|<th of the equator")
def eigs(alpha, th, n=150, m=360, q=3.0):
    a = 1-alpha
    # psi in [0,pi/2] = latitude, graded: psi = (pi/2)*(i/n)^q ; cells in psi around nodes i=0..n ; pole = one node
    psi = (np.pi/2)*(np.arange(n+1)/n)**q
    mid = (psi[1:]+psi[:-1])/2
    edge = np.concatenate([[0], mid, [np.pi/2]])
    # exact weight integrals over cells: int sin^a cos dpsi = sin^{1+a}/(1+a)
    cell = np.diff(np.sin(edge)**(1+a))/(1+a)
    dphi = 2*np.pi/m; phi = (np.arange(m)+0.5)*dphi-np.pi
    # vertical conductance: 1/int_{psi_i}^{psi_{i+1}} dpsi/(sin^a cos) (harmonic average)
    cond = []
    for i in range(n):
        lo, hi = psi[i], min(psi[i+1], np.pi/2-1e-3*(np.pi/2-psi[n-1]))
        cond.append(1/quad(lambda z: 1/(np.sin(z)**a*np.cos(z)), lo, hi, limit=200)[0])
    # horizontal: int sin^a / cos dpsi over cell / dphi
    hor = []
    for i in range(n):
        lo, hi = edge[i], edge[i+1]
        p = 1/(1+a)
        hor.append(quad(lambda v: np.where(v > 0, (np.sin(v**p)**a)/np.cos(v**p)*p*v**(p-1), p), lo**(1+a), hi**(1+a), limit=200)[0])
    N = n*m+1; idx = lambda i, j: i*m+(j % m) if i < n else n*m
    I = []; J = []; V = []; M = np.zeros(N)
    def add(u, v, c):
        I.extend([u, v, u, v]); J.extend([u, v, v, u]); V.extend([c, c, -c, -c])
    for i in range(n):
        for j in range(m):
            add(idx(i, j), idx(i+1, j), cond[i]*dphi); add(idx(i, j), idx(i, j+1), hor[i]/dphi); M[idx(i, j)] = cell[i]*dphi
    M[N-1] = cell[n]*2*np.pi
    A = sps.csr_matrix((V, (I, J)), shape=(N, N))
    keep = np.ones(N, bool); keep[:m] = ~(np.abs(phi) < th)
    A = A[keep][:, keep]; B = sps.diags(M[keep])
    lam = np.sort(spla.eigsh(A, k=4, M=B, sigma=-0.01, return_eigenvectors=False))
    return [(-(1+a)+np.sqrt((1+a)**2+4*l))/2 for l in lam]      # beta(beta+d-1+a)=lam, d=2
for alpha in (1.2, 1.5, 1.8):
    for th in (0.05, np.pi/4, np.pi/2, 3*np.pi/4, 2.9):
        b = eigs(alpha, th)
        print("  alpha=%.1f th=%.3f degrees:"%(alpha, th), ["%.4f"%x for x in b], "(alpha/2=%.2f)"%(alpha/2) if abs(th-np.pi/2) < 1e-9 else "")
