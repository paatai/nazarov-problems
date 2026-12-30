# Curated by Paata Ivanisvili
# Section 4.3 (i), Lemma 5.3, Lemma 1.5: the powers of r next to the conditioned saddle and for two close critical points (plane wave). Illustration, no proof uses it.
import numpy as np
from mpmath import mp, besselj, mpf, matrix, det, sqrt, inverse, diff
mp.dps=40; K=12
def modes(r):                                  # coefficients of (g, g_r, g_w/r, g_rr, (1/r)g_w)_r, g_ww/r^2+g_r/r) in a_k (cos) and b_k (sin) at omega=0
    J=[besselj(k,r) for k in range(K+2)]; D=[besselj(k,r,1) for k in range(K+2)]; D2=[besselj(k,r,2) for k in range(K+2)]; s=sqrt(mpf(2)); c={}
    A=[[s*J[k] for k in range(2,K)],[s*D[k] for k in range(2,K)],[s*D2[k] for k in range(2,K)],[s*(-k*k*J[k]/r**2+D[k]/r) for k in range(2,K)]]   # a-part: g, g_r, g_rr, tangential second derivative
    Bm=[[s*k*J[k]/r for k in range(2,K)],[s*(k*D[k]/r-k*J[k]/r**2) for k in range(2,K)]]                                                        # b-part: g_w/r, mixed derivative
    return matrix(A),matrix(Bm)
def cond(M,rows,vals,target):                    # conditional mean and std of target.x given M[rows] x = vals, x standard normal
    C=matrix([[M[i,j] for j in range(M.cols)] for i in rows]); G=inverse(C*C.T); t=matrix([target]); m=(t*C.T*G*matrix(vals))[0]; v=(t*t.T)[0]-(t*C.T*G*(t*C.T).T)[0]; return m,sqrt(abs(v))
print('   r      p(0)*r^5    std a2/r  std b2/r  std g_rr/r  std g_mixed/r  |  value -tau, tau=r^3: Q      mean a2/r   mean g_rr/r   ;  tau=r^2/10: Q*r^2')
for r in ('0.4','0.2','0.1','0.05','0.02'):
    r=mpf(r); A,B=modes(r); C=matrix([[A[i,j] for j in range(A.cols)] for i in (0,1)]); G=C*C.T; b0=matrix([[B[0,j] for j in range(B.cols)]]); vb=(b0*b0.T)[0]
    p=(2*mp.pi)**(-1.5)/sqrt(det(G)*vb); e2=[1]+[0]*(K-3); a2=cond(A,(0,1),[0,0],e2)[1]; b2=cond(B,(0,),[0],e2)[1]; h=cond(A,(0,1),[0,0],[A[2,j] for j in range(A.cols)])[1]; mx=cond(B,(0,),[0],[B[1,j] for j in range(B.cols)])[1]
    out=[]
    for tau in (r**3,r*r/10):
        v=[-tau*besselj(0,r),tau*besselj(1,r)]; Q=(matrix(v).T*inverse(G)*matrix(v))[0]; out.append((Q,cond(A,(0,1),v,e2)[0],cond(A,(0,1),v,[A[2,j] for j in range(A.cols)])[0]))
    print('%6.3f  %10.4f  %8.4f %8.4f %10.4f %10.4f   |  %10.2f %12.3f %12.3f  ; %10.3f'%(r,p*r**5,a2/r,b2/r,h/r,mx/r,out[0][0],out[0][1]/r,out[0][2]/r,out[1][0]*r*r))
# (c): two critical points x=(0,0), y=(r,0) of the plane wave: sqrt of the 6x6 determinant ~ r^5, and var of f(y)-f(x) given both gradients = 0 ~ r^6
c=lambda i,j,x,y: diff(lambda u,v: besselj(0,sqrt(u*u+v*v)),(x,y),(i,j))
print('   r    sqrt(det)/r^5    std(f(y)-f(x) | gradients 0)/r^3')
import sympy as sp
X,Y=sp.symbols('X Y'); ser=sum((-1)**m*((X**2+Y**2)/4)**m/sp.factorial(m)**2 for m in range(0,12)); D={(i,j):sp.lambdify((X,Y),sp.diff(ser,X,i,Y,j) if i+j else ser,'mpmath') for i in range(3) for j in range(3)}
def cov(a,xa,b,xb): s=(-1)**(b[0]+b[1]); return s*D[(a[0]+b[0],a[1]+b[1])](xa-xb,mpf(0))       # E d^a f(xa) d^b f(xb) = (-1)^|b| d^{a+b} J0(xa-xb)
for r in ('0.4','0.2','0.1','0.05'):
    r=mpf(r); L=[((0,0),0),((1,0),0),((0,1),0),((0,0),r),((1,0),r),((0,1),r)]; M=matrix([[cov(a,xa,b,xb) for b,xb in L] for a,xa in L]); T=matrix([[-1,0,0,1,0,0],[0,1,0,0,0,0],[0,0,1,0,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]]); S=T*M*T.T; g=S[1:5,1:5]; w=S[0,1:5]; v=S[0,0]-(w*inverse(g)*w.T)[0]; print('%6.3f %12.6f %16.6f'%(r,sqrt(det(M))/r**5,sqrt(v)/r**3))
