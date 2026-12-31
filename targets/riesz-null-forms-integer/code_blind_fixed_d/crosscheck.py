# Curated by Paata Ivanisvili
# Consistency: (a) series P(t,phi) of region III and (b) Taylor polynomials of region I against F_l(eta) from the Gamma functions at random points.
import random,math
import region3 as r3, region1 as r1
from region3 import *
from flint import acb_series
random.seed(4)
def direct(F,x,eta):          # x = (l-1)/2 as an arb, eta arb
    ctx.prec=900; G={}
    for u in F.us: G[u]=acb(x+arb(u)/2,eta).gamma()*acb(x+A(F.De)-arb(u)/2,-eta).rgamma()
    s=arb(0)
    for (u,v),c in F.c.items(): s+=c*(G[v].conjugate()*G[u]).imag
    return s
wa=wb=0.0
for i in (0,4,9,12,16):
    F=Form(FILES[i]); kap=4; M=110; ctx.prec=PREC; E=build(F,M)
    for _ in range(6):
        rho=kap*float(F.Amax)*random.uniform(1,40); N0=float(F.De-2)/2; ph=random.uniform(0.02,math.acos(N0/rho)); t=1/arb(rho); y=arb(ph).cos(); N=rho*y; eta=rho*arb(ph).sin()
        ctx.prec=PREC; U=[None,arb(1),2*y]
        for p in range(3,M+1): U.append(2*y*U[-1]-U[-2])
        P=arb(0)
        for n in range(len(E)-1,-1,-1): P=P*t+sum((E[n][p]*U[p] for p in range(1,M+1)),arb(0))
        d=direct(F,N-(A(F.De)-1)/2,eta)*(arb(rho)).__pow__(2*A(F.De)-2*A(F.H)+1)/arb(ph).sin(); wa=max(wa,abs(float(P/d)-1))
    r1.prep(F)
    for _ in range(6):
        l=random.randint(0,40); e0=random.uniform(0.5,40); ctx.prec=r1.PR; G=r1.Gser(F,l,e0,False); f=r1.Fser(F,G); h=0.05*e0*random.uniform(-1,1); s=arb(0)
        for c in reversed(f): s=s*arb(h)+c
        d=direct(F,A(Fr(l-1,2)),arb(e0)+arb(h)); wb=max(wb,abs(float(s/d)-1))
        # Cauchy bound against the true coefficients
        rc=0.6*math.hypot(e0,r1.dists(F,l)[1]) if not r1.dists(F,l)[0] else 0.6*e0; S=r1.sup_circle(F,l,e0,rc,False); ctx.prec=200
        assert all(abs(f[n])*arb(rc)**n<=S for n in range(r1.NT)), (l,e0)
print('largest relative deviation: region III series %.2e, region I Taylor %.2e; Cauchy bounds hold for all %d x %d coefficients'%(wa,wb,30,r1.NT))
