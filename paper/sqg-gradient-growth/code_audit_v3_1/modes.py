# Curated by Paata Ivanisvili
# Paper audit 3_1: Section 4.1 (frequencies, varsigma') and Section 5.3 (Jacobians (5.7), the two-mode estimate of Lemma 5.2).
# In the code (q1,n1,q3,n3,w1,w3) are the coefficients (alpha1,beta1,alpha3,beta3,gamma1,gamma3) of the paper.
import numpy as np, sympy as sp, itertools
from fractions import Fraction as F
# 1. symmetry class K on (R/(8pi/3)) x (R/4pi): brute force over all Fourier modes
low=[]
for j in range(0,9):
    for n in range(1,25):                      # y-modes sin(n y/2); x-modes cos(j a x), sin(j a x)
        r2=F(9*j*j,16)+F(n*n,4)
        # f(-x,2pi-y)=f(x,y):  sin(n(2pi-y)/2) = -(-1)^n sin(ny/2)
        if n%2==1: low.append((r2,'cos(%dax) sin(%dy/2)'%(j,n)))
        elif j>=1: low.append((r2,'sin(%dax) sin(%dy/2)'%(j,n)))
low.sort(key=lambda t:t[0]); print('lowest squared frequencies:',[(str(a),s) for a,s in low[:6]])
# 2. Jacobians, exact
x,y,a=sp.symbols('x y a',positive=True)
J=lambda p,q:sp.diff(p,x)*sp.diff(q,y)-sp.diff(p,y)*sp.diff(q,x)
e=sp.sin(a*x)*sp.sin(y); S=lambda k:sp.sin(k*y/2); N=lambda k:sp.cos(a*x)*S(k); C=lambda k:sp.cos(2*a*x)*S(k)
z1=J(e,S(1))-a/4*(N(1)+N(3)); z2=J(e,N(1))-a/8*(3*S(3)-S(1)-C(3)+3*C(1))
zz=[sp.lambdify((x,y,a),z,'numpy') for z in (z1,z2)]
rng=np.random.default_rng(3); X,Yv=rng.uniform(-9,9,(2,2000)); print('Jacobians: max error',[float(np.abs(f(X,Yv,0.75)).max()) for f in zz])
# 3. the exact linear system for (q1,n1) and the sharp constant in  d/dt sqrt(P) <= gamma*a*sqrt(P)  under D_+ <= nu P
lam=1.25; l=lambda r:1-lam/r
nu=-l(np.sqrt(13)/4); lN=l(np.sqrt(45)/4); l1=l(np.sqrt(40)/4); l3=l(np.sqrt(72)/4); print('L(S1),nu,L(S3),lN,l1,l3 =',l(.5),nu,l(1.5),lN,l1,l3)
def dP(v):                                     # a = 1; v=(q1,n1,q3,n3,w1,w3); derivative of P by the ODE of the paper
    q1,n1,q3,n3,w1,w3=v
    q1d=-(1/8)*(-nu*n1+lN*n3); n1d=-(1/8)*(q3+3*q1-l3*w3+3*l1*w1); return 6/nu*q1*q1d+2*n1*n1d
best=0
for _ in range(200000):
    v=rng.normal(size=6)*np.exp(rng.normal(size=6)); P=3/nu*v[0]**2+v[1]**2; D=v[2]**2/3+lN*v[3]**2+l1*v[4]**2+l3*v[5]**2
    v[2:]*=np.sqrt(nu*P/D); best=max(best,dP(v)/(2*P))
print('random sup of (sqrt P)\'/(a sqrt P) on D_+=nu P: %.5f;  bound of the paper %.5f < 0.179'%(best,np.sqrt(5.2964*0.3868)/8),' 3lN/nu=%.4f<2, 3+l3+9l1=%.5f<5.2964'%(3*lN/nu,3+l3+9*l1))
# check of the ODE itself: -<L th, J(e,chi)>/||chi||^2 by quadrature for a random th in the six modes
n=96; xs=np.arange(n)*(8*np.pi/3)/n; ys=np.arange(n)*(4*np.pi)/n; XX,YY=np.meshgrid(xs,ys,indexing='ij'); A=.75
fn={'S1':np.sin(YY/2),'N1':np.cos(A*XX)*np.sin(YY/2),'S3':np.sin(1.5*YY),'N3':np.cos(A*XX)*np.sin(1.5*YY),'C1':np.cos(2*A*XX)*np.sin(YY/2),'C3':np.cos(2*A*XX)*np.sin(1.5*YY)}
Lm=dict(S1=l(.5),N1=-nu,S3=l(1.5),N3=lN,C1=l1,C3=l3)
def jac(p,q):
    kx=np.fft.fftfreq(n,1/n)*A; ky=np.fft.fftfreq(n,1/n)/2
    d=lambda f,k,ax:np.fft.ifft(np.fft.fft(f,axis=ax)*(1j*(k[:,None] if ax==0 else k[None,:])),axis=ax).real
    return d(p,kx,0)*d(q,ky,1)-d(p,ky,1)*d(q,kx,0)
v=rng.normal(size=6); keys=['S1','N1','S3','N3','C1','C3']; Lth=sum(c*Lm[k]*fn[k] for c,k in zip(v,keys)); ee=np.sin(A*XX)*np.sin(YY)
rate=[-(Lth*jac(ee,fn[k])).mean()/(fn[k]**2).mean() for k in ('S1','N1')]
q1,n1,q3,n3,w1,w3=v; print('q1\',n1\' by quadrature',rate,' formula',[-(A/8)*(-nu*n1+lN*n3),-(A/8)*(q3+3*q1-l3*w3+3*l1*w1)])
# 4. varsigma'(y) = (2/pi) log cot(y/4)
yy=np.array([0.3,1.0,2.0,4.0,6.0]); k=np.arange(1,400001,2)
print("varsigma' series-formula:",[float(4/np.pi*np.sum(np.cos(k*t/2)/k*(1-k/k[-1]))-2/np.pi*np.log(1/np.tan(t/4))) for t in yy])
