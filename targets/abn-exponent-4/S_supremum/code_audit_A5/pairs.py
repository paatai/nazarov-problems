# Curated by Paata Ivanisvili : step (e) for concrete pairs; direct exponents A(T,T') = lim log(1/delta(T,tT'))/(2 pi t)
import numpy as np, time
from flint import arb, acb, acb_mat, ctx
from s2test import GL
from table import row
ctx.prec=420; pi=arb.pi()
def trinv(T,S,t):   # log trace of (I-P_S P_T P_S)^{-1}
    t=arb(t); nodes=[];wt=[]; span=T[-1][1]-T[0][0]
    for a,b in S:
        n=int(1.4*float(t)*(b-a)*span+34); X,W=GL(n); a=arb(a)*t;b=arb(b)*t
        nodes+=[(a+b)/2+(b-a)/2*x for x in X]; wt+=[((b-a)/2*w).sqrt() for w in W]
    N=len(nodes); A=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i,N):
            d=nodes[i]-nodes[j]; z=acb(0)
            for a,b in T: a=arb(a);b=arb(b);L=b-a; z+=L*(L*d).sinc_pi()*acb(0,-pi*d*(a+b)).exp()
            z=-z*wt[i]*wt[j]
            if i==j: z+=1
            A[i][j]=z
            if i!=j: A[j][i]=z.conjugate()
    M=acb_mat(A).inv(nonstop=True); return float((sum((M[i,i] for i in range(N)),acb(0)).real.log()/(2*pi*t)).mid())
def mk(h1,g): return [(0,h1),(h1+g,1+g)]
def pairs_of(h1,g):
    r=row(h1,g); from table import Bplus; h2=1-h1; Bp,_=Bplus(h1,h2,g); return r['d'],[(1+g,0.),(h1,r['beta2'])]+([(h1-h2,Bp)] if h1>h2 else [])
if __name__=="__main__":
    L=[((.8,1e-4),(.5,.3)),((.8,.05),(.5,.1)),((.5,.1),(.5,.1)),((.8,.05),(.8,.05)),((.5,.03),(.5,.3)),((.8,.2),(.5,.5))]
    for A,B in L:
        dA,PA=pairs_of(*A); dB,PB=pairs_of(*B); h=lambda P: min(((1-(1-2*b)/k),k,b) for k,b in P)
        hA,kA,bA=h(PA); hB,kB,bB=h(PB)
        if hA<=hB: right=kA*(1-dB)/2+bA; wrong=kB*(1-dA)/2+bB; who='T'
        else: right=kB*(1-dA)/2+bB; wrong=kA*(1-dB)/2+bA; who="T'"
        e1=trinv(mk(*A),mk(*B),8); e2=trinv(mk(*A),mk(*B),16); e1b=trinv(mk(*A),mk(*B),12)
        print("T=(%.1f,g=%g) T'=(%.1f,g=%g): d=%.3f d'=%.3f h=%.3f h'=%.3f; pair from %s; bound %.3f ; other choice %.3f ; computed e_16=%.3f slope 8->16 %.3f"%(A+B+(dA,dB,hA,hB,who,right,wrong,e2,2*e2-e1)),flush=True)
