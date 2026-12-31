# Curated by Paata Ivanisvili
# Proposition 7.6: the blow up of a small cycle walk (rational weights) is a sum of transpositions; same quotient I_p(f)/d
import numpy as np
from fractions import Fraction as F
from math import lcm
b=F(3,2); M=3; X=[1,2,3,-3,-2,-1]; pi={x:b**abs(x) for x in X}; w={}
def add(x,y,v): w[x,y]=w[y,x]=v
for x in range(1,M): add(x,x+1,b**(x+1)); add(-x,-x-1,b**(x+1))
add(1,-1,b/2); add(M,-M,b**(M+1)/2)
k=lcm(*[pi[x].denominator for x in X]); r={e:v/(pi[e[0]]*pi[e[1]]) for e,v in w.items()}; l=lcm(*[v.denominator for v in r.values()]); m={x:int(k*pi[x]) for x in X}
Y=[(x,i) for x in X for i in range(m[x])]; n=len(Y); N=np.zeros((n,n)); cnt=0
for i in range(n):
    for j in range(i+1,n):
        e=(Y[i][0],Y[j][0])
        if e in r:
            t=int(l*r[e]); cnt+=t; N[i,i]+=t/2; N[j,j]+=t/2; N[i,j]-=t/2; N[j,i]-=t/2
P=np.array([float(pi[x]) for x in X]); W=np.array([[float(w.get((x,y),0)) for y in X] for x in X]); NX=(np.diag(W.sum(1))-W)/P[:,None]
f=np.array([np.sign(x)*float(b)**(-abs(x)/2)*(np.sin(abs(x)*2*np.pi/4)+.3*np.sin(abs(x)*3*np.pi/4)) for x in X]); g=np.array([f[X.index(y[0])] for y in Y]); p=4
q=lambda N,f,P:(P*abs(f)**(p-2)*f*(N @ f)).sum()/(P*abs(f)**p).sum()
print('points',n,'transpositions',cnt,' quotients: %.10f %.10f'%(q(N,g,np.ones(n)),k*l/2*q(NX,f,P)),' lift error %.1e'%abs(N @ g-k*l/2*np.array([(NX @ f)[X.index(y[0])] for y in Y])).max())
