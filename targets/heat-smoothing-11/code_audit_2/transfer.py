# Curated by Paata Ivanisvili
# Z7, Section 1: transfer theorem and converse on random reversible chains; every inequality of the proof; the new chain on X x {1,-1} is built explicitly
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(7)
def chain(n):
    pi=rng.dirichlet(np.ones(n)*rng.choice([.3,1,4])); W=np.exp(rng.normal(size=(n,n))*rng.choice([0,1,3])); W=np.triu(W,1)*(rng.random((n,n))<rng.choice([.4,1])); W+=np.diag(np.full(n-1,.05),1)*(1); W=W+W.T
    return pi,W,(np.diag(W.sum(1))-W)/pi[:,None]
def least(N,a,phi):     # least h>=phi with (N+a)h>=0 : monotone policy iteration from below
    n=len(phi); A=N+a*np.eye(n); D=np.diag(A).copy(); free=np.zeros(n,bool); h=phi.copy()
    for it in range(10*n):
        Th=(D*h-A @ h)/D; new=free|(Th>h*(1+1e-13)+1e-300)
        if (new==free).all(): break
        free=new; c=~free
        if c.any(): h=phi.copy(); h[free]=np.linalg.solve(A[np.ix_(free,free)],-A[np.ix_(free,c)] @ phi[c])
        else: raise ValueError("no contact")
        h=np.maximum(h,phi)
    return h,free
cnt=[0,0]
w=dict(kill=9,Eh=-9,compl=0,up=-9,thm=-9,conv1=9,conv2=-9,eig=0,odd=0)
for t in range(3000):
    n=rng.integers(3,9); pi,W,N=chain(n); S=np.sqrt(pi)[:,None]*N/np.sqrt(pi)[None,:]; lam,V=np.linalg.eigh((S+S.T)/2); U=V/np.sqrt(pi)[:,None]; j=rng.integers(1,n); d=lam[j]; p=rng.choice([2.3,3,4,8.]); q=p/(p-1); E=lambda f:(pi*f).sum()
    u=U[:,j:] @ (rng.normal(size=n-j)*np.exp(rng.normal(size=n-j))); u/=np.abs(u).max()
    for direction in (0,1):
        r_=q if direction==0 else p; o=p if direction==0 else q
        a=(E(abs(N @ u)**r_)/E(abs(u)**r_))**(1/r_); phi=abs(u)**r_; h,free=least(N,a,phi); M=(N+a*np.eye(n)) @ h; pos=np.maximum((N+a*np.eye(n)) @ phi,0)
        sc=abs(N).max()*h.max(); w['kill']=min(w['kill'],M.min()/sc); w['up']=max(w['up'],((M-pos)/sc).max()); w['compl']=max(w['compl'],(M*(h>phi*(1+1e-7)+1e-12)).max()/sc); w['Eh']=max(w['Eh'],E(h)/((1+r_)*E(phi))-1)
        cnt[0]+=1; cnt[1]+=h.min()>1e-6*h.max()
        # chain on X x {+-1}: measure h^2 pi/2, conductances w h h/2 (same sign), kill: M h pi/2 *(1/2) between (x,1),(x,-1)
        m=np.concatenate([h*h*pi,h*h*pi])/2; WW=np.zeros((2*n,2*n)); B=W*np.outer(h,h)/2; WW[:n,:n]=B; WW[n:,n:]=B; k=np.where(free,0,np.maximum(M,0))/h
        for x in range(n): WW[x,n+x]=WW[n+x,x]=h[x]**2*pi[x]/2*k[x]/2
        NN=(np.diag(WW.sum(1))-WW)/m[:,None]; f=np.concatenate([u/h,-u/h]); coef=[(pi*u*U[:,i]).sum() for i in range(n)]
        for i in range(j,n):
            g=np.concatenate([U[:,i]/h,-U[:,i]/h]); w['eig']=max(w['eig'],(np.abs(NN @ g-(lam[i]+a)*g)/(abs(NN) @ abs(g)+1e-12*abs(NN).max()*abs(g).max())).max() if h.min()>1e-6*h.max() else 0)
        num=(m*abs(f)**(o-2)*f*(NN @ f)).sum() if o>2 else (m*np.sign(f)*abs(f)**(o-1)*(NN @ f)).sum(); den=(m*abs(f)**o).sum()
        if direction==0: w['thm']=max(w['thm'],num/den/(2*(1+q)**(p-2)*a))
        else: w['conv1']=min(w['conv1'],den/E(abs(u)**p)); w['conv2']=max(w['conv2'],num/(2*a*(1+p)**(2-q)*E(abs(u)**p)))
print({k:float(v) for k,v in w.items()}); print("cases, cases used for eig:",cnt); print("needed: kill>=0, up<=0, compl=0, Eh<=0, thm<=1, eig=0, conv1>=1, conv2<=1 (up to rounding)")
