# Curated by Paata Ivanisvili
# Exact check (rational arithmetic) of condition (C): m F(a)+a F(-m) <= (a+m)(max(1,a)+m) for all a,m>0,
# F piecewise linear on (0,oo) and on (-oo,0) with rational data (a jump at 0 is allowed; F(0+),F(0-)<=1).
from fractions import Fraction as Q
def tab(s): return [tuple(Q(z) for z in t.split(':')) for t in s.split()]
POS,TP=tab('0:1 0.2:1.52 0.5:1.77 1:2 2.5:4.31'),Q('1.51')          # (a,F(a)), slope beyond the last knot
NEG,TN=tab('0:0.95 0.2:0.83 0.82:1.64 1.12:2.24'),Q('2.48')         # (m,F(-m)), slope (in m) beyond the last knot
def pieces(L,t):
    r=[]
    for (x0,f0),(x1,f1) in zip(L[:-1],L[1:]): s=(f1-f0)/(x1-x0); r.append((x0,x1,f0-s*x0,s))
    x0,f0=L[-1]; r.append((x0,None,f0-t*x0,t)); return r
def minquad(A,B,C,lo,hi):   # exact minimum of A x^2+B x+C on [lo,hi]; hi=None means [lo,oo) (then A>0, or A=0 and B>=0, is required)
    v=[A*lo*lo+B*lo+C]
    if hi is not None: v.append(A*hi*hi+B*hi+C)
    else: assert A>0 or (A==0 and B>=0)
    if A>0:
        x=-B/(2*A)
        if x>lo and (hi is None or x<hi): v.append(A*x*x+B*x+C)
    return min(v)
def check():
    # On a box [a0,a1]x[m0,m1] G=(a+m)(max(1,a)+m)-mF(a)-aF(-m) = Ka a^2+m^2+c a m+u a+v m. G is strictly convex in m; the minimum over m
    # is attained at m0, m1 or at the critical point m*(a), and G(a,m*(a)) is a quadratic in a with leading coefficient (4Ka-c^2)/4.
    # So the minimum over the box is attained on an edge or, if 4Ka>c^2, at the critical point of G. Unbounded in both variables: c>-2 is needed.
    out=[]
    for a0,a1,p0,p1 in pieces(POS,TP):
        for m0,m1,n0,n1 in pieces(NEG,TN):
            if a1 is not None and a1<=1: Ka,c,u,v=Q(0),1-p1-n1,1-n0,1-p0
            else: assert a0>=1; Ka,c,u,v=Q(1),2-p1-n1,-n0,-p0
            vals=[minquad(Q(1),c*a+v,Ka*a*a+u*a,m0,m1) for a in ([a0] if a1 is None else [a0,a1])]+[minquad(Ka,c*m+u,m*m+v*m,a0,a1) for m in ([m0] if m1 is None else [m0,m1])]
            if a1 is None and m1 is None: assert c>-2
            det=4*Ka-c*c
            if det>0:
                a=(-2*u+c*v)/det; m=(-2*Ka*v+c*u)/det
                if a>a0 and m>m0 and (a1 is None or a<a1) and (m1 is None or m<m1): vals.append(Ka*a*a+m*m+c*a*m+u*a+v*m)
            w=min(vals); assert w>=0,(float(a0),float(m0),float(w)); out.append((w,a0,m0))
    assert POS[0][1]<=1 and NEG[0][1]<=1
    return out
if __name__=='__main__':
    o=check(); print('condition (C) holds exactly on all %d boxes'%len(o)); print('boxes with minimum 0 (corner a,m):',[(float(a),float(m)) for w,a,m in o if w==0])
