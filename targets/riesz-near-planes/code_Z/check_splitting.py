# Curated by Paata Ivanisvili
# check of the exact splitting J[nu,nu]=J[F,nu]+J[gamma,gamma], J[F,nu] formula, sign of the height term (k=1, d=2)
import numpy as np
rng=np.random.default_rng(1)
k=1
# nu = curve (x, eta(x)) with density rho(x) dx/sqrt(2 pi)
x=np.linspace(-60,60,24001); dx=x[1]-x[0]
def meas(eps,h):
    rho=1-eps*np.exp(-(x-0.4)**2/3)
    eta=h*np.sin(0.7*x+0.3)*np.exp(-x**2/200)
    return rho*dx/np.sqrt(2*np.pi),eta
def J(tau,mx,ex,my,ey):
    g=np.exp(-(x**2+ex**2)/2)
    sel=np.abs(x)<9
    X=x[sel][:,None];EX=ex[sel][:,None]
    E=(X-x[None,:])*X*np.exp(-((X-x[None,:])**2+(EX-ey[None,:])**2)/(2*tau))
    return tau**(-k/2-1)*((g[sel]*mx[sel]) @ (E @ my))
F=np.full_like(x,dx/np.sqrt(2*np.pi)); z=np.zeros_like(x)
for eps,h in [(0.2,0.0),(0.0,0.1),(0.15,0.1)]:
    m,eta=meas(eps,h)
    for tau in [0.3,1.0,5.0]:
        Jnn=J(tau,m,eta,m,eta)
        JFn=J(tau,F,z,m,eta); JFF=J(tau,F,z,F,z); JnF=J(tau,m,eta,F,z)
        Jgg=JFF-JFn-JnF+Jnn
        t=1+tau
        f=t**(-k/2-1)*np.sum((k-x**2/t)*np.exp(-x**2/(2*t)-eta**2/(2*tau))*m)
        dDelta2=t**(-k/2-1)*np.sum((k-(x**2+eta**2)/t)*np.exp(-(x**2+eta**2)/(2*t))*m)
        print("eps=%.2f h=%.2f tau=%.1f: Jnn-(JFn+Jgg)=%.1e JnF=%.1e  JFn-formula=%.1e  JFn-2Delta'=%.3e  height term=%.3e"%(eps,h,tau,Jnn-JFn-Jgg,JnF,JFn-f,JFn-dDelta2,t**(-k/2-1)*np.sum(eta**2/t*np.exp(-(x**2+eta**2)/(2*t))*m)))
