# Curated by Paata Ivanisvili
# Test in floating point (evidence only): the integrand I is written down directly, without the elimination of y, z, s and without the programs verify3.py / search5.py,
# and evaluated at random numbers rho, h, y, z, s, c, v0, w0 that satisfy all constraints of a slab, a band or a strip.  Expected: the largest value is negative.
#   python3 test_direct.py n dir points_per_certificate
import sys, os, json, math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
n=int(sys.argv[1]); d=sys.argv[2]; N=int(sys.argv[3]); rng=np.random.default_rng(7)
qs=math.gamma(n/2+1)/(math.gamma((n+1)/2)*math.sqrt(math.pi)); g=(2+(n-1)*math.sqrt(n+2))/(2*(n+1))
def Tp(q):          # second moment of the density with a linear (n-1)-th root: f(s)=q^(1/(n-1))(1-b s), integral over [0,1] equal to 1/2
    f=lambda b:quad(lambda s:q*(1-b*s)**(n-1),0,1)[0]-.5
    if f(0)<=0: return 1/3
    b=brentq(f,0,1); return 2*quad(lambda s:s*s*q*(1-b*s)**(n-1),0,1)[0]
def Tm(q):          # constant on [0,1-e], linear on [1-e,1]
    m=lambda e:q*(1-e)+quad(lambda s:q*((1-s)/e)**(n-1),1-e,1)[0]-.5
    e=brentq(m,1e-9,1); return 2*(q*(1-e)**3/3+quad(lambda s:s*s*q*((1-s)/e)**(n-1),1-e,1)[0])
worst=-1e9; tot=0; cnt=0; bodies=0
rd=lambda s:[json.loads(z) for z in open(os.path.join(d,s))] if os.path.exists(os.path.join(d,s)) else []
L=[('slab',x) for x in rd('slabs_n%d.txt'%n)]+[('band',x) for x in rd('bands_n%d.txt'%n)]+[('strip',x) for x in rd('strips_n%d.txt'%n)]
for k,x in L:
    q=np.array(x['pw'],float); A,B=np.array(x['A']),np.array(x['B']); A,B=(A+A.T)/2,(B+B.T)/2; de,e=np.array(x['d']),np.array(x['e']); l=x['l']; lc=x['lc']; ga=x['gam']
    for _ in range(40):          # parameters (c,v0,w0) of the certificate
        if k=='slab': c1,c2,v1,v2,o1,o2=x['slab']; c=rng.uniform(c1,c2); v=rng.uniform(v1,v2); o=rng.uniform(o1,o2)
        elif k=='strip': c=rng.uniform(x['c1'],x['c0']); v=rng.uniform(1,min(c**n,x['wm']**(1/3))); o=rng.uniform(1,x['wm']/v**3)
        else: c=rng.uniform(*x['band'][:2]); v=rng.uniform(max(1,qs*c/g),1.45); o=None
        Q=qs*c/v
        if not(.5<Q<=g): continue
        tp,tm=Tp(Q),Tm(Q)
        if k=='band':
            lo=max(1,x['band'][2]**2*(n+2)*tp/v**2,x['wl']/v**3); hi=x['band'][3]**2*(n+2)*tm/v**2
            if hi<=lo: continue
            o=rng.uniform(lo,hi)
        w=o*v**3; r,R=math.sqrt(w/((n+2)*v*tp)),math.sqrt(w/((n+2)*v*tm))
        if r>=1: continue
        bodies+=1
        for _ in range(N):
            rho=r+(R-r)*rng.random()**rng.choice([1,3]); H=min(R,(r*r+math.sqrt((rho*rho-r*r)*(R*R-r*r)))/rho); h=rho+(H-rho)*rng.random()**rng.choice([1,3]); D=1-rho/h; ym=rho**2/r**2-1; zm=R**2/h**2-1
            if ym*zm<=0 or D*D>ym*zm: continue
            y=rng.uniform(D*D/zm,ym) if rng.random()<.7 else ym; s=rng.uniform(D,math.sqrt(y*zm)); z=rng.uniform(s*s/y,zm) if rng.random()<.5 else s*s/y
            b=c/h; G=rho**q-1; dg=q*rho**q
            if k=='slab': G[1]=rho**(n+2)-x['wbar']
            I=G@A@G+y*(dg@B@dg)+(b-1)*(de@G)-b*s*(e@dg)+x['be']*(b-1)**2+ga*b*b*z+(l[0]+lc[0]*(c-1))*(rho**(n-1)-1)+(l[1]+lc[1]*(c-1))*(b-1)+l[2]*(rho**(n+2)-w)+l[3]*(rho**n-v)
            if k=='band': I+=np.array(x['mb'])@G[1:]+x['m0']
            for t,kj in zip(x['ts'],x['k']):
                if rho<t: I+=kj*((n-1)*(t-rho)/rho-y)
            for wj,(a,m) in zip(x['w'],x['wt']): I+=wj*rho**(a-1)*((n-1)*D**m+(a*D**m-m*D**(m-1)*(1-D))*y+m*D**(m-1)*(1-D)*s)
            tot+=1; worst=max(worst,I); cnt+=I>=0
print('n = %d: certificates %d, parameter triples %d, points %d, largest value of the integrand %.3e, values >=0: %d'%(n,len(L),bodies,tot,worst,cnt))
