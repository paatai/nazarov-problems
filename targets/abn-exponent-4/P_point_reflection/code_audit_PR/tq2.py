# Curated by Paata Ivanisvili
# Theorem Q (a),(b) for S=K u N (N within 1/3 of K, l=0), x_1 in {0,+-1/6}: x_1 is reached by mirrors ([P],3.4)
import numpy as np
from tq import blocks
from jplus import expect
from ucheck import uvals
def grid(S):
    """evaluation points outside S and the pieces they represent (max of the two ends of a piece is used)"""
    S=sorted(S); ed=[]
    L=S[0][0]; R=S[-1][1]; ed.append(np.r_[L-np.geomspace(.002,3,14)[::-1]]); 
    for (a,b),(c,d) in zip(S[:-1],S[1:]): ed.append(b+(c-b)*np.array([.03,.2,.5,.8,.97]))
    ed.append(R+np.geomspace(.002,3,14)); return ed
def run(nm,S,Sig,J,ts=(12,15,18,21,24)):
    S=sorted(S); G=grid(S); yo=np.concatenate(G); x1=[.0137,1/6-1e-3,-1/6+1e-3]; xN=[a+(b-a)*.4871 for a,b in S if not (a<0<b)]; pts=x1+xN+list(yo)
    L=np.array([blocks(S,Sig,[J],float(t),pts)[0] for t in ts]); assert np.isfinite(L).all()
    A=np.array([np.polyfit(2*np.pi*np.array(ts,float),L[:,i],1)[0] for i in range(len(pts))]); H1=A[:3]; HN=A[3:3+len(xN)]; Ho=np.maximum(A[3+len(xN):],0); mj=sum(Sig[j][1]-Sig[j][0] for j in J)
    pieces=[]; k=0
    ends=[(-np.inf,S[0][0])]+[(b,c) for (a,b),(c,d) in zip(S[:-1],S[1:])]+[(S[-1][1],np.inf)]
    for g,(lo,hi) in zip(G,ends):
        h=Ho[k:k+len(g)]; k+=len(g); e=np.r_[lo if np.isfinite(lo) else g[0]-1,g,hi if np.isfinite(hi) else g[-1]+1]; hh=np.r_[h[0],h,h[-1]]
        for i in range(len(e)-1): pieces.append((e[i],e[i+1],max(hh[i],hh[i+1])))
    B=mj*uvals(S,x1)+expect(S,pieces,x1); print(f"{nm}: (a) H_J(x1)={np.round(H1,3)} bound={np.round(B,3)} max ratio {np.max(H1/B):.3f} | (b) sup over outside {Ho.max():.3f}, over N {HN.max():.3f} <= min_x1 H_J={H1.min():.3f}",flush=True)
S1=[(-.5,.5),(.55,.8)]; S2=[(-.8,-.6),(-.5,.5),(.53,.6)]; S3=[(-.83,-.51),(-.5,.5),(.51,.83)]
sg=[(-.6,-.35),(-.25,.25),(.35,.6)]; sh=[(-.52,-.27),(-.25,.25),(.27,.52)]
for nm,S in (('N right .05-.3',S1),('N both sides',S2),('N both, .01-.33',S3)):
    for sn,Sig in (('gap .1',sg),('gap .02',sh)):
        for J in ([0,2],[0,1,2]): run(f"{nm}, Sigma {sn}, J={J}",S,Sig,J)
