# Curated by Paata Ivanisvili
# (KEY_3) as displayed fails for f = e_3 on {-1,1}^5: full enumeration with 40 digits, compared with the closed formula
from mpmath import mp, mpf, findroot
from itertools import product, combinations
mp.dps=40
n=5;d=3
pts=list(product((1,-1),repeat=n)); sets=[S for k in range(n+1) for S in combinations(range(n),k)]
def chi(S,x):
    r=1
    for i in S: r*=x[i]
    return r
f={x:sum(chi(S,x) for S in combinations(range(n),3)) for x in pts}
assert all(sum(f[x]*chi(S,x) for x in pts)==0 for S in sets if len(S)<d)
def run(p):
    q=mpf(p)/2; k=1-1/q; R={x:(1 if f[x]>0 else -1)*mpf(abs(f[x]))**q for x in pts}
    c=lambda g,S:sum(g[x]*chi(S,x) for x in pts)/mpf(2**n)
    a={x:abs(R[x]) for x in pts}
    low=sum(max(d-len(S),0)*c(R,S)**2 for S in sets); mid=sum(min(len(S),d)*c(a,S)**2 for S in sets); high=sum(max(len(S)-d,0)*c(R,S)**2 for S in sets)
    G=sum(sum(mpf(abs(f[x]))**(2*q)/2+mpf(abs(f[tuple(-x[i] if i==j else x[i] for i in range(n))]))**(2*q)/2-abs(mpf(f[x]+f[tuple(-x[i] if i==j else x[i] for i in range(n))])/2)**(2*q) for j in range(n)) for x in pts)/2**n
    nf=sum(mpf(abs(f[x]))**(2*q) for x in pts)/2**n
    return low/(k*k*mid),low/(k*mid),low/(k*mid+high),mpf(2)/7*((mpf(5)**q-5)/(k*(mpf(5)**q-1)))**2, G/(d*nf)
for p in ("2.1","2.5","2.7","2.8","3","4"):
    print("p =",p,[mp.nstr(z,10) for z in run(p)],"(kappa^2 form, kappa form, kappa form with high part, closed formula, STAR ratio/d)")
print("threshold p0 =",mp.nstr(2*findroot(lambda q:mpf(2)/7*((mpf(5)**q-5)/((1-1/q)*(mpf(5)**q-1)))**2-1,1.36),10))
