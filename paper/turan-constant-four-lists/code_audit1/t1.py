# Curated by Paata Ivanisvili
# (2.2), (2.10)-(2.11) in small cases: random polynomials P_j, real mu_j; mpmath-free, numpy only
import numpy as np, itertools, math
rng=np.random.default_rng(1)
P=np.polynomial.polynomial
def wr_poly(polys,mus):
    k=len(polys)
    rows=[]
    cur=[np.array(p,complex) for p in polys]
    for l in range(k):
        rows.append(cur)
        cur=[P.polyadd(P.polyder(c) if len(c)>1 else np.array([0j]),1j*m*c) for c,m in zip(cur,mus)]
    # determinant of polynomial matrix
    tot=np.array([0j])
    for perm in itertools.permutations(range(k)):
        sg=1
        for i in range(k):
            for j in range(i+1,k):
                if perm[i]>perm[j]: sg=-sg
        t=np.array([sg+0j])
        for l in range(k): t=P.polymul(t,rows[l][perm[l]])
        tot=P.polyadd(tot,t)
    return tot
def test(k,degs,real=True,mu0=False):
    polys=[]
    for d in degs:
        z=rng.normal(size=d)+1j*rng.normal(size=d)*rng.choice([0,1])
        polys.append(P.polyfromroots(z).astype(complex) if d else np.array([1+0j]))
    mus=np.zeros(k) if mu0 else np.sort(rng.normal(size=k)*rng.choice([0.3,1,3]))
    g=wr_poly(polys,mus)
    d=sum(degs)-(k*(k-1)//2 if mu0 else 0)
    g=g[:d+1]; C=g[-1]; t=P.polyroots(g) if d else np.array([])
    x=rng.normal(size=k)*rng.choice([0.3,1,3])
    if not real: x=x+1j*rng.normal(size=k)
    M=np.array([[P.polyval(xx,p)*np.exp(1j*m*xx) for xx in x] for p,m in zip(polys,mus)])
    lhs=abs(np.linalg.det(M))/abs(C)
    vd=1.0
    for i in range(k):
        for j in range(i+1,k): vd*=abs(x[j]-x[i])
    rhs=vd/np.prod([math.factorial(j) for j in range(k)])*np.prod([max(abs(x-tt)) for tt in t])
    return lhs/rhs
for k,degs in [(2,(0,0)),(2,(1,0)),(2,(2,1)),(3,(0,1,0)),(3,(2,1,1)),(4,(1,1,1,1)),(4,(0,3,0,0))]:
    r=max(test(k,degs) for _ in range(4000)); print('(2.2)',k,degs,'max lhs/rhs',round(r,4))
for k,degs in [(2,(1,3)),(2,(2,5)),(3,(0,2,4)),(3,(1,3,4)),(4,(0,1,3,5))]:
    r=max(test(k,degs,False,True) for _ in range(4000)); print('(2.10) complex points',k,degs,'max',round(r,4))
r=max(test(2,(1,1),False) for _ in range(4000)); print('(2.2) with complex points (not claimed): max',round(r,3))
