# Curated by Paata Ivanisvili
# Own check of Section 7 (1): the family g(X,Y,0) = X - gamma Y^3/X^2.
import sympy as sp, numpy as np
from scipy.integrate import dblquad
X,Y,Z,c=sp.symbols('X Y Z gamma',positive=True)
Ups=lambda a,b:b**2*(a**2-b**2)*(a**3-c*b**3)
Pi=(X**2-Y**2)*(X**2-Z**2)*(Y**2-Z**2); g=(Ups(X,Y)+Ups(Y,Z)-Ups(X,Z))/Pi
Q=Y**4+Y**3*Z+Y**2*Z**2+Y*Z**3+Z**4
print('(3.6) with gamma*Q:',sp.simplify(X-g-Y**2*Z**2/((X+Y)*(X**2-Z**2))-c*Q/((Y+Z)*(X**2-Z**2))))
q=sp.Poly(sp.expand(c*Q-(Y**4+Z**4)/6),Y,Z); a=[q.coeff_monomial(Y**(4-i)*Z**i)/sp.binomial(4,i) for i in range(5)]
H=sp.Matrix(3,3,lambda i,j:a[i+j]); print('moment matrix: det =',sp.factor(H.det()),'; 2x2 minors',[sp.factor(H.extract(s,s).det()) for s in ([0,1],[0,2],[1,2])])
def mean(gam):
    U=lambda a,b:np.sign(abs(a)-abs(b))*abs(a*a-b*b)*min(abs(a),abs(b))**2*(max(abs(a),abs(b))**3-gam*min(abs(a),abs(b))**3)
    def f(t,z,k):
        a,b,d=np.cos(z)*np.cos(t),np.cos(z)*np.sin(t),np.sin(z); P=(a*a-b*b)*(a*a-d*d)*(b*b-d*d)
        return np.cos(z)*P*((U(a,b)+U(b,d)+U(d,a)) if k else P)
    I=lambda k:dblquad(f,0,np.pi/2,0,2*np.pi,args=(k,),epsabs=1e-9)[0]
    return I(1)/I(0)
m0,m1,m4=mean(0),mean(1),mean(4); print('mean value for gamma = 0, 1, 4: %.5f %.5f %.5f; linear: %.1e; zero at gamma = %.4f'%(m0,m1,m4,m0+4*(m1-m0)-m4,m0/(m0-m1)))
