# Curated by Paata Ivanisvili
# Exponents (base R) of Part B for one admissible choice of the constants; all inequalities of B.1-B.8 are tested for all types i.
from mpmath import mp, mpf, sqrt, ceil
mp.dps=60
def test(delta,C9,d6,Jtypes=None):
    J=int(ceil(mpf(130)/delta)); M=3*C9+10
    # a full set of J^2+1 types makes delta_7 astronomically small; Jtypes lets us use fewer types for the numerical test
    I=Jtypes if Jtypes else 6
    x=[d6/mpf(M)**i for i in range(I+1)]          # s_i=R^{-x_i}
    d7=x[I]/2; d1=d7; d9=d1/60
    rs=x[I-1]                                       # r_* ~ R^{-x_{I-1}}
    e=M*d7/2; A0=ceil(9/sqrt(e)); kmax=8*(A0+1)
    ok=[]
    bp=-(2+4*delta); bm=-(2+5*delta); a=bm-2*rs; a2=a-mpf(1)/2; aa=mpf(-3)
    for i in range(1,I+1):
        S=x[i]; r0=x[i-1]; r1=(C9+2)*S; e0=bp-r1; bh=bp-(2*C9+5)*S; b1=bh-d1; tau=(M-C9-1)*S
        ok+= [r0>r1, bh-C9*S+S<e0, bh>bm, b1>=bm, e0>bm-0, bm-C9*S<e0, tau>2*d1, C9*S<=r0/2, r1>d7, r0>=S*(M-1)]
    ok+= [a>=-(2+6*delta), a2>=aa, a<bm, bm+0>a, 2*rs>rs, rs*(A0+1)<=1]
    ok+= [-d1+(10+10*delta)*d9<0, 6*d9<7*d9]
    ok+= [10*d9*(kmax+1)<=delta, 10*d9*(kmax+1)<=25*sqrt(d7)]
    ok+= [e*(A0**2-A0)>=61]
    # decay of negligible tuples: J points
    ok+= [J*delta>=130]
    # second objects: a''/a gain against 14 delta_9
    ok+= [mpf(1)/2-14*d9>mpf(1)/4]
    # comparison: 3+3d-5-10d < -2-6d
    ok+= [3+3*delta-5-10*delta < -2-6*delta, mpf(5)/2+5*delta>2+2*delta]
    # pigeonhole range: (1+d/2)(5+12d) <= 5+16d ; (1+d/2)(5/2+6d) <= 5/2+8d
    ok+= [(1+delta/2)*(5+12*delta)<=5+16*delta, (1+delta/2)*(mpf(5)/2+6*delta)<=mpf(5)/2+8*delta]
    total=-(2+6*delta)-(5+16*delta)-10*d9*(kmax+1)
    return all(ok), J, M, float(d7), int(A0), int(kmax), float(10*d9*(kmax+1)), float(total+7)/float(delta), [k for k,v in enumerate(ok) if not v]
for delta,C9,d6 in ((mpf(1)/100,50,mpf(10)**-6),(mpf(1)/200,1000,mpf(10)**-8),(mpf(1)/100,10**5,mpf(10)**-9)):
    print(test(delta,C9,d6))
