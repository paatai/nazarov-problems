# Curated by Paata Ivanisvili
from mpmath import mp, digamma as psi, mpf
mp.dps=25
def f(s,d,k):
    s=mpf(s);k=mpf(k);sg=s+k/2
    return psi(mpf(3)/2+k/4)+psi(mpf(d+1)/2-k/4)-psi(sg/2)-psi((d-sg)/2)
# [R5]: f is increasing in kappa for the additional good pairs
for (n,d) in [(4,12),(8,12),(5,12),(7,12),(4,13),(9,13),(4,14),(10,14),(4,15),(11,15)]:
    v=[f(n,d,mpf(j)/10) for j in range(0,21)]
    print((n,d),'f(0)=%s'%mp.nstr(v[0],4),'increasing:',all(v[i+1]>v[i] for i in range(20)))
# Theorem T needs f(kappa)>0 only for kappa near 2: worst case s+1=d/2
for d in range(12,18): print(d, mp.nstr(psi(2)+psi(mpf(d)/2)-2*psi(mpf(d)/4),5))
# all d from 16 to 80: the good integer pairs are exactly n<=3 and n>=d-3
ok=True
for d in range(16,81):
    g=[n for n in range(2,d-1) if f(n,d,0)>0]
    ok = ok and g==[2,3,d-3,d-2]
print('d=16..80: good integers are exactly 2,3,d-3,d-2:',ok)
print('d<=11 all strictly good:',all(f(n,d,0)>0 for d in range(4,12) for n in range(2,d-1)))
