# Curated by Paata Ivanisvili
# Rigorous check (ball arithmetic) of the certificates found by search.py, at the nodes and between the nodes.
import sys, numpy as np, time
from multiprocessing import Pool
from flint import arb, arb_series, ctx, fmpq
from sym import *
ctx.prec=128
Z=np.load('nodes.npz'); N=int(Z['N']); LL=Z['l']; VV=Z['v']
D0=arb(fmpq(5,1000)); D1=arb(fmpq(85,10000)); EPS1=arb('0.0002')
q2=lambda f: arb(fmpq(f.numerator,f.denominator))
def setup_exact():
    global MONS,ROWS,INFO,SST,NCOL,KV,NV_
    L,S=make_blocks(4); mons,rows,cols,vals,INFO,SST,NCOL=assemble(L,S)
    ROWS={}
    for r,c,v in zip(rows,cols,vals): ROWS.setdefault(r,[]).append((c,q2(v)))
    MONS=mons; KV=kap; NV_=nrm
def posdef(G):
    n=len(G); A=[r[:] for r in G]
    for k in range(n):
        d=A[k][k]
        if not d>0: return False
        for i in range(k+1,n):
            f=A[k][i]/d
            for j in range(i,n): A[i][j]=A[i][j]-f*A[k][j]
    return True
def coefE(om,conv):
    one=conv(Fr(1)); u=one+om*om; c=(one-om*om)/u; s=2*om/u
    b=build(c,s,conv); ppc=Pol({k:conv(v) for k,v in pp.d.items()}); E=ppc*(horner(TABQ['eta1'],c,conv)*conv(Fr(1,2)))+b['quad']+b['cub']*c
    return E,b['yeta'],c
def node_check(j):
    """returns ok, linear residual r_j (coefficient of kappa), dict of residual coefficients (degree>=2)"""
    if 'MONS' not in globals(): setup_exact()
    v=[arb(float(x)) for x in VV[j]]; ok=all(x>=0 for x in v[SST:])
    for name,irr,n,st in INFO:
        G=[[None]*n for _ in range(n)]; k=st
        for i in range(n):
            for m in range(i,n): G[i][m]=G[m][i]=v[k]; k+=1
        ok=ok and posdef(G)
    E,ye,c=coefE(arb(fmpq(j,N)),q2); l=arb(float(LL[j]))
    P={}
    for k in set(list(MONS)+list(E.d)+list(NV_.d)+list(KV.d)):
        x=E.d.get(k,arb(0))-D1*q2(Fr(NV_.d.get(k,0)))+l*q2(Fr(KV.d.get(k,0)))
        if k in MONS:
            for col,a in ROWS.get(MONS[k],[]): x=x-a*v[col]
        P[k]=x
    lin=[P.get((i,),arb(0)) for i in range(10)]; const=P.get((),arb(0)); r=-lin[0]
    ok=ok and const.contains(0) and all(lin[i].contains(0) for i in (1,2,3,5,6,8)) and all((lin[i]-lin[0]).contains(0) for i in (4,7,9)) and abs(const)<arb('1e-30') and all(abs(lin[i])<arb('1e-30') for i in (1,2,3,5,6,8))
    # exactness of the pattern (constant term 0, linear part a multiple of kappa) is checked separately on the matrix
    return ok,r,{k:x for k,x in P.items() if len(k)>=2}
sconv=lambda f: arb_series([arb(fmpq(f.numerator,f.denominator))],prec=3)
def up(x): return abs(x).upper()
def interval_check(j):
    ctx.cap=3
    ok0,r0,P0=node_check(j); ok1,r1,P1=node_check(j+1)
    mid=arb(fmpq(2*j+1,2*N)); rad=fmpq(1,2*N); ball=mid+arb(0,1)*arb(rad)
    h=arb(fmpq(1,N)); om=arb_series([ball,arb(1)],prec=3)
    E,ye,c=coefE(om,sconv)
    X=arb(13).sqrt()+14; tot=arb(0); parts=[]
    for d in (2,3,4):
        ks=[k for k in set(P0)|set(P1)|set(E.d) if len(k)==d]; s=arb(0)
        for k in ks:
            e2=up(E.d[k][2]*2) if k in E.d else arb(0)
            m0=P0.get(k,arb(0)); m1=P1.get(k,arb(0)); m=max(up(m0),up(m1),key=lambda t: float(t.upper()))
            m=up(m0)+up(m1) if not (up(m0)<=m and up(m1)<=m) else m
            s=s+(m+h*h/8*e2)**2
        parts.append(s.sqrt()); tot=tot+s.sqrt()*X**(d-2)
    # linear part: G = y-eta-D0-(l+|r|+EPS1)c, l linear on the interval
    rr=up(r0)+up(r1)+EPS1; l0=arb(float(LL[j])); l1=arb(float(LL[j+1]))
    lser=arb_series([l0+(l1-l0)*(ball-arb(fmpq(j,N)))/h,(l1-l0)/h],prec=3)
    G=ye-D0-(lser+rr)*c; g2=up(G[2]*2)
    def gn(i,l):
        w=arb(fmpq(i,N)); u=1+w*w; c=(1-w*w)/u; s=2*w/u
        FP=c*horner(TABQ['phi'],c,q2)/2+s*s*horner(der(TABQ['phi']),c,q2); return FP-c*horner(TABQ['eta1'],c,q2)-D0-(l+rr)*c
    low=min((gn(j,l0),gn(j+1,l1)),key=lambda t: float(t.lower())); gl=low-h*h/8*g2
    gl=arb(min(float(gn(j,l0).lower()),float(gn(j+1,l1).lower())))-arb('1e-12')-h*h/8*g2
    ok=ok0 and ok1 and bool(tot<=D1-D0) and bool(gl>0)
    return j,ok,ok0,float(tot),float(gl),float(rr)
if __name__=='__main__':
    t0=time.time(); js=range(N) if len(sys.argv)==1 else [int(a) for a in sys.argv[1:]]
    with Pool(8) as Q: R=Q.map(interval_check,js,chunksize=4)
    bad=[r for r in R if not r[1]]
    print('intervals',len(R),'failed',len(bad),bad[:6]); print('max residual bound %.5f (allowed 0.0035)'%max(r[3] for r in R),' min gap of the linear coefficient %.6f'%min(r[4] for r in R),'max |r|+eps %.2e'%max(r[5] for r in R),'time %.0f'%(time.time()-t0))
