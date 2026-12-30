# Curated by Paata Ivanisvili
# Check of the algebra behind (8.2): synthetic c(r), X(r), E(r); pure Python (Simpson rule).
# LHS = sum_xi psi^(xi) Q(h_{-xi},h_xi) with V = E+2P, V' = E'+2E, P' = E (chi_1 = 1), cut off by chi(r).
# RHS = int chi [psi Im(conj(e)e') - (1/2) d_{iX} psi |e|^2] + E-term + terms with chi'.
import cmath, math
N = 40000; a, b = 0.0, 3.0; H = (b-a)/N
def c(r):  return 0.8+0.5*math.sin(1.7*r)+1j*(0.4*math.cos(2.1*r)-0.1)
R = [a+H*i for i in range(N+1)]
def cum(f):
    out = [0j]*(N+1)
    for i in range(N):
        rm = R[i]+H/2
        out[i+1] = out[i]+H*(f(R[i])+4*f(rm)+f(R[i+1]))/6
    return out
A1 = cum(lambda r: 1-c(r).conjugate())               # log X = int (1-conj c)
X = [0.7*cmath.exp(0.3j+v) for v in A1]
def simp(v): return H/3*(v[0]+v[-1]+4*sum(v[1:-1:2])+2*sum(v[2:-1:2]))
def cumv(v):                                          # cumulative integral of samples (4th order)
    out = [0j]*(N+1)
    for i in range(N):
        if 0 < i < N-1: out[i+1] = out[i]+H*(-v[i-1]+13*v[i]+13*v[i+1]-v[i+2])/24
        else: out[i+1] = out[i]+H*(v[i]+v[i+1])/2
    return out
u = [0.2+0.1j+v for v in cumv(X)]; u0 = 0.5+0.3j
def Ef(r):  return cmath.exp((-0.4+1.3j)*r+0.3*math.sin(2*r)*1j)*(1+0.2*r*r)
def Edf(r): return Ef(r)*((-0.4+1.3j)+0.6j*math.cos(2*r))+cmath.exp((-0.4+1.3j)*r+0.3*math.sin(2*r)*1j)*0.4*r
def chi(r): 
    t = (r-a)/(b-a); return math.sin(math.pi*t)**4
def chid(r):
    t = (r-a)/(b-a); return 4*math.sin(math.pi*t)**3*math.cos(math.pi*t)*math.pi/(b-a)
C = [c(r) for r in R]; w = [math.exp(2*r)/abs(X[i])**2 for i, r in enumerate(R)]
E = [Ef(r) for r in R]; Ed = [Edf(r) for r in R]
xis = [(0.7+0.2j, 0.3-0.4j), (-0.7-0.2j, 0.3+0.4j), (0.1-0.9j, 0.25+0.1j), (-0.1+0.9j, 0.25-0.1j), (0j, 0.6+0j)]
def fam(xi):
    ex = [cmath.exp(xi*(u[i]-u0)) for i in range(N+1)]
    Ex = [E[i]*ex[i] for i in range(N+1)]; Exd = [(Ed[i]+xi*X[i]*E[i])*ex[i] for i in range(N+1)]
    Px = [v+(0.37-0.2j)*(1+xi) for v in cumv(Ex)]
    return Ex, Exd, Px
L = 0; ET = 0; BD = 0
for xi, ph in xis:
    E1, E1d, P1 = fam(-xi); E2, E2d, P2 = fam(xi)
    f = []; g = []; bd = []
    for i in range(N+1):
        V1 = E1[i]+2*P1[i]; V1d = E1d[i]+2*E1[i]; V2 = E2[i]+2*P2[i]; V2d = E2d[i]+2*E2[i]; ci = C[i].imag
        f.append(chi(R[i])*w[i]*(V1.conjugate()*V2d-V2*V1d.conjugate()+2j*ci*V1.conjugate()*V2)/2j)
        g.append(chi(R[i])*w[i]*(4*ci*P1[i].conjugate()*P2[i]+(2/1j)*((1-C[i].conjugate())*P1[i].conjugate()*E2[i]-(1-C[i])*E1[i].conjugate()*P2[i])))
        bd.append(-(1/1j)*chid(R[i])*w[i]*(P1[i].conjugate()*E2[i]-P2[i]*E1[i].conjugate()))
    L += ph*simp(f); ET += ph*simp(g); BD += ph*simp(bd)
m = []
for i in range(N+1):
    psi = sum(ph*cmath.exp(2j*(xi*(u[i]-u0)).imag) for xi, ph in xis)
    dpsi = sum(ph*2j*(xi*1j*X[i]).imag*cmath.exp(2j*(xi*(u[i]-u0)).imag) for xi, ph in xis)
    e2 = w[i]*abs(E[i])**2; im = e2*((Ed[i]/E[i]).imag+C[i].imag)
    m.append(chi(R[i])*(psi*im-0.5*dpsi*e2))
S = simp(m)+ET+BD
print("LHS", L); print("RHS", S); print("difference", abs(L-S), " size of E-term", abs(ET), " main", abs(simp(m)))
