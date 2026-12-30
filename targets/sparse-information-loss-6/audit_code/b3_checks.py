# Curated by Paata Ivanisvili
# Independent checks for B3: (1) exponents of Theorem 5 in exact arithmetic; (2) the selection in Lemma 20, Step 3, on random chains.
from fractions import Fraction as F
from itertools import combinations
import random
random.seed(7)
half=F(1,2)
def rand_x(M,mode):
    while True:
        if mode==0: a=[random.randint(1,60) for _ in range(M)]
        elif mode==1: a=[random.randint(1,8)**3 for _ in range(M)]
        else: a=[random.randint(20,30) for _ in range(M)]
        s=sum(a); x=[F(t,s) for t in a]
        if max(x)<1: return sorted(x,reverse=True)
def kap(m,k,S): return m-k+k*max(F(2),1/S)
for trial in range(20000):
    m=random.randint(2,9); M=m+1; x=rand_x(M,trial%3)
    S=[None]+[sum(x[:k]) for k in range(1,m+1)]
    K=[None]+[kap(m,k,S[k]) for k in range(1,m+1)]
    assert K[m]==2*m and K[1]==m-1+max(F(2),1/x[0])
    n=min(K[1:m]+[F(2*m-1)])
    if m>=3: assert n==min(K[1:m])
    if x[0]>=half: assert n==m+1
    if m==2 and x[0]<half: assert n==3 and K[1]<=4
    if M<=7:
        for r in range(1,m+1):
            for L in combinations(range(M),r):
                SL=sum(x[i] for i in L); BL=r-SL; I=M-r
                if I>=2:
                    if SL>=half: assert I+2*r-1==kap(m,r,SL)>=n
                    else: assert I+BL/SL==kap(m,r,SL)>=n and I+2*BL>=m+r
                else:
                    i=[j for j in range(M) if j not in L][0]
                    if x[i]<=half: assert 2*m-1>=n and SL>=half
                    else: assert 2*BL>=2*m-1
print("exponents of Theorem 5: ok")
# (2) logic of the selection in Lemma 20, Step 3, on random chains of c-values:
# if c(R)>=2h^3 c(R^Y) and c(R^Y)>=h^-3 max of all earlier values, a selected cube lies strictly after R^Y and not after R.
def selected(c):
    sel=[0]
    for v in range(1,len(c)):
        if c[v]>=2*c[sel[-1]]: sel.append(v)
    return sel
hits=0; tests=0
for trial in range(200000):
    n=random.randint(4,40); h=random.choice([2,3,5])
    lc=[0.0]
    for _ in range(n): lc.append(lc[-1]+random.choice([random.uniform(-2,2),random.uniform(-9,9),0]))
    c=[2.0**t for t in lc]
    Y=random.randint(1,n-1); r=random.randint(Y,n); a=r-Y
    if c[r]>=2*h**3*c[a] and c[a]>=max(c[:a+1])/h**3:
        tests+=1
        sel=selected(c)
        assert any(a<v<=r for v in sel)
        for u,v in zip(sel,sel[1:]): assert c[v]>=2*c[u]
print("selection logic: admissible random chains tested:",tests)
