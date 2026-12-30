# Curated by Paata Ivanisvili
# exact pattern of the linear part, and the constants of the S-reduction, with interval arithmetic
from sym import *
from flint import arb, fmpq
from poly import TABQ
L,S=make_blocks(4); mons,rows,cols,vals,info,sst,ncol=assemble(L,S)
def row(k): return {c:v for r,c,v in zip(rows,cols,vals) if k in mons and r==mons[k]}
def agg(k):
    d={}
    for r,c,v in zip(rows,cols,vals):
        if k in mons and r==mons[k]: d[c]=d.get(c,0)+v
    return {c:v for c,v in d.items() if v!=0}
a=agg((0,)); print('constant row empty',agg(())=={},' rows T,D11,D22,D33 equal',all(agg((i,))==a for i in (4,7,9)),' other linear rows empty',all(agg((i,))=={} for i in (1,2,3,5,6,8)))
print('blocks',[(n,i,k) for n,i,k,_ in info],'scalars',ncol-sst)
def ev(co,x):
    r=arb(0)
    for q in reversed(co): r=r*x+arb(fmpq(q.numerator,q.denominator))
    return r
M=20000; mn2=1e9; eps=-1e9; mn1=1e9
for i in range(M):
    x=arb(fmpq(2*i+1,2*M))+arb(0,1)*arb(fmpq(1,2*M))
    e1=ev(TABQ['eta1'],x); e2=ev(TABQ['eta2'],x); mn1=min(mn1,float(e1.lower())); mn2=min(mn2,float(e2.lower())); eps=max(eps,float((14*e2-e1).upper()))
print('min eta1 > %.4f  min eta2 > %.4f  max(14 eta2 - eta1) < %.5f'%(mn1,mn2,eps)); zs=eps/(2*mn2); print('z* < %.5f, eps1 = 9 z* epsS/(7-z*) < %.2e'%(zs,9*zs*eps/(7-zs)))
