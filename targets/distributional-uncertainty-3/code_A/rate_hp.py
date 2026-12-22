# Curated by Paata Ivanisvili
# Numerics only (guide, not a claim). Finite model of N130, form (a): discrete Fourier transform on N points of a half-integer grid.
# M(E,S) = -log min{ (||f on R_- \ E||^2 + ||f^ on R_- \ S||^2)^(1/2) : <f, Gaussian at 0> = 1, ||f|| <= 10 }, 400-bit ball arithmetic (python-flint).
# numerics only, high precision (python-flint): M_R(E,S) as in rate.py, ||f|| <= Rmax
import numpy as np, flint, sys, math
from flint import acb_mat, acb, arb, ctx
ctx.prec=400
class Rate:
    def __init__(s,N=384,X=6.0):
        s.N=N; dx=2*X/N; dxi=1/(2*X); s.n=[k-N//2+0.5 for k in range(N)]; s.x=np.array(s.n)*dx; s.xi=np.array(s.n)*dxi
        pi=arb.pi(); w=[acb(0,-2*pi*arb(k)/N).exp() for k in range(N)]   # e^{-2 pi i k/N}
        sc=(arb(1)/N).sqrt(); half=acb(0,-pi/(2*N)).exp()
        s.F=acb_mat(N,N,[acb(0,-2*pi*arb((2*(k-N//2)+1)*(2*(j-N//2)+1))/(4*N)).exp()*sc for k in range(N) for j in range(N)])
        phi=[arb.exp(-pi*arb(xx)*arb(xx)) for xx in s.x]; nn=sum(p*p for p in phi).sqrt(); s.phi=acb_mat(N,1,[acb(p/nn) for p in phi])
        s.FH=s.F.conjugate().transpose()
    def M(s,E,S,Rmax=10.0):
        def ins(v,iv): return any(-r<v<-l for l,r in iv)
        Gt=[1 if (v<0 and not ins(v,E)) else 0 for v in s.x]; Gf=[1 if (v<0 and not ins(v,S)) else 0 for v in s.xi]
        D=acb_mat(s.N,s.N,[acb(Gf[i]) if i==j else acb(0) for i in range(s.N) for j in range(s.N)])
        A0=s.FH*D*s.F
        best=None; lo,hi=-140,10
        while hi-lo>1:
            e=(lo+hi)//2; d2=arb(2)**(2*e) if e>=0 else arb(1)/arb(2)**(-2*e)
            A=A0+acb_mat(s.N,s.N,[acb(Gt[i])+acb(d2) if i==j else acb(0) for i in range(s.N) for j in range(s.N)])
            y=A.solve(s.phi,algorithm="approx"); c=sum((s.phi[i,0].conjugate()*y[i,0]).real for i in range(s.N)); nf=(sum(abs(y[i,0])**2 for i in range(s.N))).sqrt()/c
            val=1/c-d2*nf*nf  # = ||Bf||^2
            nfl=float(nf.mid());
            if nfl<=Rmax: hi=e; best=(float((val.log()/2).mid()) if float(val.mid())>0 else None,nfl,e)
            else: lo=e
        return (-best[0] if best and best[0] is not None else float('nan')),best
def meas(iv): return sum(r-l for l,r in iv)
if __name__=="__main__":
    R=Rate(int(sys.argv[1]) if len(sys.argv)>1 else 256,5.0)
    def comb(n,w,sp): return [(k*sp,k*sp+w) for k in range(n)]
    tests=[("intervals .7",[(0,.7)],[(0,.7)]),("intervals 1",[(0,1)],[(0,1)]),("2x2 gap1",[(0,.5),(1.5,2)],[(0,.5),(1.5,2)]),("2x2 gap .5",[(0,.5),(1,1.5)],[(0,.5),(1,1.5)]),
           ("interval .8",[(0,.8)],[(0,.8)]),("comb4 sp .4",comb(4,.2,.4),comb(4,.2,.4)),("comb4 sp .8",comb(4,.2,.8),comb(4,.2,.8)),("comb2 x int",comb(2,.4,1.2),[(0,.8)]),("shift .3",[(0.3,1.1)],[(0.3,1.1)])]
    for nm,E,S in tests:
        m,b=R.M(E,S); ab=meas(E)*meas(S); print("%-14s |E||S|=%.3f M=%.2f ratio %.2f ||f||=%.2f (log2 delta=%d)"%(nm,ab,m,m/ab,b[1],b[2]),flush=True)
