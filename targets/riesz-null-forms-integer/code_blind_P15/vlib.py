# Curated by Paata Ivanisvili
# Rigorous verification of a certificate L = Re sum lam_j (P^-a Q^-b - P^-b Q^-a) R^-c of order s=15 (H=8). Part A: exact algebra. Part B: positivity.
import json,sys,time
from fractions import Fraction as Fr
from collections import defaultdict
import numpy as np
from flint import arb,acb,acb_series,arb_poly,acb_mat,fmpq,ctx
S15=15; HH=8
ctx.cap=200          # the library truncates every power series at ctx.cap (default 10!)
def need(x,N):
    assert ctx.cap>=N and x.prec>=N,('series too short',x.prec,N); return x
def load(fn):
    D=json.load(open(fn)); T=[]
    for t in D["terms"]:
        T.append(tuple(tuple(Fr(x) for x in t[k]) for k in ("a","b","c","lam")))
    return T
cadd=lambda u,v:(u[0]+v[0],u[1]+v[1]); csub=lambda u,v:(u[0]-v[0],u[1]-v[1]); cmul=lambda u,v:(u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0])
def algebra(T):
    """exact: a+b+c=15, (E1), (E2), (E3)"""
    top=defaultdict(lambda:(Fr(0),Fr(0))); phi=defaultdict(lambda:(Fr(0),Fr(0))); one=(Fr(1),Fr(0))
    for a,b,c,l in T:
        assert cadd(cadd(a,b),c)==(15,0); assert a!=b
        for e,s in ((a,-1),(b,1)):
            if e[0]>7: assert e[0]==Fr(15,2) or e==(Fr(8),0); top[e]=(top[e][0]+s*l[0],top[e][1]+s*l[1])
        assert c[0]<=7 and min(a[0],b[0],c[0])>=-1
        for tr,co in (((a,b,c),csub(b,a)),((csub(a,one),b,cadd(c,one)),(-c[0],-c[1])),((a,csub(b,one),cadd(c,one)),c)):
            k=tuple(sorted(tr)); phi[k]=cadd(phi[k],cmul(co,l))
    for e,v in top.items(): assert v==(0,0),("top",e,v)
    want={tuple(sorted(((Fr(7),Fr(0)),(Fr(8),Fr(0)),(Fr(0),Fr(0))))):(14,0),tuple(sorted(((Fr(8),Fr(0)),(Fr(8),Fr(0)),(Fr(-1),Fr(0))))):(-7,0)}
    for k,v in phi.items(): assert v==want.get(k,(0,0)),(k,v)
    for k,v in want.items(): assert phi[k]==v
    return len(phi),[str(k[0])+(('%+gi'%float(k[1])) if k[1] else '') for k in top]
def ar(x): return arb(fmpq(x.numerator,x.denominator))
def ac(x): return acb(ar(x[0]),ar(x[1]))
class Form:
    def __init__(self,T):
        ex=sorted({t[0] for t in T}|{t[1] for t in T}); self.ex=ex; ix={e:i for i,e in enumerate(ex)}; self.ix=ix; n=len(ex); K=defaultdict(lambda:acb(0)); self.absK=0.
        for a,b,c,l in T:
            if c[1]==0 and c[0].denominator==1 and c[0]<=0: continue
            k=ac(l)*acb(0,1)*ac(c).rgamma(); K[(ix[a],ix[b])]=K[(ix[a],ix[b])]+k        # K (u_a t_b - u_b t_a)
        self.K={k:v for k,v in K.items()}; A=[[acb(0)]*n for _ in range(n)]
        for (i,j),v in self.K.items(): A[i][j]=A[i][j]+v; A[j][i]=A[j][i]-v
        self.A=acb_mat(n,n,[v for r in A for v in r])        # G = sum_{i,j} u_i A_ij t_j
        self.absA=np.array([[float(abs(v).upper()) for v in r] for r in A]); self.n=n
        cl=defaultdict(list)
        for e in ex: cl[(e[0]-(e[0].numerator//e[0].denominator),e[1])].append(e)
        self.cl={k:sorted(v) for k,v in cl.items()}
