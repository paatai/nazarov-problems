# Curated by Paata Ivanisvili
# d=5: true ratio R(K) = int_0^1 s^{-2} max_t [a(u_s,t)-a(u_s,0)] ds / (P-A)(q) for convex planar profiles k with D_3 symmetry, via the kernels G, W_q.
import numpy as np
from numpy.polynomial import legendre as Lg
from scipy.interpolate import RegularGridInterpolator
def legall(n,x):
    x=np.asarray(x,float); P=np.zeros((n+1,)+x.shape); D=np.zeros_like(P); P[0]=1; P[1]=x; D[1]=1
    for l in range(1,n): P[l+1]=((2*l+1)*x*P[l]-l*P[l-1])/(l+1); D[l+1]=D[l-1]+(2*l+1)*P[l]
    return P,D
J=300; damp=np.exp(-(np.arange(J+1)/(0.6*J))**4)
gp,wp=np.polynomial.legendre.leggauss(60); psi=(gp+1)/2*np.pi/3; wpsi=wp/2*np.pi/3; npsi=len(psi)
PE,DE=legall(J,np.cos(3*psi)); dPE=-3*np.sin(3*psi)*DE
gl,gw=np.polynomial.legendre.leggauss(12); s=(gl+1)/2; ws=gw/2; PU,_=legall(J,s)
nsig=161; tt=np.linspace(-1,1,nsig); sig=0.95*np.sinh(6*tt)/np.sinh(6.0)
lmax=3*J+2; PL,DL=legall(lmax,sig); ll=np.arange(lmax+1)[:,None]; D2=(2*sig*DL-ll*(ll+1)*PL)/(1-sig**2)
eta=np.zeros((J+1,nsig)); den=np.zeros((J+1,nsig))
for j in range(J+1):
    l=3*j; den[j]=2*DL[l+1]/((l+1)*(l+2))*(1-sig**2)*0.75
    eta[j]=0.75*(sig-sig**3/3+2/3) if l==0 else -0.75*(1-sig**2)**2*(2*D2[l+1]/((l+1)*(l+2)))/(l*(l+3))
w=(2*np.arange(J+1)+1)*damp
p=np.einsum('j,ja,jb,jc->abc',w,PE,PU,den,optimize=True); dP=np.einsum('j,ja,jb,jc->abc',w,dPE,PU,eta,optimize=True)
i0=nsig//2; h=np.diff(sig)
def cum(F):
    c=np.zeros_like(F); c[...,1:]=np.cumsum((F[...,1:]+F[...,:-1])/2*h,-1); return c-c[...,i0:i0+1]
I1=cum(dP); I2=cum(p*sig)
absc=np.zeros(J+1); xg,wg=np.polynomial.legendre.leggauss(1500); xg=(xg+1)/2; wg=wg/2; PG,DG=legall(lmax,xg)
for j in range(0,J+1,2): l=3*j; absc[j]=np.sum(wg*xg*(2*DG[l+1]/((l+1)*(l+2)))*(1-xg**2))*0.75
P0,_=legall(J,np.array([0.0])); cN=(2*np.arange(J+1)+1)*absc*P0[:,0]
def Nq(a): return np.einsum('j,ja->a',cN,legall(J,np.cos(3*a))[0])
Nq0=np.einsum('j,ja->a',cN,PE); dNq0=np.einsum('j,ja->a',cN,dPE)
def ratio(r,delta,parts=False):
    # r(psi), delta(psi)=angle(normal)-psi at the nodes psi
    mu=wpsi*r**4*np.sin(3*psi)/np.cos(delta); Wq=Nq(psi+delta)-Nq0*np.cos(delta)-dNq0*np.sin(delta); Y=np.sum(mu*Wq); tot=0; Zs=[]
    tgrid=np.linspace(-0.6,0.6,241)*r.min()
    for b in range(len(s)):
        val=np.zeros(len(tgrid))
        for a in range(npsi):
            g=np.sin(delta[a])*I1[a,b]-np.cos(delta[a])*I2[a,b]; val+=mu[a]*np.interp(tgrid/r[a],sig,g)
        k=val.argmax(); z=val[k]
        if 0<k<len(tgrid)-1:
            y0,y1,y2=val[k-1:k+2]; z=y1+(y2-y0)**2/(8*(2*y1-y0-y2)+1e-300)
        Zs.append(z); tot+=ws[b]*z/s[b]**2
    return tot/Y,Y,np.array(Zs)
def from_support(h,dh):
    # k with support function h(alpha) on [0,pi/3] (D_3 symmetric): boundary point angle psi(alpha)=alpha - atan(-dh/h)...; invert numerically
    al=np.linspace(0,np.pi/3,4001); H=h(al); D=dh(al); R=np.hypot(H,D); ps=al+np.arctan2(D,H); ps=np.maximum.accumulate(ps)
    a=np.interp(psi,ps,al); return np.interp(a,al,R),a-psi
if __name__=="__main__":
    for A in (0.02,0.05,0.08):
        r,d=from_support(lambda a:1+A*np.cos(3*a),lambda a:-3*A*np.sin(3*a)); print("cubic",A,ratio(r,d)[:2])
    # triangle: vertices at psi=0 (r=2), edge normal at pi/3 (distance 1)
    r=1/np.cos(np.pi/3-psi); d=np.pi/3-psi; print("triangle",ratio(r,d)[:2]); r=1/np.cos(psi); print("triangle'",ratio(r,-psi)[:2])
    # truncated: polygon with edges normal to 0 and pi/3 at distances 1 and c
    for c in (0.6,0.8,1.0,1.2,1.5):
        r1=1/np.cos(psi); r2=c/np.cos(np.pi/3-psi); r=np.minimum(r1,r2); d=np.where(r1<r2,-psi,np.pi/3-psi); print("hexagon c=",c,ratio(r,d)[:2])
    for c in (0.9,0.95,1.05,1.1):   # rounded triangle: disc of radius 1 cut by edges / hull with vertices
        r=np.minimum(1.0,c*0.9/np.cos(np.pi/3-psi)); d=np.where(r<1,np.pi/3-psi,0); print("disc cut",c,ratio(r,d)[:2])
    # Reuleaux triangle-like: support h with point at psi=0 : arcs centred at opposite vertices
    al=lambda a:a
