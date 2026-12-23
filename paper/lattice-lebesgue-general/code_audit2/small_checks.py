# Curated by Paata Ivanisvili
"""Lemma 3.1 for 60 finite sets, the constants of Lemma 2.1(2), and the number of pairs (5.3). Evidence only."""
import numpy as np
rng=np.random.default_rng(4)
def norm(R,n=512):
    a=np.zeros((n,n),complex); np.add.at(a,(R[:,0]%n,R[:,1]%n),1); return np.abs(np.fft.fft2(a)).mean()
w=9
for t in range(60):
    m=int(rng.integers(4,60)); kind=t%3
    if kind==0: R=np.argwhere(rng.random((m,m))<rng.random())
    elif kind==1: g=np.argwhere(np.ones((m,m),bool)); R=g[((g[:,0]-m/2)**2+(g[:,1]-m/2)**2)<(m/2)**2*rng.uniform(.3,1)]
    else: g=np.argwhere(np.ones((m,m),bool)); R=g[(g[:,0]*rng.normal()+g[:,1]*rng.normal())>rng.normal()*m/2]
    if len(R)==0: continue
    for v in ([0,0],[m//2,m//3],R[rng.integers(len(R))]):
        d=R-np.array(v); d=d[(d[:,0]!=0)&(d[:,1]!=0)]; s=abs((1/(d[:,0]*d[:,1])).sum())/np.pi**2
        if s>1e-9: w=min(w,norm(R)/s)
print("(3.1): smallest quotient of the two sides for 60 sets: %.3f (must be >= 1)"%w)
bad=0
for J in range(4,301):
    j=np.arange(1,J+1); val=np.sort(1/np.minimum(j,J+1-j))[::-1]; tail=val.sum()-np.concatenate([[0],np.cumsum(val)])
    for mp in range(0,J-3):
        if tail[mp]<2*np.log((J+1)/(mp+3))-1e-12: bad+=1
print("Lemma 2.1(2): worst sum of 1/min(j,J+1-j) without m' columns < 2 ln((J+1)/(m'+3)): %d cases, all J <= 300 and integers m'"%bad)
J,mp=20,2.05; r=int(np.ceil(mp/2)); print("   for m' = %.2f the step r+1 <= (m'+3)/2 of the proof reads %d <= %.3f"%(mp,r+1,(mp+3)/2))
for X in (60,120,240):
    n=sum(1 for d in range(14,X) for j in range(14,X) if d+2*j<=X); print("(5.3): X = %d: pairs %d, (X-14-28)^2/4 = %.0f"%(X,n,(X-42)**2/4))
