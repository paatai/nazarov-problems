# Curated by Paata Ivanisvili
# N203, paper audit 1: the mechanism of Lemma 4.1 on pairs of words (k = 1) with moderate E: is there always a balanced product of at most four values
# whose two values differ by at least e^{-5.8E}? Here E is defined by equality in (4.1). Evidence only (the lemma assumes E >= 10^4).
import numpy as np, itertools
rng=np.random.default_rng(8)
def pair(n,typ):
    if typ==0: x=rng.integers(0,2,n); y=x.copy(); y[0]=1-x[0]; y[1:]=np.where(rng.random(n-1)<.5,x[1:],rng.integers(0,2,n-1))
    elif typ==1:                                             # opposite Thue-Morse words behind each other: small Fourier difference near 0
        s=np.array([bin(i).count('1')%2 for i in range(n)]); x,y=s,1-s
    else: x=np.tile([1,0],n)[:n]; y=np.tile([0,1],n)[:n]
    return x,y
res=[]
for tr in range(300):
    n=int(rng.integers(8,65)); x,y=pair(n,tr%3); S=10**rng.uniform(-1.6,.4); sg=rng.uniform(2,30)/S; l=np.arange(n); W=np.exp(-l*l/(2*sg*sg)); om=rng.uniform(-2,2)
    tau=np.tan((np.arange(4000)+.5)/4000*np.pi-np.pi/2)+om; F=lambda w,t:(np.exp(1j*S*np.outer(np.atleast_1d(t),l))*W) @ w
    U=3*(1+sg); E=np.mean(np.log(U/np.abs(F(y,tau)-F(x,tau)))); b=.02
    lam=np.linspace(-2.12,2.12,213); best=0
    g=np.linspace(-40,40,4001); Fx,Fy=F(x,g),F(y,g); d=g[1]-g[0]
    best=max(best,np.abs(np.abs(Fy)**2-np.abs(Fx)**2).max(),np.abs(F(y,0)-F(x,0)).max())
    for s in range(0,106,3):                                  # quadruples with t1-t1'=s d, t2-t2'=(s+1)d
        A=Fx[s:]*np.conj(Fx[:len(g)-s]); B=Fy[s:]*np.conj(Fy[:len(g)-s]); i=np.argsort(-np.abs(B-A))[:40]
        A1=Fx[s+1:]*np.conj(Fx[:len(g)-s-1]); B1=Fy[s+1:]*np.conj(Fy[:len(g)-s-1]); k=np.argsort(-np.abs(B1))[:40]; k2=np.argsort(-np.abs(B1-A1))[:40]
        kk=np.r_[k,k2]; best=max(best,np.abs(np.outer(B[i],np.conj(B1[kk]))-np.outer(A[i],np.conj(A1[kk]))).max())
    res.append((-np.log(best)/E,E,tr%3))
r=np.array(res); print('pairs',len(r),'E between %.1f and %.1f; largest cost log(1/difference)/E = %.3f (Lemma 4.1: <= 5.8)'%(r[:,1].min(),r[:,1].max(),r[:,0].max()))
