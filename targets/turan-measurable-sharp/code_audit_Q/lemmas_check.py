# Curated by Paata Ivanisvili
# Lemma 7 (identity, estimate of X), Lemma 8 (monotone in tau, P concave, bound for P), Step 3 (size of the K_j), Step 1/2 facts
import numpy as np
from math import *
rng=np.random.default_rng(5); bad=0
# --- identity omega{|v-tau|<R sqrt(v(1-v))} = (2/pi) arctan R : exact interval (l-psi,l+psi) and brute force
M=200000; th=(np.arange(M)+.5)*pi/M; v=np.sin(th/2)**2; sq=np.sin(th)/2
err=0
for _ in range(400):
    tau=rng.choice([0,1,rng.random(),rng.random()**6,1-rng.random()**6]); R=float(np.exp(rng.normal(0,2.5)))
    err=max(err,abs(np.mean(np.abs(v-tau)<R*sq)-2/pi*atan(R)))
print('Lemma 7 identity: max error of brute force (grid %d): %.2e'%(M,err)); bad+=err>3e-5
# --- estimate X <= 2 sqrt(8 kappa/(pi e)), adversarial
def X(vj,K): 
    g=np.zeros(M)
    for a,k in zip(vj,K):
        if k>0: g=np.maximum(g,np.log(k/np.maximum(np.abs(v-a),1e-300)))
    return g.mean()
M2=4000; best=0
def Xs(vj,K,vv):
    A=np.log(np.maximum(K[:,None],1e-300)/np.maximum(np.abs(vv[None,:]-vj[:,None]),1e-300)); return np.maximum(A.max(0),0).mean()
vv=np.sin((np.arange(M2)+.5)*pi/(2*M2))**2; rec={}
for m in (1,2,3,4,6,10):
    for kap in (.05,.2,.43,.7,1.,2.):
        b=0
        for tr in range(12):
            a=rng.random(m); w=rng.dirichlet(np.ones(m)); val=Xs(a,kap*w,vv); st=.3
            for it in range(250):
                a2=np.clip(a+rng.normal(0,st,m)*(rng.random(m)<.6),0,1); w2=np.abs(w+rng.normal(0,st*.3,m)); w2/=w2.sum()
                x=Xs(a2,kap*w2,vv)
                if x>val: a,w,val=a2,w2,x
                elif it%30==29: st*=.7
            b=max(b,val)
        rec[m,kap]=b/(2*sqrt(8*kap/(pi*e)))
print('sup of X / (2 sqrt(8 kappa/(pi e))) found, by m and kappa:'); 
for m in (1,2,3,4,6,10): print('  m=%2d:'%m,' '.join('%.3f'%rec[m,k] for k in (.05,.2,.43,.7,1.,2.)))
bad+=max(rec.values())>1
# --- Lemma 8
def L(tau,K): return np.maximum(np.log(K/np.maximum(np.abs(v-tau),1e-300)),0).mean()
for K in (.03,.1,.24,.2648,.4,.5,.8,1.3):
    a=[L(t,K) for t in np.linspace(0,.5,26)]; P=a[0]; bad+= not all(a[i+1]<=a[i]+2e-5 for i in range(25))
    if K<1: ub=4*sqrt(K)/pi*(1+((1-K)**-.5-1)/9); bad+= P>ub+1e-5; print('  K=%.4f P=%.5f bound=%.5f  L(1/2)=%.5f'%(K,P,ub,a[-1]))
# --- Step 3: (5.4), claims on K_j, random admissible configurations
s=.36; w1=0; cnt=0
for _ in range(200000):
    z=.5*rng.random() if rng.random()<.8 else .5; m=int(rng.integers(2,30)); d=(1+rng.random())/(m-1+z)*rng.random(); r0=z*d
    # zeros <= 1-r0, spaced d, first one > -r0, exactly m of them
    lo=(m-1)*d+1e-15-r0; hi=min(1-r0,m*d-r0)   # x_m in (lo,hi]
    if hi<=lo: continue
    xm=lo+(hi-lo)*rng.random(); x1=xm-(m-1)*d; p0=max(0,-x1); cnt+=1
    c=min(r0,s*d); c0=min(z,s)/(m-1+z); SK=(m-1)*c+(max(c-p0,0) if x1<0 else c)
    assert (m-1)*d+r0<=1+p0+1e-12 and p0<r0
    w1=max(w1,SK-m*c0); bad+= c>(1+p0)*c0+1e-12
    # simplified version: for every K in (0,r0]: kappa_K <= m K/(1+p0), and m r0/(1+p0) <= 2z/(1+z)
    K=r0*rng.random() if rng.random()<.7 else r0
    kap=(m-1)*K+(max(K-p0,0) if x1<0 else K); bad+= kap>m*K/(1+p0)+1e-12; bad+= m*r0/(1+p0)>2*z/(1+z)+1e-12
print('Step 3: %d configurations, max(sum K_j - m c_0) = %.2e'%(cnt,w1)); bad+=w1>1e-12
print('violations:',bad)
