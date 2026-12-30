# Curated by Paata Ivanisvili
# sanity test of the multi-level Theorem 1 against exact heights: random S (1-3 comps), Sigma (3-5 comps of very different lengths), units pi; T=|S||Sigma|
import sys, math, numpy as np, time
from flint import ctx
from heights2 import heights
from obst import cells, Lam
def norm(Q,m):
    t=sum(r-l for l,r in Q); c=(Q[0][0]+Q[-1][1])/2; return [((l-c)*m/t,(r-c)*m/t) for l,r in Q]
def martin(Q):
    ed=cells(Q,(Q[-1][1]-Q[0][0])*1.1,40); xx,h,L=Lam(ed); I=np.zeros(len(xx),bool)
    for l,r in Q: I|=(xx>l)&(xx<r)
    u=np.zeros(len(xx)); J=np.where(I)[0]; u[J]=np.linalg.solve(L[np.ix_(J,J)],np.ones(len(J))); return xx,u
def multilevel(G,mS,s):
    """(s/2) sum_{m>=2} (sig_m-sig_{m+1}) (g_m+sbar)/(g_m+sig_{m+1}) + (sig_1-sig_2) mS"""
    N=len(G); L=np.array([r-l for l,r in G]); o=np.argsort(-L); sg=np.append(L[o],0.); sb=(sg[0]+sg[1])/2; b=(sg[0]-sg[1])*mS
    for m in range(2,N+1):
        idx=sorted(o[:m]); g=min(G[idx[i+1]][0]-G[idx[i]][1] for i in range(m-1)); b+=s/2*(sg[m-1]-sg[m])*(g+sb)/(g+sg[m])
    return b
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); s=math.sqrt(T); ctx.prec=int(260+10*T); t0=time.time(); W=[]
    while time.time()-t0<float(sys.argv[3]):
        M=int(rng.integers(1,4)); N=int(rng.integers(3,6))
        L=rng.dirichlet(np.ones(M)); g=np.exp(rng.uniform(np.log(.02),np.log(.6),M)); x=0; Q=[]
        for i in range(M): Q.append((x,x+L[i])); x+=L[i]+g[i]
        L=10**rng.uniform(-2,0,N); L/=L.sum(); g=np.exp(rng.uniform(np.log(.02),np.log(1.5),N)); x=0; R=[]
        for i in range(N): R.append((x,x+L[i])); x+=L[i]+g[i]
        S=norm(Q,s); G=norm(R,s); xs,uS=martin(S); mS=uS.max(); b=multilevel(G,mS,s)
        X=[l+q*(r-l) for l,r in S for q in (.08,.25,.4,.5,.6,.75,.92)]; h=heights(S,G,X)[:,0]; W.append((h.max(),b,M,N))
    W=np.array(W); print('T',T,'runs',len(W),'max(th0-bound) %.3f, max ratio th0/bound %.3f'%((W[:,0]-W[:,1]).max(),(W[:,0]/W[:,1]).max()),'| bound<=T/2 in',int((W[:,1]<=T/2).sum()))
