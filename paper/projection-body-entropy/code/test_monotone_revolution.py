# Curated by Paata Ivanisvili
# Independent test of S(Pi K) <= S(K) for bodies of revolution K = Z(f), 3 <= d <= 8 (floating point, no error bounds).
import numpy as np
from scipy.special import roots_gegenbauer, eval_gegenbauer
rng=np.random.default_rng(20261229)
def setup(d,Lmax=160,n=600):
    nu=(d-2)/2
    t,w=roots_gegenbauer(n,nu); w=w/w.sum()
    ls=np.arange(0,Lmax+1,2)
    P=[];D1=[];D2=[]
    for l in ls:
        c=eval_gegenbauer(l,nu,1.0)
        P.append(eval_gegenbauer(l,nu,t)/c)
        D1.append(2*nu*eval_gegenbauer(l-1,nu+1,t)/c if l>=1 else 0*t)
        D2.append(4*nu*(nu+1)*eval_gegenbauer(l-2,nu+2,t)/c if l>=2 else 0*t)
    P=np.array(P);D1=np.array(D1);D2=np.array(D2)
    norm=(P**2*w).sum(1)
    r=np.ones(len(ls))
    for i,l in enumerate(ls):
        for m in range(l//2): r[i]*=-(2*m+1)/(d-1+2*m)
    lam=ls*(ls+d-2); kap=(d-1)*r/(d-1-lam)
    return dict(d=d,t=t,w=w,P=P,D1=D1,D2=D2,norm=norm,kap=kap)
def cosine(s,f):                       # h = C f with its curvature density
    a=(s['P']*s['w']*f).sum(1)/s['norm']*s['kap']
    H=a @ s['P'];H1=a @ s['D1'];H2=a @ s['D2'];t=s['t']
    A=(1-t*t)*H2-t*H1+H; Bq=H-t*H1
    return H,A*Bq**(s['d']-2),A.min(),Bq.min()
def S(s,h,f):
    w=s['w'];m=(w*h*f).sum()
    return (w*h*f*np.log(f*h**(s['d']+1))).sum()/m-2*np.log(m)
bad=0;tot=0;worst=9
for d in range(3,9):
    s=setup(d);t=s['t'];mr=9;cnt=0;ratios=[]
    for k in range(250):
        kind=k%4
        if kind==0: g=sum(rng.normal()*rng.uniform(0,2.5)/(j+1)*eval_gegenbauer(2*(j+1),0.5,t) for j in range(6))
        elif kind==1: c=rng.uniform(0,1);b=rng.uniform(.06,.5);g=np.log(rng.uniform(.001,.2)+np.exp(-((abs(t)-c)/b)**2))
        elif kind==2: b1,b2=rng.uniform(.08,.4,2);g=np.log(1e-3+np.exp(-(t/b1)**2)+rng.uniform(.1,20)*np.exp(-((1-abs(t))/b2**2)))
        else: g=rng.uniform(-3,3)*np.log(rng.uniform(.02,1)+t*t)+rng.normal()*np.cos(rng.integers(2,8)*np.arccos(t)*2)
        f0=np.exp(g-g.mean())
        h1,f1,a1,b1_=cosine(s,f0)
        if min(a1,b1_)<=0 or f1.min()<1e-12: continue
        h2,f2,a2,b2_=cosine(s,f1/f1.max())
        if min(a2,b2_)<=0: continue
        s1=S(s,h1,f1);s2=S(s,h2,f2);tot+=1;cnt+=1
        if s1>1e-7:
            ratios.append(s2/s1)
            if s2>s1: bad+=1;print('VIOLATION',d,k,kind,s1,s2)
    print(d,'samples',cnt,'ratio S(Pi K)/S(K) (minus ball value): max %.4f median %.4f'%(max(ratios),np.median(ratios)))
print('total',tot,'violations',bad)
# check of the second variation (Theorem 1.5(c))
for d in (3,4,6):
    s=setup(d,40,200);t=s['t']
    for i,l in ((1,2),(2,4),(3,6)):
        e=1e-3;psi=s['P'][i];nrm=(s['w']*psi**2).sum();lam=l*(l+d-2)
        H=1+e*psi;H1=e*s['D1'][i];H2=e*s['D2'][i];A=(1-t*t)*H2-t*H1+H;f=A*(H-t*H1)**(d-2)
        h2,f2,_,_=cosine(s,f);mu=(d-1)*s['kap'][i]*(d-1-lam)/(d-1)
        print(d,l,'%.4f %.4f | %.4f %.4f'%(S(s,H,f)/e**2/nrm,.5*(lam-d)*(lam-2*d),S(s,h2,f2)/e**2/nrm,.5*(lam-d)*(lam-2*d)*mu**2))
