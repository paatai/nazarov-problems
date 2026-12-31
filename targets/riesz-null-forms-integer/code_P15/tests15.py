# Curated by Paata Ivanisvili
"""Independent tests (mpmath only, not part of the proof). T1: vertex sum at random triangles from the kernel itself. T2: the kernel -> coefficient of C^n by a contour integral -> Fourier integral, compared with the Gamma formula.
T3: size bound for thin triangles. T4: minimum of the normalized multipliers at random points (own evaluation of the Gamma formula)."""
import mpmath as mp, random, json, sys
from fractions import Fraction as Fr
mp.mp.dps=40; H=8
beta=[(k,Fr(u),Fr(v),Fr(b)) for k,u,v,b in json.load(open('form15.json'))]
f=lambda x: mp.mpf(x.numerator)/x.denominator
BT=[(k,f(u),f(v),f(b)) for k,u,v,b in beta]
def L(P,Q,R):
    D=P*P+Q*Q+R*R-2*P*Q-2*Q*R-2*R*P; X=D/(P*Q)
    return sum(b*X**k*(P**(u-H)*Q**(v-H)-P**(v-H)*Q**(u-H))*R**(1-u-v) for k,u,v,b in BT)
def B(P,Q,R):        # B=VL by differentiation along P->e^t P, Q->e^-t Q, C fixed
    C=P+Q-R; g=lambda t: L(P*mp.exp(t),Q*mp.exp(-t),P*mp.exp(t)+Q*mp.exp(-t)-C)
    return mp.diff(g,0,h=mp.mpf(10)**(-12))
def p15(P,Q,R): return ((P+Q-R)*(P*Q)**(-H)+(P+R-Q)*(P*R)**(-H)+(Q+R-P)*(Q*R)**(-H))/2
random.seed(3); worst=0
mp.mp.dps=60
for _ in range(20):
    a=[random.uniform(-1,1) for _ in range(6)]; x=mp.matrix(a[:2]); y=mp.matrix(a[2:4]); z=mp.matrix(a[4:6]); d2=lambda s,t: sum((s[i]-t[i])**2 for i in range(2))
    P,Q,R=d2(x,y),d2(x,z),d2(y,z); S=B(P,Q,R)+B(P,R,Q)+B(Q,R,P); T=28*p15(P,Q,R); scale=abs(B(P,Q,R))+abs(B(P,R,Q))+abs(B(Q,R,P)); worst=max(worst,abs(S-T)/scale)
print("T1: vertex sum, largest relative error",mp.nstr(worst,3),flush=True)
def m_formula(n,tau):
    eta=mp.mpf(tau)/2; z=mp.mpf(n-1)/2+1j*eta; tot=mp.mpf(0)
    for k,u,v,b in BT:
        rg=mp.rgamma(u+v-1)
        if rg==0: continue
        for i in range(k+1):
            if 2*i<=n: tot+=b*mp.binomial(k,i)*mp.mpf(-4)**(k-i)/mp.factorial(n-2*i)*mp.im(mp.gamma(z-i+u)*mp.conj(mp.gamma(z-i+v)))*rg
    return tau*tot
def coef(n,t,rad=mp.mpf('1.2'),N=64):
    # coefficient of C^n of beta(t,C)=B(e^t,e^-t,2cosh t-C), contour |C|=rad
    s=mp.mpc(0); P,Q=mp.exp(t),mp.exp(-t)
    def bt(C): 
        g=lambda q: L(P*mp.exp(q),Q*mp.exp(-q),P*mp.exp(q)+Q*mp.exp(-q)-C); return mp.diff(g,0,h=mp.mpf(10)**(-14))
    for j in range(N):
        C=rad*mp.expjpi(2*mp.mpf(j)/N); s+=bt(C)*mp.expjpi(-2*mp.mpf(j)*n/N)
    return mp.re(s/N)/rad**n
mp.mp.dps=36
for n,tau in ((0,1.0),(0,6.0),(1,0.7),(2,3.0),(3,1.5),(4,2.0),(6,4.0),(9,9.0)):
    ts=[mp.mpf(j)*mp.mpf('0.1') for j in range(0,130)]; val=mp.mpf(0)
    for j,t in enumerate(ts): val+=(1 if j==0 else 2)*coef(n,t)*mp.cos(tau*t)*mp.mpf('0.1')     # trapezoidal rule, even analytic integrand
    print("T2: n=%d tau=%g quadrature %s formula %s"%(n,tau,mp.nstr(val,12),mp.nstr(m_formula(n,mp.mpf(tau)),12)),flush=True)
mp.mp.dps=60
for typ in (0,1):
    r=[]
    for e in (1,2,3,4,5):
        mu=mp.mpf(10)**(-e); th=mp.mpf('1.1'); a=(0,0); 
        if typ==0: x,y,z=(0,0),(mu*mp.cos(th),mu*mp.sin(th)),(1,0)      # x,y close
        else: x,y,z=(0,0),(1,0),(1+mu*mp.cos(th),mu*mp.sin(th))        # y,z close
        d=lambda s,t:(s[0]-t[0])**2+(s[1]-t[1])**2; P,Q,R=d(x,y),d(x,z),d(y,z); r.append(mp.nstr(abs(B(P,Q,R))*mu**14,6))
    print("T3: |B| mu^14 (M about 1), type",typ,r,flush=True)
mp.mp.dps=50; mn=None
for _ in range(1500):
    if random.random()<.6: n=random.randint(0,60); eta=mp.mpf(10)**random.uniform(-3,2)
    else: n=int(10**random.uniform(1,6)); eta=mp.mpf(n)*mp.mpf(10)**random.uniform(-4,1)
    z=mp.mpf(n-1)/2+1j*eta; tot=mp.mpf(0); lr=2*mp.re(mp.loggamma(z)) if n>0 or True else 0
    for k,u,v,b in BT:
        rg=mp.rgamma(u+v-1)
        if rg==0: continue
        for i in range(k+1):
            if 2*i<=n:
                fall=mp.mpf(1)
                for q in range(2*i): fall*=(n-q)
                tot+=b*mp.binomial(k,i)*mp.mpf(-4)**(k-i)*fall*rg*mp.im(mp.exp(mp.loggamma(z-i+u)+mp.conj(mp.loggamma(z-i+v))-lr))
    a2=1+abs(z)**2; val=tot/eta/a2**mp.mpf('3.5')/(1+eta**2/mp.sqrt(a2))**2
    if mn is None or val<mn[0]: mn=(val,n,eta)
print("T4: minimum of the normalized multiplier at 1500 random points",mp.nstr(mn[0],5),"at n=%d eta=%s"%(mn[1],mp.nstr(mn[2],5)))
