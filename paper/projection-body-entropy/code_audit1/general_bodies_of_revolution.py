# Curated by Paata Ivanisvili
# S(Pi K) <= S(K)?  general bodies of revolution (not only zonoids): meridian curvature radius R1(phi)>0 arbitrary, symmetric
import numpy as np
from scipy.special import roots_gegenbauer, eval_gegenbauer
rng=np.random.default_rng(7)
def setup(d,Lmax=120,n=500):
    nu=(d-2)/2; t,w=roots_gegenbauer(n,nu); w=w/w.sum(); ls=np.arange(0,Lmax+1,2)
    P=np.array([eval_gegenbauer(l,nu,t)/eval_gegenbauer(l,nu,1.0) for l in ls])
    D1=np.array([2*nu*eval_gegenbauer(l-1,nu+1,t)/eval_gegenbauer(l,nu,1.0) if l>=1 else 0*t for l in ls])
    D2=np.array([4*nu*(nu+1)*eval_gegenbauer(l-2,nu+2,t)/eval_gegenbauer(l,nu,1.0) if l>=2 else 0*t for l in ls])
    r=np.array([np.prod([-(2*m+1)/(d-1+2*m) for m in range(l//2)]) if l else 1.0 for l in ls]); lam=ls*(ls+d-2)
    return dict(d=d,t=t,w=w,P=P,D1=D1,D2=D2,nm=(P**2*w).sum(1),kap=(d-1)*r/(d-1-lam))
def Pi(s,f):
    a=(s['P']*s['w']*f).sum(1)/s['nm']*s['kap']; t=s['t']
    H=a @ s['P'];H1=a @ s['D1'];H2=a @ s['D2']; A=(1-t*t)*H2-t*H1+H;B=H-t*H1
    return H,A*B**(s['d']-2),min(A.min(),B.min())
def S(s,h,f):
    w=s['w'];m=(w*h*f).sum(); return (w*h*f*np.log(f*h**(s['d']+1))).sum()/m-2*np.log(m)
G=4001; ph=np.linspace(0,np.pi/2,G); dph=ph[1]
def body(s,R1):   # R1 on grid ph
    c=R1*np.cos(ph); x=np.concatenate([[0],np.cumsum((c[1:]+c[:-1])/2*dph)])
    q=R1*np.sin(ph); z=np.concatenate([[0],np.cumsum((q[1:]+q[:-1])/2*dph)]); z=z[-1]-z
    h=x*np.sin(ph)+z*np.cos(ph)
    with np.errstate(divide='ignore',invalid='ignore'): R2=np.where(ph>1e-9,x/np.sin(np.maximum(ph,1e-9)),R1[0])
    f=R1*R2**(s['d']-2); pt=np.arccos(np.abs(s['t']))
    return np.interp(pt,ph,h),np.interp(pt,ph,f)
for d in (3,4,5,6):
    s=setup(d); worst=0; bad=0; n=0; worst_nz=0
    for k in range(400):
        kind=k%4
        if kind==0: g=sum(rng.normal()*rng.uniform(0,2)/(j+1)*np.cos(2*(j+1)*ph) for j in range(6))
        elif kind==1: c=rng.uniform(0,np.pi/2);b=rng.uniform(.08,.5);g=np.log(rng.uniform(.002,.2)+np.exp(-((ph-c)/b)**2))
        elif kind==2: g=np.log(2e-3+np.exp(-(ph/rng.uniform(.1,.4))**2)+rng.uniform(.05,20)*np.exp(-((np.pi/2-ph)/rng.uniform(.1,.4))**2))
        else: g=rng.uniform(-2,2)*np.log(rng.uniform(.03,1)+np.cos(ph)**2)+rng.normal()*np.cos(2*rng.integers(1,8)*ph)
        h,f=body(s,np.exp(g-g.mean())); S1=S(s,h,f)+0
        h2,f2,mn=Pi(s,f/f.max())
        if mn<=0: continue
        S2=S(s,h2,f2); n+=1
        # is K a zonoid? sign of the inverse cosine transform is not tested; report ratio only
        if S1>1e-5: worst=max(worst,S2/S1)
        if S2>S1+1e-6: bad+=1
    print(d,'samples',n,'violations',bad,'max ratio %.4f'%worst)
