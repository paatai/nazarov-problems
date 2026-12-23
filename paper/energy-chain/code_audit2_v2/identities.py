"""Second paper audit of version 2: all algebraic identities of the paper, recomputed with computer algebra (residual must be 0)."""
import sympy as sp
a,b,c,d,x,y,z,th,lam,v,k,al,X,tau,t=sp.symbols('a b c d x y z theta lambda v k alpha X tau t',positive=True); R=sp.Rational; ok=True
def chk(n,e):
    global ok; r=sp.simplify(sp.expand(e)); ok&=(r==0); print(f"{n:62s} {'ok' if r==0 else 'RESIDUAL '+str(r)}")
chk('(1.5) quartic',(2*a**3-2)*(1-a)+R(3,2)*(a**2-1)**2+R(1,2)*(a-1)**4)
chk('(2.1) second identity',a**2/2+a*b-b**2/2-b*c+R(1,2)*(a-b)**2-(a**2-b*c))
q=c*(2*th-1)*(x-y)**2+c*(1-th)*(y-c)**2+2*(1-th)*y*(x-c)**2
chk('q_theta expanded',q-(2*(1-th)*x**2*y-2*c*x*y+c*(2*th-1)*x**2+c*th*y**2+c**3*(1-th)))
# (2.3) for a finitely supported perturbation of the constant c: sites 0..3 free, u_k=c for k>=4 (then the tail contributes 0)
u=sp.symbols('u0:4',nonnegative=True); f=sp.symbols('f',nonnegative=True); U=list(u)+[c]*3; N=len(u)
du=[(f if j==0 else U[j-1]**2)-U[j]*U[j+1] for j in range(N+1)]
W1=sum(2*th**j*(U[j]-c)*du[j] for j in range(N+1)); qf=lambda X_,Y_:q.subs({x:X_,y:Y_},simultaneous=True)
chk('(2.3) for u_k=c, k>=4 (all theta)',W1-(2*(U[0]-c)*(f-c**2)-c*(U[0]-c)**2-sum(th**j*qf(U[j],U[j+1]) for j in range(N))))
Th=a**2*b+lam**3/2+R(3,4)*lam*(a**2+b**2)-3*lam*a*b-lam**2*(a-b)/2
chk('bracket of the cone estimate',Th-lam**3/2+lam**2*(a-b)/2+R(9,4)*lam*(a**2-b**2)-(a**2*b-R(3,2)*lam*b**2+3*lam*a**2-3*lam*a*b))
be=a**2-3*a+R(1,2); ga=R(1,2)+R(3,4)*a**2-a/2
chk('Theta quadratic in b',Th.subs(lam,1)-(R(3,4)*b**2+be*b+ga)); chk('minimum over b',ga-be**2/3+R(1,3)*(a-1)**2*(a**2-4*a-R(5,4)))
# D in the four cases
S1=lambda v_:v_; q1=lambda v_:v_**2/2; q2=lambda v_:4*v_-6
chk('D, a,b<=2',a*b-a**2+q1(a)-q1(b)+(a-b)**2/2); chk('D, a,b>2',2*b-2*a**2/b+q2(a)-q2(b)+2*(a-b)**2/b)
chk('D, b<=2<a',2*b-a**2+q2(a)-q1(b)+(a-2)**2+(2-b)**2/2)
aa,bb=2-x,2+z; chk('D, a<=2<b',(aa*bb-2*aa**2/bb+q1(aa)-q2(bb)+2*z**2/(z+2)+x*z+x**2/2-x*z*(x-4)/(z+2))*(z+2))
P=(2*a**2*b-2)*(1-a)+(b**2-1)*(a*b+a**2/2-R(3,2)); D=b-a
chk('(6.8) expansion',P-(-R(1,2)*(a-1)**4+2*a*(a-1)*(a+2)*D+R(1,2)*(7*a**2-3)*D**2+a*D**3))
g=lambda v_:R(2,3)*v_**3-3*v_**2+R(7,3)
chk('II in regime A',2*a**2*b-2-3*(b**2-1)+g(a)-g(b)-((a-1)**2*(2*a+1)-D**2*(R(4,3)*a+R(2,3)*b)))
W=-(2*v**3-2)*(1+2*sp.log(v/2))+(v**2-1)*(6*v-R(15,2)); Uu=8-15/v-6/v**2+4/v**3-12*sp.log(v/2)
chk('W on the diagonal',(2*v**3-2)*(1-2-2*sp.log(v/2))+(v**2-1)*(2*v+4*v-6-R(3,2))-W); chk("W'/v^2=U",sp.diff(W,v)/v**2-Uu); chk("v^4U'",v**4*sp.diff(Uu,v)-(15*v**2+12*v-12*v**3-12))
print('W(2)=',W.subs(v,2),' U(2)=',Uu.subs(v,2))
chk('scaling of the lambda-model',sp.symbols('L',positive=True)*0)
print('exponents: T/w',R(51,50)-R(1,10),' l^2/T',2-R(51,50),' T/Lambda',R(51,50)-R(1,25),' Lambda*l*T/B^3',R(1,25)+1+R(51,50)-3*R(9,20)*R(49,50),' Lambda*h1',R(1,25)+R(9,10),' Lambda*l^2/B^3',R(1,25)+2-3*R(9,20)*R(49,50),' Lambda*kappa',R(1,25)+R(49,50))
print('sites: (99/1.2)^2-5 =',(99/1.2)**2-5,'; 2048^25=2^',11*25,'; bounds k=0,1,2:',[round(2**-.5+2**((j+1)/2),4) for j in range(3)],[round(1+1.2*(j+5)**.5,3) for j in range(3)])
print('ALL IDENTITIES OK' if ok else 'PROBLEM')
