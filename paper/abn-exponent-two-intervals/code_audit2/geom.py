# Curated by Paata Ivanisvili
# Own numerical tests for Section 4 (paper audit 2, N131): Martin functions from theta' = prod(z-xi_i)/sqrt(R), Gauss-Chebyshev quadrature.
import numpy as np, sys, time
rng=np.random.default_rng(11)
nq=60; tk=np.cos((2*np.arange(1,nq+1)-1)*np.pi/(2*nq))
def xi_of(a,b):
    N=len(a); m=(a+b)/2; r=(b-a)/2; A=np.zeros((N,N)); rhs=np.zeros(N); c=m.mean()
    for i in range(N):
        x=m[i]+r[i]*tk; w=np.ones(nq)
        for j in range(N):
            if j!=i: w=w/np.sqrt(np.abs((x-a[j])*(x-b[j])))
        for k in range(N): A[i,k]=np.sum(w*(x-c)**k)/np.sum(w)
        rhs[i]=-np.sum(w*(x-c)**N)/np.sum(w)
    co=np.linalg.solve(A,rhs); p=np.r_[1,co[::-1]]; z=np.sort(np.roots(p).real)+c; return z
def up(a,b,xi,i,ph):      # |theta'| dx in the variable x=m+r cos(ph): u' dx = -prod/.. ; returns du/dphi
    m=(a[i]+b[i])/2; r=(b[i]-a[i])/2; x=m+r*np.cos(ph); v=np.ones_like(x)
    for j in range(len(a)):
        v=v*np.abs(x-xi[j]) if j!=i else v*(x-xi[j])
        if j!=i: v=v/np.sqrt(np.abs((x-a[j])*(x-b[j])))
    return v
gl,gw=np.polynomial.legendre.leggauss(40)
def height(a,b,xi,i,x=None):   # u_E(x) = int from b_i down to x
    m=(a[i]+b[i])/2; r=(b[i]-a[i])/2; x=xi[i] if x is None else x; P=np.arccos(np.clip((x-m)/r,-1,1)); ph=P*(gl+1)/2
    return np.sum(gw*up(a,b,xi,i,ph))*P/2
def aD(D): return 2*np.sqrt(D*(1+D))/(1+2*D)
def rnd(N,sc=None):
    l=10**rng.uniform(-2.5,0,N); g=10**rng.uniform(-2.5,.7,N-1); a=np.r_[0,np.cumsum(l[:-1]+g)]; b=a+l; L=l.sum(); return a/L,b/L
t0=time.time(); worst=9; ws=None; cnt=0; w43=9; w45=9; w47=9; wM1=9
for it in range(int(sys.argv[1])):
    N=rng.integers(2,7); a,b=rnd(N); xi=xi_of(a,b)
    if not (np.all(xi>a) and np.all(xi<b)): continue
    h=np.array([height(a,b,xi,i) for i in range(N)]); wM1=min(wM1,1-2*h.max()); gaps=a[1:]-b[:-1]
    G=np.r_[0,np.cumsum(gaps)]
    for i0 in range(N):
        R=[i for i in range(i0+1,N) if rng.random()<.7]; Lf=[i for i in range(i0-1,-1,-1) if rng.random()<.7]
        s=2*h[i0]; g0=0
        for i in R: g=G[i]-G[i0]; s+=2*aD(g-g0)*h[i]; g0=g
        g0=0
        for i in Lf: g=G[i0]-G[i]; s+=2*aD(g-g0)*h[i]; g0=g
        if len(R)+len(Lf)>0:
            cnt+=1
            if 1-s<worst: worst=1-s; ws=(N,i0,R,Lf)
    # Lemma 4.3: close the gaps
    M=N-1; am,bm=a[:M],b[:M]; xm=xi_of(am,bm); L=(bm-am).sum(); B=bm[-1]
    for i in range(M):
        for x in rng.uniform(am[i],bm[i],3):
            Tx=B-(bm[i]-x)-(bm-am)[i+1:].sum(); w43=min(w43,(np.sqrt(max((B-Tx)*(Tx-B+L),0))-height(am,bm,xm,i,x))/L)
    w45=min(w45,np.min((xi[:M]-xm)/(bm-am)))                                   # Lemma 4.5
    x=xi[-1]; kap=np.prod(x-xi[:M])/np.sqrt(abs(np.prod((x-a)*(x-b)))); dL=np.sum(1/(b-x)-1/(a-x))/kap; w47=min(w47,dL-2*aD((a[-1]-b[-2])/1.0))   # Prop 4.7, L=1
print('chains',cnt,'smallest slack in Theorem 4.8:',worst,ws); print('(M1) 1-2 max u >=',wM1,'; Lemma 4.3 slack >=',w43,'; Lemma 4.5 (xi-xi0)/length >=',w45,'; Prop 4.7 slack >=',w47,' time',round(time.time()-t0,1))
# Lemma 4.6 on random data
mu,p0,g=10**rng.uniform(-3,3,(3,400000)); v=p0*rng.uniform(0,1,400000); L=mu+p0; A1=v*(p0-v); tau=g+v; A2=tau*(tau+mu)
S=(p0*np.sqrt(A2/A1)-mu*np.sqrt(A1/A2))/(tau+mu/2)-2*aD(g/L); print('Lemma 4.6 slack >=',S.min())
# Lemma 4.2: finite differences
a,b=rnd(4); xi=xi_of(a,b)
def data(a,b):
    xi=xi_of(a,b); h=np.array([height(a,b,xi,i) for i in range(len(a))]); p=[]
    for i in range(len(a)-1):   # p_{i+1}-p_i
        m=(b[i]+a[i+1])/2; r=(a[i+1]-b[i])/2; x=m+r*tk; w=np.ones(nq)
        for j in range(len(a)): w=w*np.abs(x-xi[j])/np.sqrt(np.where(j==i,np.abs(x-a[j]),1)*np.where(j==i+1,np.abs(x-b[j]),1)*np.where((j!=i)&(j!=i+1),np.abs((x-a[j])*(x-b[j])),1))
        p.append(np.sum(w)*np.pi/nq)
    return np.array(p),h,xi
p,h,xi=data(a,b); kap=np.array([np.prod(np.abs(xi[i]-np.delete(xi,i)))/np.sqrt(abs(np.prod((xi[i]-a)*(xi[i]-b)))) for i in range(4)])
hd=np.array([.3,-.2,.5,.1]); va=np.array([np.sum(hd/(kap*(q-xi))) for q in a]); vb=np.array([np.sum(hd/(kap*(q-xi))) for q in b]); e=1e-6
p1,h1,_=data(a+e*va,b+e*vb); p2,h2,_=data(a-e*va,b-e*vb); print('Lemma 4.2: dp =',np.abs((p1-p2)/(2*e)).max(),' error of dh =',np.abs((h1-h2)/(2*e)-hd).max())
