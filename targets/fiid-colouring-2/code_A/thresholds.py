# Curated by Paata Ivanisvili
# Choice of the thresholds c_n (in thousandths). In every round the available vertices with the smallest numbers of available
# neighbours are activated, such that a proportion of about 1/J of the available neighbours of an available vertex is
# activated. The choice is only a heuristic; nothing in the proof depends on how the thresholds were found.
import sys
from math import comb
d,J=int(sys.argv[1]),int(sys.argv[2])
alpha=1.0/J
p=[0.0]*(d+1); p[d]=1.0
out=[]
for n in range(1,J+1):
    rem=alpha; c=None
    for i in range(1,d+1):
        if p[i]<=rem: rem-=p[i]
        else:
            c=1000*i+max(1,round(1000*rem/p[i])); break
    if c is None: c=1000*(d+1)
    out.append(c)
    pi=[min(1000,max(0,c-1000*i))/1000 for i in range(d+1)]
    al=sum(p[i]*pi[i] for i in range(1,d+1))
    ga=sum(p[i]*pi[i]*(1-al)**(i-1) for i in range(1,d+1))
    a=sum(p[i]*(1-pi[i])*(1-ga)**(i-1) for i in range(1,d+1))
    e=1-ga-a
    p=[0.0]+[sum(p[i]*(1-pi[i])*comb(i-1,k-1)*a**(k-1)*e**(i-k) for i in range(k,d+1))/a for k in range(1,d+1)]
print("# Curated by Paata Ivanisvili"); print(J); print(*out)
