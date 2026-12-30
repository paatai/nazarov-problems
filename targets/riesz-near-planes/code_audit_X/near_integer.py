# Curated by Paata Ivanisvili
# Part (b): p=2, s=2-tau, nu'=(1+|x|^2)^{-tau/2} nu_h; density normalised by (2 pi)^{tau/2}; D = value - 1.
# Sketch s=2+tau: nu_h convolved in direction e with kappa, kappa(|w|<r)=r^tau, r<=1. Example h=.05 of the text.
import numpy as np
from scipy.special import ive, gamma
from scipy.optimize import minimize
from two_sheets import panels, field
h=.05; a,b,g,lam=.2,.6,1.2,4.5
eta=lambda r:np.maximum(1-r*r,0); H=lambda r:lam*(np.exp(-r*r/(2*a))-g*a/b*np.exp(-r*r/(2*b)))
def grid(z,t):
    st=np.sqrt(t); return panels(np.unique(np.concatenate([np.linspace(0,min(6,z+9*st),31),np.clip(z+st*np.linspace(-9,9,61),0,None)])),8)
ker=lambda r,z,t:np.exp(-(r-z)**2/(2*t))*ive(0,r*z/t)*r/t
def Dm(z,t,tau):
    r,w=grid(z,t); return np.sum(w*ker(r,z,t)*np.expm1(tau/2*(np.log(t)-np.log1p(r*r))-(h*eta(r))**2/(2*t)+np.log1p(h*h*H(r))))
W,WW=panels(np.concatenate([[0],np.geomspace(1e-9,1,60)]),6)
def fminus(v,t,tau):                                  # f_t(v)*exp(v^2/2t)-like quantity: returns f_t(v)
    v=np.asarray(v)[:,None]; S=.5*(np.exp(-(v-W)**2/(2*t))+np.exp(-(v+W)**2/(2*t))); S0=np.exp(-v**2/(2*t))
    return t**(-tau/2)*(S0[:,0]+np.sum((S-S0)*tau*W**(tau-1)*WW,axis=1))
def Dp(z,u,t,tau):
    r,w=grid(z,t); e=h*eta(r); m=e>0; f0=fminus([u],t,tau)[0]; F=np.full_like(r,f0)
    if m.any(): F[m]=.5*(fminus(e[m]-u,t,tau)+fminus(e[m]+u,t,tau))
    return np.sum(w*ker(r,z,t)*((1+h*h*H(r))*F-1))
if __name__=='__main__':
    print('Curated by Paata Ivanisvili')
    T=np.concatenate([np.geomspace(1e-7,1e6,120),np.linspace(.1,1.5,60)])
    for tau in (0,3e-5,1e-4,1.5e-4,3e-4):
        L=sorted(((Dm(z,t,tau),z,t) for t in T for z in np.concatenate([np.linspace(0,3,13),np.sqrt(t)*np.linspace(.2,4,8)])),reverse=True)
        q=minimize(lambda x:-Dm(abs(x[0]),np.exp(x[1]),tau)*1e4,[L[0][1],np.log(L[0][2])],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-10)); z,t=abs(q.x[0]),np.exp(q.x[1])
        far=2**(-tau/2)*gamma(1-tau/2)-1
        Ht=lambda r:(np.exp(-tau/2*np.log1p(np.asarray(r)**2))*(1+h*h*H(r))-1)/h**2
        I=field(h,eta,Ht,t,2,s=2-tau,rmax=7,nr=30,nth=120) if t<10 else float('nan')
        print('s=2-%.1e: max D = %.4e at |z|=%.1e, t=%.4f; value at infinity E|N|^-tau-1 = %.2e; I = %.5f'%(tau,-q.fun/1e4,z,t,far,I),flush=True)
    for tau in (1e-4,3e-4):
        L=sorted(((Dp(z,u,t,tau),z,u,t) for t in np.concatenate([np.geomspace(1e-7,1e5,60),np.linspace(.2,1,25)]) for z in (0,.3,.7,1,2,5) for u in (0,.01,.03,.05,.1)),reverse=True)
        v,z,u,t=L[0]; far=2**(tau/2)*gamma(1+tau/2)-1; far_grid=max(x[0] for x in L if x[1]>=5)
        print('s=2+%.1e: max D on the grid = %.4e at z=%.2f, u=%.2f, t=%.4f; flat bound m_tau-1 = %.2e, largest D at z=5: %.2e'%(tau,v,z,u,t,far,far_grid),flush=True)
