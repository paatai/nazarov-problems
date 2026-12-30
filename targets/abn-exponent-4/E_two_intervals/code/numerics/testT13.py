# Curated by Paata Ivanisvili
# sanity test of Theorem 1 and Theorem 3 against exact heights: random S (1-3 comps), Sigma (2-4 comps), units pi; T=|S||Sigma|; prints the largest excess th_0(x)-bound(x) (must be O(log T))
import sys, math, numpy as np, time
from flint import ctx
from heights2 import heights
from obst import cells, Lam
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); s=math.sqrt(T); ctx.prec=int(260+10*T); t0=time.time(); W=[]
def norm(Q,m):
    t=sum(r-l for l,r in Q); c=(Q[0][0]+Q[-1][1])/2; return [((l-c)*m/t,(r-c)*m/t) for l,r in Q]
def rnd(n,lo,hi,al):
    L=rng.dirichlet(np.ones(n)*al); g=np.exp(rng.uniform(np.log(lo),np.log(hi),n)); x=0; Q=[]
    for i in range(n): Q.append((x,x+L[i])); x+=L[i]+g[i]
    return Q
def martin(Q,pts=None):
    ed=cells(Q,(Q[-1][1]-Q[0][0])*1.1,40); xx,h,L=Lam(ed); I=np.zeros(len(xx),bool)
    for l,r in Q: I|=(xx>l)&(xx<r)
    u=np.zeros(len(xx)); J=np.where(I)[0]; u[J]=np.linalg.solve(L[np.ix_(J,J)],np.ones(len(J))); return xx,u
while time.time()-t0<float(sys.argv[3]):
    M=int(rng.integers(1,4)); N=int(rng.integers(2,5)); S=norm(rnd(M,.02,.6,1.),s); G=norm(rnd(N,.02,.8,1.),s)
    xs,uS=martin(S); xi,uG=martin(G); nj=sorted([uG[(xi>l)&(xi<r)].max() for l,r in G]); n2=nj[-2]
    sg=sorted([r-l for l,r in G]); s1,s2=sg[-1],sg[-2]; sb=(s1+s2)/2; g=min(G[i+1][0]-G[i][1] for i in range(N-1)); mS=uS.max()
    b1=min(s/2*(s1+s2*sb/g),(sb+g)*s/math.pi*math.log(1/math.tan(math.pi*g/(4*(sb+g))))+(s1-s2)*mS/2)
    hull=S[-1][1]-S[0][0]; X=[];B=[]
    for l,r in S:
        for q in (.08,.25,.4,.5,.6,.75,.92):
            x=l+q*(r-l); X.append(x); B.append(s*np.interp(x,xs,uS)+(hull-(r-l)+2*abs(x-(l+r)/2))*n2)
    h=heights(S,G,X)[:,0]; B=np.array(B); W.append((h.max()-b1,(h-B).max(),h.max(),b1,B[(h-B).argmax()],T/2,M,N))
W=np.array(W); print('T',T,'runs',len(W),'max(th0-T1) %.3f  max(th0-T3) %.3f'%(W[:,0].max(),W[:,1].max()),'| ratio th0/T1: max %.3f  th0/T3 max %.3f'%((W[:,2]/W[:,3]).max(),0),'| T1<=T/2 in',int((W[:,3]<=T/2).sum()))
