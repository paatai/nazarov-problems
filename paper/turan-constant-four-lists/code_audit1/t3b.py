# Curated by Paata Ivanisvili
# Lemma 3.1, k = 5 and k = 4, with 80 digits (the double precision run lost all digits for small mu_j)
from flint import acb_mat, acb, arb, ctx, acb_poly
import random, math, itertools
ctx.dps=80
random.seed(3)
def deriv(c,m):  # (D+i mu) c
    return c.derivative()+acb(0,1)*m*c
def wr(polys,mus):
    k=len(polys); rows=[]; cur=list(polys)
    for l in range(k):
        rows.append(cur); cur=[deriv(c,m) for c,m in zip(cur,mus)]
    # evaluate at d+1 points and interpolate
    d=sum(p.degree() for p in polys)
    xs=[acb(j)-acb(d)/2 for j in range(d+1)]
    ys=[acb_mat([[rows[l][j](x) for j in range(k)] for l in range(k)]).det() for x in xs]
    return acb_poly.interpolate(xs,ys), rows
def rnd(s): return arb(random.gauss(0,1))*arb(s)
def case(k,degs):
    sc=random.choice([0.3,1.0,3.0]); c=random.choice([0,1])
    polys=[acb_poly.from_roots([acb(rnd(sc),rnd(sc)*c) for _ in range(d)]) if d else acb_poly([1]) for d in degs]
    s=random.choice([0.1,1.0,5.0]); mus=[rnd(s) for _ in range(k)]
    g,rows=wr(polys,mus); C=g[g.degree()]
    # roots with double start values via flint
    t=g.roots() if g.degree()>0 else []
    f=random.choice([0.3,1.0,3.0]); a,b=rnd(f),rnd(f); be=abs(b-a)
    I=acb(0,1)
    A=[[rows[l][j](acb(a))*(I*mus[j]*a).exp() for j in range(k)] for l in range(k)]
    rb=[rows[0][j](acb(b))*(I*mus[j]*b).exp() for j in range(k)]
    m=[max(float(abs(a-x)),float(abs(b-x))) for x in t]
    be=float(be); L=max(abs(float(x)) for x in mus)+sum(1/x for x in m)+(k-1)/be
    r=0
    for l in range(k):
        B=[row[:] for row in A]; B[l]=rb
        D=float(abs(acb_mat(B).det()/C))
        r=max(r,math.factorial(l)*math.factorial(k-1-l)*D/(be**(k-1)*L**(k-1-l)*math.prod(m)))
    return r
for k,degs in [(4,(1,0,2,1)),(5,(1,1,1,1,1)),(5,(0,3,0,1,0)),(6,(1,0,2,0,1,0))]:
    v=[case(k,degs) for _ in range(1500)]
    print(k,degs,'max of lhs/rhs',round(max(v),6))
