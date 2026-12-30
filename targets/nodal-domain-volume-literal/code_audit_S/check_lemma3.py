# Curated by Paata Ivanisvili
# Audit of N093 (constructor S), Theorem 2, Lemma 3: brute-force test on random grids. Q = N x N grid (N odd), bad squares random
# (clusters), hypothesis: no *-connected set of bad squares of diameter >= N/10. Claims: (1) left-right and bottom-top paths of good
# squares exist and all lie in one component K(Q); (2) for two neighbouring grids with the hypothesis on 3Q: K(Q), K(Q') connected in
# Q u Q'; (3) central square good and not surrounded => it lies in K(Q). Also: Lemma 1 counting (squares with index distance >= 5).
import numpy as np
from collections import deque
rng=np.random.default_rng(1)
N4=[(1,0),(-1,0),(0,1),(0,-1)]; N8=[(a,b) for a in (-1,0,1) for b in (-1,0,1) if (a,b)!=(0,0)]
def comps(M,nb):
    lab=-np.ones(M.shape,int); out=[]
    for s in zip(*np.where(M)):
        if lab[s]>=0: continue
        k=len(out); lab[s]=k; q=deque([s]); L=[s]
        while q:
            i,j=q.popleft()
            for a,b in nb:
                u,v=i+a,j+b
                if 0<=u<M.shape[0] and 0<=v<M.shape[1] and M[u,v] and lab[u,v]<0: lab[u,v]=k; q.append((u,v)); L.append((u,v))
        out.append(np.array(L))
    return lab,out
def hyp(bad,thr): 
    _,c=comps(bad,N8); return all(max(np.ptp(L[:,0]),np.ptp(L[:,1]))<thr for L in c)
def K(good):
    lab,c=comps(good,N4); n,m=good.shape
    lr=[k for k,L in enumerate(c) if L[:,1].min()==0 and L[:,1].max()==m-1]; bt=[k for k,L in enumerate(c) if L[:,0].min()==0 and L[:,0].max()==n-1]
    return lab,lr,bt
def surrounded(bad,p):   # p enclosed by bad squares: no 4-path of non-bad squares from p to outside (duality), p itself not bad
    n,m=bad.shape; B=np.zeros((n+2,m+2),bool); B[1:-1,1:-1]=bad; lab,_=comps(~B,N4); return lab[p[0]+1,p[1]+1]!=lab[0,0]
tot=viol=0; t2=v2=t3=v3=0
for N in (21,31,41):
    thr=N/10
    for t in range(4000):
        p=rng.choice([0.02,0.05,0.08,0.12]); bad=rng.random((N,3*N))<p
        if rng.random()<.5:   # add small rings and blobs
            for _ in range(rng.integers(1,8)):
                i,j=rng.integers(1,N-3),rng.integers(1,3*N-3); r=rng.integers(0,2); bad[i-1:i+2,j-1:j+2]|=(np.array([[0,1,0],[1,0,1],[0,1,0]],bool) if r else rng.random((3,3))<.6)
        if rng.random()<.3: c=N+N//2; bad[N//2-1:N//2+2,c-1:c+2]=np.array([[0,1,0],[1,0,1],[0,1,0]],bool)
        Q=bad[:,N:2*N]
        if not hyp(Q,thr): continue
        tot+=1; lab,lr,bt=K(~Q)
        if not(len(lr)==1 and len(bt)==1 and lr==bt): viol+=1; continue
        c=(N//2,N//2)
        if not Q[c] and not surrounded(Q,c): t3+=1; v3+= lab[c]!=lr[0]
        if hyp(bad,thr):
            t2+=1; two=bad[:,N:3*N]; l2,_=comps(~two,N4); la,lra,_=K(~bad[:,N:2*N]); lb,lrb,_=K(~bad[:,2*N:3*N])
            a=np.argwhere(la==lra[0])[0]; b=np.argwhere(lb==lrb[0])[0]; v2+= l2[tuple(a)]!=l2[b[0],b[1]+N]
print('Lemma 3 (1): tested %d, violations %d; (2): %d, %d; (3): %d, %d'%(tot,viol,t2,v2,t3,v3))
C0=max(9*N*N*2.0**(2-N/1620) for N in range(3240,60000,20)); print('Lemma 2: C_0 = %.3e at N>=3240, so log2(b_*) = %.1f is possible (needs C_0*8^162*b_*<=1/2, 8^81 b_*<=1/2, b_*<=32^-81)'%(C0,min(-1-np.log2(C0)-486,-244,-405)))
# Lemma 1: a *-path with h squares has >= h/81 squares with pairwise distance >=5: greedy
worst=1e9
for t in range(2000):
    h=rng.integers(1,400); P=[(0,0)]; S={(0,0)}
    for _ in range(20*h):
        if len(P)==h: break
        a,b=N8[rng.integers(8)]; q=(P[-1][0]+a,P[-1][1]+b)
        if q not in S: P.append(q); S.add(q)
    ch=[]
    for q in P:
        if all(max(abs(q[0]-r[0]),abs(q[1]-r[1]))>=5 for r in ch): ch.append(q)
    worst=min(worst,len(ch)*81/len(P))
print('Lemma 1: min over random paths of 81*#separated/h = %.2f (>=1)'%worst)
