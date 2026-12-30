# Curated by Paata Ivanisvili
# Test of Lemma 2.3 (key inequality for the canonical measure): random sets E, random poles, also poles in E. Evidence only.
import numpy as np
rng=np.random.default_rng(3)
def canon(a,b,M=4000):
    # nodes/weights of w_E by substitution: on each interval G runs from -1 to 1; use Gauss-Chebyshev in G: x_i(cos th)
    d=(b-a).sum(); e=d/2; K=len(a); th=(np.arange(M)+.5)*np.pi/M; g=np.cos(th)
    # roots of (g-1)prod(x-a)-(g+1)prod(x-b)=0, one in each [a_i,b_i]: bisection
    X=[];W=[]
    for i in range(K):
        lo=np.full(M,a[i]);hi=np.full(M,b[i])
        for _ in range(60):
            x=(lo+hi)/2; T=np.prod([(x-a[k])/(x-b[k]) for k in range(K)],axis=0); G=(T+1)/(T-1)
            up=G>g; hi=np.where(up,x,hi); lo=np.where(up,lo,x)
        x=(lo+hi)/2; T=np.prod([(x-a[k])/(x-b[k]) for k in range(K)],axis=0)
        lt=sum(1/(x-a[k])-1/(x-b[k]) for k in range(K)); Gp=-2*T*lt/(T-1)**2
        X.append(x);W.append(1/(M*Gp)*1/e)     # dw = dg/(pi e sqrt(1-g^2)) * dx/dg ; sum over preimages of 1/G' = e
    return np.concatenate(X),np.concatenate(W)
worst=[-9]*5
for it in range(400):
    K=rng.integers(1,6); p=np.sort(rng.random(2*K)); 
    if rng.random()<.5: p=np.sort(np.concatenate([[c,c+10**rng.uniform(-3,-1)] for c in np.linspace(0,.8,K)+rng.random(K)*.05]))
    a,b=p[::2],p[1::2]
    if np.min(np.diff(p))<1e-5: continue
    d=(b-a).sum(); x,w=canon(a,b); assert abs(w.sum()-1)<1e-3,(w.sum(),a,b)
    N=rng.integers(1,8); mode=rng.integers(0,3)
    if mode==0: z=rng.choice(x,N)-1j*10.**rng.uniform(-6,-1,N)
    elif mode==1: z=np.full(N,rng.choice(x))-1j*10.**rng.uniform(-6,-2)
    else: z=rng.random(N)-1j*rng.random(N)
    q=(1/(x[:,None]-z)).sum(1); tau=N/d*10.**rng.uniform(-4,4)
    I=(w*np.log(np.abs(q-1j*tau))).sum(); B1=np.log(4*N/d)+np.sqrt(tau*d/N); B2=np.log(tau)+3*np.sqrt(N/(tau*d))
    worst[0]=max(worst[0],I-B1); worst[1]=max(worst[1],I-B2)
    # (b) subset A: remove a random part
    o=np.argsort(rng.random(len(x)) if rng.random()<.5 else -np.abs(x-z[0].real)); th=10.**rng.uniform(-3,-.1); c=np.cumsum(w[o]); inB=np.zeros(len(x),bool); inB[o[c<=th]]=True; th=w[inB].sum()
    if th>0:
        kap=10.**rng.uniform(-6,0); C=rng.random()*N/d*1e-2; ta=kap*N/d
        L=(w*np.log(np.abs(q)+C))[~inB].sum(); R=(1-th)*np.log(N/d)+np.log(4)+np.sqrt(kap)+th*np.log(1/kap)+C*C/(2*ta*ta); worst[2]=max(worst[2],L-R)
        C=rng.random()*N/(th*th*d); L=(w*np.log(np.abs(q)+C))[inB].sum(); R=th*(np.log(N/d)+2*np.log(1/th)+4); worst[3]=max(worst[3],L-R)
        worst[4]=max(worst[4],max(w[inB].sum()-np.sqrt(min(1,1e9)),0))
print('largest value of left side minus right side: (a1) %.4f (a2) %.4f (b) %.4f (c) %.4f'%tuple(worst[:4]))
y=np.linspace(0,12,120001); d=np.log(1+np.exp(-2*y))+(np.sinh(y)-y)/np.cosh(y); print('min of log(2/delta)-B(delta): %.4f at delta=%.3f'%(d.min(),1/np.cosh(y[d.argmin()])))
