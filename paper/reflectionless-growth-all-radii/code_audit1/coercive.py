# Curated by Paata Ivanisvili
# Test of Proposition 7.4 (also for s = k, Section 8.1): T_kappa(q) >= c_7 I_kappa[q], c_7 independent of kappa,
# for radial mixtures of Gaussians q >= 0 on R^k. V, W up to the positive constants c_3, c_4. No proof.
import numpy as np
rng=np.random.default_rng(1)
u=np.linspace(-60,60,2401); du=u[1]-u[0]; v=np.exp(u)
def setup(k,s):
    return k+1-s, 2*(k-s)          # alpha, kappa_c
r=np.exp(np.linspace(np.log(1e-4),np.log(80),1500)); lr=np.log(r)
def grad(a,b,k,vv):                 # -d/dr q_v on the grid r, array (len(vv), len(r))
    out=0
    for ai,bi in zip(a,b):
        w=1+4*bi*vv[:,None]; out=out+ai*2*bi*r*w**(-k/2-1)*np.exp(-bi*r**2/w)
    return out
def field(a,b,k,e):                 # int v^{e-1} (-grad q_v) dv
    s=0
    for i in range(0,len(v),200):
        vv=v[i:i+200]; s=s+(vv[:,None]**e*grad(a,b,k,vv)).sum(0)*du
    return s
def T(a,b,k,s,kap):
    al,kc=setup(k,s); q=sum(ai*np.exp(-bi*r**2) for ai,bi in zip(a,b))
    f=field(a,b,k,al/2)*field(a,b,k,(al-kap)/2)*q*r**k
    return np.trapezoid(f,lr)
def I(a,b,k,s,kap):
    al,kc=setup(k,s); kp=kap-kc; sg=np.exp(np.linspace(-40,14,700)); tot=[]
    for x in sg:
        g=grad(a,b,k,np.array([x]))[0]; tot.append(x**((3-kp)/2)*np.trapezoid(abs(g)**3*r**k,lr))
    return np.trapezoid(tot,np.log(sg))
def positive(a,b):
    return (sum(ai*np.exp(-bi*r**2) for ai,bi in zip(a,b))>=-1e-12).all()
for k,s in ((2,1.5),(2,1.8),(2,2.0),(3,2.5),(3,3.0)):
    al,kc=setup(k,s); worst={}
    fam=[([1],[1])]
    while len(fam)<60:
        n=rng.integers(2,5); b=np.exp(rng.uniform(-6,6,n)); a=rng.uniform(-1,1,n); a[np.argmin(b)]=1.0
        if positive(a,b): fam.append((a,b))
    for kp in (0.3,0.1,0.03,0.01,0.001):
        if kc+kp>=al: continue
        rat=[T(a,b,k,s,kc+kp)/I(a,b,k,s,kc+kp) for a,b in fam]
        worst[kp]=(round(min(rat),4),round(rat[0],4))
    print("k,s =",k,s,{kp:tuple(map(float,w)) for kp,w in worst.items()},"(min over 60 q, Gaussian)",flush=True)
