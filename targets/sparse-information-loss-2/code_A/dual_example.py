# Curated by Paata Ivanisvili
# dual example: exponent q<=2, weight u, sigma=u^{-1/(q-1)}; checks A_q-constant/kappa, and norms by a power-type iteration
import numpy as np, sys
def build(N,q,m=6):
    eta=1/(16*np.sqrt(N)); kap=N**(1.5*q-1); b=2-q; beta=b/(q-1)
    lev=[[0.0]]
    for k in range(N): lev.append([p+c*16.0**-k for p in lev[-1] for c in (.25,.75)])
    lastp=np.array(lev[N]); lN=16.0**-N
    def Hg(x): # hilbert transform of gamma
        d=x-lastp; return 8.0**N*np.sum(np.log(np.abs(d/(d-lN))))
    cells=[]  # (left,right,log sigma)
    for k in range(N):
        l=16.0**-k
        for p in lev[k]:
            lo,hi=p+5*l/16+1e-12*l,p+.75*l-1e-12*l
            for _ in range(60):
                mid=(lo+hi)/2
                if Hg(mid)>0: lo=mid
                else: hi=mid
            z=(lo+hi)/2; h=eta*l/2
            sJ=(kap/eta)**(-1/(q-1))*8.0**k
            for j in range(m): cells.append((z-h+j*2*h/m,z-h+(j+1)*2*h/m,sJ))
            def fill(a,bb):  # graded cells on [a,bb] outside J
                r=[a]; s=np.sign((a+bb)/2-z)
                x=a
                while x<bb-1e-15*l:
                    step=max(h/2,abs(x-z)*0.35) if s>0 else max(h/2,min(abs(x-z)*0.35/1.35,1e9))
                    y=min(bb,x+step); 
                    if bb-y<0.2*step: y=bb
                    c=(x+y)/2; cells.append((x,y,8.0**k/N*max(abs(c-z)/l,eta)**beta)); x=y
            fill(p,p+l/4); fill(p+5*l/16,z-h); fill(z+h,p+.75*l); fill(p+13*l/16,p+l)
    for p in lev[N]:
        for j in range(4): cells.append((p+j*lN/4,p+(j+1)*lN/4,8.0**N))
    x=0.0;st=.05
    while x<200:
        cells.append((-x-st,-x,1/N)); cells.append((1+x,1+x+st,1/N)); x+=st; st*=1.3
    cells=np.array(sorted(cells)); return cells,lev,kap
def run(N,q):
    c,lev,kap=build(N,q); a,b,s=c[:,0],c[:,1],c[:,2]; h=b-a; u=s**(1-q)
    U=np.r_[0,np.cumsum(u*h)]; S=np.r_[0,np.cumsum(s*h)]; E=np.r_[a,b[-1]]
    M=len(a); Aq=0
    for i in range(M):
        L=E[i+1:]-E[i]; Aq=max(Aq,np.max((U[i+1:]-U[i])/L*((S[i+1:]-S[i])/L)**(q-1)))
    t=(a+b)/2
    K=np.log(np.abs((t[:,None]-a[None,:])/(t[:,None]-b[None,:])))  # H of indicator of cell j at midpoints
    g=np.random.default_rng(1).standard_normal(M)*1.0
    best=0
    for start in range(3):
        f=np.random.default_rng(start).standard_normal(M) if start else np.ones(M)
        for it in range(60):   # nonlinear power iteration on L^q(sigma)->L^q(u)
            f/= (np.sum(np.abs(f)**q*s*h))**(1/q)
            Hf=K@(f*s); nr=(np.sum(np.abs(Hf)**q*u*h))**(1/q); best=max(best,nr)
            psi=np.sign(Hf)*np.abs(Hf)**(q-1)*u*h
            v=(K.T@psi)/h; f=np.sign(v)*np.abs(v)**(1/(q-1))
    AS=np.zeros(M)
    for k in range(N):
        for p in lev[k]:
            i0=np.searchsorted(E,p-1e-14); i1=np.searchsorted(E,p+16.0**-k-1e-14*16.0**-k)
            AS[i0:i1]+=(S[i1]-S[i0])*16.0**k
    inn=(t>0)&(t<1)
    r=(np.sum(AS**q*u*h)/np.sum((s*h)[inn]))**(1/q)
    print('q=%.2f N=%d cells=%d  Aq/kappa=%.2f  ||H||/N=%.2f  ||A_S||/N^1.5>=%.2f'%(q,N,M,Aq/kap,best/N,r/N**1.5),flush=True)
for q in (2.0,1.5,1.2):
    for N in (1,2,3,4,5): run(N,q)
