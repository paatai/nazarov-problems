# Curated by Paata Ivanisvili
# Growth of a perturbation of size eps of pi_1(d) in the recursion (2.4)-(2.6) (law of the number of available neighbours, maximum norm).
#   usage: python3 amplification.py d thresholds_file
import sys
from math import comb
from mpmath import mp,mpf
mp.dps=400
d=int(sys.argv[1]); T=[int(x) for l in open(sys.argv[2]) if l[0]!='#' for x in l.split()][1:]
def run(eps):
    p=[mpf(0)]*(d+1); p[d]=mpf(1); out=[]
    for n,c in enumerate(T):
        q=[mpf(min(1000,max(0,c-1000*i)))/1000 for i in range(d+1)]
        if n==0: q[d]+=eps
        S=sum(p); l=[z/S for z in p]; R=range(1,d+1)
        a=sum(l[i]*q[i] for i in R); g=sum(l[i]*q[i]*(1-a)**(i-1) for i in R); s=sum(l[i]*(1-q[i])*(1-g)**(i-1) for i in R); e=1-g-s
        p=[mpf(0)]+[sum(p[i]*(1-q[i])*comb(i-1,k-1)*s**(k-1)*e**(i-k) for i in range(k,d+1)) for k in R]
        S=sum(p); out.append([z/S for z in p])
    return out
e=mpf(10)**(-250); A,B=run(mpf(0)),run(e)
print('d=%d: log10 of (change)/eps after 5, 10, 20, 40, 60, 80, 100 rounds:'%d,[round(float(mp.log10(max(abs(x-y) for x,y in zip(A[n-1],B[n-1]))/e)),1) for n in (5,10,20,40,60,80,100)])
