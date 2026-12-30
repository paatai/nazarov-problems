# Curated by Paata Ivanisvili
# exploratory / certificate generator: d=4, l_j >= 0 with delta=1, contact matrix M <= mu1*I
import sys, time
from fractions import Fraction as Fr
import cert, cert3
from cert import pmul
class RelM1(cert3.Rel):
    def __init__(self,d,k,ce,mu1):
        super().__init__(d,Fr(1),k,ce)
        # replace delta=1 by mu1 in the C blocks
        mu1=Fr(mu1); one={(0,0,0,0):Fr(1)}; Y={(0,0,0,0):Fr(1),(0,0,0,1):Fr(-1)}
        C01={(0,0,1,0):mu1,(1,1,0,0):Fr(-1)}
        CC=[[{(0,0,0,1):mu1,(2,0,0,0):Fr(-1)},C01],[C01,{(0,0,0,0):mu1,(0,2,0,0):Fr(-1)}]]
        bsr=lambda k:[(0,0,s,r) for r in range(k//2+1) for s in range(k-2*r+1)] if k>=0 else []
        new=[b for b in self.blocks if b[0] not in ('C','CY')]
        def locmat(name,W,bases,g):
            idx=[(q,b) for q in range(2) for b in bases[q]]; n=len(idx); M=[[None]*n for _ in range(n)]
            for i in range(n):
                for j in range(i,n):
                    M[i][j]=pmul(pmul(W[idx[i][0]][idx[j][0]],{tuple(idx[i][1][t]+idx[j][1][t] for t in range(4)):Fr(1)}),g)
            new.append((name,M))
        locmat('C',CC,[bsr(k-1),bsr(k)],one); locmat('CY',CC,[bsr(k-2),bsr(k-1)],Y); self.blocks=new
if __name__=='__main__':
    k,ce=int(sys.argv[1]),int(sys.argv[2])
    for m in sys.argv[3:]:
        t=time.time(); R=RelM1(4,k,ce,Fr(m)); R.solve(1e-9); U=R.verify()
        print('mu1',m,'level',k,ce,'U %.6f'%float(U),'U-c4 %.6f'%(float(U)-0.6896416352),'%.0fs'%(time.time()-t),R.status,flush=True)
