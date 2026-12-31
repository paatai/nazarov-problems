# Curated by Paata Ivanisvili
# Own test of the area identity (4.1) (theta = 0) for X^o = D, x_1 = r, x_0 = 0: Z from f = 1/z + e z, |e| <= 1, P from e = 1.
# zeta_Z = ( z(1-e r^2) / ( r (z-r)(1-e r z) ) )^{1/2};  b_Z = 1/(2r(1-e r^2)),  p = 1/(2r(1-r^2)).
# LHS = 2 pi Re(p-b_Z);  RHS = 2 int_D |zeta_Z' - P'|^2 dA + area omitted (= 1/2 |f'(r)| int_{E} |w-f(r)|^{-3} dA(w), E = ellipse {z^-1+e z: ...}).
import numpy as np
gl=np.polynomial.legendre.leggauss
def G(r,e,z):
    # derivative of g = zeta_Z - P with common factor (z/(r(z-r)))^{1/2} ; |factor| only matters
    A=np.sqrt((1-e*r*r)/(1-e*r*z)+0j); B=np.sqrt((1-r*r)/(1-r*z)+0j)      # principal roots: Re(1-..)>0
    # choose sign of A so that A/B = 1 at z=r : both principal roots equal 1 there
    dA=A*0.5*e*r/(1-e*r*z); dB=B*0.5*r/(1-r*z)
    L=0.5*(1/z-1/(z-r))
    return np.abs(z/(r*(z-r)))*np.abs((A-B)*L+dA-dB)**2
def integral(r,e,n=160,m=400):
    x,w=gl(n); a=2*np.pi*(np.arange(m)+0.5)/m; wa=2*np.pi/m
    tot=0
    # polar about 0
    rho=(x+1)/2; wr=w/2
    R,AA=np.meshgrid(rho,a,indexing='ij'); z=R*np.exp(1j*AA)
    chi0=np.abs(z-r)**2/(np.abs(z)**2+np.abs(z-r)**2)
    tot+=np.sum(wr[:,None]*R*G(r,e,z)*chi0)*wa
    # polar about r
    c=np.cos(a); Rm=-r*c+np.sqrt(r*r*c*c+1-r*r)
    R=np.outer((x+1)/2,Rm); z=r+R*np.exp(1j*a)[None,:]
    chir=np.abs(z)**2/(np.abs(z)**2+np.abs(z-r)**2)
    tot+=np.sum((w/2)[:,None]*Rm[None,:]*R*G(r,e,z)*chir)*wa
    return tot
def omitted(r,e,n=200,m=400):
    # E: w = s e^{-ia} + s e e^{ia}?  boundary w = e^{-ia}+e e^{ia}; interior points s*(boundary), 0<=s<=1 (ellipse centred at 0); area element s |Im(conj(b) b')| ds da
    x,w=gl(n); s=(x+1)/2; ws=w/2; a=2*np.pi*(np.arange(m)+0.5)/m
    b=np.exp(-1j*a)+e*np.exp(1j*a); db=-1j*np.exp(-1j*a)+1j*e*np.exp(1j*a)
    J=np.abs(np.imag(np.conj(b)*db)); fr=1/r+e*r; f1=abs(e-1/r**2)
    W=np.outer(s,b)
    return 0.5*f1*np.sum(ws[:,None]*s[:,None]*J[None,:]*np.abs(W-fr)**-3)*2*np.pi/m
for r in (0.3,0.5,0.7):
    for e in (-1,1j,np.exp(0.7j),0.5,-0.4+0.3j,0.0):
        lhs=2*np.pi*np.real(1/(2*r*(1-r*r))-1/(2*r*(1-e*r*r)))
        rhs=2*integral(r,e)+omitted(r,e)
        print('r=%.1f e=%s  LHS %.8f  RHS %.8f  diff %.1e'%(r,np.round(e,3),lhs,rhs,lhs-rhs))
