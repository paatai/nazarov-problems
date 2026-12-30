# Curated by Paata Ivanisvili
# Independent high-precision check of Lemma 1 (all c, and c=+-1) and of the stronger form with kappa instead of kappa^2 in front of (|a|^q-|b|^q)^2
from mpmath import mp, mpf, exp, log, cosh, sinh, sqrt
import random, sys
mp.dps=60
random.seed(5)
def slack(q,A,B,c,k2):
    # 4G_p - |h0(a)-h0(b)|^2 - k2 (A^q-B^q)^2 , normalised by max(A,B)^(2q)=1
    S=A*A+B*B+2*A*B*c
    r=mpf(4)**(1-q)*S**q if S>0 else mpf(0)
    return A**(2*q)+B**(2*q)+2*A**q*B**q*c-k2*(A**q-B**q)**2-r
qs=[mpf(1)+mpf(10)**(-e) for e in (30,20,12,8,5,3,2)]+[mpf(x)/8 for x in range(9,40)]+[mpf(x) for x in (5,7,10,20,50,100,1000,10**5)]
worst={}
for name in ("kappa^2","kappa"):
    w=(mpf(1),None)
    for q in qs:
        k=1-1/q; k2=k*k if name=="kappa^2" else k
        pts=[]
        for e in range(0,40): pts+= [exp(-mpf(2)**(-e)/1), exp(-mpf(2)**(-e)/q)]
        pts+=[mpf(10)**(-j) for j in range(1,30)]+[mpf(0),mpf(1)]+[exp(-mpf(j)/(10*q)) for j in range(1,200)]
        for B in pts:
            for c in (mpf(1),mpf(-1)):
                s=slack(q,mpf(1),B,c,k2)
                if s<w[0]: w=(s,(mp.nstr(q,12),mp.nstr(B,12),mp.nstr(c,5)))
        for _ in range(400):
            B=mpf(random.random())**random.choice([1,3,mpf(1)/5]); B=B**(1/q) if random.random()<.5 else B
            c=mpf(random.choice([random.uniform(-1,1),-1+10**random.uniform(-12,0),1-10**random.uniform(-12,0)]))
            s=slack(q,mpf(1),B,c,k2)
            if s<w[0]: w=(s,(mp.nstr(q,12),mp.nstr(B,12),mp.nstr(c,12)))
    print(name,"min of (rhs-lhs), normalised:",mp.nstr(w[0],8),"at (q,B/A,c) =",w[1])
# optimality of kappa: the largest k2 allowed at c=1, B->A is 1-1/q
for q in (mpf(3)/2,mpf(2),mpf(5)):
    for w in (mpf(1)/10,mpf(1)/1000):
        v=q*w; kmax=(cosh(v)**2-cosh(w)**(2*q))/sinh(v)**2
        print("q",mp.nstr(q,4),"w",mp.nstr(w,4),"largest admissible k2 at c=1:",mp.nstr(kmax,12)," kappa =",mp.nstr(1-1/q,8)," kappa^2 =",mp.nstr((1-1/q)**2,8))
