# Curated by Paata Ivanisvili
# first conjugate point (Sherman): smallest d with a nonzero p in H_L having zeros of order j at 0 and n-j at d; list = N clusters (step D=1) of multiplicity k
import numpy as np, math
from flint import acb_mat, acb, arb, ctx
from multiprocessing import Pool
I_=acb(0,1)
def row(cl,x,b): # b-th derivative /b! of (t^a e^{ift}) at x
    out=[]
    for f,k in cl:
        e=(I_*arb(f)*x).exp()
        for a in range(k):
            s=acb(0)
            for r in range(min(a,b)+1): s+=math.comb(a,r)*x**(a-r)*(I_*arb(f))**(b-r)/math.factorial(b-r)
            out.append(s*e)
    return out
def W(cl,j,n,d,prec):
    ctx.prec=prec; M=[row(cl,arb(0),b) for b in range(j)]+[row(cl,d,b) for b in range(n-j)]; return acb_mat(M).det()
def first(cl,n,j,dmax,steps,prec):
    # W is real up to a constant phase; divide by leading behaviour d^{j(n-j)}
    prev=None; ph=None
    for i in range(1,steps+1):
        d=arb(dmax*i/steps); v=W(cl,j,n,d,prec)/d**(j*(n-j)); 
        if ph is None: ph=v/abs(v)
        r=float((v/ph).real.mid()) if True else 0
        s=(v/ph).real; sg=1 if s>0 else (-1 if s<0 else 0)
        if prev is not None and sg*prev<0: return dmax*(i-.5)/steps
        if sg!=0: prev=sg
    return None
def job(q):
    k,N=q; n=k*N; cl=[(l-(N-1)/2,k) for l in range(N)]; S=N-1; best=None
    for j in range(n//2,n):
        d=first(cl,n,j,40./max(S,1)*max(1,n/6),400,400+30*n)
        if d is not None and (best is None or d<best[0]): best=(d,j)
    return q,best
if __name__=="__main__":
    jobs=[(k,N) for N in (2,3,4,6,8) for k in (1,2,3,4,6) if k*N<=24]
    with Pool(8) as P:
        for q,b in P.imap(job,jobs):
            k,N=q; m=k*N-1
            if b: print("k=%d N=%d: first conjugate point D*d=%.3f (zeros %d+%d), S*d/m=%.3f"%(k,N,b[0],b[1],k*N-b[1],b[0]*(N-1)/m),flush=True)
            else: print(q,"none found")
