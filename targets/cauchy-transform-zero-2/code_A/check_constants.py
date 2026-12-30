# Curated by Paata Ivanisvili
# (1) Theorem 4: area(D_t sym.diff. -D_t)/r_t^3 -> 8|c|/m for an atom at 0 with other point charges.
# (2) Lemma 7: conformal centre: f''(0)/(2 f'(0)^2) = -c/m for the level domain of the atom.
# (3) Condition (S): arcsine measure (balanced) and uniform measure on a circle (not balanced).
import numpy as np
m=1.0; w=np.array([1.0, -0.4+0.9j, 2j]); a=np.array([0.3,0.5,0.2]); c=np.sum(a/(0-w))
phi=2*np.pi*np.arange(4096)/4096
U=lambda y: m*np.log(abs(y))+sum(ai*np.log(abs(y-wi)) for ai,wi in zip(a,w))
U0=sum(ai*np.log(abs(wi)) for ai,wi in zip(a,w))
for r in (0.05,0.01,0.002):
    t=U0+m*np.log(r); s=np.full(phi.size,r)
    for _ in range(60):                                   # radial Newton iteration for U=t
        y=s*np.exp(1j*phi); dU=np.real(np.exp(1j*phi)*(m/y+sum(ai/(y-wi) for ai,wi in zip(a,w)))); s=s-(U(y)-t)/dU
    area=np.mean(s**2)*np.pi; rt=np.sqrt(area/np.pi); asym=np.mean(abs(s**2-np.roll(s,2048)**2))*np.pi
    # conformal map: H holomorphic with Re H = U'-t, f^{-1}(y)=y exp(H/m); H'(0)=c -> second coefficient by a contour integral of the inverse map
    y=1e-3*r*np.exp(1j*phi); finv=y*np.exp((sum(ai*np.log(1-y/wi) for ai,wi in zip(a,w))+U0-t)/m)
    c1=np.mean(finv/y); c2=np.mean(finv/y**2); kappa=-(c2/c1**3)/( (1/c1)**2 ) # f = z/c1 - c2/c1^3 z^2
    print('r=%.3f  asym/r_t^3=%.5f  8|c|/m=%.5f   kappa=%.5f%+.5fi  -c/m=%.5f%+.5fi'%(r,asym/rt**3,8*abs(c)/m,kappa.real,kappa.imag,(-c/m).real,(-c/m).imag))
def frac(V,x,h,L=3,n=801):                                # area(D sym.diff. (2x-D))/h^2 in B(x,Lh); D={V<0} near x
    g=np.linspace(-L,L,n); X,Y=np.meshgrid(g,g); Z=X+1j*Y; ins=abs(Z)<L; A=V(x+h*Z)<0; B=V(x-h*Z)<0
    return np.sum((A!=B)&ins)*(g[1]-g[0])**2
x=0.3
for s in (1e-1,1e-2,1e-3):
    h=s*np.sqrt(1-x*x); G=lambda z: np.log(np.maximum(abs(z+np.sqrt(z-1+0j)*np.sqrt(z+1+0j)),1e-300))-s
    print('level s=%.0e  arcsine: %.4f   circle: %.4f'%(s,frac(G,x,h),frac(lambda z: np.log(np.maximum(abs(z),1))-s,1.0,np.exp(s)-1)))
