# Curated by Paata Ivanisvili
# Test 8: a solution without symmetry. 1/c = 1/a-1/b+1/d makes C(nu)(0) = 0; two levels. The criterion must hold with p = p' = 0.
from test7 import data, solve2
for (a,b,d) in ((1.,2.,3.),(1.,1.5,6.),(1.,1.2,10.)):
    c=1/(1/a-1/b+1/d); h,m1,mr,ml,A,c0=data(a,b,c,d)
    if h<=0: # exchange the two intervals: scale so that the lower level is on the right
        a,b,c,d=1.,d/c,a/c,b/c; h,m1,mr,ml,A,c0=data(a,b,c,d)
    p,pp=solve2(h,m1,mr,ml,nmid=20,ratio=0.6,hmin=1e-7); q,qq=solve2(h,m1,mr,ml,'N','N',nmid=20,ratio=0.6,hmin=1e-7)
    print("a,b,c,d=%.4f %.4f %.4f %.4f level h=%.4f m1=%.4f direct c=%.1e  comb: p=%.1e p'=%.1e;  free holes: |p+p'|=%.5f, p-p'=%.5f, criterion %s"%(a,b,c,d,h,m1,c0,p.real,pp.real,abs(q+qq),(q-qq).real,abs(q+qq)<=(q-qq).real))
