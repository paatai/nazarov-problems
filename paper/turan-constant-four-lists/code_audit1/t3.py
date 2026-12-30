# Curated by Paata Ivanisvili
# Lemma 3.1 and Proposition 3.2 in small cases
import numpy as np, math
P=np.polynomial.polynomial
exec(open('t1.py').read().split('def test')[0])
rng=np.random.default_rng(7)
def derivs(polys,mus,a,k):
    cur=[np.array(p,complex) for p in polys]; out=[]
    for l in range(k):
        out.append([P.polyval(a,c)*np.exp(1j*m*a) for c,m in zip(cur,mus)])
        cur=[P.polyadd(P.polyder(c) if len(c)>1 else np.array([0j]),1j*m*c) for c,m in zip(cur,mus)]
    return np.array(out)
def case(k,degs):
    polys=[]
    sc=rng.choice([0.3,1,3])
    for d in degs:
        z=(rng.normal(size=d)+1j*rng.normal(size=d)*rng.choice([0,1]))*sc
        polys.append(P.polyfromroots(z).astype(complex) if d else np.array([1+0j]))
    mus=rng.normal(size=k)*rng.choice([0.1,1,5])
    g=wr_poly(polys,mus)[:sum(degs)+1]; C=g[-1]; t=P.polyroots(g) if sum(degs) else np.array([])
    a,b=rng.normal(size=2)*rng.choice([0.3,1,3]); be=abs(b-a)
    A=derivs(polys,mus,a,k); rowb=derivs(polys,mus,b,1)[0]
    m=np.maximum(abs(a-t),abs(b-t)); L=max(abs(mus))+sum(1/m)+(k-1)/be
    r=0
    for l in range(k):
        B=A.copy(); B[l]=rowb; D=abs(np.linalg.det(B)/C)
        r=max(r,math.factorial(l)*math.factorial(k-1-l)*D/(be**(k-1)*L**(k-1-l)*np.prod(m)))
    return r
for k,degs in [(2,(0,0)),(2,(2,1)),(2,(5,0)),(3,(0,0,0)),(3,(1,2,0)),(3,(3,3,3)),(4,(1,0,2,1)),(5,(1,1,1,1,1))]:
    print('Lemma 3.1',k,degs,'max of lhs/rhs',round(max(case(k,degs) for _ in range(3000)),4))
