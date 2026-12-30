# Curated by Paata Ivanisvili
# Test of (4.7) + closed kernel: D_s from the series (J terms) against K0[G_X(a+3eta)+G_{-X}(a-3eta)] + sum_{j<=M} v_j e_j ; also max of |e_j| N^2/(K0*bracket)
import numpy as np
def tab(nmax,x):
    P=np.empty(nmax+1); P[0]=1; P[1]=x
    for m in range(1,nmax): P[m+1]=((2*m+1)*x*P[m]-m*P[m-1])/(m+1)
    return P
def tabv(nmax,x):
    P=np.empty((nmax+1,)+x.shape); P[0]=1; P[1]=x
    for m in range(1,nmax): P[m+1]=((2*m+1)*x*P[m]-m*P[m-1])/(m+1)
    return P
rng=np.random.default_rng(5)
K0=2/(np.pi*np.sqrt(3))
def G(X,z):
    s=np.sign(z); z=abs(z); return s*((1+X)*np.sin(z/2)-np.sqrt(2)*np.sqrt(max(X-np.cos(z),0.)))
J=30000; j=np.arange(1,J+1); n=3*j+1; M=300; jj=np.arange(1,M+1); N=jj+.5
def D_series(X,s,sig):
    PX=tab(J+1,X); v=PX[j-1]-PX[j+1]
    def w(x):
        P=tab(3*J+2,x); return (P[n-1]-P[n+1])/(2*n+1)
    return .5*np.sum(v*tab(J,s)[j]*(w(sig)-w(0.)))
def setup(X,a):
    PX=tab(M+1,X); return PX[jj-1]-PX[jj+1],tab(M,np.sin(a))[jj]
def Phih(X,a,e,v,pa):
    pe=tabv(3*M+1,np.sin(e)); r=np.empty_like(e)
    ej=np.sqrt(np.cos(a)*np.cos(e))[None,:]*pa[:,None]*pe[3*jj+1]-(K0/(2*N))[:,None]*(np.sin(np.outer(N,a+3*e))-((-1.)**jj)[:,None]*np.sin(np.outer(N,a-3*e)))
    g=np.array([G(X,a+3*x)+G(-X,a-3*x) for x in e])
    return K0*g+v @ ej
for t in range(14):
    Psi=rng.uniform(.05,3.09); a=rng.uniform(.01,1.45); ph=rng.uniform(.02,1.5); sg=rng.choice([-1,1]); X=np.cos(Psi)
    pts=sorted(p for p in [abs(Psi-a)/3,(Psi+a)/3,abs(np.pi-Psi-a)/3,(np.pi-Psi+a)/3,(2*np.pi-Psi+a)/3,(np.pi+Psi-a)/3,(2*np.pi-Psi-a)/3,(np.pi+Psi+a)/3,a/3] if 0<p<ph)
    # sigma=sg*sin(ph): D=-(1/2) int_0^sigma Phi = -sg/(2 sqrt cos a) int_0^ph Phih(eta=sg p) sqrt(cos p) dp
    v,pa=setup(X,a); br=[0]+pts+[ph]; I=0
    gx,gw=np.polynomial.legendre.leggauss(60)
    for lo,hi in zip(br[:-1],br[1:]):
        # substitution removing square-root endpoint singularities: p=lo+(hi-lo)*(3y^2-2y^3)
        y=(gx+1)/2; p=lo+(hi-lo)*(3*y**2-2*y**3); I+=np.sum(gw/2*(hi-lo)*6*y*(1-y)*Phih(X,a,sg*p,v,pa)*np.sqrt(np.cos(p)))
    print('Psi %.4f a %.4f sigma=%+.4f  series %.8f  kernel %.8f'%(Psi,a,sg*np.sin(ph),D_series(X,np.sin(a),sg*np.sin(ph)),-sg*I/(2*np.sqrt(np.cos(a)))))
# error bound of the text for e_j, j>=9, and own bound r_j+t_j for j>=1
aa=np.linspace(0,1.56,400)[:,None]; ee=np.linspace(0,1.56,401)[None,:]; w1=0;w2=0
TA=tabv(200,np.sin(aa)); TE=tabv(601,np.sin(ee))
for k in list(range(1,60))+[80,120,200]:
    Nn=k+.5
    e1=np.sqrt(np.cos(aa)*np.cos(ee))*TA[k]*TE[3*k+1]-K0/(2*Nn)*(np.sin(Nn*(aa+3*ee))-(-1.)**k*np.sin(Nn*(aa-3*ee)))
    own=K0/Nn*(.094/Nn**2+np.tan(aa)/(4*Nn)+.0105/Nn**2+np.tan(ee)/(12*Nn)); w2=max(w2,(np.abs(e1)/own).max())
    if k>=9:
        bd=K0/Nn**2*(np.tan(aa)/4+1.01/12*np.tan(ee)+.18*np.maximum(aa,3*ee)); r=np.abs(e1)[1:,1:]/bd[1:,1:]; w1=max(w1,r.max())
print('max |e_j|/bound(text, j>=9)',w1,'  max |e_j|/bound(own, j>=1)',w2)
