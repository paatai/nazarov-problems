# Curated by Paata Ivanisvili
# spline of Section 13: Delta v0 as combination of parallelogram indicators; test with polynomials (exact rational moments)
import sympy as sp, itertools
x,y=sp.symbols('x y'); t=sp.symbols('t1:5')
dirs=[(1,0),(0,1),(1,1),(1,-1)]
def mom(Y,vs,shift=(0,0)):      # integral of Y against shifted convolution of segment measures
    X=shift[0]+sum(t[i]*v[0] for i,v in enumerate(vs)); Z=shift[1]+sum(t[i]*v[1] for i,v in enumerate(vs))
    f=sp.expand(Y.subs({x:X,y:Z},simultaneous=True))
    for i in range(len(vs)): f=sp.integrate(f,(t[i],0,1))
    return f
def diffmom(Y,a,b,rest):        # <d_a d_b v0, Y> = (d0-da)*(d0-db)*rest
    s=0
    for (sa,pa) in [(1,(0,0)),(-1,a)]:
        for (sb,pb) in [(1,(0,0)),(-1,b)]:
            s+=sa*sb*mom(Y,rest,(pa[0]+pb[0],pa[1]+pb[1]))
    return s
a1,a2,a3,a4=dirs
ok=True
for Y in [x**4,y**4,x**2*y**2,x**3*y,x**5+3*x*y**4,x**2*y**4+y**3]:
    lap=sp.diff(Y,x,2)+sp.diff(Y,y,2)
    lhs=mom(lap,dirs)
    h=sp.Rational(1,2)
    rhs=h*(diffmom(Y,a1,a3,[a2,a4])+diffmom(Y,a1,a4,[a2,a3]))+h*(diffmom(Y,a2,a3,[a1,a4])-diffmom(Y,a2,a4,[a1,a3]))
    ok&=sp.simplify(lhs-rhs)==0
print("spline identity:",ok)
