# Curated by Paata Ivanisvili
# check_far.py : check of the integrator for FAR_CONTENTS_v2.md. Floating point, no part of a proof.
# (1) formula (3.2) against numerical integration; (2) the numbers |E(g)| after (3.2); (3) the function of Lemma 1, Step 1:
# V = 0 for x < 0, V = -alpha for x > d, V <= gamma|Im z|, with gamma = (2/pi)alpha/d; (4) Corollary 4: random configurations.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(1230)
I=lambda c: 2*c/np.sqrt(c*c-1)*np.arctan(np.sqrt((c+1)/(c-1)))-np.pi/2
print("(1) largest difference of (3.2) and the integral: %.1e"%max(abs(I(c)-quad(lambda f: np.cos(f)/(c-np.cos(f)),0,np.pi/2)[0]) for c in (1.05,1.2,1.5,2,3,10)))
print("(2) |E(g)| for h_0 = l' = 1, B_+ -> 0, g = 1/3, 1/2, 1, 3/2, 2, 3:",[round(1+2*brentq(lambda d: 2/np.pi*I(1+2*d)-g,1e-9,50),2) for g in (1/3,.5,1,1.5,2,3)])
# (3) V(z) = gamma*|y| + Poisson integral of the boundary values; compare with Re(-i gamma int_0^z (w/(w-d))^{1/2}dw)
d,al=1.3,.7; ga=2/np.pi*al/d; bad=0.; dev=0.
def bv(x):
    x=np.clip(x,0,d); p=np.arcsin(np.sqrt(x/d)); return -ga*d*(p-np.sin(p)*np.cos(p))
tt=(np.arange(200000)+.5)/200000*np.pi-np.pi/2
for _ in range(40):
    x,y=rng.uniform(-2,4),np.exp(rng.uniform(-4,1)); V=ga*y+np.mean(bv(x+y*np.tan(tt)))
    s=(np.arange(20000)+.5)/20000; z=x+1j*y; w=z*s**2; G=np.sqrt(w/(w-d)+0j); G=np.where(G.imag>0,-G,G)
    dev=max(dev,abs(V-np.real(-1j*ga*np.mean(G*2*s)*z))); bad=max(bad,V-ga*y)
print("(3) height at the obstacle %.6f (alpha = %.6f); two formulas differ by <= %.1e; max V - gamma|y| = %.1e (must be <= 0)"%(-bv(np.array([5.]))[0],al,dev,bad))
def M(x,obst,hl,l1,B):
    """M(x) for m of (3.1): J' = [0,l1], obst = list of (left,right,c)"""
    tot=0.
    for sgn in (1,-1):
        rec=0.; val=0.; ev=[]
        for a,b,c in obst:
            near=(a-x) if sgn>0 else (x-b)
            if near>0: ev.append((near,'H',c))
        dj=-x if sgn>0 else x-l1
        if dj>0: ev.append((dj,'J',0))
        for dist,k,c in sorted(ev):
            if k=='H':
                if c>rec: val+=(c-rec)/dist; rec=c
            else:
                f=np.linspace(0,np.pi/2,400); hts=hl*l1/2*np.sin(f)+B; s=dist+l1/2*(1-np.cos(f))
                h=np.maximum(hts,rec); val+=(h[0]-rec)/dist+np.sum(np.diff(h)*2/(s[1:]+s[:-1])); rec=h[-1]
        tot+=val
    return 2/np.pi*tot
n=0; w=-9.; q=0.
while n<150:
    l1=rng.uniform(.5,1.5); h0=rng.uniform(.5,1.5); Q=rng.integers(1,5); X=rng.uniform(1.5,6); D=rng.uniform(.5,1)*X
    obst=[]; p=l1+X; r=-X
    for j in range(Q):
        e=rng.uniform(.05,.6); c=rng.uniform(.01,.12)
        if rng.random()<.5: obst.append((p,p+e,c)); p+=e+D*rng.uniform(1,1.5)
        else: obst.append((r-e,r,c)); r-=e+D*rng.uniform(1,1.5)
    c=max(o[2] for o in obst); B=max(c,rng.uniform(.01,.15)); g=rng.uniform(.4,2.5)
    e0=2/np.pi*(h0*I(1+X/l1)+2*B/X)                       # d_0 >= X'/2, that is c = 1+2(X'/2)/l'
    k1=g-e0-8*c/(np.pi*D); k0=g-4*c/(np.pi*X)
    if k1<=0: continue
    f=lambda rr: 2/np.pi*(h0*I(1+2*rr/l1)+B/rr)-k0
    if f(X/2)>0: continue
    rho0=brentq(f,1e-9,X/2); bound=l1+2*rho0+sum(o[1]-o[0]+4*o[2]/(np.pi*k1) for o in obst)
    lo=min([o[0] for o in obst]+[0])-6*rho0-2; hi=max([o[1] for o in obst]+[l1])+6*rho0+2; xs=np.linspace(lo,hi,6001); dx=xs[1]-xs[0]
    inside=np.array([0<=x<=l1 or any(o[0]<=x<=o[1] for o in obst) for x in xs]); val=np.array([1e9 if ins else M(x,obst,h0,l1,B) for x,ins in zip(xs,inside)])
    E=np.sum(val>=g)*dx; w=max(w,E-bound-4*dx*(Q+1)); q=max(q,E/bound); n+=1
print("(4) Corollary 4, %d random configurations: largest |E(g)| - bound - (grid error) = %.4f (must be <= 0); largest quotient %.3f"%(n,w,q))
