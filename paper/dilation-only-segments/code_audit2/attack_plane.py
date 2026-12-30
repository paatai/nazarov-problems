# Curated by Paata Ivanisvili
# Paper audit 2: plane examples (n = 2).  (1) Lemma 2.1(b): largest share of the test set on segments from C; (2) example for (4) in Section 6.2;
# (3) the inequality 1-u < r2-r1 for parallel lines (Section 4.2, (ii)) and the case of two directions (Step 4).
import numpy as np
rng=np.random.default_rng(5)
def share(Y,Z,inG,m=4000):
    th=(np.arange(m)+.5)/m; P=(1-th)[:,None]*Y+th[:,None]*Z; return inG(P).mean()
def inK(P,c0): r=np.hypot(P[:,0],P[:,1]); return (r<=1)&(P[:,0]>=r*c0-1e-15)
for dl,s,t0 in ((.3,.5,.6),(.7,.2,1.2),(.1,.6,1.0)):
    u=1-dl+dl*s; c0=np.cos(t0); r=(s+u)/2; ang=.3*t0; x=r*np.array([np.cos(ang),np.sin(ang)]); xh=u*x/r
    for rho in (.1,.04):
        for eps in (.02,.005,.001,.0002):
            def inG(P): 
                q=np.hypot(P[:,0],P[:,1]); return (inK(P,c0)&(q>=u)&(np.hypot(*(P-xh).T)>=rho))|(np.hypot(*(P-x).T)<eps)
            best=0
            for _ in range(700):                       # segments through the small ball, y in C, z on the boundary of K
                a=rng.uniform(-t0,t0); y=s*np.sqrt(rng.random())**.2*np.array([np.cos(a),np.sin(a)]); p=x+eps*rng.uniform(-.7,.7,2); dvec=p-y
                lam=np.linspace(1,12,1200); Pz=y+lam[:,None]*dvec; good=inK(Pz,c0)
                if not good[0]: continue
                z=Pz[np.where(~good)[0][0]-1] if (~good).any() else Pz[-1]
                best=max(best,share(y,z,inG)/dl)
            print('delta=%.1f s=%.1f rho=%.2f eps=%.4f  largest share/delta = %.4f'%(dl,s,rho,eps,best))
u=.8; l=.15; d1=.3; bad=0; mx=0
f=lambda P: np.sqrt(u*u-P[...,1]**2)+l-P[...,0]
for _ in range(20000):
    h=rng.uniform(-.1,.1); t=np.sqrt(u*u-h*h)+l-l/d1-rng.exponential(1.); h2=rng.uniform(-.1,.1); t2=np.sqrt(u*u-h2*h2)+l-rng.exponential(.3)
    th=np.linspace(0,1,400)[:,None]; P=(1-th)*np.array([t,h])+th*np.array([t2,h2]); mx=max(mx,(f(P)<=l).mean())
P=np.column_stack([rng.uniform(-.3,1.2,400000),rng.uniform(-.1,.1,400000)]); ff=f(P); c0=np.cos(.7); q=np.hypot(P[:,0],P[:,1])
A=(ff>0)&inK(P,c0)&(q>=u); B=(ff>0)&(ff<=l); print('example (4): largest share of {f<=l} on segments from {f>=l/d1}: %.4f (delta1 = %.1f); K\' cap B_0 = {0<f<=l}: %s'%(mx,d1,(A==B).all()))
d=np.linspace(0,.79,400); g=np.sqrt(1-d*d)-np.sqrt(u*u-d*d); print('crossing length minimal at distance 0:',g.argmin()==0,' increasing:',(np.diff(g)>0).all())
