# Curated by Paata Ivanisvili : true exponents at finite t: A_x(U,W) ~ log K(x,x)/(2 pi t), F in PW_{tW}, constraint off U (ball arithmetic)
import numpy as np, time
from flint import arb, acb, acb_mat, ctx
ctx.prec=500; pi=arb.pi(); CG={}
def GL(n):
    if n not in CG:
        X=[];W=[]
        for k in range(n): x,w=arb.legendre_p_root(n,k,weight=True); X.append(x);W.append(w)
        CG[n]=(X,W)
    return CG[n]
def expo(U,W_,t,xs):          # log K(x,x)/(2 pi t) at the points xs (in U)
    t=arb(t); nd=[];wt=[]; span=max(b for a,b in U)-min(a for a,b in U)
    for a,b in W_:
        n=int(1.4*float(t)*(b-a)*span+36); X,Wt=GL(n); a=arb(a)*t;b=arb(b)*t; nd+=[(a+b)/2+(b-a)/2*x for x in X]; wt+=[((b-a)/2*w).sqrt() for w in Wt]
    N=len(nd); A=[[None]*N for _ in range(N)]; UU=[(arb(a),arb(b)) for a,b in U]
    for i in range(N):
        for j in range(i,N):
            d=nd[i]-nd[j]; z=acb(0)
            for a,b in UU: L=b-a; z+=L*(L*d).sinc_pi()*acb(0,-pi*d*(a+b)).exp()
            z=-z*wt[i]*wt[j]
            if i==j: z+=1
            A[i][j]=z
            if i!=j: A[j][i]=z.conjugate()
    R=acb_mat([[acb(0,-2*pi*nd[i]*arb(x)).exp()*wt[i] for x in xs] for i in range(N)]); S=acb_mat(A).solve(R,nonstop=True)
    out=[]
    for k in range(len(xs)):
        v=sum((R[i,k].conjugate()*S[i,k] for i in range(N)),acb(0)).real; out.append(float((v.log()/(2*pi*t)).mid()) if v>0 else np.nan)
    return np.array(out)
