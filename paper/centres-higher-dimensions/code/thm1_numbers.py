# Curated by Paata Ivanisvili
"""Theorem 1 (constructor_A.md): the numbers of Section 1.6, in ball arithmetic (python-flint).
d=5 in two cases, d=6 as the worst case of d>=6 (the monotonicity in d is proved in the text)."""
from flint import arb, ctx
ctx.prec=100
PI=arb.pi(); s2=(2*PI).sqrt()
def num(d):
    n=d-1; kap=s2*(arb(1)/2-arb(1)/d); De=(2/PI).sqrt()-kap; De=De if bool(De>0) else arb(0)
    EG=arb(2).sqrt()*arb((d+1)/2).gamma()/arb(d/2).gamma(); g=arb(2).sqrt()*arb((n+1)/2).gamma()/arb(n/2).gamma()
    cs=1-De*d/s2; k1=kap-n*De; Ds=De*d*EG/2; return n,kap,De,EG,g,cs,k1,Ds,cs+Ds,(1/s2+k1/2)*g,arb(1)/2+k1/s2
def Atilt(al,k1): return (al-al.atan()+k1*(PI/2).sqrt()*((1+al*al).sqrt()-1))/(2*PI)
def lower(d,amax,al,x1,show=True):
    """lower bound of D(h)/rho, h=x1*rho, for all a<=amax, |a|<=al"""
    n,kap,De,EG,g,cs,k1,Ds,Cs,c1,c=num(d); amax,al,x1=arb(amax),arb(al),arb(x1)
    rm=c/(c1-amax); assert bool(Atilt(al,k1)>amax*rm); At=(1+al*al).sqrt(); assert bool(x1<(c1-amax)/c)
    l0=amax/c1; l1=(amax+c*x1)/c1; L3=c1/(c*n)*(l1**n-l0**n); L4=c1/(c*(n+1))*(l1**(n+1)-l0**(n+1))
    xi=n*(At*L3+2*rm*L4/(1-rm*x1)); assert bool(xi<x1)
    X=rm*xi; e=X/(1-rm*x1+X); f=(1-e).root(n); D=(x1*sum((f**j for j in range(n)),arb(0))-e/rm)/d
    if show: print("  d=%d: a<=%s, rho<=%s, |a_vec|<%s, A<%s, xi=%s, D/rho>=%s"%(d,amax.str(6),rm.str(6),al.str(4),At.str(6),xi.str(6),D.str(6)))
    return D
for d in (5,6):
    n,kap,De,EG,g,cs,k1,Ds,Cs,c1,c=num(d)
    print("d=%d kappa=%s Delta=%s E|G|=%s g_n=%s c*=%s kappa'=%s D*=%s C*=%s c1=%s c=%s C*/n=%s"%((d,)+tuple(v.str(8) for v in (kap,De,EG,g,cs,k1,Ds,Cs,c1,c,Cs/n))))
n,kap,De,EG,g,cs,k1,Ds,Cs,c1,c=num(5)
D1=lower(5,"0.15","1.1","0.6"); print("  needed (a>=0): C*/(n c*)=",(Cs/n/cs).str(6),"->",bool(D1>Cs/n/cs))
D2=lower(5,"0.28815","1.68","0.6"); print("  needed (a>=0.15): (C*/n-0.15)/c*=",((Cs/n-arb("0.15"))/cs).str(6),"->",bool(D2>(Cs/n-arb("0.15"))/cs), " C*/n<0.28815:",bool(Cs/n<arb("0.28815")))
D3=lower(6,"0.2","1.3","0.6"); print("  needed: 1/n = 0.2 ->",bool(D3>arb("0.2")))
