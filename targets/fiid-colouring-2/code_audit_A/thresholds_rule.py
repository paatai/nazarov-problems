# Curated by Paata Ivanisvili
"""Audit A: thresholds of the type used in the text: in every round about a fraction 1/J of the available neighbours is activated, those with the fewest available
neighbours first; c_n is rounded to 3 decimals.  Reproduces thresholds_7.txt and thresholds_10.txt.  Floating point, used only for the controls (8,3), (11,4).  Usage: thresholds_rule.py d J"""
import sys
from math import comb
d,J=int(sys.argv[1]),int(sys.argv[2]); p=[0.0]*(d+1); p[d]=1.0; out=[]
for n in range(J):
    s=sum(p); l=[x/s for x in p]; rem=1.0/J; i=1
    while i<d and l[i]<=rem: rem-=l[i]; i+=1
    c=1000*i+max(1,round(1000*rem/l[i])); out.append(c); pi=[min(1000,max(0,c-1000*k))/1000 for k in range(d+1)]; R=range(1,d+1)
    a=sum(l[k]*pi[k] for k in R); g=sum(l[k]*pi[k]*(1-a)**(k-1) for k in R); sg=sum(l[k]*(1-pi[k])*(1-g)**(k-1) for k in R); e=1-g-sg
    p=[0.0]+[sum(p[i]*(1-pi[i])*comb(i-1,k-1)*sg**(k-1)*e**(i-k) for i in range(k,d+1)) for k in R]
print(*out)
