# Curated by Paata Ivanisvili
# Own exact and numerical checks of Section 3 of constant-maximal-sections-su4: (3.6)-(3.8), Lemma 3.9, concavity, invariance.
import sympy as sp, numpy as np
X,Y,Z,p=sp.symbols('X Y Z p',positive=True)
Ups=lambda a,b:(a**2-b**2)*(a**3-b**3)*b**2                         # for a>b>=0
Pi=(X**2-Y**2)*(X**2-Z**2)*(Y**2-Z**2); g=(Ups(X,Y)+Ups(Y,Z)-Ups(X,Z))/Pi
Q=Y**4+Y**3*Z+Y**2*Z**2+Y*Z**3+Z**4
print('(3.6):',sp.simplify(X-g-Y**2*Z**2/((X+Y)*(X**2-Z**2))-Q/((Y+Z)*(X**2-Z**2))))
Q1=((3*Y+Z)**4+(Y+3*Z)**4)/144+(Y+Z)**4/24+sp.Rational(2,9)*(Y**4+Z**4)
print('Q1:',sp.expand(Q-Q1-(Y**4+Z**4)/6))
S=((Y+Z)**4+(Y-Z)**4)/(12*(X+Y)*(X-Z)*(X+Z))+(Y**4+Z**4)/(6*(X+Y)*(X+Z)*(Y+Z))+Q1/((Y+Z)*(X-Z)*(X+Z)); print('(3.8):',sp.simplify(X-g-S))
b=(1-2*p**2)**2*(572*p**2*(1-p**2)-32); r=1/sp.sqrt(2)
A=sp.integrate(sp.expand(p**2*(1-p**2)*b),(p,0,r)); B=sp.integrate(sp.expand((1-p**2)**2*b),(p,r,1)); print('J parts:',sp.nsimplify(sp.simplify(A)),sp.simplify(B),' J =',sp.simplify(A-B),float(A-B))
# numerical: g on t with the definition (absolute values), W-invariance, C^1, concavity on the chamber, tangent inequality, mean value over S(E)
U=lambda a,b:abs(a*a-b*b)*(abs(a)**3-abs(b)**3)*np.minimum(a*a,b*b)
def G(v): a,b,c=v; return (U(a,b)+U(b,c)+U(c,a))/((a*a-b*b)*(a*a-c*c)*(b*b-c*c))
def grad(v,h=1e-6): return np.array([(G(v+h*e)-G(v-h*e))/(2*h) for e in np.eye(3)])
rng=np.random.default_rng(0)
def cham(n):
    v=rng.normal(size=(n,3)); w=np.sort(np.abs(v),axis=1)[:,::-1]; w[:,2]*=np.sign(rng.normal(size=n)); return w
P=cham(4000); worst=-9; eq=9
for i in range(0,4000,2):
    x,n=P[i],P[i+1]; d=G(n)-n @ grad(x); worst=max(worst,d/np.linalg.norm(n)); c=n @ x/np.linalg.norm(n)/np.linalg.norm(x); eq=min(eq,-d/np.linalg.norm(n)/(1-c)**1 if c<1-1e-6 else 9)
print('largest value of (g(nu)-<nu,grad g(x)>)/|nu|: %.2e (must be <= 0); smallest quotient with 1-cos: %.4f'%(worst,eq))
v=rng.normal(size=(400000,15))
def herm(v):
    n=len(v); M=np.zeros((n,4,4),complex); k=0
    for i in range(4):
        for j in range(i+1,4): M[:,i,j]=(v[:,k]+1j*v[:,k+1])/np.sqrt(2); M[:,j,i]=M[:,i,j].conj(); k+=2
    D=np.array([[1,-1,0,0],[1,1,-2,0],[1,1,1,-3]])/np.sqrt([[2],[6],[12]]); dd=v[:,12:15] @ D
    for i in range(4): M[:,i,i]=dd[:,i]
    return M
M=herm(v/np.linalg.norm(v,axis=1)[:,None]); e=np.linalg.eigvalsh(M)[:,::-1]; XX=e[:,0]+e[:,1]; YY=e[:,0]+e[:,2]; ZZ=e[:,0]+e[:,3]
gg=G(np.array([XX,YY,ZZ])); print('mean of g over S(E), Monte Carlo: %.5f +- %.5f; |e|^2 mean %.4f'%(gg.mean(),gg.std()/len(gg)**.5,(e**2).sum(1).mean()))
from scipy.integrate import dblquad
num=dblquad(lambda t,z:(lambda a,b,c:(a*a-b*b)*(a*a-c*c)*(b*b-c*c)*(U(a,b)+U(b,c)+U(c,a))*np.cos(z))(np.cos(z)*np.cos(t),np.cos(z)*np.sin(t),np.sin(z)),-np.pi/2,np.pi/2,0,2*np.pi,epsabs=1e-9)[0]
den=dblquad(lambda t,z:(lambda a,b,c:((a*a-b*b)*(a*a-c*c)*(b*b-c*c))**2*np.cos(z))(np.cos(z)*np.cos(t),np.cos(z)*np.sin(t),np.sin(z)),-np.pi/2,np.pi/2,0,2*np.pi,epsabs=1e-9)[0]
I10=float(sp.integrate(sp.cos(p)**10,(p,-sp.pi/2,sp.pi/2))); print('mean of g by quadrature: %.5f; int Pi*U*: %.6f, paper 3*I10*J/84 = %.6f'%(num/den,num,3*I10*float(A-B)/84))
