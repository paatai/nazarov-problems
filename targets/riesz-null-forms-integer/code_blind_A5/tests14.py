# Curated by Paata Ivanisvili
"""Independent floating point tests (not part of the proof).
T1: kernel B=VL as an explicit sum of monomials -> coefficients of C^n (contour |C|=1) -> Fourier integral in t, compared with the formula for m_n.
T2: |B| M^{15} mu^{13} for thin triangles.  T3: I_2(box B)=pi^2 B at one point (triple integral).  T4: minimum of the normalized multipliers on a random grid (30 digits)."""
import numpy as np, mpmath as mp, random, math
from common import *
beta=load(); SA,SB=polys(beta)
def kernel():
    B={}
    for (k,u,v),be in beta.items():
        c=1-u-v; E={}
        for a,b,sg in ((u-H,v-H,1),(v-H,u-H,-1)):
            for key,x in (((a,b,c),sg*(a-b)),((a+1,b,c-1),sg*c),((a,b+1,c-1),-sg*c)): E[key]=E.get(key,0)+x
        for _ in range(k):
            N={}
            for (a,b,c_),x in E.items():
                for (i,j,l),y in (((1,-1,0),1),((-1,1,0),1),((-1,-1,2),1),((0,0,0),-2),((-1,0,1),-2),((0,-1,1),-2)): N[(a+i,b+j,c_+l)]=N.get((a+i,b+j,c_+l),0)+x*y
            E=N
        for key,x in E.items(): B[key]=B.get(key,0)+be*x
    return {k:v for k,v in B.items() if v}
B=kernel(); mp.mp.dps=30
F=lambda x:mp.mpf(x.numerator)/x.denominator
BL=[(F(a),F(b),F(c),F(x)) for (a,b,c),x in B.items()]
def ev(L,P,Q,R): return sum(x*P**a*Q**b*R**c for a,b,c,x in L)
def m_formula(n,tau):
    eta=mp.mpf(tau)/2; w=mp.mpc(mp.mpf(n-1)/2-2,eta); g=mp.gamma(w+.5)/mp.gamma(w); S=lambda T:sum(F(c)*mp.conj(w)**a*w**b for (a,b),c in T.items())
    return tau/mp.factorial(n)*abs(mp.gamma(w))**2*(mp.im(S(SA))+mp.im(S(SB)*g)/mp.sqrt(mp.pi))
def m_quad(n,tau,N=48):
    def bn(t):
        s=0
        for j in range(N): C=mp.e**(2j*mp.pi*(j+mp.mpf(1)/3)/N); s+=ev(BL,mp.e**t,mp.e**(-t),2*mp.cosh(t)-C)*C**(-n)
        return mp.re(s/N)
    h=mp.mpf(1)/16; T=mp.mpf(24)      # trapezoidal rule, integrand analytic and O(e^{-|t|})
    return h*(bn(mp.mpf(0))+2*sum(bn(j*h)*mp.cos(tau*j*h) for j in range(1,int(T/h)+1)))
print('T1 (n,tau): relative difference of quadrature and formula',[(n,tau,mp.nstr(m_quad(n,tau)/m_formula(n,tau)-1,2)) for n,tau in ((0,1.),(1,.5),(2,2.),(3,1.),(4,3.),(5,1.),(7,2.))],flush=True)
r=[]; random.seed(2)
for e in (1e-1,1e-2,1e-3,1e-4,1e-5):
    q=0
    for _ in range(12):
        th=random.uniform(0,math.pi)
        for case in range(2):                          # y-z short, or x-y short; the long side has length 1
            p1=mp.mpf(1); short=mp.mpf(e); third=p1+short**2-2*short*mp.cos(th)
            P,Q,R=(p1,third,short**2) if case==0 else (short**2,p1,third); M=mp.sqrt(max(P,Q,R)); q=max(q,abs(ev(BL,P,Q,R))*M**15*short**13)
    r.append(mp.nstr(q,4))
print('T2 max of |B|M^15 mu^13 for mu/M=1e-1,...,1e-5:',r,flush=True)
box={}
for (a,b,c),x in B.items():
    for key,y in (((a-1,b-1,c),a*b),((a,b-1,c-1),b*c),((a-1,b,c-1),a*c)):
        if x*y: box[key]=box.get(key,0)+x*y
EX=np.array([[float(a),float(b),float(c)] for a,b,c in box]); CO=np.array([float(x) for x in box.values()])
def I2(P,Q,R,n=56,nx=40):
    gx,gw=np.polynomial.legendre.leggauss(n); s=(gx+1)/2; rr=s/(1-s); jac=gw/2/(1-s)**2; xi=np.cos(np.pi*(np.arange(nx)+.5)/nx); tot=0.
    for i in range(n):
        a=rr[i]**2; b=(rr**2)[:,None]; PP=np.full((n,nx),P+a); QQ=np.broadcast_to(Q+b,(n,nx)); RR=R+a+b-2*rr[i]*rr[:,None]*xi[None,:]
        val=np.zeros((n,nx))
        for (ea,eb,ec),x in zip(EX,CO): val+=x*PP**ea*QQ**eb*RR**ec
        tot+=jac[i]*rr[i]*((jac*rr)[:,None]*val).sum()*np.pi/nx
    return 4*np.pi*tot
P,Q,R=1.,1.3,.9; print('T3 I_2(box B)/(pi^2 B) at (1,1.3,0.9):',I2(P,Q,R)/(math.pi**2*float(ev(BL,mp.mpf(P),mp.mpf('1.3'),mp.mpf('.9')))),flush=True)
mn=(9,None)
for _ in range(6000):
    n=random.choice([random.randint(0,12),random.randint(0,60),int(10**random.uniform(1,7))]); x=mp.mpf(n-1)/2; eta=mp.mpf(10)**random.uniform(-3,1.5) if random.random()<.5 else abs(x+1)*mp.tan(random.uniform(.01,1.57)); w=mp.mpc(x-2,eta)
    g=mp.exp(mp.loggamma(w+.5)-mp.loggamma(w)); S=lambda T:sum(F(c)*mp.conj(w)**a*w**b for (a,b),c in T.items()); v=(mp.im(S(SA))+mp.im(S(SB)*g)/mp.sqrt(mp.pi))/eta
    v=v*mp.gamma(6.5)/(abs(w)**2*abs(w+1)**2*(abs(w+2)**2+4)**3.25)/((1+eta**-2) if n in (3,5) else 1)
    if v<mn[0]: mn=(v,(n,float(eta)))
print('T4 smallest normalized multiplier in 6000 random points:',mp.nstr(mn[0],5),mn[1])
