# Wedges conv({0} x Z x [-W/2,W/2]  u  {1} x {z0} x [-(W/2+e), W/2+e]), Z a polytope in R^m, z0 in Z: exact facet formulas, 60 digits.
# Explains the value 0.99951 for d=4, N=1000 in near_equality.txt (rounding in the convex hull program at the scale 10^9).
import numpy as np, math
from mpmath import mp, mpf, sqrt
from scipy.spatial import ConvexHull
mp.dps=60
def b1(facets,volZ,m,W,e):
    """facets = list of (|F|, distance of z0 to aff F)"""
    W=mpf(W); e=mpf(e)
    I=lambda j,k: mp.beta(j+1,k+1)                      # int t^j (1-t)^k
    area=volZ*W; mom=mpf(0)                              # base
    for a,h in facets:                                   # lateral facets
        q=sqrt(1+h*h)*a; area+=q*(W*I(0,m-1)+2*e*I(1,m-1)); mom+=q*(W*I(1,m-1)+2*e*I(2,m-1))
    q=2*sqrt(1+e*e)*volZ; area+=q*I(0,m); mom+=q*I(1,m)  # the two end facets
    return mom/area
rng=np.random.default_rng(3); lo=mpf(9)
for m in (1,2,3,4):
    d=m+2; out=[]
    for N in (3,10,30,100,1000,10**4,10**6):
        best=mpf(9)
        for rep in range(40):
            if m==1: Z=np.array([[-1.],[1.]]); fac=lambda z:[(mpf(1),abs(mpf(float(p[0]))-mpf(float(z[0])))) for p in Z]; vol=mpf(2)
            else:
                Z=rng.normal(size=(m+4,m)); H=ConvexHull(Z); vol=mpf(H.volume)
                def fac(z,H=H,Z=Z):
                    L=[]
                    for s,eq in zip(H.simplices,H.equations):
                        E=Z[s[1:]]-Z[s[0]]; a=math.sqrt(max(np.linalg.det(E@E.T),0))/math.factorial(m-1) if m>1 else 1.0
                        L.append((mpf(a),abs(mpf(float(eq[:-1]@z+eq[-1])))))
                    return L
            z0=(Z*rng.dirichlet(np.ones(len(Z)))[:,None]).sum(0); F=fac(z0)
            # exact consistency: sum |F| h = m |Z|; rescale the volume to remove the double precision error
            vol=sum(a*h for a,h in F)/m
            F=[(a*mpf(N)**(m-1),h*N) for a,h in F]; v=vol*mpf(N)**m
            best=min(best,2*(d-1)*b1(F,v,m,mpf(N)**3,mpf(N)**2))
        out.append(mp.nstr(best,12)); lo=min(lo,best)
    print('d=%d: min of 2(d-1) b_1 for N=3,10,30,100,1e3,1e4,1e6:'%d,out)
print('smallest value - 1 =',mp.nstr(lo-1,5))
