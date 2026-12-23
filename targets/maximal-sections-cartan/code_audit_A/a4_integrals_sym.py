# Curated by Paata Ivanisvili
# (3.1) of the fourth report for symbolic a, b > 0
import sympy as sp
x,y,a,b=sp.symbols('x y a b',positive=True)
L=sp.Symbol('L') # log((a+y)/y)
def inner(num):
    # num: polynomial in x (coefficients polynomials in y,a,b); integral over x in [0,a] of num/(x+y)^2
    X=sp.Symbol('X',positive=True) # X=x+y
    p=sp.Poly(sp.expand(num.subs(x,X-y)),X)
    pol=0; lg=0
    for (k,),c in p.terms():
        e=k-2
        if e==-1: lg+=c
        else: pol+=c*((a+y)**(e+1)-y**(e+1))/(e+1)
    return sp.together(pol),sp.expand(lg)
W=x*y*(a-x)*(a+y)*(b+x)*(b-y)
def full(num):
    pol,lg=inner(num)
    lg=sp.Poly(sp.expand(lg),y)
    # antiderivative of lg w.r.t. y, vanishing at 0
    P=sum(c*y**(k+1)/(k+1) for (k,),c in lg.terms())
    # int lg*log((a+y)/y) = [P log((a+y)/y)]_0^b - int P*(1/(a+y)-1/y) dy
    rest=sp.cancel(sp.together(pol-P*(1/(a+y)-1/y)))
    q,r=sp.div(sp.Poly(sp.numer(rest),y),sp.Poly(sp.denom(rest),y))
    q=q.as_expr(); frac=sp.apart(sp.cancel(r.as_expr()/sp.denom(rest)),y)
    A=sp.integrate(sp.expand(q),(y,0,b))
    # frac = c/(a+y) (+ maybe d/y)
    c=sp.simplify(frac*(a+y)); 
    return sp.factor(sp.expand(A)),sp.factor(sp.simplify(P.subs(y,b))),sp.factor(c)
for name,num,target in (('W/(x+y)^2',W,a**3*b**3/12),('2(x-y)W/(x+y)^2',2*(x-y)*W,a**3*b**3*(a-b)/18),('4xyW/(x+y)^2',4*x*y*W,a**4*b**4/18)):
    A,Pb,c=full(num)
    print(name,'| polynomial part - target =',sp.factor(sp.expand(A-target)),'| coefficient of log((a+b)/b):',Pb,'| of log((a+b)/a):',c,flush=True)
print('int W - target =',sp.factor(sp.integrate(sp.integrate(sp.expand(W),(x,0,a)),(y,0,b))-a**3*b**3*(2*(a+b)**2+a*b)/144))
