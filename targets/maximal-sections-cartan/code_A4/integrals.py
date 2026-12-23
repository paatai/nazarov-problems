# Curated by Paata Ivanisvili
# The integrals (3.1) of constructor_A4.md by computer algebra (m = 4): I3 = int_0^a int_0^b W/(x+y)^2, I2 = int int 2(x-y) W/(x+y)^2, I1 = int int 4xy W/(x+y)^2, I0 = int int W ; W = x y (a-x)(a+y)(b+x)(b-y)
import sympy as sp
x,y,a,b,r=sp.symbols('x y a b r',positive=True)
W=sp.expand(x*y*(a-x)*(a+y)*(b+x)*(b-y))
def II(num):                                  # integrate num/(x+y)^2 over rectangle, by polynomial division in x
    q,rem=sp.div(sp.Poly(sp.expand(num),x),sp.Poly((x+y)**2,x)); c1,c0=rem.coeff_monomial(x),rem.coeff_monomial(1)
    # c1 x + c0 = c1 (x+y) + (c0-c1 y)
    F=sp.integrate(q.as_expr(),(x,0,a))+c1*(sp.log(a+y)-sp.log(y))+(c0-c1*y)*(1/y-1/(a+y))
    return sp.simplify(sp.expand(sp.integrate(sp.expand(F),(y,0,b))))
I3=sp.factor(II(W)); print('I3 =',I3)
I2=sp.factor(II(2*(x-y)*W)); print('I2 =',I2)
I1=sp.factor(II(4*x*y*W)); print('I1 =',I1)
I0=sp.factor(sp.integrate(sp.integrate(W,(x,0,a)),(y,0,b))); print('I0 =',I0)
e=sp.symbols('e'); sub={a:(sp.cos(e)-sp.sqrt(3)*sp.sin(e))/sp.sqrt(2),b:(sp.cos(e)+sp.sqrt(3)*sp.sin(e))/sp.sqrt(2)}
for n,I in (('I3',I3),('I2',I2),('I1',I1),('I0',I0)):
    print(n,'/cos^3(3e) series',sp.series(sp.simplify(I.subs(sub))/sp.cos(3*e)**3,e,0,5))
