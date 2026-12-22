# Curated by Paata Ivanisvili
# Exact check of the comparisons of powers of kappa in Sections 5-7 of main.tex (version 3, every exponent below 2/3).
# Exponents are (constant, coefficient of eps), 0 < eps <= 1/500. "L << R" needs exponent(L) - exponent(R) >= 0 at eps = 0 and > 0 at eps = 1/500.
from fractions import Fraction as F
q=lambda a,b=0:(F(a),F(b)); add=lambda *c:(sum(x[0] for x in c),sum(x[1] for x in c)); mul=lambda m,c:(F(m)*c[0],F(m)*c[1])
kap=q(1); b=q(F(1,3),10); Y=q(F(1,3),9); rho=q(F(1,5)); om=q(F(1,3),1); eps=q(0,1); one=q(0); R=q(F(-2,3),10); M=q(F(36,100)); H=add(kap,om)
S=add(mul(2,eps),b,rho,mul(2,kap)); G=add(q(F(1,10)),om,mul(-1,Y))
T=[('kappa << b^2',kap,mul(2,b)),('Y << rho',Y,rho),('rho Y << b',add(rho,Y),b),('b << rho',b,rho),('b << omega',b,om),('M << omega',M,om),
('E: k/Y',add(kap,mul(-1,Y)),om),('E: b^3/rho^3',add(mul(3,b),mul(-3,rho)),om),('E: k/rho',add(kap,mul(-1,rho)),om),('E: rho^2',mul(2,rho),om),('E: rho b',add(rho,b),om),
('k << omega Y',kap,add(om,Y)),
('G: k/Y^2',add(kap,mul(-2,Y)),G),('G: b^3/rho^4',add(mul(3,b),mul(-4,rho)),G),('G: k/rho^2',add(kap,mul(-2,rho)),G),('G: rho',rho,G),('G: b',b,G),
('H: k/b',add(kap,mul(-1,b)),om),('H: k^(3/5)',q(F(3,5)),om),('H: b omega/Y',add(b,om,mul(-1,Y)),om),('H: k/Y',add(kap,mul(-1,Y)),om),
('tail: omega << b/Y',om,add(b,mul(-1,Y))),('tail: b^3/Y^3 << b/Y',add(mul(3,b),mul(-3,Y)),add(b,mul(-1,Y))),
('P: k^-eps rho Y^3 (k om)^2/(k b) << S',add(mul(-1,eps),rho,mul(3,Y),mul(2,H),mul(-1,kap),mul(-1,b)),S),
('P: k^-eps om^2 rho b k Y << S',add(mul(-1,eps),mul(2,om),rho,b,kap,Y),S),('P: k^-eps om^2 rho b b^2 << S R(T)',add(mul(-1,eps),mul(2,om),rho,b,mul(2,b)),add(S,R)),
('P: feedback << k^(1/5)',add(rho,kap,mul(2,b),mul(-4,Y)),q(F(1,5))),('P: R^(1/2) << Y^(-7/2)',mul(F(1,2),R),mul(F(-7,2),Y)),
('kY << b^2',add(kap,Y),mul(2,b)),('k Y^2 << b^3',add(kap,mul(2,Y)),mul(3,b)),('Y << b/omega',Y,add(b,mul(-1,om)))]
e=F(1,500); bad=0
for n,L,Rr in T:
    d=(L[0]-Rr[0],L[1]-Rr[1]); v0,v1=d[0],d[0]+d[1]*e; ok=v0>=0 and v1>0; bad+=not ok
    print('ok ' if ok else 'BAD',n.ljust(40),'%s %+s eps'%d,' at 0: %.4f, at 1/500: %.4f'%(v0,v1))
print('failed:',bad)
# non-linear ones, on a fine grid of eps in (0,1/500]
for i in range(1,1001):
    e=F(i,500000)
    x1=F(2,3)+20*e-(F(2,3)-10*e)*(1+e)**2; assert x1>28*e                                  # x_1(t) in Lemma 6.2
    dA=-(F(1,3)+9*e)+(F(2,3)-10*e)*(1+e)*(1+e/4); assert dA<F(1,3)-18*e                    # (6.12)
    assert F(1,3)+10*e-(F(1,3)-18*e)==28*e
print('nonlinear comparisons ok')
# numbers in Section 5: (9/50)a T1 <= 0.19 log(b/kappa), and the exponents of the bootstrap
assert F(18,100)*(1+F(1,500))**2<F(19,100) and F(19,100)*F(2,3)<F(127,1000)
Ms=F(4,9); g=F(127,1000)
print('kappa^(1/2)/M_*: %.4f, b/M_*^(1/2): %.4f, M_*^(1/2): %.4f, b^(1/2): %.4f'%(F(1,2)-Ms,F(1,3)-Ms/2,(Ms-g)/2,F(1,6)))
print('final: 0.488-0.127 = %.3f >= 0.36; b exponent at eps=1/500: %.5f <= 0.3534'%(0.488-0.127,F(1,3)+F(10,500)))
