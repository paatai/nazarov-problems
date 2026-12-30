# Curated by Paata Ivanisvili
# Attack on Lemma 13.14 (only extremal needles are tight for A_0) and on Remark 13.15 / Theorem 13.4(a), n=2.
import numpy as np
rng=np.random.default_rng(7)
def ratio(h,x,z,thr,excl=None,m=4001):
    r=(np.arange(m)+.5)/m; w=x[None,:]+r[:,None]*(z-x)[None,:]
    ok=h(w)<=thr+1e-12
    if excl is not None: ok&=np.linalg.norm(w-excl[0],axis=1)>=excl[1]
    return ok.mean()
s=.5; S=1.7; a=.8
# (E+) unit disc centred (0,1), p=0 on the boundary: j(w)=|w|^2/(2 w_2)
def hp(w):
    j=np.where(w[:,1]>0,(w**2).sum(1)/np.maximum(2*w[:,1],1e-300),0); return (j-s)/(1-s)
def h0(w): return 1+(w[:,1]+w[:,0]**2)/a
def hm(w): y=w[:,0]/w[:,1]; return (S-w[:,1]*(2-y**2))/(S-1)
def sample(case,near):
    if case=='+':
        th=rng.uniform(0.02,np.pi-.02); e=2*np.sin(th)*np.array([np.cos(th),np.sin(th)])
        if near: th2=th+rng.normal()*.05; f=2*np.sin(th2)*np.array([np.cos(th2),np.sin(th2)])*(1-abs(rng.normal())*.02); return s*e*(1-abs(rng.normal())*.02),f,(th,)
        def pt(sc):
            while 1:
                q=rng.uniform(-1,1,2)
                if q@q<=1: return sc*(q+np.array([0,1]))
        return pt(s),pt(1.),None
    if case=='0':
        y,y2=rng.uniform(-1,1,2)
        if near: y2=np.clip(y+rng.normal()*.05,-1,1); return np.array([y,-y*y-a-abs(rng.normal())*.02]),np.array([y2,-y2*y2-abs(rng.normal())*.02]),None
        return np.array([y,-y*y-a-rng.exponential()*2]),np.array([y2,-y2*y2-rng.exponential()*2]),None
    if case=='-':
        y,y2=rng.uniform(-1,1,2); k1=k2=1
        if near: y2=np.clip(y+rng.normal()*.05,-1,1); k1=1+abs(rng.normal())*.02;k2=1+abs(rng.normal())*.02
        else: k1=np.exp(rng.exponential()*1.5);k2=np.exp(rng.exponential()*1.5)
        t1=S/(2-y*y)*k1;t2=k2/(2-y2*y2); return t1*np.array([y,1]),t2*np.array([y2,1]),None
def ang(case,x,z):       # distance to the set N of extremal needles
    if case=='+': e=x/ s;  return min(np.linalg.norm(e-z)+0*1, 9)
    if case=='0': return abs(x[0]-z[0])+abs(x[1]+x[0]**2+a)+abs(z[1]+z[0]**2)
    y1,y2=x[0]/x[1],z[0]/z[1]; return abs(y1-y2)+abs(x[1]*(2-y1**2)-S)+abs(z[1]*(2-y2**2)-1)
for d in (.3,.7):
  for case,h in (('+',hp),('0',h0),('-',hm)):
    mn=9; far=0
    for i in range(30000):
        x,z,_=sample(case,i%2); q=ratio(h,x,z,1-d,m=801)-(1-d); mn=min(mn,q)
        if q<.004: far=max(far,ang(case,x,z))
    print('delta',d,'case E'+case,'min(ratio-(1-delta))=%.4f'%mn,' largest distance to N among almost tight pairs (<0.004): %.3f'%far)
# Remark 13.15 on (E+), p=0: forbid pairs near one extremal needle, remove a small ball at w0
d=.5; th=1.1; e=2*np.sin(th)*np.array([np.cos(th),np.sin(th)]); x0,z0=s*e,e; w0=x0+(1-d)*(z0-x0)
for rho,eps in ((.3,.02),(.3,.01),(.2,.004)):
    bad=0;cnt=0;mn=9
    for i in range(60000):
        dirn=rng.uniform(0,np.pi); v=np.array([np.cos(dirn),np.sin(dirn)])
        if i%2: v=(z0-x0)/np.linalg.norm(z0-x0)+rng.normal(size=2)*.4; v/=np.linalg.norm(v)
        c=w0+eps*rng.uniform(-1,1)*np.array([-v[1],v[0]])
        # chord ends in the direction +v up to bdry K, -v into C
        T=np.linspace(0,2,2001); P=c+T[:,None]*v; ins=((P-np.array([0,1]))**2).sum(1)<=1; z=P[np.where(ins)[0][-1]]
        P=c-T[:,None]*v; inC=((P-s*np.array([0,1]))**2).sum(1)<=s*s; k=np.where(inC)[0]
        if len(k)==0: continue
        x=P[rng.choice(k[:max(1,len(k)//(1 if i%3 else len(k)))])]
        if np.linalg.norm(x-x0)<rho and np.linalg.norm(z-z0)<rho: continue
        cnt+=1; q=ratio(hp,x,z,1-d,(w0,eps),m=2001)-(1-d); mn=min(mn,q)
    print('Rem.13.15: rho',rho,'eps',eps,'segments through the ball',cnt,'min(ratio-(1-delta))=%.4f'%mn)
