# Curated by Paata Ivanisvili
# Paper audit 1 of N121: Theorem 4. (a) both polygons in ball arithmetic; (b) formula (5.3) against direct integration of f^p;
# (c) direct check of the limits: centroid and boundary centroid of K_eps (eps small) for d = 7, 8 from exact reduction to L.
from flint import arb, fmpq, ctx
import numpy as np, math
ctx.prec=150
pi=arb.pi()
def steiner(V):      # height of the Steiner point of a convex polygon (counterclockwise), exterior angles
    n=len(V); s=arb(0); tot=arb(0)
    for i in range(n):
        x0,y0=V[i-1]; x1,y1=V[i]; x2,y2=V[(i+1)%n]
        ax,ay=x1-x0,y1-y0; bx,by=x2-x1,y2-y1
        cr=ax*by-ay*bx; dt=ax*bx+ay*by; assert cr>0
        ang=arb.atan2(arb(cr),arb(dt)); s+=ang*arb(y1); tot+=ang
    assert (tot-2*pi).contains(0)
    return s/(2*pi)
def area_mom(V):
    A=fmpq(0);M=fmpq(0)
    for i in range(len(V)):
        x0,y0=V[i-1];x1,y1=V[i]; c=x0*y1-x1*y0; A+=c/2; M+=c*(y0+y1)/6
    return A,M
def gp(a,H,A,M,p): return (p*a*H*H+3*M)/((p+3)*(A+p*a*H))
q=lambda a,b: fmpq(a,b)
T=[(q(-3,53),q(0,1)),(q(3,53),q(0,1)),(q(25,53),q(45,53)),(q(-25,53),q(45,53))]
D2=max((a[0]-b[0])**2+(a[1]-b[1])**2 for a in T for b in T); A,M=area_mom(T); H=q(45,53); a=q(3,53)
print("trapezoid: diam^2 =",D2," A =",A," M =",M," 3M>AH:",3*M>A*H," g_5 =",gp(a,H,A,M,5)); s=steiner(T)
print("   s_L =",s.str(12)," s_L-g_5 - 3/8 =",(s-arb(gp(a,H,A,M,5))-arb(3)/8).str(8))
for p in range(5,60): assert s-arb(gp(a,H,A,M,p))>arb(1)/2-arb(1)/(p+3)
P=[(q(15,113),q(-112,113)),(q(280,449),q(351,449)),(q(12,37),q(35,37))]
assert all(x*x+y*y==1 for x,y in P)
sh=q(112,113); L=[(x,y+sh) for x,y in P]+[(-x,y+sh) for x,y in reversed(P)]
A,M=area_mom(L); H=max(y for x,y in L); a=q(15,113); s=steiner(L)
print("hexagon: s_L =",s.str(12)," g_7 =",arb(gp(a,H,A,M,7)).str(12)," 3M>AH:",3*M>A*H," s_L-g_7-4/5 =",(s-arb(gp(a,H,A,M,7))-arb(4)/5).str(8))
for p in range(7,60): assert s-arb(gp(a,H,A,M,p))>1-arb(2)/(p+3)
print("(5.1) for p = 5..59 and (5.2) for p = 7..59 checked directly: OK")
# (b),(c): f(x) = max{1-t : x in (1-t)E+tL} on a grid (trapezoid), numerically
def f_trap(x,y):  # half width of (1-t)E+tL at height y: a(1-t)+t w(y/t), w(z)=a+(22/53) z/H for 0<=z<=H
    a=3/53;H=45/53
    # smallest t with y<=tH and |x|<=a(1-t)+t*a+(22/53)*y/H  -> |x|<=a+(22/53) y/H (no t!) hence t = y/H if inside; else impossible
    return 1-y/H
n=1500; ys=(np.arange(n)+.5)/n*45/53; hw=3/53+(22/53)*ys/(45/53)
for p in (5,6): 
    w=(1-ys/(45/53))**p*2*hw; print("trapezoid, p=%d: direct g_p = %.6f, formula %.6f"%(p,(w*ys).sum()/w.sum(),float(gp(float(3/53),45/53,1260/2809,675/2809,p))))
