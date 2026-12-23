# Curated by Paata Ivanisvili
import sys, time
from ext import Ext
from full import *
import numpy as np
from scipy.optimize import linprog
flint.ctx.prec=320
arb=flint.arb; fq=flint.fmpq
def tofq(x): return fq(x.numerator,x.denominator)
def weight2(X,l,e,K,H):
    x=Fr(l-1,2); w2=Fr(1); e=Fr(e)
    for j in range(-K,H):
        if X.d is None: m=(x+j)**2+e
        else:
            y=x+X.dl+1; m=((x+j)*(y-j-1)+e)**2+e*((y-j-1)-(x+j))**2
        w2*= m**2 if j<0 else m
    w2/=((x+1)**2+e)
    if X.d is None and H%2==0: w2*=(x+1)**2/((x+1)**2+e)      # Im prod_{j<H}(x+j+i eta)/eta has lower degree in e for even H
    if X.d is not None: w2/=(1+x**2+e)
    return w2 if w2!=0 else Fr(1)
def matrix(H,d,K,pts,forms):
    X=Ext(H,d,K); rows=[]; bs=[beta(L) for L in forms]
    for l,e in pts:
        t=X.table(l,e); w=arb(tofq(weight2(X,l,e,K,H))).sqrt()
        val=lambda b: sum((c*t[(v,u)] for (u,v),c in b.items()),Fr(0))     # E(v,u), v<u ; base = E(0,H) <-> beta(H,0)=1
        rows.append([arb(tofq(t[(0,H)]))/w]+[arb(tofq(val(b)))/w for b in bs])
    return rows
def orth(rows):
    n=len(rows); m=len(rows[0])-1
    cols=[[rows[i][j+1] for i in range(n)] for j in range(m)]; Q=[]; T=[]   # Q_j = sum_i T[j][i] cols_i
    for j in range(m):
        c=cols[j][:]; tr=[arb(0)]*m; tr[j]=arb(1)
        for rep in range(2):
            for i in range(len(Q)):
                s=sum((a*b for a,b in zip(Q[i],c)),arb(0)); s=arb(s.mid())
                c=[a-s*b for a,b in zip(c,Q[i])]; tr=[a-s*b for a,b in zip(tr,T[i])]
        nr=arb(sum((a*a for a in c),arb(0)).sqrt().mid())
        Q.append([arb((a/nr).mid()) for a in c]); T.append([arb((a/nr).mid()) for a in tr])
    return Q,T
def solve(H,d,K,pts,forms,box=1e7,cap=1e3):
    rows=matrix(H,d,K,pts,forms); n=len(rows); m=len(forms); Q,T=orth(rows)
    A=np.array([[float(q[i].mid()) for q in Q] for i in range(n)])*np.sqrt(n); b=np.array([float(r[0].mid()) for r in rows])
    r=linprog(np.r_[np.zeros(m),-1.0],A_ub=np.c_[-A,np.ones(n)],b_ub=b,bounds=[(-box,box)]*m+[(None,cap)],method='highs')
    if r.status!=0: return None,None,None,r.status
    x=r.x[:-1]; co=[sum((arb(float(x[j])*np.sqrt(n))*T[j][i] for j in range(m)),arb(0)) for i in range(m)]
    act=[pts[i] for i in np.argsort(b+A@x)[:m+2]]
    return -r.fun,co,act,0
def points(lmax_extra=(20,26,34,45,60,90,150,300,1000,5000),ne=0.2,emax=8):
    es=sorted(set([0.0]+[round(10**k,8) for k in np.arange(-2.5,emax+.01,ne)]+[0.25*j for j in range(1,30)]))
    ls=list(range(0,16))+list(lmax_extra)
    return [(l,Fr(e).limit_denominator(10**8)) for l in ls for e in es if not (e==0 and l==1)]
if __name__=="__main__":
    pts=points()
    for H in [int(h) for h in sys.argv[1].split(',')]:
        for K in [int(k) for k in sys.argv[2].split(',')]:
            t0=time.time(); F=nullspace_forms(H,K); m,co,act,st=solve(H,None,K,pts,F)
            print("d=inf FULL H=%d s=%d K=%d params %d: margin %s status %d (%.0fs)"%(H,2*H-1,K,len(F),m,st,time.time()-t0),flush=True)
