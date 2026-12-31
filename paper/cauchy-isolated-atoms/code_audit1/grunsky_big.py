# Curated by Paata Ivanisvili
# t = z+e/z+d/z^2 with e=0.2, d=0.41 (two points |z|,|w|>1 with equal values exist): Grunsky norm for larger N (exact rational Faber recursion)
from fractions import Fraction as Fr
import numpy as np
def G(e,d,N):
    K=2*N+3; f=[Fr(0)]*K; f[0]=Fr(1); f[2]=e; f[3]=d      # t = q^-1 * f(q)
    pw=[None]; cur=[Fr(1)]+[Fr(0)]*(K-1); M=np.zeros((N,N))
    for n in range(1,N+1):
        new=[Fr(0)]*K
        for i in range(K):
            if cur[i]!=0:
                for j,x in ((0,f[0]),(2,f[2]),(3,f[3])):
                    if i+j<K: new[i+j]+=cur[i]*x
        cur=new; pw.append(cur)
        dd=[Fr(0)]*(n+1); rem=[Fr(0)]*(n+1); rem[n]=Fr(1)
        for k in range(n,0,-1):
            dd[k]=rem[k]
            for i in range(1,k+1): rem[i]-=dd[k]*pw[k][k-i]
        for l in range(1,N+1): M[l-1,n-1]=float(sum(dd[k]*pw[k][k+l] for k in range(1,n+1)))*np.sqrt(l/n)
    return np.linalg.svd(M,compute_uv=False)[0]
for (e,d) in ((Fr(1,5),Fr(41,100)),(Fr(1,5),Fr(2,5)),(Fr(3,10),Fr(7,20))):
    print(float(e),float(d),[round(G(e,d,N),4) for N in (10,20,30,40)])
