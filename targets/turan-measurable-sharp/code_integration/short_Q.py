# Curated by Paata Ivanisvili
# integrator's own test of the short proof of Theorem Q (auditor's Section 5), one core, numpy only:
# (A) Lemma 6.1(a) of the paper; (B) estimate (6.1) for many choices of v_j, K_j; (C) for J=[0,1], t0=1 and random F, d, r0, r: direct value of
# int log(1/|f/f(1)|) dmu_F - log(1/beta), and the bound (64 z/(pi e (1+z)))^(1/2) (1-pi^2 z^2/15) for m>=2, log 4 for m<=1; (D) the function of z
import numpy as np
rng=np.random.default_rng(7); G=20000; th=(np.arange(G)+.5)*np.pi/G; v=np.sin(th/2)**2; pe=np.pi*np.e
e=0
for _ in range(400):
    tau=rng.random(); R=10**rng.uniform(-2,2); e=max(e,abs(np.mean(abs(v-tau)<R*np.sqrt(v*(1-v)))-2/np.pi*np.arctan(R)))
print('(A) max error',e)
q=0
for _ in range(4000):
    m=rng.integers(1,9); vj=np.sort(rng.random(m)) if rng.random()<.6 else np.linspace(0,1,m+1)[:m]; K=10**rng.uniform(-3,.3)*(np.ones(m) if rng.random()<.5 else rng.random(m)+1e-3)
    X=np.mean(np.max(np.log(np.maximum(1,K[:,None]/abs(v-vj[:,None]))),axis=0)); q=max(q,X/np.sqrt(32*K.sum()/pe))
print('(B) max quotient in (6.1)',q)
w1=-9; w2=-9; cnt=0; kap=0
for _ in range(20000):
    d=10**rng.uniform(-1.7,.7); r0=rng.uniform(0,d/2)*rng.choice([1,.2,1]); s=rng.choice([-1,1]); x=1+s*r0; Z=x+d*np.arange(-int(3/d)-3,int(3/d)+4)
    r=1. if rng.random()<.7 else 10**rng.uniform(-1,1)
    n=int(rng.integers(1,6)); p=np.sort(rng.random(2*n)); iv=[(p[2*i],p[2*i+1]) for i in range(n)]
    if rng.random()<.5:                      # worst sets: parts of the windows around the points of Z
        a=rng.uniform(.05,1)*r0; iv=[(max(0,z-a),min(1,z+a)) for z in Z if z+a>0 and z-a<1]
    iv=[(a,b) for a,b in iv if b-a>1e-9]
    if not iv or r0<1e-6: continue
    L=np.array([b-a for a,b in iv]); be=L.sum(); c=np.concatenate([[0],np.cumsum(L)]); u=v*be; i=np.clip(np.searchsorted(c,u)-1,0,len(iv)-1); t=np.array([a for a,_ in iv])[i]+u-c[i]
    f=lambda t: .5*np.log((1-r)**2+4*r*np.sin(np.pi*(t-x)/d)**2+1e-300)
    val=np.mean(f(1.)-f(t))-np.log(1/be); W=[z for z in Z if z+r0>1e-12 and z-r0<1-1e-12]; m=len(W); z=r0/d; cnt+=1
    if m<=1: w1=max(w1,val-np.log(4))
    else:
        w2=max(w2,val-np.sqrt(64*z/(pe*(1+z)))*(1-np.pi**2*z*z/15)); qq=max(0,-W[0])
        for K in r0*rng.random(5): kap=max(kap,sum(K if zz>=0 else max(K-qq,0) for zz in W)*(1+qq)/(m*K))
print('(C) cases',cnt,' max of value minus bound: m<=1',w1,' m>=2',w2,' max kappa(1+q)/(mK)',kap)
z=np.linspace(1e-6,.5,200001); print('(D) max',np.max(np.sqrt(64*z/(pe*(1+z)))*(1-np.pi**2*z*z/15)),' 4/sqrt(pi e)',4/np.sqrt(pe),' log 4',np.log(4),' G(1/2)',1.5*(1+.65/4)**2-2)
