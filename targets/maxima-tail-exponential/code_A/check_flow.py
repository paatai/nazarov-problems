# Curated by Paata Ivanisvili
# Floating-point check (evidence only): ascending curves of U_F for a small tree (one main crest, 2 pairs of side crests), X = 10.
# The curves start in the strip of a side crest and should pass the neck and then follow the main crest towards the root.
# usage: python3 check_flow.py
import numpy as np
from math import erf
AL,D0,NU=0.95,0.3,0.1; E=NU/(2*AL*D0); X=10.0; n=10; t1=np.sqrt(2*np.log(X)); dl=(X+t1)**2
th=lambda w: -AL*((w-1-E)**2-E*E)+NU*np.log((1.3-w)/D0)
xx=np.linspace(-6,30,72001); ex=np.where(np.abs(1.3-(1+xx/X))>1e-9,-AL*((xx/X-E)**2-E*E)+NU*np.log(np.abs(1.3-(1+xx/X))/D0+1e-300),-99)
om0=1/(np.sum(np.exp(X*X*ex))*(xx[1]-xx[0])); print('omega_0 = %.4f'%om0)
def omega(z): return om0*np.exp(-AL*((z-X-E*X)**2-(E*X)**2))*((1.3*X-z)/(D0*X))**n
gg=np.linspace(0,1,1201)
def psi(z):
    """returns log Psi and omega/Psi"""
    if z.real<=1.2*X:
        um=max(z.real-X,0)+9; u=gg**2*um; A=-AL*((z-u-X-E*X)**2-(z-X-E*X)**2)+n*np.log((1.3*X-z+u)/(1.3*X-z))
        f=np.exp(A); J=np.sum((f[1:]+f[:-1])/2*np.diff(u)); lo=np.log(om0)-AL*((z-X-E*X)**2-(E*X)**2)+n*np.log((1.3*X-z)/(D0*X))
        return lo+np.log(J),1/J
    u=gg*12; f=omega(z+u); I=np.sum((f[1:]+f[:-1])/2*np.diff(u)); P=1-I; return np.log(P+0j),omega(z)/P
s=(np.arange(40)+.5)/40
def Phi(z): return 0.5*(1+erf(z.real/np.sqrt(2)))+1j*z.imag*np.mean(np.exp(-(z.real+1j*z.imag*s)**2/2))/np.sqrt(2*np.pi)
class Crest:
    def __init__(c,N): c.N=N; c.k=np.array([1/(1+j)**2+1/N for j in range(N)]+[1.0])
    def logG(c,z):
        lp,la=psi(z); j0=int(np.clip(round(z.real/X),0,c.N)); R=0; dR=0
        for j in range(c.N+1):
            a=j-z/X
            if a.real>9: R+=c.k[j:].sum(); break
            if a.real<-9: continue
            R+=c.k[j]*Phi(a); dR-=c.k[j]*np.exp(-a*a/2)/np.sqrt(2*np.pi)/X
        return z*z/2+lp+np.log(R),z+la+dR/R
main=Crest(45); side=Crest(15); xl=(150.0,300.0)
def field(z):
    """conj(F'/F) - z  = grad U"""
    L=[main.logG(z)]
    for x in xl:
        w=-1j*(z-x)
        if w.real>-30 and abs(w.imag)<25:
            l,d=side.logG(w); L.append((l+z*x-x*x/2-dl+1j*np.pi/2,-1j*d+x))
        zz=np.conj(z); w=-1j*(zz-x)
        if w.real>-30 and abs(w.imag)<25:
            l,d=side.logG(w); L.append((np.conj(l+zz*x-x*x/2)-dl+1j*np.pi/2,np.conj(-1j*d+x)))
    m=max(l.real for l,_ in L); t=np.array([np.exp(l-m) if l.real-m>-600 else 0 for l,_ in L]); d=np.array([d for _,d in L])
    return np.conj(np.sum(t*d)/np.sum(t))-z, m+np.log(abs(np.sum(t)))-abs(z)**2/2
def run(z0,smax,name):
    z=z0; out=[]; L=0; h=.004; k=0
    while L<smax:
        def f(z):
            g,_=field(z); return g/(abs(g)+1e-6)
        k1=f(z); k2=f(z+h/2*k1); z=z+h*k2; L+=h; k+=1
        if k%250==0:
            g,U=field(z); out.append((z,U,abs(g)))
    print(name); 
    for z,U,g in out[::max(1,len(out)//9)]: print('   z = %8.3f%+8.3fi   U = %9.4f  |grad U| = %.4f'%(z.real,z.imag,U,g))
run(150.3+17j,24,'from the up child at 150'); run(299.8-16.5j,24,'from the down child at 300'); run(149.6+17j,24,'from the up child at 150, other side')
