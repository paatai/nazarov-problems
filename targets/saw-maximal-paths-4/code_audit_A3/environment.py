# Curated by Paata Ivanisvili
"""Hostile audit A3: the environment, SITE percolation on Z^3 (p_c is about 0.3116); evidence only.
 1  (Ren): frequency of good blocks, (g1) and (g2) exactly as in 4.1 of constructor_A3.md, for L=40, 80 (cube of side 3L), and the largest diameter of another cluster that meets the middle cube.  It has to be
    smaller than L/10: for p near p_c this needs a very large L; the numbers show that this diameter grows much slower than L.
 2  Lemmas 3 and 4: maximal number F of disjoint open crossings of plates Pi (vertex capacities, max-flow) for several normals, and of the translate Pi+z' of Lemma 8: F/a^2 and |F(Pi)-F(Pi+z')|/a^2.
usage: python3 environment.py [seed]"""
import sys, math
import numpy as np
from scipy import ndimage
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 5)
def good(p,L):
    n=3*L; op=rng.random((n,n,n))<p; lab,k=ndimage.label(op); sz=np.bincount(lab.ravel()); sz[0]=0; K=int(sz.argmax()); ob=ndimage.find_objects(lab); mid=np.unique(lab[L//2:5*L//2,L//2:5*L//2,L//2:5*L//2])
    g1=all(max(s.stop-s.start for s in ob[c-1])-1<L/10 for c in mid if c and c!=K); m=L//10; I=(lab==K).astype(np.int32); C=np.pad(I.cumsum(0).cumsum(1).cumsum(2),((1,0),)*3); lo,hi=L//4,11*L//4-m; a=np.arange(lo,hi+1); f=lambda i,j,l: C[np.ix_(a+i*m,a+j*m,a+l*m)]
    s=f(1,1,1)-f(0,1,1)-f(1,0,1)-f(1,1,0)+f(0,0,1)+f(0,1,0)+f(1,0,0)-f(0,0,0); return g1,bool((s>0).all()),max([max(s.stop-s.start for s in ob[c-1])-1 for c in mid if c and c!=K]+[0])
for L,T in ((40,10),(80,4),(130,2)):
    for p in (.36,.40,.45,.50,.60):
        r=[good(p,L) for _ in range(T)]; print(f'1  L={L}, p={p}: (g1) in {sum(x for x,_,_ in r)}/{T}, (g2) in {sum(y for _,y,_ in r)}/{T}; largest diameter of another cluster: mean {np.mean([z for _,_,z in r]):.1f} (L/10 = {L/10:.0f})',flush=True)
def flow(op,c,nu,E,a,h,z):
    n=op.shape[0]; g=np.stack(np.meshgrid(*[np.arange(n)]*3,indexing='ij'),-1).reshape(-1,3); r=g-c-z; L=r@nu; I=(L>=-h)&(L<=2*h)&(np.abs(r@E)<=a/2).all(1)&op.ravel(); ids=-np.ones(n**3,np.int64); v=np.flatnonzero(I); N=len(v); ids[v]=np.arange(N); s,t=2*N,2*N+1; R=[np.arange(N)]; Cc=[np.arange(N)+N]                      # in -> out
    for st in (n*n,n,1):
        w=v+st; ok=(w<n**3)&np.isin(w,v,assume_unique=False) if False else np.zeros(N,bool); w2=np.minimum(w,n**3-1); ok=(w<n**3)&(ids[w2]>=0)&((g[w2]-g[v]).sum(1)==1); a1,b1=ids[v[ok]],ids[w2[ok]]; R+= [a1+N,b1+N]; Cc+=[b1,a1]
    lo=np.flatnonzero(L[v]<-h+1); hi=np.flatnonzero(L[v]>2*h-1); R+=[np.full(len(lo),s),hi+N]; Cc+=[lo,np.full(len(hi),t)]; R=np.concatenate(R); Cc=np.concatenate(Cc); return maximum_flow(csr_matrix((np.ones(len(R),np.int32),(R,Cc)),shape=(2*N+2,2*N+2)),s,t).flow_value
for p in (.36,.42,.60):
    for nu in ((1,0,0),(1,1,0),(1,1,1),(3,1,2)):
        nu=np.array(nu,float); nu/=np.linalg.norm(nu); Q,_=np.linalg.qr(np.column_stack([nu,[.3,1,.2],[.1,.4,1]])); E=Q[:,1:]; out=[]
        for a,h in ((20,4),(36,5)):
            zp=np.rint((3*h+3*math.sqrt(3))*nu); n=int(2*(a*.75+5*h+12)); d=[]; 
            for _ in range(4): op=rng.random((n,n,n))<p; c=np.array([n//2]*3)-np.rint(1.5*h*nu); F,G=flow(op,c,nu,E,a,h,np.zeros(3)),flow(op,c,nu,E,a,h,zp); d.append((F/a**2,abs(F-G)/a**2))
            out.append(f'a={a}, h={h}: F/a^2 = {np.mean([x for x,_ in d]):.3f}, mean |F-F\'|/a^2 = {np.mean([y for _,y in d]):.3f}')
        print(f'2  p={p}, nu=({nu[0]:.2f},{nu[1]:.2f},{nu[2]:.2f}): '+'; '.join(out),flush=True)
print('DONE')
