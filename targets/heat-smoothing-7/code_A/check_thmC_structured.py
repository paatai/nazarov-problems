# Curated by Paata Ivanisvili
# Theorem C and Lemma 2, 4 on structured functions (tails, bumps minus low degree parts, thresholds), n<=8, and integrated form of Theorem A
import numpy as np
rng=np.random.default_rng(11); w={}
def upd(k,v): w[k]=max(w.get(k,-1e9),float(v))
for n in (3,5,7,8):
    M=2**n; S=np.array([bin(i).count('1') for i in range(M)]); fl=[np.arange(M)^(1<<i) for i in range(n)]
    def wht(u):
        u=u.copy().astype(float); h=1
        while h<M:
            u=u.reshape(-1,2*h); a,b=u[:,:h].copy(),u[:,h:].copy(); u=np.concatenate([a+b,a-b],1).ravel(); h*=2
        return u
    mul=lambda u,m:wht(m*wht(u))/M; D=lambda i,u:(u-u[fl[i]])/2; wt=S
    for tr in range(60):
        d=rng.integers(1,n+1); kind=rng.integers(4)
        if kind==0: f=rng.normal(size=M)
        elif kind==1: r=rng.uniform(.2,.95); f=r**0*np.prod([1+r*np.where((np.arange(M)>>i)&1,-1,1) for i in range(n)],0)
        elif kind==2: f=(S>=rng.integers(1,n+1)).astype(float)*np.where(S%2,-1,1)
        else: f=np.exp(rng.normal()*3*S/n)*np.cos(rng.uniform(0,3)*S)
        f=mul(f,(S>=d).astype(float)); 
        if np.max(abs(f))<1e-9: continue
        p=rng.uniform(2.05,4); q=p/2; a=q-1; f=f/np.mean(abs(f)**p)**(1/p)
        for t in (.02,.1,.3,1.):
            ks=-np.log(np.mean(abs(mul(f,np.exp(-t*S)))**p)**(1/p))/t; upd("d*t/(log(e/t)*|log|)",d/(np.log(np.e/t)*ks+1e-300))
        T1=np.exp(rng.uniform(-5,0)); L=rng.choice([.5,2,8]); t1=rng.choice([0,.01,.2])
        def Q(t):
            T=T1+L*(t-t1); u=mul(f,np.exp(-t*S)); g=np.maximum(mul(u*u,np.exp(-T*S)),1e-280); G=mul(sum(D(i,u)**2 for i in range(n)),np.exp(-T*S)); B=np.mean(g**q)
            return (np.mean(g**a*G)+(L+1)/2*np.mean(g**a*mul(g,S)))/B
        q1=Q(t1)
        for s in (.01,.1,.5,1.5): upd("Q(t)/(factor*Q(t1))",Q(t1+s)/(q1*(1-np.exp(-2*T1))**(-1/L)))
        upd("d/(factor*Q(t1))",d/(q1*(1-np.exp(-2*T1))**(-1/L)))
print(w)
