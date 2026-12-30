# Curated by Paata Ivanisvili
"""DO3, far contact sets, d = 4, R = 1, no diameter condition (l_j = 1+<x,p_j>+(1-|x|^2)/2 >= 0).
(a) contact matrix M <= 0.98 I ; (b) sum lambda_j <p_j,e>^2 >= 0.01.  Exact upper bounds for |g| (rational arithmetic, see cert3.verify)."""
import sys, time, json, numpy as np
from fractions import Fraction as Fr
import cert3
from cert import pmul, SC
from do3sdp import RelM1
class RelB(cert3.Rel):
    def __init__(self,d,k,ce,m0):
        super().__init__(d,Fr(1),k,ce); m0=Fr(m0)
        bsr=[(0,0,s,r) for r in range(k//2+1) for s in range(k-2*r+1)]; g={(0,2,0,0):Fr(1),(0,0,0,0):-m0}
        n=len(bsr); M=[[None]*n for _ in range(n)]
        for i in range(n):
            for j in range(i,n): M[i][j]=pmul(g,{tuple(bsr[i][t]+bsr[j][t] for t in range(4)):Fr(1)})
        self.blocks.append(('m0',M))
        b2=[(0,0,s,r) for r in range((k-1)//2+1) for s in range(k-1-2*r+1)]; g2=pmul(g,{(0,0,0,0):Fr(1),(0,0,0,1):Fr(-1)}); n=len(b2); M=[[None]*n for _ in range(n)]
        for i in range(n):
            for j in range(i,n): M[i][j]=pmul(g2,{tuple(b2[i][t]+b2[j][t] for t in range(4)):Fr(1)})
        self.blocks.append(('m0Y',M))
if __name__=='__main__':
    which=sys.argv[1]; t=time.time()
    R=RelM1(4,3,2,Fr(98,100)) if which=='a' else RelB(4,3,2,Fr(1,100))
    R.solve(1e-10); U=R.verify()
    print('certificate',which,'|g| <= %.8f'%float(U),'c4-U = %.2e'%(0.6896416352122605-float(U)),'rounding part %.1e'%float(R.res),R.status,'%.0fs'%(time.time()-t))
    np.savez_compressed('do3_cert_%s.npz'%which,**{'b%d'%i:np.array([[int(round(x*SC)) for x in row] for row in L.tolist()],dtype=np.int64) for i,L in enumerate(R.fac)})
    json.dump(dict(which=which,U=str(U),blocks=[b[0] for b in R.blocks]),open('do3_cert_%s.json'%which,'w'))
