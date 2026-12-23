# Curated by Paata Ivanisvili
# usage: random_points.py n seconds x0 seed lo,hi   (lo <= lamh <= hi)
# random parameter points; (m,e,eta) near the ridge of the feasible set: a law of (h,x,A) is drawn from the relations without the new ones by a random linear objective
import sys
from p8_extended import *
n=int(sys.argv[1]); G=Geo(n); fk=FK(n); t0=time.time(); tm=float(sys.argv[2]); x0=float(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4])); lo,hi=[float(t) for t in sys.argv[5].split(',')]; out=[]
def ridge(lh,T):
    """random feasible (m,e,eta) of the first-moment relations (no spectral ones)"""
    q=ExtN(G,.97,lh,T,.97,1.02,x0=x0,NG=14,NA=12,fk=fk); h,x,A=q.h,q.x,q.A; s=A**(n+1); J=s*h*x**(-float(n)); p=(n+1)/(n-1)
    Au=[h**(-float(n)),-s,-(h*h-(x*x-h*h)/(n-1))]; bu=[1,-1,-1]
    for t in (.85,.95,1.,1.1,1.3):
        for sg in (1,-1): F=np.maximum(sg*(t-h),0); dF=-sg*(sg*(t-h)>0); Au.append(-((n-1)*F*(h-A**p)-dF*(x*x-h*h))); bu.append(0)
    Wf=np.maximum(x**(n+2.)-x0**(n+2),0); Ae=[np.ones_like(h),J,s*h,J*np.minimum(x,x0)**(n+2.),J*Wf/50]; be=[1,1,1,lh,T/50]
    # variance of A limited to a plausible size: E (A-1)^2 <= .01
    Au.append((A-.985)**2); bu.append(.006+.02*max(lh-1,0)+.01*T)
    c=rng.normal()*J*x**(n-1.)+rng.normal()*A+rng.normal()*h+.3*rng.normal()*s
    r=linprog(c,A_ub=np.array(Au),b_ub=bu,A_eq=np.array(Ae),b_eq=be,bounds=(0,None),method='highs',options=dict(time_limit=3.))
    if r.status: return None
    w=r.x; return w@(J*x**(n-1.)),w@A,w@h
cnt=dict(plus=0,open=0,time=0,none=0)
while time.time()-t0<tm:
    lh=float(np.exp(rng.uniform(np.log(lo),np.log(hi)))); T=float(rng.choice([0.,.003,.02,.08,.2,.5])*rng.uniform(.5,1.5)); a=ridge(lh,T)
    if a is None: cnt['none']+=1; continue
    th=rng.uniform(.3,1); m,e,eta=a; e=min(e,1.) 
    mF=1+float(rng.exponential(.12)); q=ExtN(G,m,lh,T,e,eta,x0=x0,NG=18,NA=15,fk=fk,mF=mF); r=q.solve(mar=1e-5,tl=12.); k='plus' if r>0 else 'open' if r==-1 else 'time'; cnt[k]+=1; out.append((k,round(q.val*1e6),round(lh,3),round(T,3),round(m,4),round(e,4),round(eta,4),round(mF,3)))
print('n',n,'x0',x0,'lh in',(lo,hi),cnt,'not closed:',[o for o in out if o[0]!='plus'][:6]); print('   smallest vals',sorted([o for o in out if o[0]=='plus'],key=lambda o:o[1])[:4],flush=True)
