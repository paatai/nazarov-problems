# Curated by Paata Ivanisvili : independent check of E by direct quadrature of the linearized force
import mpmath as mp
s=mp.mpf('1.5')
def E0(xi): return 2*(mp.quad(lambda u:(1-mp.cos(xi*u))*u**(-s-1),[0,1,5])+mp.quad(lambda u:u**(-s-1),[5,mp.inf])-mp.quadosc(lambda u:mp.cos(xi*u)*u**(-s-1),[5,mp.inf],omega=xi))
def Ky(u,v): r2=u*u+v*v; return r2**(-(s+1)/2)-(s+1)*v*v*r2**(-(s+3)/2)
def Aj(j): return 2*mp.quad(lambda u:Ky(u,j),[0,1,j,4*j,20*j,200*j,mp.inf])
def Gj(xi,j): return 2*(mp.quad(lambda u:Ky(u,j)*mp.cos(xi*u),[0,2,5,10])+mp.quadosc(lambda u:Ky(u,j)*mp.cos(xi*u),[10,mp.inf],omega=xi))
c=mp.sqrt(mp.pi)*mp.gamma(s/2)/mp.gamma((s+1)/2)
for xi in (mp.mpf(1),mp.mpf(3)):
    far=sum(2*Aj(j) for j in range(1,4))-2*c*(s-1)*mp.zeta(s,4)
    print("xi",xi,"direct",mp.nstr(E0(xi)+far-sum(2*(-1)**j*Gj(xi,j) for j in range(1,7)),8))
