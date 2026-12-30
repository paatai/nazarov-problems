# Curated by Paata Ivanisvili
# Enumerate small-degree Pisot numbers theta in the admissible window for (p,q), count distinct level-n positions of C_a+C_b, report dimension.
import itertools, math, sys
import numpy as np
from sympy import Poly, symbols, factor_list
from count import run, root
x=symbols('x')
def pisots(lo,hi,maxdeg=4,H=6):
    seen={}
    for D in range(2,maxdeg+1):
        for c in itertools.product(range(-H,H+1),repeat=D):
            if c[0]==0: continue
            P=list(c)+[1]
            r=np.roots(P[::-1])
            real=[z.real for z in r if abs(z.imag)<1e-9 and z.real>1]
            if not real: continue
            th=max(real)
            if not (lo<th<hi): continue
            others=sorted(abs(z) for z in r); 
            if others[-2]>=1-1e-9: continue
            key=round(th,9)
            if key in seen: continue
            # irreducible?
            fl=factor_list(Poly(sum(P[i]*x**i for i in range(D+1)),x))[1]
            if len(fl)!=1 or fl[0][1]!=1: continue
            seen[key]=P
    return [(k,seen[k]) for k in sorted(seen)]
if __name__=="__main__":
    p,q=int(sys.argv[1]),int(sys.argv[2]); maxdeg=int(sys.argv[3]) if len(sys.argv)>3 else 3
    H=int(sys.argv[4]) if len(sys.argv)>4 else 5
    lo=2**(1/min(p,q)); hi=2**(1/p+1/q)
    pl=pisots(lo,hi,maxdeg,H)
    print(f"(p,q)=({p},{q}) window theta in ({lo:.4f},{hi:.4f}); {len(pl)} Pisot numbers deg<={maxdeg}, |coef|<={H}")
    for k,P in pl:
        cap=int(sys.argv[5]) if len(sys.argv)>5 else 400000
        th,a,b,ds,nd,out=run(P,p,q,12,cap)
        n1,N1,_=out[-2] if len(out)>=2 else out[-1]; n2,N2,r2=out[-1]
        dim=math.log(N2/N1)/(p*q*math.log(th)) if len(out)>=2 else float('nan')
        flag="  <-- NULL" if dim<0.9995 else ""
        print(f"  theta={th:.5f} P={P} a={a:.4f} b={b:.4f} d={ds:.4f} univ={ (2**(p+q)-1)*th**(-p*q)<1 } dim~{dim:.4f} Nr^n={r2:.3g}{flag}",flush=True)
