# Curated by Paata Ivanisvili
# Theorem E: the sign algorithm with phases for V(y) = R y + (eps/2)|y| g(y/|y|), |g| <= 1 (so (V2), (V3) hold with eps),
# R symmetric, identity on A and on B, arbitrary large coupling T between A and B. Sanity check only.
import numpy as np
rng=np.random.default_rng(11)
def run(n,tn,eps,c0=.5):
    m=2*n; T=rng.normal(size=(n,n)); T*=tn/np.linalg.norm(T,2); R=np.block([[np.eye(n),T],[T.T,np.eye(n)]]); W=rng.normal(size=(m,m))
    def V(y):
        s=np.linalg.norm(y)
        if s==0: return 0*y
        g=np.sign(W @ (y/s)); g/=np.sqrt(m); return R @ y+.5*eps*s*g
    a=np.abs(rng.normal(size=m))**rng.choice([1,3]); a/=np.linalg.norm(a); A=np.arange(m)<n
    de=c0/4; rho=32*eps/c0; y=a.copy(); P=lambda y:.5*V(y) @ y; ph=0; mingain=9; C=np.linalg.norm(R,2)+eps
    while True:
        v=V(y); y0=y.copy(); H=0
        while True:
            S=np.sign(y)*v<de*a
            if np.linalg.norm(a[S])<2*rho:
                bad=np.linalg.norm(a[S]); u=np.where(S,de*a*np.where(v>=0,1,-1),0); w=v+u
                return ph,mingain/eps,bad/rho,np.linalg.norm(u)/eps,(np.abs(w)/a).min()/de,C/(16*eps)+1
            part=S&A if np.linalg.norm(a[S&A])>=np.linalg.norm(a[S&~A]) else S&~A
            h=np.where(part,-2*y,0); y=y+h; v=v+V(h); H+=np.linalg.norm(h)
            if H>=1: break
        ph+=1; mingain=min(mingain,P(y)-P(y0)); assert P(y)>=P(y0)+16*eps-1e-12 and H<=3
print('n, |T|, eps -> complete phases, min gain/eps (>=16), |a1_S|/rho (<2), |u|/eps (<=16), min|v+u|/(delta a) (>=1), bound for phases')
for n in (50,200):
    for tn in (.9,3,20):
        for eps in (5e-3,5e-4): r=run(n,tn,eps); print(n,tn,eps,[int(r[0]),'none' if r[0]==0 else round(float(r[1]),1)]+[round(float(x),3) for x in r[2:]])
