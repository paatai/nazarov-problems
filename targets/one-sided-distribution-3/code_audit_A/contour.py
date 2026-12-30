# Curated by Paata Ivanisvili
# Hostile audit of N130: (1) the shifted-contour representation in Proposition 5 (signs, direction of the shift) for an explicit g;
# (2) the bounds (4.2) for the entire function chi_X^ at complex points in the closed upper half-plane; (3) Proposition 8's formula.
import mpmath as mp, itertools, random
mp.mp.dps = 30
M = 1; N0 = int(mp.ceil(8*M)); kap = 1+mp.log(N0); lam = mp.pi/(2*mp.e*kap); gam = lam/30
l = [1/(2*kap*k) for k in range(1, N0+1)]
sums = []
for S in itertools.product([0,1], repeat=N0):
    sums.append((mp.fsum(l[i] for i in range(N0) if S[i]), (-1)**sum(S)))
den = mp.factorial(N0)*mp.fprod(l)
def cdf(s):                       # P(sum l_k U_k <= s)
    if s <= 0: return mp.mpf(0)
    if s >= mp.fsum(l): return mp.mpf(1)
    return mp.fsum(sg*(s-t)**N0 for t, sg in sums if s > t)/den
def theta(x): return cdf(-mp.mpf(1)/2-x)      # = int_x^infty h
def hhat(z):
    r = mp.exp(1j*mp.pi*z)
    for lk in l:
        w = 2j*mp.pi*lk*z
        r *= mp.expm1(w)/w if abs(w) > mp.mpf(10)**(-15) else 1+w/2
    return r
def chihat(z, X): return (hhat(4*X*z)-hhat(X*z))/(2j*mp.pi*z)
def Omega(t):
    return mp.exp(1-lam*t) if t <= N0/lam else mp.exp(-N0)*(N0/(lam*t))**N0
# (2)
random.seed(1); worst = 0
for _ in range(4000):
    r = mp.mpf(10)**random.uniform(-2, 4); ph = random.uniform(0, 1)*mp.pi
    z = r*mp.expj(ph); X = 1
    worst = max(worst, abs(chihat(z, X))/(4*X*min(1,Omega(X*r)) if Omega(X*r)<1 else 4*X))
print("max |chi_X^|/(4X Omega) on random points of the upper half-plane:", mp.nstr(worst, 8))
# (1)
X = mp.mpf(1); c = mp.mpf('0.7'); xi1 = mp.mpf('-0.4')
def g(x): return mp.exp(-c*(x+2*X)+2j*mp.pi*xi1*x) if x >= -2*X else 0
def ghat(z): return mp.exp(4j*mp.pi*X*(z-xi1))/(c+2j*mp.pi*(z-xi1))
for H, u, xi in [(mp.mpf(0), mp.mpf('0.2'), mp.mpf('-0.9')), (mp.mpf('0.0079'), mp.mpf('0.2'), mp.mpf('-1.7')), (mp.mpf('0.0079'), mp.mpf(1), mp.mpf('0.3'))]:
    br = [-2*X, -X] + [-X+X*k/8 for k in range(1, 5)]
    lhs = mp.quad(lambda x: theta(x/X)*g(x)*mp.exp(-2j*mp.pi*x*(xi-1j*H)), br)
    RX = N0/(lam*X)
    def integrand(s):
        et = u/X+gam*min(abs(s), RX); d = gam*mp.sign(s) if abs(s) < RX else 0
        return ghat(xi+s-1j*(H+et))*chihat(-s+1j*et, X)*(1-1j*d)
    pts = [-900,-300,-100,-RX]+[-40+4*k for k in range(21)]+[RX,100,300,900]
    pts = sorted(set([mp.mpf(p) for p in pts]))
    rhs = mp.quad(integrand, pts)
    print("H,u,xi=", mp.nstr(H,4), mp.nstr(u,3), mp.nstr(xi,3), " P^(xi-iH)=", mp.nstr(lhs,12), " contour integral=", mp.nstr(rhs,12), " diff=", mp.nstr(abs(lhs-rhs),3))
