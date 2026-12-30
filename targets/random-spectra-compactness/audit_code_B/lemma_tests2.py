# Curated by Paata Ivanisvili
import numpy as np, math
rng=np.random.default_rng(11)
# T4: Lemma 9.  F: A° -> C^M rows of a matrix with orthonormal columns (possibly restricted), |F(a)|^2<=1.
def lemma9(M,Nq,theta,n=4096,reps=60,kind=0):
    A=np.sort(rng.choice(np.arange(1,n+1),Nq,replace=False))
    X=rng.normal(size=(Nq,M))+1j*rng.normal(size=(Nq,M))
    if kind==1: X*= (rng.random((Nq,1))**4+1e-3)   # very unequal rows
    if kind==2: # structured: u_j = e_{a_j} blocks
        X=np.zeros((Nq,M),complex)
        for i in range(Nq): X[i,i%M]=1
    if kind==3: # rank-one like clusters
        X=np.exp(2j*np.pi*np.outer(np.arange(Nq),np.arange(M))/Nq)
    F,_=np.linalg.qr(X)
    w=(np.abs(F)**2).sum(1)
    keep=np.ones(Nq,bool)
    if kind==1: keep=w>np.median(w)   # a window A°
    F0=F[keep]; A0=A[keep]; e0=w[keep].sum()/M
    G=2*n
    def ev(c):  # c: len x M
        f=np.zeros((G,M),complex); f[A0]=c; return np.fft.ifft(f,axis=0)*G
    f0=ev(F0); Phi=(np.abs(f0)**2).sum(1)/M
    acc=0
    for r in range(reps):
        z=(rng.random(len(A0))<theta)[:,None]
        g=ev(F0*z); acc+=np.mean(((np.abs(g)**2).sum(1)/(theta*M)-theta*Phi-(1-theta)*e0)**2)
    return acc/reps/(21/(theta*M))
for kind in range(4):
    for (M,Nq,th) in [(1,50,0.3),(4,200,0.1),(16,300,0.2),(64,400,0.5),(30,400,0.05)]:
        print("T4 Lemma 9 kind",kind,"M",M,"#A°",Nq,"theta",th," E int|..|^2 /(21/(theta M)) =",round(lemma9(M,Nq,th,kind=kind),3))
# T5: Step 2: maximise the three sums over sequences obeying (D.6)
C1=1.0
best={'g1':0,'g2':0}
for trial in range(200000):
    L=int(rng.integers(3,16)); C=1.0; s=1.0
    def seq():
        g2=rng.random(L)**rng.uniform(1,12)*(rng.random(L)<rng.uniform(0.2,1)); g2=g2/max(g2.sum(),1e-300)*rng.uniform(0.3,1)
        sj=2.0**np.arange(L)*C*s
        sig=g2*sj*rng.uniform(1,2,L)   # sigma_j in [s_j g2, 2 s_j g2]
        return np.sqrt(g2),sig
    g,a=seq(); h,b=seq()
    J=int(rng.integers(0,4))
    A,B=np.meshgrid(a,b,indexing='ij'); GG=np.outer(g,h); mx=np.maximum(A,B); mn=np.minimum(A,B)
    I,K=np.meshgrid(np.arange(L),np.arange(L),indexing='ij'); far=np.abs(I-K)>J
    with np.errstate(divide='ignore',invalid='ignore'):
        r1=np.where(mx>0,GG*np.sqrt(mn/mx),0); r2=np.where(mx>0,GG*np.sqrt(s/mx),0)
    best['g1']=max(best['g1'],(r1*far).sum()/(14*2**(-J/2))); best['g2']=max(best['g2'],r2.sum()/(40/np.sqrt(C)))
print("T5 max ratio first terms / bound, second terms / bound:",best)
