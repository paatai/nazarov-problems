# Curated by Paata Ivanisvili
# Sanity checks for the hostile audit of targets/landis-split-potentials/constructor_A.md (evidence only, the proofs do not use them).
# (1) Lemma 2(a): min over nu of g_nu(E) <= sqrt(2p) for E in the set W, complex V_1.
# (2) Optimality: decay rate of the ground state of the square well tends to sqrt(2p) from below.
# (3) Boundary identity (5.1) for a complex step potential V_1 and a separated solution.
# (4) Formula (2.2): for f = (H-E)g with a given g one has int f psi_j = 0, and int_{-oo}^t k_E(t,s) f(s) ds returns g(t).
# (5) Random complex V_1, |V_1| <= 1: decay rate of localized eigenfunctions never exceeds sqrt(2).
import numpy as np, cmath, math
from scipy.optimize import brentq
rng = np.random.default_rng(1)

def check1(N=200000, p=1.0):
    r = np.sqrt(rng.random(N))*p; w = r*np.exp(2j*np.pi*rng.random(N))
    s = rng.exponential(3.0, N)*(rng.random(N) < .8)
    v = p*np.exp(2j*np.pi*rng.random(N))          # extreme points of the disc |V_1| <= p
    nu = np.sqrt(s+2*p)
    worst = np.max((np.abs(nu**2-(s+w))+p)/(2*nu))   # ess sup over the full disc = |nu^2-E|+p
    print('(1) max over samples of g_nu(E), nu^2=s+2p :', worst, ' sqrt(2p) =', math.sqrt(2*p))

def check2(p=1.0):
    out = []
    for L in (1, 2, 4, 8, 16):
        f = lambda E: math.sqrt(E+p)*math.tan(math.sqrt(E+p)*L)-math.sqrt(p-E)   # even ground state
        up = min(p, -p+(math.pi/(2*L))**2)
        E = brentq(f, -p+1e-14, up-1e-12)
        out.append((L, E, math.sqrt(p-E)))
    print('(2) L, E_L, decay rate:', [(L, round(E, 6), round(a, 6)) for L, E, a in out], ' limit sqrt(2p) =', math.sqrt(2*p))

def transfer(q, h):                       # solves y'' = q y on an interval of length h, constant complex q
    k = cmath.sqrt(q)
    if abs(k) < 1e-12: return np.array([[1, h], [0, 1]], complex)
    return np.array([[cmath.cosh(k*h), cmath.sinh(k*h)/k], [k*cmath.sinh(k*h), cmath.cosh(k*h)]])

def check3():
    h, m = 0.5, 12
    err = 0
    for _ in range(20):
        vals = rng.random(m)*np.exp(2j*np.pi*rng.random(m)); tail = vals[-1]
        a = 9+rng.random()*5                 # spectral value of A
        E = (rng.normal()+1j*rng.normal())
        # theta'' = (a-V1) theta, decaying at +infinity: start from the tail and go back
        kt = cmath.sqrt(a-tail); y = np.array([1, -kt], complex); T = m*h
        ys = [y]
        for j in range(m-1, -1, -1):
            y = np.linalg.solve(transfer(a-vals[j], h), y); ys.append(y)
        ys = ys[::-1]                         # ys[j] = (theta,theta')(j h)
        th0 = ys[0]
        for j0, ic in ((1, (1, 0)), (2, (0, 1))):
            z = np.array(ic, complex); I = 0
            for j in range(m):
                f = lambda t: (transfer(a-vals[j], t)@ys[j])[0]*(transfer(-(vals[j]+E), t)@z)[0]
                x, wt = np.polynomial.legendre.leggauss(24)
                I += sum(wt[i]*f(h*(x[i]+1)/2) for i in range(24))*h/2
                z = transfer(-(vals[j]+E), h)@z
            # tail integral in closed form: theta = th e^{-kt s}, psi = alpha e^{k s}+beta e^{-k s}
            k = cmath.sqrt(-(tail+E)); al = (z[0]+z[1]/k)/2; be = (z[0]-z[1]/k)/2
            I += ys[m][0]*(al/(kt-k)+be/(kt+k))
            rhs = -th0[1] if j0 == 1 else th0[0]
            err = max(err, abs((a+E)*I-rhs)/abs(rhs))
    print('(3) relative error in (5.1), 20 random complex step potentials:', err)

def check4():
    h, T, m = 0.5, 8.0, 32                    # step potential on (-8,8), complex values, |V_1| <= 1
    vals = rng.random(m)*np.exp(2j*np.pi*rng.random(m)); E = 0.7+0.9j
    g = lambda t: np.exp(-t*t)*(1+.5j*t)
    g2 = lambda t: np.exp(-t*t)*((4*t*t-2)*(1+.5j*t)-2j*t)
    x, wt = np.polynomial.legendre.leggauss(20)
    # psi_1, psi_2 with data (1,0), (0,1) at -T (a change of the base point does not change k_E)
    P = np.eye(2, dtype=complex); I = np.zeros(2, complex); err = 0
    for j in range(m):
        a = -T+j*h; q = -(vals[j]+E)
        for i in range(20):
            s = h*(x[i]+1)/2; t = a+s; M = transfer(q, s)@P
            f = -g2(t)-(vals[j]+E)*g(t)
            I += wt[i]*h/2*f*M[0]
        P = transfer(q, h)@P
        val = P[0, 0]*I[1]-P[0, 1]*I[0]       # int_{-oo}^t k_E(t,s) f(s) ds at t = a+h
        err = max(err, abs(val-g(a+h)))
    print('(4) max error of (2.2) at the grid points:', err, ' int f psi_j / size of psi_j:', np.abs(I)/np.abs(P[0]))

def check5(samples=24, N=700, R=22.0):
    x = np.linspace(-R, R, N); dx = x[1]-x[0]; worst = 0; cnt = 0
    for _ in range(samples):
        v = np.exp(2j*np.pi*rng.random())*rng.choice([1.0, rng.random()])
        L = rng.uniform(.8, 7); k = rng.integers(1, 6)
        vals = np.exp(2j*np.pi*rng.random(k)) if rng.random() < .5 else -v*np.exp(1j*rng.normal(0, .4, k))
        vals = vals/np.maximum(1, np.abs(vals))
        V = np.full(N, v, complex); idx = np.abs(x) < L
        V[idx] = vals[np.minimum(((x[idx]+L)/(2*L)*k).astype(int), k-1)]
        H = np.diag(2/dx**2-V)-np.diag(np.ones(N-1)/dx**2, 1)-np.diag(np.ones(N-1)/dx**2, -1)
        E, Q = np.linalg.eig(H)
        for j in range(N):
            q = np.abs(Q[:, j])**2; q /= q.sum()
            if q[np.abs(x) > R-3].sum() < 1e-10:
                rate = cmath.sqrt(-(E[j]+v)).real; rate = abs(rate); worst = max(worst, rate); cnt += 1
    print('(5) localized eigenfunctions found:', cnt, ' largest decay rate:', worst, ' bound sqrt(2) =', math.sqrt(2))

check1(); check2(); check3(); check4(); check5()
