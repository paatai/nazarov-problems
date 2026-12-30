# Curated by Paata Ivanisvili
# N203 paper audit 2: Theorem 1.2 for small n by brute force: min over pairs x != y of max over I of |E_x T_I - E_y T_I|, compared with p^{-1} (log n) X^{1.55}
import numpy as np, math, sys
def table(n,q):
    # V[w] = vector of E_w T_I for all I (bit masks over the places 1..n), for all words of length m; recursion on the first letter
    p=1-q; S=1<<n; I=np.arange(S); V=np.zeros((1,S)); V[0,0]=1.0                     # empty word: only I=empty gives 1
    first=(I&1)==1; sh=I>>1
    for m in range(1,n+1):
        W=np.empty((2*V.shape[0],S)); T=V[:,sh]                                     # letter retained: place 1 is taken, the other places shift
        for a in (0,1): W[a*V.shape[0]:(a+1)*V.shape[0]]=q*V+p*np.where(first[None],a*T,T)
        V=W
    return V[:,1:]
def gap(V,mask):
    A=V[:,mask]; best=9.; arg=None
    for i in range(A.shape[0]-1):
        d=np.abs(A[i+1:]-A[i]).max(1); j=int(d.argmin())
        if d[j]<best: best=d[j]; arg=(i,i+1+j)
    return best,arg
print("q, n: gap over all I | over |I|<=1,2,3 ; log(1/gap) ; quotient by p^{-1}(log n)X^{1.55} ; worst pair (first letter = highest bit)")
for q in (.02,.1,.3,.5,.7,.9):
    for n in range(2,11):
        V=table(n,q); size=np.array([bin(i).count('1') for i in range(1,1<<n)]); g,arg=gap(V,size>=1); gs=[gap(V,size<=k)[0] for k in (1,2,3)] if n<=8 else []
        X=1+math.log(n)/(1+math.log(1/q)); b=math.log(n)*X**1.55/(1-q); w=[format(a,'0%db'%n) for a in arg]
        print("q=%.2f n=%2d gap %.3e |"%(q,n,g)," ".join("%.2e"%t for t in gs),"; %.2f ; %.3f ; %s %s"%(-math.log(g),-math.log(g)/b,w[0],w[1]),flush=True)
