# Lemma 4: exact maximum of |Q'' cap W| over all windows W of length R, for one stage (toy M; own code).
import numpy as np
def stage(T,N,M):
    Om=(N-1)//2; Lam=np.ceil(4*N*(1+T*M)+4*Om+10)
    c=np.array([k-Om+(Lam+T*k)*m for m in list(range(-M,0))+list(range(1,M+1)) for k in range(N)]); c.sort()
    assert np.min(np.diff(c))>4 and np.min(np.abs(c))-2>=3*Om
    return c,Lam
def maxwin(c,R):                                   # the maximum is attained when the window starts or ends at an end of an interval
    l,r=c-2,c+2
    F=lambda x:(lambda i:4.*i+np.clip(x-l[np.minimum(i,len(l)-1)],0,4)*(i<len(l)))(np.searchsorted(r,x,'right'))
    s=np.concatenate([l,r,l-R,r-R]); return np.max(F(s+R)-F(s))
for T,N,M in [(16,33,60),(16,101,40),(40,81,60),(100,201,40)]:
    c,Lam=stage(T,N,M); Rs=np.unique(np.concatenate([np.geomspace(1,4*Lam*M,60),[T-1,T,2*T,N*T,Lam/4,Lam]]))
    q=[(maxwin(c,R),40*R/T+16) for R in Rs]
    print(f"T={T} N={N} M={M}: |Q''|={4*len(c)} (8NM={8*N*M}); max over R of |Q'' cap W|/(40R/T+16) = {max(a/b for a,b in q):.3f}; best constants needed: |Q'' cap W| <= {max((a-8)/R*T for (a,b),R in zip(q,Rs)):.2f} R/T + 8")
