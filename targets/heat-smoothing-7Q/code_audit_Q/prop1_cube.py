# Curated by Paata Ivanisvili
# own check of Proposition 1 on the discrete cube (vector valued f), n = 2, 3, m = 1, 2, 3
import numpy as np, itertools
rng=np.random.default_rng(11)
c2=np.array([1/90,-3/20,3/2,-49/18,3/2,-3/20,1/90])
def setup(n):
    X=np.array(list(itertools.product([1,-1],repeat=n))); idx={tuple(x):i for i,x in enumerate(X)}
    S=[np.array([idx[tuple(np.where(np.arange(n)==i,-x,x))] for x in X]) for i in range(n)]
    return X,S
def P(R,X): 
    return np.prod(1+np.exp(-R)*X[:,None,:]*X[None,:,:],-1)/len(X)
def run(n,m,r,L,lam,t1,T1,s,f,X,S,full=True):
    a=r-1; rho=[(1+L)*lam**j for j in range(m+1)]; T=T1+L*s; N=len(X)
    u=P(t1+s,X) @ f; D=lambda v,i:(v-v[S[i]])/2
    sq=(u**2).sum(1); Gam=sum((D(u,i)**2).sum(1) for i in range(n)); Gam2=Gam+sum((D(D(u,i),j)**2).sum(1) for i in range(n) for j in range(n) if i!=j)
    PT=P(T,X); K=[PT @ sq]
    for j in range(1,m+1): K.append(P(rho[j]*s,X) @ K[-1]**r)
    F=np.mean(K[m]**r)
    if not full: return np.log(F)
    q=[r**(m+1-j) for j in range(m+2)]
    Lap=lambda v:sum(0.5*(v[S[i]]-v) for i in range(n))
    nu=[Lap(k)/k for k in K]; th=PT @ Gam/K[0]; N2=PT @ Gam2/K[0]
    kap=[rho[0]*nu[0]-2*th]
    Pc=[None]+[P(rho[j]*s,X)*(K[j-1]**r)[None,:]/K[j][:,None] for j in range(1,m+1)]   # law of X_{j-1} given X_j
    for j in range(1,m+1): kap.append(rho[j]*nu[j]+r*Pc[j] @ kap[j-1])
    # arrays on (x_j,...,x_m): axes order j..m
    def LJ(A):
        out=0
        for i in range(n):
            B=A
            for ax in range(A.ndim): B=np.take(B,S[i],axis=ax)
            out=out+0.5*(B-A)
        return out
    def up(v,j,l):   # function of x_l as array on (x_j..x_m)
        sh=[1]*(m+1-j); sh[l-j]=N; return v.reshape(sh)
    H=[None]*(m+1); chi=[None]*(m+1)
    for j in range(m+1):
        h=np.ones([N]*(m+1-j))
        for l in range(j,m+1): h=h*up(K[l]**a,j,l)
        H[j]=h; chi[j]=LJ(h)/h
    top=K[m]**r/F/N
    def cexp(A,j):   # E[A(x_{j-1},...)|G_j]
        W=Pc[j].T.reshape([N,N]+[1]*(m-j)); return (A*W).sum(0)
    def mean(A,j):
        A=A*np.ones([N]*(m+1-j))
        for l in range(j+1,m+1): A=cexp(A,l)
        return (A*top).sum()
    eta=[up(nu[j],j,j)-chi[j] for j in range(m+1)]; Y=[r*up(nu[j],j,j)-eta[j] for j in range(m+1)]
    G=[rho[0]*eta[0]]; dl=[0*eta[0]]
    for j in range(1,m+1): dl.append(cexp(G[j-1],j)); G.append(rho[j]*eta[j]+dl[j])
    Yt=[r*up(kap[j],j,j)-G[j] for j in range(m+1)]
    Rj=[rho[j]**2*eta[j]*Y[j]+2*rho[j]*dl[j]*Y[j]+a*dl[j]**2 for j in range(m+1)]
    val=mean(Yt[m]**2,m)-mean(Yt[m],m)**2
    for j in range(m): val+=q[j+1]*mean(cexp(Yt[j]**2,j+1)-cexp(Yt[j],j+1)**2,j+1)
    SR=sum(q[j+1]*mean(Rj[j],j) for j in range(m+1)); last=4*q[0]*mean(up(N2-th**2,0,0),0)
    return val+SR+last,SR,(N2+th/(np.exp(2*T)-1)-th**2).min()
for n,m,r in ((2,1,1.7),(2,2,1.6),(3,1,1.9),(3,2,1.5),(2,3,1.8)):
    X,S=setup(n); f=rng.normal(size=(2**n,2)); f=f-f.mean(0)
    a=run(n,m,r,0.6,1.4,0.1,0.4,0.3,f,X,S); h=0.01
    v=[run(n,m,r,0.6,1.4,0.1,0.4,0.3+k*h,f,X,S,False) for k in range(-3,4)]
    print(f"cube n={n} m={m} r={r}: fd {(c2 @ np.array(v))/h**2:.8f} formula {a[0]:.8f}  sum q R_j {a[1]:.5f}  min of Lemma-2 defect {a[2]:.2e}")
