# Curated by Paata Ivanisvili
# Possible counterexample to Conjecture M near a k-plane: remove a part of the plane near the maximum point
# and replace it by a part smeared in the normal directions (variance eta^2 in n-k directions).
# nu = c0*plane(size L) - a*G(b,0) + a2*G(b,eta^2), density >=0 if a<=c0.
import sys, numpy as np, warnings; warnings.filterwarnings("ignore")
from scipy.optimize import minimize
k=int(sys.argv[1]); n=int(sys.argv[2]); s=float(sys.argv[3]); seed=int(sys.argv[4]); rng=np.random.default_rng(seed)
L2=float(sys.argv[5]) if len(sys.argv)>5 else 1e8
lt=np.linspace(-16,16,641); taus=np.exp(lt); wt=taus*(lt[1]-lt[0])
mult=np.array([k,n-k])
def comps(p):
    c0,a,a2,b2,e2=p
    S=np.array([[L2,0],[b2,0],[b2,e2]]); dens=np.array([c0,-a,a2])      # density of the in-plane marginal at 0
    m=dens*(S[:,0])**(k/2)                                                # mass (units (2 pi)^{k/2}=1)
    return m,S
def Th(z,t,p):   # z=(|z_plane|, |z_normal|)
    m,S=comps(p); v=t+S
    return t**(-s/2)*np.sum(m*np.prod((t/v)**(mult/2),1)*np.exp(-0.5*(z[0]**2/v[:,0]+z[1]**2/v[:,1])))
ZX,ZY,ZT=[g.ravel() for g in np.meshgrid(np.r_[0,np.geomspace(.05,30,18)],(0,.1,.3,1),np.geomspace(1e-5,1e5,81),indexing='ij')]
TS=np.geomspace(1e-3,1e3,1201)
def Thv(X,Y,T,p):
    m,S=comps(p); out=np.zeros(len(T))
    for i in range(3):
        v0=T+S[i,0]; v1=T+S[i,1]
        out+=m[i]*np.exp(0.5*mult[0]*np.log(T/v0)+0.5*mult[1]*np.log(T/v1)-0.5*(X**2/v0+Y**2/v1)-0.5*s*np.log(T))
    return out
def globalmax(p):
    V=Thv(ZX,ZY,ZT,p); i=int(V.argmax()); return V[i],(ZX[i],ZY[i],ZT[i])
def max0(p):
    V=Thv(0*TS,0*TS,TS,p); i=V[1:-1].argmax()+1; return V[i],TS[i]
def I(p,t0,val):
    m,S=comps(p); S=S/t0; m=m/(val*t0**(s/2)); tot=np.zeros(len(taus))
    q11,q12,q22=1+1/taus,-1/taus,1/taus
    for i in range(3):
        for j in range(3):
            ex=np.zeros(len(taus)); va=np.zeros(len(taus))
            for l in range(2):
                A,B=S[i,l],S[j,l]; det=(1+A*q11)*(1+B*q22)-A*B*q12**2
                ex-=0.5*mult[l]*np.log(det); va+=mult[l]*((1+B*q22)*A+A*q12*B)/det
            tot+=m[i]*m[j]*np.exp(ex)*va
    g=wt*tot*taus**(-(s+3)/2); return g.sum(),np.abs(g).sum()
best=(9,)
for tr in range(4000):
    c0=1-10**rng.uniform(-3,-0.3); a=c0*rng.uniform(0.2,1); a2=a*(1+rng.uniform(-.2,.6)); b2=10**rng.uniform(-1.5,1.5); e2=10**rng.uniform(-3,0.5)
    p=(c0,a,a2,b2,e2); v,t0=max0(p)
    if not 2e-3<t0<5e2: continue
    val,ab=I(p,t0,v)
    if val/ab<best[0] or val<0:
        gv,gz=globalmax(p)
        if gv<=v*(1+1e-6) and val/ab<best[0]: best=(val/ab,val,p,t0,v)
print("k",k,"n",n,"s",s,"best ratio, I, params(c0,a,a2,b2,eta2), t0, value:",best)
