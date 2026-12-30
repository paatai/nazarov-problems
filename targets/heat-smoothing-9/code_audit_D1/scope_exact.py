# Curated by Paata Ivanisvili
# (a) exact rational counterexample to the analogue of the Corollary for biased bits, p = 4; (b) second claim of the Corollary on random f, all rho; (c) derivative formula, exact
from fractions import Fraction as Fr
from itertools import product, combinations
import random
s=Fr(1,8); w=(1-s,s); f={(0,0):5,(0,1):-16,(1,0):-16,(1,1):-21}
E=lambda g:sum(w[i]*w[j]*g(i,j) for i in (0,1) for j in (0,1))
assert E(lambda i,j:f[i,j])==0
nf=E(lambda i,j:Fr(f[i,j])**4)
e1=sum(w[j]*sum(w[i]*f[i,j] for i in (0,1))**4 for j in (0,1)); e2=sum(w[i]*sum(w[j]*f[i,j] for j in (0,1))**4 for i in (0,1))
print("(a) biased bits P=1/8, p=4: ||E_1f||^4+||E_2f||^4 =",float(e1+e2),"> (n-1)||f||^4 =",float(nf),"  ratio sum(||f||^p-||E_jf||^p)/||f||^p =",float((2*nf-e1-e2)/nf))
random.seed(2); worst=9
for t in range(300):
    n=random.choice([2,3,4]); p=random.choice([2,4,6]); pts=list(product((1,-1),repeat=n))
    v={x:Fr(random.randint(-9,9)) for x in pts}; m=sum(v.values())/2**n; v={x:v[x]-m for x in pts}
    a={}
    for k in range(n+1):
        for B in combinations(range(n),k):
            tot=Fr(0)
            for y in product((1,-1),repeat=k):
                z=[v[x] for x in pts if all(x[b]==y[i] for i,b in enumerate(B))]; tot+=(sum(z)/len(z))**p
            a[B]=tot/2**k
    full=a[tuple(range(n))]
    if full==0: continue
    for r in (Fr(1,10),Fr(1,3),Fr(1,2),Fr(9,10),Fr(999,1000)):
        A=sum(r**len(B)*(1-r)**(n-len(B))*a[B] for B in a); worst=min(worst,float((r*full-A)/(r*full)))
        dA=sum(a[B]*((len(B)*r**(len(B)-1) if B else 0)*(1-r)**(n-len(B))-(n-len(B))*r**len(B)*((1-r)**(n-len(B)-1) if len(B)<n else 0)) for B in a)
        rhs=sum(r**len(B)*(1-r)**(n-len(B))*sum(a[B]-a[tuple(b for b in B if b!=j)] for j in B) for B in a)
        assert r*dA==rhs
print("(b) min of (rho E|f|^p - E|f(eps x)|^p)/(rho E|f|^p) over random f:",worst,">= 0;  (c) rho A'(rho) = E_B sum_{j in B}(a(B)-a(B-j)): exact equality in all cases")
