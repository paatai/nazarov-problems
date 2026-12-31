# Curated by Paata Ivanisvili
# numerical sanity check of every inequality in the proof of Theorem 1 (p=4, cube)
import numpy as np
rng=np.random.default_rng(0)
def setup(n):
    M=2**n; W=np.array([[(-1)**bin(i&k).count('1') for k in range(M)] for i in range(M)],float); S=np.array([bin(i).count('1') for i in range(M)],float)
    flip=[np.array([x^(1<<i) for x in range(M)]) for i in range(n)]
    return M,W,S,flip
worst={}
def upd(k,v): worst[k]=max(worst.get(k,-1e9),v)
for n in (2,3,4,5,6):
    M,W,S,fl=setup(n); mul=lambda u,m:W @ (m*(W @ u))/M; D=lambda i,u:(u-u[fl[i]])/2
    for tr in range(200):
        f=rng.normal(size=M)*np.exp(rng.normal(size=M)*rng.choice([0,1,2.5])); t=rng.choice([0,0.05,0.5]); T=np.exp(rng.uniform(-5,1)); L=rng.choice([0.3,1,4,20])
        def q(t,T):
            u=mul(f,np.exp(-t*S)); g=mul(u*u,np.exp(-T*S)); Du=[D(i,u) for i in range(n)]; Gam=sum(v*v for v in Du)
            G2=Gam+sum(D(j,Du[i])**2 for i in range(n) for j in range(n) if i!=j)
            G=mul(Gam,np.exp(-T*S)); K=mul(G2,np.exp(-T*S)); B=np.mean(g*g); return g,G,K,np.mean(g*G)/B,np.mean(g*mul(g,S))/B,B
        g,G,K,Nn,kp,B=q(t,T); c=1/(np.exp(2*T)-1)
        upd("G^2-g(K+cG)",np.max((G**2-g*(K+c*G))/(G**2+1e-300)))
        upd("kappa-4N",(kp-4*Nn)/(4*Nn+1e-12))
        h=1e-5; Q=lambda s:(lambda r:r[3]+(L+1)/2*r[4])(q(t+s,T+L*s)); lb=lambda s:np.log(q(t+s,T+L*s)[5])
        if t>1e-3 or True:
            Qp=(Q(2*h)-Q(0))/(2*h) if t==0 else (Q(h)-Q(-h))/(2*h)
            upd("Q'-2cN",(Qp-2*c*Nn)/(abs(Qp)+2*c*Nn+1e-9)); 
            bp=(lb(2*h)-lb(0))/(2*h) if t==0 else (lb(h)-lb(-h))/(2*h); upd("|b'+4Q|",abs(bp+4*Q(0 if t else h))/(abs(bp)+1e-9))
        H=f*abs(f); k4=np.mean(f**4); k=np.mean(f**3*mul(f,S))/k4
        for s in (0.01/k,0.1/k,0.3/k): upd("1-E f^3 P_s f - 1.5ks",(1-np.mean(f**3*mul(f,np.exp(-s*S)))/k4)-1.5*k*s)
print({k:float("%.3e"%v) for k,v in worst.items()})
