# Curated by Paata Ivanisvili
# P4 Theorem 2, Claim: eta_M/||g||_p = distance from g to T in L^p(pi), p = 4, R = 2M; ball arithmetic matrices (python-flint), damped IRLS for min ||x||_4, Cx = r
import flint, math, sys, time
from flint import arb_mat, arb, ctx
ctx.prec=600
def eta(b,Y0,M,its=70):
    p=4; R=2*M; a=arb(b)*(arb(1)/2-arb(1)/p); th=[arb.pi()*j/(R+1) for j in range(1,R+1) if 3*j<2*(R+1)]; m=len(th)
    C=arb_mat([[(a*min(y,M)).exp()*(t*y).sin() for y in range(1,R+1)] for t in th]); G=[(arb.pi()*y/Y0).sin() if y<=Y0 else arb(0) for y in range(1,R+1)]; r=C*arb_mat([[v] for v in G]); CT=C.transpose()
    mid=lambda A: arb_mat([[A[i,j].mid() for j in range(A.ncols())] for i in range(A.nrows())]); r=mid(r); x=None; ng=float(sum(v**4 for v in G))**.25
    for k in range(its):
        D=[arb(1)]*R if x is None else [1/(x[i,0]**2+arb(10)**-40) for i in range(R)]
        S=mid(arb_mat([[CT[i,j]*D[i] for j in range(m)] for i in range(R)])); z=mid((mid(C*S)).solve(r,algorithm="approx")); new=mid(S*z); x=new if x is None else mid(x*(arb(2)/3)+new*(arb(1)/3))
    res=max(abs(float((C*x-r)[i,0].mid())) for i in range(m)); return float(sum(x[i,0]**4 for i in range(R)).mid())**.25/ng,res
for b,Y0 in ((1.0,10),(2.0,10)):
    for M in (12,24,48,96):
        t=time.time(); e,res=eta(b,Y0,M); print("b",b,"Y0",Y0,"M",M,"dist(g,T)/||g||_4 = %.4f  (constraint residual %.1e, %.0f s)"%(e,res,time.time()-t),flush=True)
