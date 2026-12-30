# Curated by Paata Ivanisvili
# Lemma 6.1(a): |Q(r)-J(r)|_{l^2} against N^{-2}(r+r^3); recurrence 2Q_k' = beta_k Q_{k-1} - beta_{k+1} Q_{k+1} (with beta_{n+1}=0);
# the leading term predicted by Duhamel's formula is r^3/(24 N^2).
import numpy as np, math
from scipy.special import jv
def Q(n,r):
    N=n+.5; ct,st=np.cos(r/N),np.sin(r/N); out=[]
    for m in range(n+1):
        q=1.0
        for j in range(1,m+1): q*=st*math.sqrt((2*j-1)/(2*j))
        a,b=0.0,q
        for l in range(m+1,n+1):
            c=((2*l-1)*ct*b-math.sqrt((l-1)**2-m*m)*a)/math.sqrt(l*l-m*m); a,b=b,c
        out.append(b)
    return np.array(out)          # Q_0..Q_n, with Q_0^2 + 2 sum Q_k^2 = 1
def diff(n,r):
    q=Q(n,r); k=np.arange(0,n+80); j=jv(k,r); q=np.concatenate([q,np.zeros(len(k)-len(q))]); d=(q-j)**2
    return math.sqrt(d[0]+2*d[1:].sum()), abs(q[0]**2+2*(q[1:]**2).sum()-1)
for n in (40,100,200):
    N=n+.5; worst=0
    for r in np.concatenate([np.linspace(.05,3,12),np.linspace(4,3.1*N,40)]):
        d,e=diff(n,r); worst=max(worst,d*N*N/(r+r**3)); assert e<1e-9
    rs=[n**.4,n**.55,n**.66]
    print('n',n,'max N^2|Q-J|/(r+r^3) =',round(worst,4),'; 24 N^2|Q-J|/r^3 at r=n^.4,n^.55,n^.66:',[round(24*N*N*diff(n,r)[0]/r**3,3) for r in rs])
    r=0.6*n; h=1e-4; q=Q(n,r); dq=(Q(n,r+h)-Q(n,r-h))/(2*h); beta=lambda k:math.sqrt(max(0,1-(k-.5)**2/N**2))
    err=[abs(2*dq[k]-(beta(k)*q[k-1]-(beta(k+1)*q[k+1] if k<n else 0))) for k in range(1,n+1)]
    err0=abs(2*dq[0]-(beta(0)*(-q[1])-beta(1)*q[1]))
    print('   recurrence error',max(err),err0)
