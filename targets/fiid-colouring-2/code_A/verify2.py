# Curated by Paata Ivanisvili
# Second check of Proposition 3 (constructor_A.md), written separately from certificate.cpp.
#   usage: OPENBLAS_NUM_THREADS=1 python3 verify2.py d q thresholds_file grid_file
# Differences: the numbers of phase 1 are enclosed with mpmath intervals (600 binary digits); all time intervals of the grid
# are treated at the same time with numpy arrays; the upper bounds "top" are not passed from one interval to the next.
# Only the grid is taken from certificate.cpp, and it is only a candidate.
#
# Logic for the grid 0=t_0<...<t_K=1. For k=1,...,K-1 vectors lo_k<=hi_k are found with
#   G(lo_k,t_k)>=lo_k and G(hi_k,t_k)<=hi_k;  lo_K=0, hi_0=1.
# For k=0,...,K-1 it is checked that lo_{k+1}<=hi_k and  D_xG(x,s)v_k<=0.995 v_k for lo_{k+1}<=x<=hi_k, t_k<=s<=t_{k+1}.
# Then x(t_k)<=hi_k for all k: true for k=0; if true for k, then x(t_{k+1}) and min(hi_k,hi_{k+1}) lie in the box
# [lo_{k+1},hi_k], on which G(.,t_{k+1}) is a contraction, and min(hi_k,hi_{k+1}) is a supersolution at t_{k+1}.
import sys, time
import numpy as np
from math import comb
from mpmath import iv, mpf
d,q=int(sys.argv[1]),int(sys.argv[2])
rd=lambda f,typ:[typ(x) for line in open(f) if line[0]!="#" for x in line.split()]
L=rd(sys.argv[3],int); J=L[0]; th=[None]+L[1:]; assert len(th)==J+1
grid=rd(sys.argv[4],float); K=len(grid)-1; assert grid[0]==0 and grid[-1]==1 and all(a<b for a,b in zip(grid,grid[1:]))
INF=np.inf
def upa(x): return np.where(x==0,0.0,np.nextafter(x,INF))      # used only for sums and products of nonnegative numbers
def dna(x): return np.maximum(0.0,np.nextafter(x,-INF))
class IA:                                                       # nonnegative interval, arrays
    __slots__=("l","h")
    def __init__(s,l,h): s.l=l; s.h=h
    def __add__(s,o): return IA(dna(s.l+o.l),upa(s.h+o.h))
    def __mul__(s,o):
        z=(s.h==0)|(o.h==0); return IA(dna(s.l*o.l),np.where(z,0.0,np.nextafter(s.h*o.h,INF)))
class FL:                                                       # plain numbers, arrays
    __slots__=("l",)
    def __init__(s,l,h=None): s.l=l if h is None else (l+h)/2
    def __add__(s,o): return FL(s.l+o.l)
    def __mul__(s,o): return FL(s.l*o.l)
class DV:                                                       # value and directional derivative
    __slots__=("a","b")
    def __init__(s,a,b=None): s.a=a; s.b=b
    def __add__(s,o): return DV(s.a+o.a, s.b if o.b is None else (o.b if s.b is None else s.b+o.b))
    def __mul__(s,o):
        b=None
        if s.b is not None: b=s.b*o.a
        if o.b is not None: b=s.a*o.b if b is None else b+s.a*o.b
        return DV(s.a*o.a,b)
# ---- phase 1 with mpmath intervals ----
iv.prec=600
def out(x):   # outward rounded doubles of an mpmath interval of a nonnegative number
    if x.b==0: return (0.0,0.0)
    return (max(0.0,np.nextafter(float(mpf(x.a)),-INF)),np.nextafter(float(mpf(x.b)),INF))
ONE,ZERO=iv.mpf(1),iv.mpf(0)
def isum(L):
    s=ZERO
    for z in L: s=s+z
    return s
PI=[None]+[[iv.mpf(min(1000,max(0,th[n]-1000*i)))/1000 for i in range(d+1)] for n in range(1,J+1)]
CO=[None]+[[iv.mpf(1000-min(1000,max(0,th[n]-1000*i)))/1000 for i in range(d+1)] for n in range(1,J+1)]
p=[[ZERO]*(d+1)]; p[0][d]=ONE; Pn=[ONE]; al=[None];ga=[None];be=[None];de=[None];si=[None]
for n in range(1,J+1):
    law=[x/Pn[-1] for x in p[-1]]; R=range(1,d+1)
    A=isum(law[i]*PI[n][i] for i in R); g=isum(law[i]*PI[n][i]*(1-A)**(i-1) for i in R); b=isum(law[i]*PI[n][i]*(ONE-(1-A)**(i-1)) for i in R if i>1)
    s=isum(law[i]*CO[n][i]*(1-g)**(i-1) for i in R); dd=isum(law[i]*CO[n][i]*(ONE-(1-g)**(i-1)) for i in R if i>1); e=b+dd
    al.append(A);ga.append(g);be.append(b);de.append(dd);si.append(s);Pn.append(Pn[-1]*s)
    p.append([ZERO]+[isum(p[n-1][i]*CO[n][i]*comb(i-1,k-1)*s**(k-1)*e**(i-k) for i in range(k,d+1)) for k in R])
PI=[None]+[[out(x) for x in r] for r in PI[1:]]; CO=[None]+[[out(x) for x in r] for r in CO[1:]]
AL,GA,BE,DE,SI=[[None]+[out(x) for x in z[1:]] for z in (al,ga,be,de,si)]; PN=[out(x) for x in Pn]
# ---- generating functions; y: dict class -> value; T: number type (IA or FL); dual: values are DV ----
def make(T,dual):
    base=(lambda c: T(np.float64(c[0]),np.float64(c[1])))
    return (lambda c: DV(base(c))) if dual else base
def gen(y,cst,phi):
    zero=lambda c: c[1]==0
    def tot(L):
        r=None
        for z in L: r=z if r is None else r+z
        return r
    def pows(x,m):
        r=[cst((1.0,1.0))]
        for _ in range(m): r.append(r[-1]*x)
        return r
    def diffpow(pb,ps,z,m): return z*tot([pb[i]*ps[m-1-i] for i in range(m)])       # (s+z)^m-s^m, m>=1
    W=[{d:cst((1.0,1.0))}]; e=[None]; h=[None]; F={}
    for n in range(1,J+1):
        h.append(cst((1.0,1.0)) if phi is None else cst(phi[n][1])+cst(phi[n][0])*y["d",n])
        e.append(cst(DE[n])*y["a",n] if zero(BE[n]) else cst(DE[n])*y["a",n]+cst(BE[n])*y["b",n])
        ps=pows(cst(SI[n]),d); pe=pows(e[n],d); new={}
        for k in range(1,d+1):
            t=tot([W[n-1][i]*cst(CO[n][i])*cst((float(comb(i-1,k-1)),)*2)*ps[k-1]*pe[i-k] for i in range(k,d+1) if i in W[n-1] and not zero(CO[n][i])])
            if t is not None: new[k]=t
        W.append(new)
    pl=pows(y["L"],d); B=pl; F["L"]=tot([W[J][i]*pl[i-1] for i in W[J]])
    for n in range(J,0,-1):
        F["d",n]=tot([W[n][i]*B[i-1] for i in W[n]])
        stay=cst(SI[n])*h[n]; s1=stay+e[n]; s2=stay+cst(DE[n])*y["a",n]; zz=cst(AL[n])*y["c",n]; gg=cst(GA[n])
        p1=pows(s1,d);p1g=pows(s1+gg,d);p2=pows(s2,d);p2z=pows(s2+zz,d);ps=pows(cst(SI[n]),d);pe=pows(e[n],d)
        w=W[n-1]; F["a",n]=tot([w[i]*cst(CO[n][i])*diffpow(p1g,p1,gg,i-1) for i in w if i>=2 and not zero(CO[n][i])])
        F["b",n]=tot([w[i]*cst(PI[n][i])*diffpow(p2z,p2,zz,i-1) for i in w if i>=2 and not zero(PI[n][i])])
        F["c",n]=tot([w[i]*cst(PI[n][i])*p2z[i-1] for i in w if not zero(PI[n][i])])
        nb=[]
        for i in range(d+1):
            t=[]
            if not zero(CO[n][i]):
                t.append(cst(CO[n][i])*tot([cst((float(comb(i,k)),)*2)*ps[k]*pe[i-k]*B[k] for k in range(i+1)]))
                if i>=1: t.append(cst(CO[n][i])*diffpow(p1g,p1,gg,i))
            if i>=1 and not zero(PI[n][i]): t.append(cst(PI[n][i])*diffpow(p2z,p2,zz,i))
            nb.append(tot(t) if t else cst((0.0,0.0)))
        B=nb
    return F
C=[(z,n) for n in range(1,J+1) for z in "abcd"]+["L"]
def ones(cst): return {k:cst((1.0,1.0)) for k in C}
F1=gen(ones(make(IA,False)),make(IA,False),None); wt={k:(float(v.l),float(v.h)) for k,v in F1.items() if v is not None and float(v.h)>0}
live=[k for k in C if k in wt]; assert all(wt[k][0]>0 for k in live)
def quot(x,y): return (max(0.0,np.nextafter(x[0]/y[1],-INF)),np.nextafter(x[1]/y[0],INF))
phi=[None]+[quot(wt["d",n],PN[n]) for n in range(1,J+1)]; phi=[None]+[(f,(max(0.0,np.nextafter(1-f[1],-INF)),np.nextafter(1-f[0],INF))) for f in phi[1:]]
def evalG(x,s,T,dual):      # x: dict of T or DV; s: T, the number 1-t; returns lists of positive and negative parts
    cst=make(T,dual); li=(lambda z: DV(z)) if dual else (lambda z:z); r=s*s*s; pos={k:None for k in live}; neg={k:None for k in live}; f=lambda a: T(np.float64(a),np.float64(a))
    frac=lambda a,b: T(np.float64(max(0.0,np.nextafter(a/b,-INF))) if a else np.float64(0.0),np.float64(np.nextafter(a/b,INF)) if a else np.float64(0.0))
    for j in range(2,q+1):
        c1=li(frac(q-j,q)*r); c2=li(frac(j,q)*r); y={k:(c1+c2*x[k] if k in wt else cst((0.0,0.0))) for k in C}; F=gen(y,cst,phi); cf=li(f((j-1)*comb(q,j))*s)
        for k in live:
            inv=cst((max(0.0,np.nextafter(1/wt[k][1],-INF)),np.nextafter(1/wt[k][0],INF))); v=cf*inv*F[k]; D=pos if j%2==0 else neg; D[k]=v if D[k] is None else D[k]+v
    return pos,neg
# ---- candidates in plain arithmetic, for all inner grid points at once ----
t0=time.time(); tt=np.array(grid[1:-1]); sf=FL(1-tt); x={k:np.ones(K-1) for k in live}
for it in range(6000):
    a,b=evalG({k:FL(x[k]) for k in live},sf,FL,False); new={k:a[k].l-b[k].l for k in live}; err=max(np.max(np.abs(new[k]-x[k])) for k in live); x=new
    if err<1e-12: break
print("Curated by Paata Ivanisvili"); print("d=%d q=%d J=%d, %d intervals, %d classes of positive probability; %d iterations, error %.1e, %.0f s"%(d,q,J,K,len(live),it+1,err,time.time()-t0),flush=True)
v={k:np.ones(K-1) for k in live}
for it in range(2000):
    a,b=evalG({k:DV(FL(x[k]),FL(v[k])) for k in live},sf,FL,True); new={k:1+a[k].b.l-b[k].b.l for k in live}; err=max(np.max(np.abs(new[k]/v[k]-1)) for k in live); v=new
    if err<1e-4: break
print("weights: %d iterations, largest %.1f, %.0f s"%(it+1,max(np.max(v[k]) for k in live),time.time()-t0),flush=True)
eps=1e-7; lo={k:np.maximum(0.0,x[k]-eps*v[k]) for k in live}; hi={k:np.minimum(1.0,x[k]+eps*v[k]) for k in live}
# ---- checks with intervals ----
s=IA(np.nextafter(1-tt,-INF),np.nextafter(1-tt,INF)); ok=True
a,b=evalG({k:IA(lo[k],lo[k]) for k in live},s,IA,False); ok&=all(np.all(np.nextafter(a[k].l-b[k].h,-INF)>=lo[k]) for k in live); print("subsolutions:",ok,flush=True)
a,b=evalG({k:IA(hi[k],hi[k]) for k in live},s,IA,False); ok2=all(np.all(np.nextafter(a[k].h-b[k].l,INF)<=hi[k]) for k in live); print("supersolutions:",ok2,flush=True)
g=np.array(grid); S=IA(np.maximum(0.0,np.nextafter(1-g[1:],-INF)),np.minimum(1.0,np.nextafter(1-g[:-1],INF)))
bl={k:np.append(lo[k],0.0) for k in live}; bh={k:np.append(1.0,hi[k]) for k in live}; ok3=all(np.all(bl[k]<=bh[k]) for k in live)
vv={k:np.append(1.0,v[k]) for k in live}; assert all(np.all(vv[k]>0) for k in live)
a,b=evalG({k:DV(IA(bl[k],bh[k]),IA(vv[k],vv[k])) for k in live},S,IA,True)
kap=np.max(np.array([np.nextafter(np.nextafter(a[k].b.h-b[k].b.l,INF)/vv[k],INF) for k in live]),axis=0); i=int(np.argmax(kap))
print("contraction factors: largest %.6f on [%.6f,%.6f]; boxes ordered: %s"%(kap[i],grid[i],grid[i+1],ok3))
print("RESULT:", "verified" if (ok and ok2 and ok3 and kap[i]<0.996) else "NOT verified", "(%.0f s)"%(time.time()-t0))
