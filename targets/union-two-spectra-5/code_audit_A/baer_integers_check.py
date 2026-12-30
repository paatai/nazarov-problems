# Curated by Paata Ivanisvili
# Integer version of the example (Proposition 8.2 of the paper): halves of A_G, B_G in [0,N), best of the four choices.
# Prints R(A), R(B), R(K_1), n, and sum of M(k)^2 over (q+1)/8 <= M(k) <= q+1 divided by n^2 (claimed >= 1/64).
import sys, runpy
from collections import Counter
sys.argv=['x',sys.argv[1],sys.argv[2],'1']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    env=runpy.run_path('baer_grid.py')
GF=env['GF']; p,e=int(sys.argv[1]),int(sys.argv[2]); q=p**e; K=GF(p,6*e); Qm=q**6-1; N=q**4+q*q+1
cub=[0]+[K.exp[i*(Qm//(q**3-1))] for i in range(q**3-1)]; cs=set(cub)
tr=lambda x: K.add(K.add(x,K.pw(x,q**2)),K.pw(x,q**4))
BG=sorted({K.log[x]%N for x in range(1,K.Q) if tr(x)==0})
def Rz(S):
    c=Counter(a-b for a in S for b in S if a>b); return max(c.values()) if c else 0
done=0
for i in range(1,Qm):
    g=K.exp[i]
    if g in cs: continue
    c=K.mul(g,K.pw(g,q**3)); nc=K.mul(c,K.mul(K.pw(c,q),K.pw(c,q*q)))
    if nc==1: continue
    AG=sorted({K.log[K.add(u,K.mul(g,K.pw(u,q)))]%N for u in cub if u})
    MG=Counter((a-b)%N for a in AG for b in BG); KG={k for k in MG if MG[k]==q+1}
    h=(N+1)//2; best=None
    for s in (0,1):
        for t in (0,1):
            A=[a for a in AG if (a>=h)==bool(s)]; B=[b for b in BG if (b>=h)==bool(t)]
            cnt=sum(1 for a in A for b in B if (a-b)%N in KG)
            if best is None or cnt>best[0]: best=(cnt,A,B)
    cnt,A,B=best; M=Counter(a-b for a in A for b in B); K1=[k for k in M if M[k]>1]; n=max(len(A),len(B))
    en=sum(v*v for v in M.values() if (q+1)/8<=v<=q+1 and v>1)
    assert 4*cnt>=len(KG)*(q+1) and Rz(A)<=3 and Rz(B)<=1 and Rz(K1)<=3 and 64*en>=n*n and 4*n>=q*q
    done+=1
    if done<=3: print('q',q,'n',n,'R(A)',Rz(A),'R(B)',Rz(B),'R(K1)',Rz(K1),'energy/n^2 %.2f'%(en/n/n),'signs of k:',sum(k>0 for k in K1),sum(k<0 for k in K1))
    if done>=int(20): break
print('q',q,'all',done,'choices of g passed')
