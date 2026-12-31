# Curated by Paata Ivanisvili
"""N129 O1 blind reconstruction: tests of Claim 3 (random sets, linear programming on the projection), of Claim 4 (grid) and of the transitions (d = 2 pi)."""
import numpy as np
from lp import sup,T,pi
def fx(L,b):
    """the argument of T_N in Claims 1-3"""
    if L<=2*pi: return np.sin((2*L-b)/4)/np.sin(b/4) if b>=2*L-2*pi else 1/np.sin(b/4)
    K=int(np.ceil(L/(2*pi)-1e-12)); x=max(b/(2*pi*K),1-(L-b)/(2*pi*(K-1))); return 1/np.sin(pi*x/2)
def proj(A):
    ev=[]
    for a,c in A:
        while a<c-1e-12: k=np.floor(a/(2*pi)+1e-12); e=min(c,2*pi*(k+1)); ev.append((a-2*pi*k,e-2*pi*k)); a=e
    ev.sort(); out=[]
    for a,c in ev:
        if out and a<=out[-1][1]+1e-9: out[-1]=(out[-1][0],max(out[-1][1],c))
        else: out.append((a,c))
    return out
if __name__=="__main__":
    rng=np.random.default_rng(3)
    for N in (1,2,3):
        w=0; n=0
        for k in range(150):
            L=rng.uniform(2*pi,6*pi); b=L*rng.uniform(.05,.97); m=rng.integers(1,5); g=rng.dirichlet(np.ones(m+1)*rng.choice([.5,2]))*(L-b); e=rng.dirichlet(np.ones(m)*rng.choice([.5,2]))*b; A=[]; y=g[0]
            for i in range(m): A.append((y,y+e[i])); y+=e[i]+g[i+1]
            F=[q for q in proj(A) if q[1]-q[0]>1e-6]; C=T(N,fx(L,b))
            if len(F)==1 and F[0][1]-F[0][0]>2*pi-1e-6: v=1/C
            else: v=max(sup(N,F,t,60) for t in np.linspace(0,2*pi,41))/C
            w=max(w,v); n+=1
        K=lambda L: int(np.ceil(L/(2*pi))); z=0
        for L,b in ((2*pi*1.3,3.),(2*pi*1.3,7.),(2*pi*2.5,9.),(2*pi*2.5,14.),(4*pi,5.)):      # the sharp configuration of Section 3
            x=np.arcsin(1/fx(L,b))*2/pi; q=2*pi*x; r=L-2*pi*(K(L)-1); size=sum(max(0,min(L,2*pi*j+q)-2*pi*j) for j in range(K(L))); z=max(z,abs(size-b)+abs(sup(N,[(0,q)],q/2+pi,90)/T(N,fx(L,b))-1))
        print("Claim 3, N=%d: largest quotient over %d random sets %.6f; sharp configuration: error %.1e"%(N,n,w,z),flush=True)
    G=[(L,b) for L in np.concatenate([np.linspace(.05,20,400),2*pi*np.array([.5,1,2,3])]) for b in np.linspace(.001,1,400)*L]; d=[2*L/b-1-fx(L,b) for L,b in G]; print("Claim 4: smallest value of 2L/b-1-f on %d points: %.2e"%(len(G),min(d)))
    e=1e-7; print("transitions: b=2L-d: %.1e; L=d: %.1e, L=2d: %.1e; f(L,L)-1: %.1e"%(max(abs(fx(L,2*L-2*pi+e)-fx(L,2*L-2*pi-e)) for L in (3.5,5.,6.)),max(abs(fx(2*pi+e,b)-fx(2*pi-e,b)) for b in (.5,3.,6.)),max(abs(fx(4*pi+e,b)-fx(4*pi-e,b)) for b in (.5,5.,12.)),max(abs(fx(L,L)-1) for L in (1.,3.,2*pi,9.,4*pi,15.))))
