# Curated by Paata Ivanisvili
# N060 R2, hostile audit: independent numerical attempts to refute Lemmas 2(a), 6, 7, 9 and the two-sided uniqueness.
import numpy as np
rng=np.random.default_rng(20261230)
def solve(w,tl,rl,tr,rr,c,beta,z=None):
    """ordered z with F_i = c_i; tl<z<tr exterior points with masses rl, rr. c: vector. returns z, residual"""
    n=len(w); T=np.concatenate([tl,tr]); R=np.concatenate([rl,rr]); lo=tl.max() if len(tl) else -np.inf; hi=tr.min() if len(tr) else np.inf
    if z is None:
        a=lo if np.isfinite(lo) else hi-n-1.0; b=hi if np.isfinite(hi) else lo+n+1.0; z=a+(b-a)*(np.arange(n)+1)/(n+1)
    def F(z):
        D=z[:,None]-z[None,:]; np.fill_diagonal(D,1); K=np.sign(D)*np.abs(D)**(-beta); np.fill_diagonal(K,0); E=z[:,None]-T[None,:]
        H=beta*np.abs(D)**(-1-beta); np.fill_diagonal(H,0); He=beta*np.abs(E)**(-1-beta)
        return K @ w+(np.sign(E)*np.abs(E)**(-beta)) @ R, H, He @ R
    def U(z):
        D=np.abs(z[:,None]-z[None,:])**(1-beta); return -(w @ D @ w)/2/(1-beta)-(w @ (np.abs(z[:,None]-T[None,:])**(1-beta)) @ R)/(1-beta)+(w*c) @ z
    for it in range(400):
        f,H,he=F(z); g=w*(c-f)
        if np.max(np.abs(c-f))<1e-11*(1+np.max(np.abs(f))): break
        A=-(w[:,None]*w[None,:])*H; A[np.diag_indices(n)]=w*(H @ w)+w*he
        s=np.linalg.solve(A,-g); t=1.0; u0=U(z)
        while True:
            y=z+t*s
            if np.all(np.diff(y)>0) and y[0]>lo and y[-1]<hi and U(y)<=u0+1e-4*t*(g @ s)+1e-13*abs(u0): break
            t/=2
            if t<1e-14: return z,np.max(np.abs(c-f))
        z=y
    return z,np.max(np.abs(c-F(z)[0]))
def trap(w,beta):
    n=len(w); x=np.linspace(-1,1,n)*n**(1/(1+beta))
    for it in range(500):
        D=x[:,None]-x[None,:]; np.fill_diagonal(D,1); K=np.sign(D)*np.abs(D)**(-beta); np.fill_diagonal(K,0); H=beta*np.abs(D)**(-1-beta); np.fill_diagonal(H,0)
        g=K @ w-x
        if np.max(np.abs(g))<1e-11*(1+np.max(np.abs(x))): break
        A=-H*w[None,:]; A[np.diag_indices(n)]=H @ w+1; s=np.linalg.solve(A,g); t=1.0
        while np.any(np.diff(x+t*s)<=0) or np.max(np.abs(s))*t>1e6: t/=2
        x=x+(t if t==1 else .9*t)*s
    return x,np.max(np.abs(g))
stat=dict(n7=0,bad7=0,min7=9,n9=0,bad9=0,bad6=0,n2=0,max2=0,skip=0)
for trial in range(900):
    beta=rng.choice([.1,.3,.5,.7,.9]); sig=rng.choice([.5,2,4]); n=rng.integers(3,9)
    w=np.exp(sig*rng.normal(size=n)); kl,kr=rng.integers(1,5,2)
    tl=-np.cumsum(np.exp(rng.normal(size=kl))); tr=n+np.cumsum(np.exp(rng.normal(size=kr))); rl=np.exp(sig*rng.normal(size=kl)); rr=np.exp(sig*rng.normal(size=kr))
    c0=rng.normal()*w.mean(); e0=rng.choice([0,1,5])*w.mean()*rng.random(); c=np.full(n,c0); c[0]-=e0
    z,r=solve(w,tl,rl,tr,rr,c,beta)
    if r>1e-7*(1+w.max()): stat['skip']+=1; continue
    # Lemma 2(a): 0 := z_0, block [0,y]; needs the constant field on the block only (e0=0)
    if e0==0:
        o=z[0]; T=np.concatenate([tl,tr])-o; R=np.concatenate([rl,rr]); p=z-o
        for i in range(1,n):
            y=p[i]; a=(R[np.abs(T)>y]*np.abs(T[np.abs(T)>y])**(-1-beta)).sum()+(w[p>y]*p[p>y]**(-1-beta)).sum(); Np=w[:i+1].sum()
            stat['n2']+=1; stat['max2']=max(stat['max2'],a*y**(1+beta)/Np*beta*(1-beta)/2**(8+beta))
    # Lemma 7: y without left exterior, y_n=z_n, by bisection in the constant c'<0
    lo,hi=-14.0,14.0; ok=True; y=None
    for _ in range(55):
        m=(lo+hi)/2; y,r=solve(w,np.zeros(0),np.zeros(0),tr,rr,np.full(n,-np.exp(m)),beta)
        if r>1e-6*(1+np.exp(m)): ok=False; break
        if y[-1]<z[-1]: lo=m
        else: hi=m
        if hi-lo<1e-12: break
    if not ok or abs(y[-1]-z[-1])>1e-7: stat['skip']+=1; continue
    q=np.diff(y)/np.diff(z); stat['n7']+=1; stat['min7']=min(stat['min7'],q.min())
    if q.min()<1-1e-6 or np.any(np.diff(q)>1e-6*q[:-1]): stat['bad7']+=1
    # Lemmas 6 and 9
    G,r=trap(w,beta)
    if r>1e-7: stat['skip']+=1; continue
    s=np.diff(G)/np.diff(y); stat['bad6']+=int(np.any(np.diff(s)<-1e-6*s[:-1])); y0=y-y[0]; l=rng.integers(1,n-1); G0=G-G[0]; b=y0[l]/G0[l]; G0=G0*b; th=b**(-1-beta)
    f=lambda x,t:(t-x)**(-beta)-t**(-beta); P=lambda x,j:(w[1:j+1]*x[1:j+1]**(-beta)).sum(); d=P(G0,l)-P(y0,l); tol=1e-6*(1+abs(P(y0,l)))
    terms=[w[i]*w[j]*(f(y0[i],y0[j])-f(G0[i],G0[j])) for i in range(l+1) for j in range(l+1,n)]
    bad=d<-tol or d>th*y0[l]+tol or min(terms)<-tol*w.sum()**2 or sum(terms)>th*w[:l+1].sum()*y0[l]*(1+1e-6)+tol*w.sum()**2
    for j in range(l+1,n): bad|=th*((w[l+1:j+1]*y0[l+1:j+1]).sum()-w[:j+1].sum()*y0[l])>w[:j+1].sum()*P(y0,j)*(1+1e-6)
    stat['n9']+=1; stat['bad9']+=int(bad)
print(stat)
# two-sided uniqueness: very different boundary conditions at the two ends
for beta in (.3,.7):
    for sig in (1.,3.):
        W=np.exp(sig*rng.normal(size=121)); W[60]=max(W[60],1); out=[]
        for m in (5,15,30,60):
            w=W[60-m:61+m]; v=[]
            for L,R,ml,mr in ((3*m,3*m,1,1),(30*m,2*m,1,100),(2*m,30*m,100,1)):
                z,r=solve(w,np.array([-L*1.]),np.array([ml*w.sum()]),np.array([R*1.]),np.array([mr*w.sum()]),np.zeros(2*m+1),beta); v.append(np.log((z[m+1]-z[m])/(z[m]-z[m-1])))
            out.append(max(v)-min(v))
        print("two-sided",beta,sig,"spread of log(gap ratio) for m=5,15,30,60:",["%.1e"%x for x in out])
