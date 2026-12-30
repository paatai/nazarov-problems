# Curated by Paata Ivanisvili
# Checks for Theorem M6: V = span{ w^{m_g} P_g(w) }, a, b on the unit circle.
# (1) (W) for complex points on the circle; (2) the jet lemma with L = 2M + 2 sum_{T_s != 0} 1/m_s + (k-1)/|b-a|.
import numpy as np, math, sys
from numpy.polynomial import polynomial as Po
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def der(p,j):
    for _ in range(j): p=Po.polyder(p) if len(p)>1 else np.zeros(1,complex)
    return p
def pdet(rows): # determinant of a matrix of polynomials (Leibniz by recursion)
    k=len(rows)
    if k==1: return rows[0][0]
    s=np.zeros(1,complex)
    for j in range(k):
        s=Po.polyadd(s,(-1)**j*Po.polymul(rows[0][j],pdet([[r[i] for i in range(k) if i!=j] for r in rows[1:]])))
    return s
worstW=0;worstJ=0
for tr in range(4000):
    k=int(rng.integers(2,5)); n=[int(x) for x in rng.integers(1,4,k)]
    m=[0]
    for g in range(1,k): m.append(m[-1]+n[g-1]+int(rng.integers(0,4)))
    f=[]
    for g in range(k):
        z=np.exp(1j*rng.uniform(0,2*np.pi,n[g]-1))*(1 if rng.random()<.6 else np.exp(rng.normal(0,.5,n[g]-1)))
        P=Po.polyfromroots(z) if n[g]>1 else np.ones(1,complex)
        f.append(np.concatenate([np.zeros(m[g],complex),P]))
    if rng.random()<.5: # make the functions nearly dependent on parts of the circle: random coefficients
        f=[x*np.exp(rng.normal(0,1)) for x in f]
    W=pdet([[der(p,j) for p in f] for j in range(k)])
    e0=sum(m)-k*(k-1)//2; d=sum(n)-k
    W=W[:e0+d+1]; c=W[-1]; T=Po.polyroots(W[e0:]) if d>0 else np.zeros(0)
    fac=np.prod([math.factorial(j) for j in range(k)])
    # (1)
    x=np.exp(1j*rng.uniform(0,2*np.pi,k)) if rng.random()<.5 else np.exp(1j*(rng.uniform(0,2*np.pi)+rng.uniform(0,.5,k)))
    A=np.array([[Po.polyval(y,p) for p in f] for y in x]); D=1
    for i in range(k):
        for j in range(i): D*=x[i]-x[j]
    rhs=abs(c)*abs(D)/fac*np.prod([max(abs(x-t)) for t in T])
    worstW=max(worstW,abs(np.linalg.det(A))/rhs)
    # (2)
    a=np.exp(1j*rng.uniform(0,2*np.pi)); b=a*np.exp(1j*rng.uniform(.01,3.1)*rng.choice([-1,1])); be=abs(b-a)
    ms=np.array([max(abs(a-t),abs(b-t)) for t in T]); M=m[-1]
    L=2*M+2*(1/ms).sum()+(k-1)/be
    J=np.array([[Po.polyval(a,der(p,j)) for p in f] for j in range(k)]); fb=np.array([Po.polyval(b,p) for p in f])
    for l in range(k):
        Q=J.copy(); Q[l]=fb
        r=math.factorial(l)*math.factorial(k-1-l)*abs(np.linalg.det(Q))/(abs(c)*be**(k-1)*L**(k-1-l)*np.prod(ms))
        worstJ=max(worstJ,r)
print('largest ratio (W) on the circle',worstW,' jet lemma',worstJ)
