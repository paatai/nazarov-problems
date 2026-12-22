# Curated by Paata Ivanisvili
# Quick random test of the one-step inequality for the candidate B_1 (level normalised to 1).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)

def B1(F,f,lam,w,m,Q,D=3.0,M=42.0):
    S=2*Q
    K=2*M*(Q+1)*np.log1p(Q)+4*Q
    r=S*np.abs(f)
    y=1-lam
    G=K*F+y*y*(D*w-(1+r)*w*w/(S*S*m)-m)-M*m*(1+r)*np.log1p(r)
    return np.where(np.abs(f)>=0.5,w,np.minimum(w,G))

def sample(Q,n):
    # sample V_+,V_- in D_Q with midpoint in D_Q; many scales
    def lu(lo,hi,size): return np.exp(rng.uniform(np.log(lo),np.log(hi),size))
    m1=np.ones(n)
    # m2>=m1 or equal
    m2=np.where(rng.random(n)<0.5,1.0,lu(1,2*Q,n))
    w1=lu(1,Q,n); w1=np.where(rng.random(n)<0.2,1.0,w1); w1=np.where(rng.random(n)<0.1,Q,w1)
    w2=m2*lu(1,Q,n); w2=np.where(rng.random(n)<0.2,m2,w2)
    sc=lu(1e-3/Q,1.0,n)
    f=rng.normal(size=n)*sc
    df=rng.normal(size=n)*lu(1e-3/Q,1.0,n)
    f1=f-df; f2=f+df
    lam=1-rng.uniform(-1.2,1.2,n)
    eps=np.where(rng.random(n)<0.5,rng.choice([-1.0,1.0],n),rng.uniform(-1,1,n))
    l1=lam-eps*df; l2=lam+eps*df
    F1=np.abs(f1)*m1*(1+np.where(rng.random(n)<0.6,0,lu(1e-3,10,n)))
    F2=np.abs(f2)*m2*(1+np.where(rng.random(n)<0.6,0,lu(1e-3,10,n)))
    ok=(0.5*(w1+w2)<=Q)
    return [a[ok] for a in (F1,f1,l1,w1,m1,F2,f2,l2,w2,m2)]

for Q in [1.0,1.5,2,4,10,100,1e4]:
    worst=np.inf; tot=0
    for it in range(20):
        F1,f1,l1,w1,m1,F2,f2,l2,w2,m2=sample(Q,400000)
        a=B1(F1,f1,l1,w1,m1,Q); b=B1(F2,f2,l2,w2,m2,Q)
        c=B1((F1+F2)/2,(f1+f2)/2,(l1+l2)/2,(w1+w2)/2,np.minimum(m1,m2),Q)
        gap=(c-(a+b)/2)
        rel=gap/np.maximum(1e-300,np.abs((w1+w2)/2))
        worst=min(worst,rel.min()); tot+=len(gap)
        assert min(a.min(),b.min(),c.min())>=-1e-9*Q, (a.min(),b.min())
    print("Q=%g tested=%d min relative gap=%.3e"%(Q,tot,worst),flush=True)
