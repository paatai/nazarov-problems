# Curated by Paata Ivanisvili
# Exact check of the section formula (1.1) of the fourth report for m = 4 (and m = 2), one orbit at a time.
# For fixed (eta, p) formula (1.1) says that the density of t = <u, g x>, x = diag(lambda), is proportional to
#    (ab(a+b))^{-(m-1)} int int W^{m/2-1} (p - k)_+^{m/2-1} dx dy ,   k = ((T+l(x-y))^2 - l^2 (x+y)^2)/(x+y)^2, T = t + 2 l u_2.
# With T = -l(x-y) + (x+y) R s, R^2 = p + l^2, s in [-1,1], all moments in t are polynomials in a, b, l, p.
# Expected (irreducible representation, invariants of degrees 2 and 3 only):
#    E t = 0, E t^2 = |u|^2|x|^2/d, E t^3 = c_m F(u)F(x), E t^4 = 3|u|^4|x|^4/(d(d+2)), F = sqrt6 tr x^3,
#    c_m = (d-1)/(d+2) * (m+2) / dim H_3(R^d);   E t^5 = c' |u|^2|x|^2 F(u)F(x) (constant not tested, only the form).
import sympy as sp
x,y,a,b,s=sp.symbols('x y a b s'); l,R=sp.symbols('l R')
def run(m):
    d=3*m+2; e=sp.Rational(m,2)-1; assert e==int(e); e=int(e)
    W=x*y*(a-x)*(a+y)*(b+x)*(b-y)
    u2=(b-a)/3; u1=u2+a; u3=u2-b
    U2=sp.expand(u1**2+u2**2+u3**2); FU=sp.sqrt(6)*sp.expand(u1**3+u2**3+u3**3)
    # x: lambda_2 = 2l/3 (l = 3 lambda_2/2), lambda_{1,3} = -lambda_2/2 +- rho, rho^2 = p + 9 lambda_2^2/4 = p + l^2 = R^2
    lam2=2*l/3; X=[-lam2/2+R,lam2,-lam2/2-R]
    X2=sp.expand(sum(v**2 for v in X)); FX=sp.sqrt(6)*sp.expand(sum(v**3 for v in X))
    out=[]
    for k in range(6):
        f=sp.expand((1-s**2)**e*(-2*l*u2-l*(x-y)+(x+y)*R*s)**k)
        fs=sp.integrate(f,(s,-1,1))
        g=sp.expand(sp.expand(W**e)*(x+y)*fs)       # dt = (x+y) R ds, (p-k) = R^2 (1-s^2): the powers of R alone are constants of the orbit
        I=sp.integrate(sp.integrate(g,(x,0,a)),(y,0,b))
        out.append(sp.factor(sp.expand(I)))
    M0=out[0]
    print('m =',m,': M0/(ab(a+b))^(m-1) =',sp.cancel(M0/(a*b*(a+b))**(m-1)))
    dimH3=sp.binomial(d+2,3)-d; cm=sp.Rational(d-1,d+2)*(m+2)/dimH3
    print('   E t =',sp.simplify(out[1]/M0),'| E t^2 - expected =',sp.simplify(out[2]/M0-U2*X2/d),'| E t^3 - expected =',sp.simplify(sp.expand(out[3]/M0-cm*FU*FX)),'(c =',cm,')',
          '| E t^4 - expected =',sp.simplify(out[4]/M0-3*U2**2*X2**2/(d*(d+2))),'| E t^5/(|u|^2|x|^2F(u)F(x)) =',sp.simplify(sp.cancel(sp.expand(out[5]/M0)/sp.expand(U2*X2*FU*FX))),flush=True)
run(2); run(4)
