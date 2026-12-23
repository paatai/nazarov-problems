# Curated by Paata Ivanisvili
# Independent floating-point test of the certificates of constructor_A6.md, written from the text (evidence only; the proof uses verify6.cpp and check_cover6.py).
# This is code_A3/check3.py with the additional terms: k0 - m3 rho^n - m5 rho^(n+2) (left out in the test of E Psi, where their mean is >= 0 by the choice of the cell) and the two-point terms (i,t,q).
# usage: python3 check6.py certs_n13.txt
import sys, numpy as np
from math import pi
def read(fn):
    tok=' '.join(l for l in open(fn) if not l.startswith('#')).split(); i=0; L=[]
    def f(k):
        nonlocal i; q=np.array([float(x) for x in tok[i:i+k]]); i+=k; return q
    while i<len(tok):
        n,k,near,no,nt,nF=[int(x) for x in f(6)]; c1,c2,r,R=f(4); a=f(k); T0=f(k*k).reshape(k,k); T1=f(k*k).reshape(k,k); sig=f(k); tau=f(k); eta,Z,m1,m2,m1b,m2b=f(6)
        L.append(dict(n=n,near=near,c1=c1,c2=c2,r=r,R=R,a=a,T0=T0,T1=T1,sig=sig,tau=tau,eta=eta,Z=Z,mu=(m1,m1b,m2,m2b),om=f(3*no).reshape(no,3),kn=f(2*nt).reshape(nt,2),F=f(3*nF).reshape(nF,3),ex=f(3),T=f(3*int(f(1)[0])).reshape(-1,3)))
    return L
def Psi(C,rho,b,c,y,z,s):
    n=C['n']; g=rho[:,None]**C['a']-1; gd=C['a']*rho[:,None]**C['a']; D=1-rho*b/c; m1,m1b,m2,m2b=C['mu']
    v=np.einsum('pi,ij,pj->p',g,C['T0'],g)+y*np.einsum('pi,ij,pj->p',gd,C['T1'],gd)+2*(b-1)*(g@C['sig'])-2*b*s*(gd@C['tau'])+C['eta']*(b-1)**2-C['Z']*b*b*z
    for al,ka,w in C['om']: v=v+w*(g[:,0]-al*g[:,1]+ka)**2
    for t,k in C['kn']: v=v+k*((n-1)*np.maximum(t-rho,0)/rho-y*(rho<t))
    for a,k,w in C['F']: v=v+w*((n-1)*rho**(a-1)*D**k+a*rho**(a-1)*D**k*y+k*rho**(a-1)*D**(k-1)*(1-D)*(s-y))
    for i,t,q in C['T']: v=v+q*(1-C['r']**(n-1))*(rho**C['a'][int(i)]-C['r']**C['a'][int(i)])
    v=v+C['ex'][2]-C['ex'][0]*rho**n-C['ex'][1]*rho**(n+2)
    return v-(m1+m1b*(c-1))*g[:,0]-(m2+m2b*(c-1))*(b-1)
_L={}
def leg(n,l,t):   # normalized Gegenbauer polynomial of S^(n-1) at t, by the three-term recurrence
    if (n,t) not in _L:
        a=[1.0,t]
        for k in range(1,3001): a.append(((2*k+n-2)*t*a[-1]-k*a[-2])/(k+n-2))
        _L[(n,t)]=a
    return _L[(n,t)][l]
def spec(L,lm=3000):
    w=9
    for C in L:
        n,k=C['n'],len(C['a']); e=np.eye(k)[0]; sm=lambda M:(np.linalg.eigvalsh(M/np.sqrt(np.outer(np.diag(M),np.diag(M)))).min() if (np.diag(M)>0).all() else -9.); nu=1.0; w=min(w,sm(C['T0'][1:,1:]),sm(C['T1']))
        for l in range(2,lm+1,2):
            nu*=-(l-1)/(n-3+l); la=l*(l+n-2); u=nu*C['sig']+la*nu*C['tau']; M=C['T0']+la*C['T1']+np.outer(e,u)+np.outer(u,e)+(C['eta']*nu**2-C['Z']*la*nu**2)*np.outer(e,e)
            for i,t,q in C['T']: P=leg(n,l,t); f=np.eye(k)[int(i)]; M=M-q*P/2*(np.outer(e,f)+np.outer(f,e))
            if l==2: M=(M+C['om'][:,2].sum()*np.outer(e,e)) if len(C['om']) else M; q=[i for i in range(k) if i!=1]; M=M[np.ix_(q,q)]
            w=min(w,sm(M))
    return w
def rnd(L,N,seed):
    rng=np.random.default_rng(seed); w=-9.; wn=-9.
    for C in L:
        r,R=C['r'],C['R']
        for sc in ([None,None]+([.1,.01,.001] if C['near'] else [])):
            if sc is None: rho=r+(R-r)*rng.random(N); c=C['c1']+(C['c2']-C['c1'])*rng.random(N)
            else: rho=1+sc*rng.normal(size=N); c=1+min(sc,C['c2']-1)*rng.random(N); ok=(rho>r)&(rho<R); rho,c=rho[ok],c[ok]
            H=np.minimum(R,r*r/rho+np.sqrt(np.maximum(0,(1-r*r/rho**2)*(R*R-r*r)))); u=rng.random(len(rho)); h=rho+(H-rho)*np.where(rng.random(len(rho))<.25,0,u**2 if sc is None else np.minimum(1,sc*sc*30*u)); D=1-rho/h; A2=rho**2/r**2-1; B2=R*R/h**2-1; b=c/h
            for m in range(8):
                y=A2*(1 if m<2 else rng.random(len(rho))**(1+3*(m%3))); y=np.maximum(y,1e-13); z0=D*D/y; z=z0+np.maximum(B2-z0,0)*(0 if m%2==0 else rng.random(len(rho))**6); ok=z0<=B2+1e-12
                for s in (D,np.sqrt(y*z),D+(np.sqrt(y*z)-D)*rng.random(len(rho))):
                    v=Psi(C,rho,b,c,y,z,s)[ok]
                    if C['near']: q=((rho-1)**2+(b-1)**2+(c-1)**2)[ok]; wn=max(wn,(v/np.maximum(q,1e-14)).max())
                    else: w=max(w,v.max())
    return w,wn
def body(n,kind,M=3000):   # convex bodies of revolution in isotropic position, NOT solutions; b:=R p by quadrature, h:=c/b is replaced by the true support function where the inequalities need it
    th=(np.arange(M)+.5)*pi/2/M; w=np.sin(th)**(n-2); w/=w.sum(); x,y=np.cos(th),np.sin(th)
    def gauge(lam):
        X=x*lam
        if kind==0: return np.max([X*np.cos(a)/d+y*np.sin(a)/d for a,d in ((0,1.1),(.6,.95),(1.1,.97),(pi/2,1.0))],axis=0)
        if kind==1: return np.maximum(np.hypot(X,y),X/np.cos(.5))
        if kind==2: return (X**3+y**3)**(1/3)
        if kind==3: return np.maximum(X,y)
        if kind==4: return np.hypot(X,y)+.15*X
        return np.max([np.hypot(X,y),(X*np.cos(.8)+y*np.sin(.8))/.93],axis=0)
    lo,hi=.3,3.0
    for _ in range(60): m=(lo+hi)/2; rho=1/gauge(m); lo,hi=(m,hi) if (w*rho**(n+2)*(n*x*x-1)).sum()>0 else (lo,m)
    rho=rho/((w*rho**(n-1)).sum())**(1/(n-1)); a=(np.arange(1500)+.5)*pi/1500; wa=np.sin(a)**(n-3); wa/=wa.sum()
    b=np.array([(wa*np.interp(np.arccos(np.minimum(1,np.abs(np.sin(t)*np.cos(a)))),th,rho**(n-1))).sum() for t in th]); return w,th,rho,b
def Tth(n,th,p,t):   # mean of the zonal function p over the sphere of radius arccos t around the point with polar angle th
    a=(np.arange(400)+.5)*pi/400; wa=np.sin(a)**(n-3); wa/=wa.sum(); s=np.sqrt(1-t*t); return np.array([(wa*np.interp(np.arccos(np.clip(np.abs(np.cos(x)*t+np.sin(x)*s*np.cos(a)),0,1)),th,p)).sum() for x in th])
_T={}
def Tc(n,th,rho,t):
    key=(n,t,round(float(rho[0]),9),round(float(rho[-1]),9))
    if key not in _T: _T[key]=Tth(n,th,rho**(n-1),t)
    return _T[key]
def meanPsi(C,w,th,rho,b):
    # part (i) of the proof without the equation: Psi is evaluated with an arbitrary convex pair rho<=h, h:=true support function, and b independent of h: the terms with b use grad b, the terms with D use grad h
    n=C['n']; phi=np.log(rho); pts=np.c_[rho*np.cos(th),rho*np.sin(th)]; h=np.array([(pts@np.array([np.cos(t),np.sin(t)])).max() for t in th]); h=np.maximum(h,rho); d1=np.gradient(phi,th); d2=np.gradient(np.log(h),th); d3=np.gradient(b,th); D=1-rho/h; y=d1**2; s=d1*d2
    g=rho[:,None]**C['a']-1; gd=C['a']*rho[:,None]**C['a']; v=np.einsum('pi,ij,pj->p',g,C['T0'],g)+y*np.einsum('pi,ij,pj->p',gd,C['T1'],gd)+2*(b-1)*(g@C['sig'])+2*d1*d3*(gd@C['tau'])+C['eta']*(b-1)**2-C['Z']*d3**2
    for al,ka,q in C['om']: v=v+q*(g[:,0]-al*g[:,1]+ka)**2
    for t,k in C['kn']: v=v+k*((n-1)*np.maximum(t-rho,0)/rho-y*(rho<t))
    for a,k,q in C['F']: v=v+q*((n-1)*rho**(a-1)*D**k+a*rho**(a-1)*D**k*y+k*rho**(a-1)*D**(k-1)*(1-D)*(s-y))
    for i,t,q in C['T']:   # the exact value of the two-point term, which is >= 0 if rho >= r
        r=min(C['r'],rho.min()); a=C['a'][int(i)]; v=v+q*(rho**a-r**a)*(Tc(n,th,rho,t)-r**(n-1))
    return (w*v).sum()
if __name__=="__main__":
    L=read(sys.argv[1]); n=L[0]['n']; print("n=%d, %d certificates"%(n,len(L))); print("(S): smallest eigenvalue of the matrices (l<=3000, and T1) after scaling to unit diagonal: %.2e"%spec(L)); w,wn=rnd(L,1500,1)
    print("(P): largest value of Psi at random admissible points, certificates with c1>1: %.2e; with c1=1: largest value of Psi/((rho-1)^2+(b-1)^2+(c-1)^2): %.2e"%(w,wn))
    for k in range(6): B=body(n,k,1200); print("(i): body %d, rho in [%.3f,%.3f]: least E Psi over all certificates %.2e"%(k,B[2].min(),B[2].max(),min(meanPsi(C,*B) for C in L)))
