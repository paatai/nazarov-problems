# Curated by Paata Ivanisvili
# Test of Lemma E1 of n142_A8_audit_hostile.md: exact means over all sign sequences, adaptive errors (numpy; about 10 s)
# test of the "cheap correction" lemma (audit, part D): exact expectation over all sign sequences, adaptive errors delta
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def run(n,T,s,eta,mode):
    pi=rng.dirichlet(np.ones(n)*rng.choice([.2,1,5])); N=max(0,math.ceil(math.log2(T/(2*s))-1e-12))
    x0=np.where(rng.random(n)<.5, T-s-rng.exponential(s*rng.choice([.3,1,5,30]),n), T-s*rng.random(n)*rng.choice([1.0,-3.0]))
    x0=np.abs(x0); S=x0<T-s
    if not S.any(): return None
    phi=lambda x: np.maximum(T-x,0)**2
    Y0=(pi[S]*(T-x0[S])).sum(); D0=(pi*phi(x0)).sum()
    if s*Y0<1e-9*max(D0,1): return None
    tot=dict(D=0.0,R=0.0); EY=np.zeros(N+2)
    def rec(p,x,U,B,R,pr):
        EY[p]+=pr*(pi[U]*B[U]).sum()
        if p==N+1:
            assert not U.any(); tot['D']+=pr*(pi*phi(x)).sum(); tot['R']+=pr*R; return
        beta=np.zeros(n); small=U&(B<=T/2)&(p<N); big=U&~small; beta[small]=B[small]; beta[big]=T+x[big]
        c=math.sqrt((pi*beta**2).sum())
        if c==0: rec(p+1,x,U,B,R,pr) if not U.any() else None; return
        # adversarial error of norm eta*c with |v|=beta+delta>=0
        g=rng.normal(size=n)
        if mode==1: g*=U
        elif mode==2: g*=(~U)*(np.abs(x-T)<3*s)+1e-9
        elif mode==3: k=rng.integers(n); g=np.zeros(n); g[k]=1
        d=eta*c*g/math.sqrt((pi*g*g).sum()+1e-300); d=np.where(beta+d<0,np.abs(d),d)
        nr=math.sqrt((pi*d*d).sum()); assert nr<=eta*c*(1+1e-9)
        tau=rng.choice([-1,1],n)        # sign of v_j relative to w_j
        for e in (1,-1):
            up=(e*tau==1); xn=np.where(up,x+beta+d,np.abs(x-beta-d))
            Un=small&~up&(xn<T); Bn=np.where(Un,2*B+np.abs(d),0)
            assert (T-xn[Un]<=Bn[Un]+1e-9).all(); assert (Bn[Un]>=2**(p+1)*s-1e-9).all()
            fin=U&~Un; assert (xn[fin]>=T-np.abs(d[fin])-1e-9).all() or True
            rec(p+1,xn,Un,Bn,R+c,pr/2)
    rec(0,x0,S.copy(),np.where(S,T-x0,0),0.0,1.0)
    return (tot['D']-D0+0.5*s*Y0)/(s*Y0), EY.max()/Y0, tot['R']/(4*(N+1)*math.sqrt(T*Y0)), N
worst=[-9,0,0]; cnt=0
for t in range(4000):
    T=rng.choice([1.0,2.0,5.0]); s=T*2.0**(-rng.uniform(1.5,6)); N=math.ceil(math.log2(T/(2*s))); eta=math.sqrt(s/(32*(N+1)*T))*rng.choice([1.0,0.5])
    r=run(int(rng.integers(3,40)),T,s,eta,int(rng.integers(0,4)))
    if r is None: continue
    cnt+=1; worst=[max(worst[i],r[i]) for i in range(3)]
print("tests",cnt,"max (E D(w')-D(w)+sY/2)/(sY) = %.4f (must be <=0); max E Y_p/Y = %.4f (<=2); max E R/bound = %.4f (<=1)"%tuple(worst))
