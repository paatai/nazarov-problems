# Curated by Paata Ivanisvili
# Paper audit 1, N060 (paper/reflectionless-products, version 18, Section 25). Checks (numerical, not needed for the proofs):
#  (1) (-d^2/dt^2)^{alpha/2} of h=(t_-)^{alpha/2}: zero on t<0, and -a' t^{-alpha/2} on t>0 (Lemma 25.6(d),(e));
#  (2) the field of x_+^{beta/2} on the line, k(t)=sign(t)|t|^{-beta}, vanishes on t>0 and is c'(t_-)^{alpha/2} on t<0 (up to the
#      renormalizing constant): checks the constant-direction solution directly from the definition of the field;
#  (3) spectral gap of Lemma 25.11 by a Rayleigh-Ritz computation for functions of theta_1 and |theta_{d+1}| (d=2), eigenvalue d+1-alpha;
#  (4) Rayleigh quotient of the half-space profile w=(sqrt(x_d^2+y^2)-x_d)^{alpha/2} on S^d: must be Lambda_a, a=alpha/2.
import mpmath as mp, numpy as np
mp.mp.dps=20
for al in (1.2,1.5,1.8):
    al=mp.mpf(al); be=2-al
    h=lambda t: (-t)**(al/2) if t<0 else mp.mpf(0)
    def frac(t):
        g=lambda z:(2*h(t)-h(t+z)-h(t-z))*z**(-1-al)
        eps=mp.mpf('1e-6'); # near 0: second difference ~ -h''(t) z^2
        h2=(al/2)*(al/2-1)*(abs(t))**(al/2-2) if t<0 else 0
        near=-h2*eps**(2-al)/(2-al)
        return near+mp.quad(g,[eps,1e-4,1e-2,abs(t)/2,abs(t),2*abs(t),10,100,mp.inf])
    v1=frac(mp.mpf(-1)); p1=frac(mp.mpf(1)); p2=frac(mp.mpf(2))
    print('alpha',al,' (1): at t=-1:',mp.nstr(v1,6),' at 1:',mp.nstr(p1,8),' ratio f(2)/f(1)=',mp.nstr(p2/p1,8),' 2^{-alpha/2}=',mp.nstr(2**(-al/2),8))
    # (2) W(t)-W(1) for nu = tau_+^{be/2} dtau, W(t)=int [k(t-tau)-k(-tau)1_{tau>1}] dnu
    def dW(t,t0):
        f=lambda u: (mp.sign(t-u)*abs(t-u)**(-be)-mp.sign(t0-u)*abs(t0-u)**(-be))*u**(be/2)
        pts=sorted(set([mp.mpf(0)]+[x for x in (t,t0) if x>0]+[mp.mpf(5),mp.mpf(50),mp.mpf(5000)]))+[mp.inf]
        return mp.quad(f,pts)
    a=dW(mp.mpf(3),mp.mpf(1)); b1=dW(mp.mpf(-1),mp.mpf(1)); b2=dW(mp.mpf(-2),mp.mpf(1))
    print('    (2): W(3)-W(1)=',mp.nstr(a,5),' [W(-2)-W(1)]/[W(-1)-W(1)]=',mp.nstr(b2/b1,8),' 2^{alpha/2}=',mp.nstr(2**(al/2),8))
# (3),(4) on S^2 (d=2): coordinates theta=(x1,x2,y); use polynomials x1^i x2^j y^{2k}
from itertools import product
from scipy.linalg import eigh
def gauss(al,n=60,m=120):
    # y=cos-type variable: y in (0,1), weight y^{1-al}: Gauss-Jacobi on (0,1)
    from scipy.special import roots_jacobi
    z,w=roots_jacobi(n,0,1-al); y=(z+1)/2; w=w/2**(2-al)
    ph=2*np.pi*(np.arange(m)+.5)/m
    return y,2*w,ph,2*np.pi/m
for al in (1.2,1.5,1.8):
    y,w,ph,dp=gauss(al); Y,P=np.meshgrid(y,ph,indexing='ij'); r=np.sqrt(1-Y**2); X1=r*np.cos(P); X2=r*np.sin(P); W=(w[:,None]*dp)*np.ones_like(Y)
    B=[]; G=[]
    for i,j,k in product(range(5),range(5),range(3)):
        if i+j+2*k<=5:
            f=X1**i*X2**j*Y**(2*k)
            g=np.array([i*X1**max(i-1,0)*X2**j*Y**(2*k)*(i>0),j*X1**i*X2**max(j-1,0)*Y**(2*k)*(j>0),2*k*X1**i*X2**j*Y**max(2*k-1,0)*(k>0)])
            n=np.array([X1,X2,Y]); g=g-(g*n).sum(0)*n
            B.append(f);G.append(g)
    M=np.array([[np.sum(W*a*b) for a in B] for b in B]); S=np.array([[np.sum(W*(a*b).sum(0)) for a in G] for b in G])
    e,V=np.linalg.eigh(M); keep=e>1e-10; T=V[:,keep]/np.sqrt(e[keep]); ev=np.linalg.eigvalsh(T.T@S@T)
    print('alpha',al,'(3) lowest eigenvalues:',np.round(ev[:5],6),' d+1-alpha=',3-al)
    a=al/2; q=np.sqrt(X2**2+Y**2)-X2; ww=q**a
    gx2=a*q**(a-1)*(X2/np.sqrt(X2**2+Y**2)-1); gy=a*q**(a-1)*Y/np.sqrt(X2**2+Y**2)
    g=np.array([0*gx2,gx2,gy]); n=np.array([X1,X2,Y]); g=g-(g*n).sum(0)*n
    print('      (4) Rayleigh quotient of the half-space profile:',np.sum(W*(g**2).sum(0))/np.sum(W*ww**2),' Lambda_a=',a*(a+2-al))
