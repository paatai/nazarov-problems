# Curated by Paata Ivanisvili
# usage: python3 bgk.py Mach nx nv L seconds
import numpy as np, sys, time
# reduced BGK (d=3, delta=2) in the shock frame, time stepping to the steady state; sanity check of Theorem 1(c)
Mach=float(sys.argv[1]); d=3; de=d-1.0
rm,Tm=1.0,1.0; um=Mach*np.sqrt((d+2)/d*Tm)
j=rm*um; P=rm*(um**2+Tm); a=P/j; us=(3+de)*a/(2*(2+de)); up=2*us-um; rp=j/up; Tp=up*(a-up)
nx=int(sys.argv[2]); nv=int(sys.argv[3]); L=float(sys.argv[4])
x=np.linspace(-L,L,nx); dx=x[1]-x[0]
vmax=um+7*np.sqrt(Tp); vmin=up-7*np.sqrt(Tp)
xi=np.linspace(vmin,vmax,nv); dv=xi[1]-xi[0]
g=lambda r,u,T: r[:,None]/np.sqrt(2*np.pi*T[:,None])*np.exp(-(xi[None,:]-u[:,None])**2/(2*T[:,None]))
s=0.5*(1+np.tanh(x/2.0))
r=rm+(rp-rm)*s; u=j/r; T=Tm+(Tp-Tm)*s
F=g(r,u,T); G=de*T[:,None]*F
FL=g(np.array([rm]),np.array([um]),np.array([Tm]))[0]; GL=de*Tm*FL
FR=g(np.array([rp]),np.array([up]),np.array([Tp]))[0]; GR=de*Tp*FR
pos=xi>0
dt=0.5*dx/max(abs(vmin),abs(vmax)); 
t0=time.time(); n=0
def adv(H,HL,HR):
    out=np.empty_like(H)
    Hm=np.vstack([HL[None,:],H[:-1]]); Hp=np.vstack([H[1:],HR[None,:]])
    out[:,pos]=xi[pos]*(H[:,pos]-Hm[:,pos])/dx
    out[:,~pos]=xi[~pos]*(Hp[:,~pos]-H[:,~pos])/dx
    return out
while time.time()-t0<float(sys.argv[5]):
    r=F.sum(1)*dv; u=(F*xi).sum(1)*dv/r; e=((xi[None,:]-u[:,None])**2*F+G).sum(1)*dv
    T=e/((1+de)*r); M=g(r,u,T)
    dF=-adv(F,FL,FR); dG=-adv(G,GL,GR)
    F=(F+dt*dF+dt*M)/(1+dt); G=(G+dt*dG+dt*de*T[:,None]*M)/(1+dt); n+=1
r=F.sum(1)*dv; u=(F*xi).sum(1)*dv/r; e=((xi[None,:]-u[:,None])**2*F+G).sum(1)*dv; T=e/((1+de)*r)
res=np.abs(dF+(M-F)).max()
print("Mach",Mach,"steps",n,"time",n*dt,"residual",res)
print("T_+",Tp,"max T",T.max(),"bound a^2/4",a*a/4,"rho_-",rm,"rho_+",rp,"min rho",r.min(),"j^2/P",j*j/P,"max rho",r.max())
fl=(F*xi).sum(1)*dv; fp=(F*xi**2).sum(1)*dv; fe=(xi*(xi**2*F+G)).sum(1)*dv
print("flux variation",np.ptp(fl)/j,np.ptp(fp)/P,np.ptp(fe)/(j*(um**2+(3+de)*Tm)))
print("rho monotone",bool(np.all(np.diff(r)>-1e-6)))
i=np.linspace(0,nx-1,21).astype(int); print(np.c_[x[i],r[i],u[i],T[i]].round(3))
