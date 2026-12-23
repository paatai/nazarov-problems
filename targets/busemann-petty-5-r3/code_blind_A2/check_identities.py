# Curated by Paata Ivanisvili
# (1) the two pointwise divergence identities behind Theorem E, checked symbolically;  (2) the two integral identities for smooth bodies (quadrature);  (3) sharpness: ball with a cap cut off.
import sympy as sp, numpy as np
h,R,p,x,y,z=sp.symbols('h R p x y z',positive=True)   # A = [[x,z],[z,y]] in an orthonormal frame with grad h = (g,0), g^2 = R^2-h^2
g2=R**2-h**2; tr=x+y; det=x*y-z**2; Q=g2*x             # Q = <A grad h, grad h>
def div_cof(a):      # div( adj(A) a grad h ) = a (2 det - h tr) + a_h <adj A grad h, grad h> + a_R det |grad h|^2 / R
    return a*(2*det-h*tr)+sp.diff(a,h)*(g2*y)+sp.diff(a,R)*det*g2/R
def div_F(F):        # div( F grad h ) = F (tr - 2h) + F_h |grad h|^2 + F_R <A grad h, grad h>/R
    return F*(tr-2*h)+sp.diff(F,h)*g2+sp.diff(F,R)*Q/R
a=1/(h*(R+h)); F=(R**2+h*R-h**2)/(h**2*(R+h))
print('E(a):',sp.simplify(div_cof(a)+div_F(F)-(det/(h*R)-(2*R**3/h**3-1)+2*Q/(h**2*R))))
l=lambda r:(1+sp.log(r))/r
a=h*(l(h)-l(R))/g2; F=-1/h+(1+sp.log(h))/(R+h)+R*sp.log(R/h)/g2
print('E(b):',sp.simplify(sp.expand_log(div_cof(a)+div_F(F)-(h/R**3*sp.log(R)*det-(sp.log(h)-g2/h**2)-Q/(h*R*(R+h))),force=True)))
# (2) bodies h = 1 + e*(sum of harmonics), grid in (theta,phi)
nt,nf=240,256; t,w=np.polynomial.legendre.leggauss(nt); th=np.arccos(t); ph=np.arange(nf)*2*np.pi/nf
T,P=np.meshgrid(th,ph,indexing='ij'); W=(w[:,None]/2)*np.ones(nf)/nf
s,cs=np.sin(T),np.cos(T)
def body(c):   # polynomial h = 1 + c0*X^3 + c1*Y^2 Z + c2*X Y + c3*Z^4, derivatives by formulas in coordinates
    X=sp.sin(x)*sp.cos(y); Y=sp.sin(x)*sp.sin(y); Z=sp.cos(x)
    H=1+c[0]*X**3+c[1]*Y**2*Z+c[2]*X*Y+c[3]*Z**4
    e=[H,sp.diff(H,x),sp.diff(H,y)/sp.sin(x),sp.diff(H,x,2)+H,sp.diff(H,y,2)/sp.sin(x)**2+sp.cos(x)/sp.sin(x)*sp.diff(H,x)+H,sp.diff(sp.diff(H,y)/sp.sin(x),x)]
    return [np.broadcast_to(sp.lambdify((x,y),v,'numpy')(T,P),T.shape) for v in e]
E=lambda f:np.sum(W*f)
for c in [(.05,.04,-.05,.03),(.12,-.1,.08,.05),(0,0,.3,0)]:
    H,h1,h2,A11,A22,A12=body(c); g=h1**2+h2**2; Rr=np.sqrt(H*H+g); D=A11*A22-A12**2; q=A11*h1*h1+2*A12*h1*h2+A22*h2*h2
    ev=((A11+A22)/2-np.sqrt((A11-A22)**2/4+A12**2)).min()
    Tm=E(g/(H*Rr**3)*D); lr=E(H/Rr**3*D*np.log(Rr))
    print('min eig A',round(ev,3),'check E[h det/R^3]=',round(E(H/Rr**3*D),10),'| E|grad log rho|^2 =',Tm,'identity (a):',2*E(Rr**3/H**3-1)-2*E(q/(H*H*Rr)),'| E log(h/rho) =',E(np.log(H))-lr,'identity (b):',E(g/H**2)-E(q/(H*Rr*(Rr+H))))
# (3) unit ball with the cap of angle b cut off: h = cos(b-s), rho = cos b/cos s for s <= b
for b in (.5,.2,.05):
    s0=(t+1)*b/2; ws=w*b/2*np.sin(s0)/2
    d=np.log(np.cos(b-s0)*np.cos(s0)/np.cos(b)); print('cap',b,'E log(h/rho)/E|grad log h|^2 =',np.sum(ws*d)/np.sum(ws*np.tan(b-s0)**2),' /E|grad log rho|^2 =',np.sum(ws*d)/np.sum(ws*np.tan(s0)**2))
