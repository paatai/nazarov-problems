# Curated by Paata Ivanisvili
# as tt.py, with regularised quadrature, long double Newton (divided difference) basis
import numpy as np, sys
from multiprocessing import Pool
from scipy.optimize import minimize
def quad(E,law,N=400):
    tot=sum(b-a for a,b in E); s=(np.arange(N)+.5)/N; sb=np.arange(N+1)/N
    F=(lambda s: tot*(1-np.cos(np.pi*s))/2) if law=='arc' else (lambda s: tot*s)
    u=F(s); h=np.diff(F(sb))/2; x=np.empty(N)
    for i,ui in enumerate(u):
        acc=0
        for a,b in E:
            if ui<=acc+(b-a) or (a,b)==E[-1]: x[i]=a+ui-acc; break
            acc+=b-a
    return x,np.ones(N)/N,h
def dd(lam,x):   # divided differences f_j(x)=[lam_1..lam_j]e^{i . x}, and derivative, via integral recursion with small-gap Taylor
    # use matrix exponential structure: solve ODE exactly by eigen-expansion if gaps are large, else series
    n=len(lam); x=np.atleast_1d(np.asarray(x,complex)); T=np.array([np.exp(1j*l*x) for l in lam],dtype=complex); T=[T[i] for i in range(n)]; out=[T[0]]
    # table
    cur=[t for t in T]
    for k in range(1,n):
        new=[]
        for i in range(n-k):
            d=lam[i+k]-lam[i]; new.append((cur[i+1]-cur[i])/d)
        cur=new; out.append(cur[0])
    return np.array(out)
def Jn(lam,T,X,W,h):
    n=len(lam); lam=np.asarray(lam,float); A=dd(lam,T).T; u,s,vh=np.linalg.svd(A); c=vh[-1].conj(); V=c @ dd(lam,X); V0=(c @ dd(lam,np.array([0.0])))[0]; e=1e-5; dV=(c @ dd(lam,X+e)-c @ dd(lam,X-e))/(2*e)
    return float((W*0.5*np.log(np.abs(V)**2+(h*np.abs(dV)/np.e)**2+1e-300)).sum()-np.log(np.abs(V0)+1e-300))
def J2(p,X,W,h):
    D,tr,ti=p; t=tr+1j*ti
    if abs(D)<1e-4: V=np.abs(X-t); dV=np.ones_like(X); V0=abs(t)
    else: V=np.abs(np.sin(D*(X-t)/2))*2/abs(D); dV=np.abs(np.cos(D*(X-t)/2)); V0=abs(np.sin(D*t/2))*2/abs(D)
    return float((W*0.5*np.log(V**2+(h*dV/np.e)**2)).sum()-np.log(V0+1e-300))
def job(q):
    E,law,n,seed=q; rng=np.random.default_rng(seed); X,W,h=quad(E,law); best2=9e9
    for D in np.concatenate([[0],np.linspace(.3,45,150)]):
        for tr in np.linspace(.02,1.3,65):
            v=J2((D,tr,0.),X,W,h)
            if v<best2: best2=v; a2=(D,tr,0.)
    for st in (a2,(a2[0]*1.01,a2[1]+.01,.01)):
        r=minimize(lambda p:J2(p,X,W,h),st,method='Nelder-Mead',options=dict(maxiter=600)); 
        if r.fun<best2: best2=r.fun; a2=r.x
    bn=9e9; an=None; G=0.25
    for tr in range(20):
        gaps=rng.random(n-1)*rng.choice([1.,4,10,20]); T=rng.random(n-1)*1.05
        if tr<8 and abs(a2[0])>.3: gaps=np.abs(a2[0])*np.ones(n-1)*(1+.03*rng.random(n-1)); T=a2[1]+.03*rng.standard_normal(n-1)
        g=lambda p: Jn(np.concatenate([[0],np.cumsum(G+np.abs(p[:n-1]))]),p[n-1:2*(n-1)]+1j*p[2*(n-1):],X,W,h)
        r=minimize(g,np.concatenate([gaps,T,0.0*T]),method='Nelder-Mead',options=dict(maxiter=1500,maxfev=1500,xatol=1e-7,fatol=1e-10))
        if r.fun<bn: bn=r.fun; an=r.x
    return E,law,n,best2,a2,bn/(n-1),an
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); jobs=[]
    for i in range(int(sys.argv[2])):
        k=rng.integers(1,4); e=np.sort(rng.random(2*k)); E=[(float(e[2*j]),float(e[2*j+1])) for j in range(k)]
        if i%3==0: # periodic sets
            per=rng.choice([.3,.4,.5]); w=per*rng.choice([.1,.3]); st=rng.random()*per; E=[(float(st+j*per),float(min(1,st+j*per+w))) for j in range(4) if st+j*per<.97]
        for n in (3,4): jobs.append((E,['arc','uni'][i%2],n,i))
    with Pool(8) as P:
        for E,law,n,b2,a2,bn,an in P.imap(job,jobs): print("%s %s n=%d: J2=%.4f (D=%.2f t=%.2f) Jn/(n-1)=%.4f diff %.4f gaps=%s t=%s"%([(round(a,2),round(b,2)) for a,b in E],law,n,b2,a2[0],a2[1],bn,bn-b2,np.round(.25+np.abs(an[:n-1]),2),np.round(an[n-1:2*n-2],2)),flush=True)
