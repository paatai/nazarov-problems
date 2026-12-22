# Curated by Paata Ivanisvili
# numerical check (40 digits) of the formulas of Lemma 1 in PLANAR_LOWER.md for random triples
import numpy as np
from mpmath import mp, mpf, sin, cos, log, sqrt, quad, diff, pi
mp.dps=40
rng=np.random.default_rng(1)
R=lambda a,b: mpf(rng.uniform(a,b))
def I(a,b):
    d=b[0]-a[0]; c=a[1]*b[0]-a[0]*b[1]
    return c*(1/a[0] if abs(d)<mpf(10)**-30 else log(b[0]/a[0])/d)
cr=lambda a,b: a[1]*b[0]-a[0]*b[1]     # positive if b has the larger angle from the s-axis (clockwise)
Q=lambda zV,zo: quad(lambda u:u*u/((1-u)*zo+u*zV)**2,[0,1])
P1=lambda zV,zo: quad(lambda u:u/((1-u)*zo+u*zV),[0,1])
pt=lambda x,r:(x*sin(r),x*cos(r))
w1=w2=w3=0; mn=1e9; mj=1e9
for _ in range(60):
    r=sorted(R(.05,3.1) for _ in range(3)); x=[R(.3,1.3) for _ in range(3)]; A,V,B=[pt(x[i],r[i]) for i in range(3)]
    al=R(0,6.283); d=(cos(al),sin(al))
    f=lambda t:-I(A,(V[0]+t*d[0],V[1]+t*d[1]))-I((V[0]+t*d[0],V[1]+t*d[1]),B)
    e1=(V[0]-A[0],V[1]-A[1]); e2=(B[0]-V[0],B[1]-V[1])
    ex=d[0]*(cr(d,e1)*Q(V[0],A[0])+cr(d,e2)*Q(V[0],B[0])); w1=max(w1,abs(diff(f,0,2)-ex)/(1+abs(ex)))
    ex1=-(cr(d,e1)*P1(V[0],A[0])+cr(d,e2)*P1(V[0],B[0])); w2=max(w2,abs(diff(f,0,1)-ex1)/(1+abs(ex1)))
    # radial: each edge separately convex
    g=lambda t:-I(A,(V[0]*(1+t),V[1]*(1+t))); mn=min(mn,diff(g,0,2)); g=lambda t:-I((V[0]*(1+t),V[1]*(1+t)),B); mn=min(mn,diff(g,0,2))
    # angular
    h=lambda t:-I(A,pt(x[1],r[1]+t))-I(pt(x[1],r[1]+t),B); lo=x[1]/sin(r[1])*(P1(V[0],A[0])*min(0,A[1]-V[1])+P1(V[0],B[0])*min(0,V[1]-B[1])); w3=min(w3,diff(h,0,2)-lo)
    # J on the circle convex in each variable
    J=lambda a,b: log(mp.tan(b/2)/mp.tan(a/2))-I(pt(1,a),pt(1,b)); mj=min(mj,diff(lambda t:J(r[0],r[2]+t),0,2),diff(lambda t:J(r[0]+t,r[2]),0,2))
print('second derivative along d, largest rel. error',mp.nstr(w1,3),'; first derivative',mp.nstr(w2,3))
print('radial moves, smallest second derivative of -I (>=0):',mp.nstr(mn,5)); print('angular lower bound: smallest difference (>=0):',mp.nstr(w3,5)); print('J convex: smallest second derivative (>=0):',mp.nstr(mj,5))
