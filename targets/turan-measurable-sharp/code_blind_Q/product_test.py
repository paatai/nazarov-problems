# Curated by Paata Ivanisvili
# direct random test of Theorem U and Theorem Q for products of N factors (N=1..5), E = union of at most 4 intervals.
# margin_U = N log(2eL/eps) + mean_E log|p| - log sup_I|p| ,  margin_Q = N log(4L/eps) + log sup_E|p| - log sup_I|p| ; both must be >=0
import numpy as np
rng=np.random.default_rng(11)
g,w=np.polynomial.legendre.leggauss(40)
def run(trials):
    best={}
    for _ in range(trials):
        N=rng.integers(1,6); L=1.0
        h=np.pi*10**(rng.uniform(-1.5,1.3,N))*rng.choice([-1,1],N)
        zero=rng.random(N)                        # factor k vanishes at zero[k] if ratio=1
        k=rng.integers(1,5); q=np.sort(rng.random(2*k)); 
        if rng.random()<0.6:                      # shrink E around chosen zeros
            sc=10**(-2*rng.random()); c=rng.choice(zero,k); q=np.sort(np.clip(np.repeat(c,2)+sc*rng.uniform(-.5,.5,2*k),0,1))
        iv=[(q[2*i],q[2*i+1]) for i in range(k) if q[2*i+1]-q[2*i]>1e-6]
        if not iv: continue
        eps=sum(b-a for a,b in iv)
        r=np.where(rng.random(N)<0.7,1.0,rng.random(N))
        def logp(t):
            s=0
            for j in range(N): s=s+0.5*np.log((1-r[j])**2+4*r[j]*np.sin(h[j]*(t-zero[j])/2)**2+1e-300)
            return s
        tI=np.linspace(0,1,4001); M=logp(tI).max()
        m=-1e9; mean=0
        for a,b in iv:
            tE=np.linspace(a,b,801); m=max(m,logp(tE).max())
            pts=[a,b]
            for j in range(N):
                per=2*np.pi/abs(h[j]); z=zero[j]+per*np.arange(np.ceil((a-zero[j])/per),np.floor((b-zero[j])/per)+1); pts+=list(z)
            pts=np.unique(np.clip(pts,a,b))
            for u,v in zip(pts[:-1],pts[1:]):
                mid=(u+v)/2
                for e in (u,v):
                    x=(g+1)/2; mean+=np.sum(w/2*3*x**2*abs(mid-e)*logp(e+(mid-e)*x**3))
        mU=N*np.log(2*np.e*L/eps)+mean/eps-M; mQ=N*np.log(4*L/eps)+m-M
        b=best.setdefault(int(N),[9,9]); b[0]=min(b[0],mU/N); b[1]=min(b[1],mQ/N)
    return best
r=run(60000)
print("N: minimum over trials of margin_U/N, margin_Q/N")
for N in sorted(r): print(N, round(r[N][0],4), round(r[N][1],4))
