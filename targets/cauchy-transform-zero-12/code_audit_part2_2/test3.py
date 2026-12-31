# Curated by Paata Ivanisvili
# Test 3: one atom, TWO holes ([a,b], [-d,-c]). Disc from the comb (free border, Cantor foldings) against explicit injective maps
# f = f2 o f1, f1, f2 = Joukowski maps of the outside of one slit with real parameters lam, mu in [-1,1] (slit -> ellipse -> vertical slit).
import numpy as np, time
from combdisc import solve
from test1 import two
from test2 import cantor
pi=np.pi
def jou(h,r,lam):
    """map of the outside of [h-r,h+r]; returns function with first two derivatives at real points outside of the slit"""
    def f(x):
        w=(x-h)/r; s=np.sqrt(w*w-1)*np.sign(w); z=w+s           # w=(z+1/z)/2
        dz=1+w/s; ddz=-1/s**3
        g=h+r/2*(z+lam/z); 
        dg=0.5*(1-lam/z**2)*dz
        ddg=0.5/r*((2*lam/z**3)*dz**2+(1-lam/z**2)*ddz)
        return g,dg,ddg
    return f
def crange(a,b,c,d,A,c0):
    best=[]
    for lam in np.linspace(-1,1,81):
        f1=jou((a+b)/2,(b-a)/2,lam)
        x0,d1,e1=f1(0.); u=f1(-d)[0]; v=f1(-c)[0]
        for mu in np.linspace(-1,1,81):
            f2=jou((u+v)/2,(v-u)/2,mu)
            _,d2,e2=f2(x0)
            fp=d2*d1; fpp=e2*d1**2+d2*e1
            best.append(c0+A*fpp/(2*fp))
    return min(best),max(best)
if __name__=="__main__":
    for (a,b,d) in ((1.,4.,4.),(1.,4.,4.4),(1.,4.,5.),(1.,4.,7.),(1.,20.,30.)):
        c,m1,mr,ml,A,C1=two(a,b,d); c0=-A*C1/m1
        LA=pi*(1-mr-ml); 
        lo,hi=crange(a,b,c,d,A,c0)
        print("a,b,c,d = %.2f %.2f %.4f %.2f m1=%.4f: c(Z_0)=%.6f, explicit maps reach c from %.6f to %.6f"%(a,b,c,d,m1,c0,lo,hi))
        for name,hole in (("free holes",lambda L:[('N',L)]),("Cantor step 3",lambda L:cantor(L,3)),("Cantor step 4",lambda L:cantor(L,4))):
            t=time.time()
            segs=[('A',LA)]+hole(2*pi*ml)+[('A',LA)]+hole(2*pi*mr)
            p,pp=solve(segs,m1,nmid=12,ratio=0.55,hmin=1e-6)
            cs=-(p+pp); R=(p-pp).real
            print("    %-14s centre %.6f%+.0ej radius %.6f, real part of the disc from %.6f to %.6f; |p+p'| <= p-p': %s (%.0fs)"%(name,cs.real,cs.imag,R,cs.real-R,cs.real+R,abs(cs)<=R,time.time()-t),flush=True)
