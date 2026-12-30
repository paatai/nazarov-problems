# Curated by Paata Ivanisvili
# Hostile audit of Theorem S3, Section 2: interval arithmetic (mpmath.iv, 40 digits) and exact rationals. Own program.
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf
iv.dps=40; mp.dps=40
q=lambda x: iv.mpf(x.numerator)/iv.mpf(x.denominator)
def zeta(a,LM=140):                         # (2.6) with a rigorous tail of the series
    A=q(a); u=1+A; t=A/u; s=iv.mpf(0)
    for l in range(2,LM): s+=iv.mpf(l+1)*A**(l-2)*u**(iv.mpf(1)/4-l)/(iv.mpf(l)-iv.mpf(1)/4)
    # tail: (l+1)/(l-1/4) <= 2, a^{l-2}u^{1/4-l} = a^{-2} u^{1/4} t^l, t <= 1/2
    tail=2*A**(-2)*u**(iv.mpf(1)/4)*t**LM/(1-t); s+=iv.mpf([0,tail.b])
    return iv.mpf(9)/32*(s+4*(u+2+3/u)*(u**(iv.mpf(1)/4)-1)-iv.mpf(4)/9*(1/u+1/u**2+1/u**3)*(u**(iv.mpf(9)/4)-1))
print("table of zeta(a) (upper ends) and the comparison zeta(a_{i+1}) <= 0.6+0.9 a_i^2")
ok=True
for i in range(1,11):
    z=zeta(Fr(i,10)); r=Fr(6,10)+Fr(9,10)*Fr(i-1,10)**2; good=bool(z.b<q(r).a); ok&=good
    print(i/10, mp.nstr(mpf(z.b),8), float(r), good)
W=zeta(Fr(1)); print("W in",mp.nstr(mpf(W.a),15),mp.nstr(mpf(W.b),15),"1 < W < 1.02:",bool(W.a>1 and W.b<1.02),"| all rows:",ok)
# exact rationals: Steps 5-7
m=Fr(1,4); mm=m*(m+2)
c1=8*(1-m)**2-mm+(4-m)*(2-m)*1-Fr(37,16)*mm*(2-m)-Fr(11,2)*mm; c2=4-1-(Fr(11,2)-Fr(111,16)); print("c1 (W=1) =",c1,float(c1)," c2 =",c2," coefficient of I3 =",-4+4+22)
def A(n):
    n1=Fr(1,4)-n; return Fr(12,10)+Fr(3,2)*n+Fr(37,16)*n1*(2+n)+Fr(102,100)*(Fr(5,8)-n)+Fr(53,32)*n1**2
def Ein(n0):                                # lower bound 4 (n0 r0^-3 -1)^2/log(1/r0), r0^2 = 3 n0/(2+n0)
    r2=q(3*n0/(2+n0)); return 4*(q(n0)*r2**(-iv.mpf(3)/2)-1)**2/(-iv.log(r2)/2)
print("n in [0.2,0.25]: 2.25 >",float(A(Fr(1,5))),Fr(9,4)>A(Fr(1,5)),"margin",float(Fr(9,4)-A(Fr(1,5))))
for lo,n0 in ((Fr(3,20),Fr(1,5)),(Fr(1,10),Fr(3,20)),(Fr(0),Fr(1,10))):
    e=Ein(n0); print("n in [%s,%s]: E_in >="%(float(lo),float(n0)),mp.nstr(mpf(e.a),8)," E+3/2-A(lo) >=",mp.nstr(mpf((e+q(Fr(3,2)-A(lo))).a),6))
dA=lambda n: Fr(3,2)+Fr(37,16)*(-Fr(7,4)-2*n)-Fr(102,100)-Fr(53,16)*(Fr(1,4)-n)
print("A' at 0 and 1/4:",float(dA(Fr(0))),float(dA(Fr(1,4))),"(A' is affine in n)")
print("energy of q for n0=1/4:",(Fr(81,128)*2-Fr(27,128)*8+Fr(3,128)*26),"= 3/16")
