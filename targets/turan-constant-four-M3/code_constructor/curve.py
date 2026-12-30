# Curated by Paata Ivanisvili
# macroscopic rational curve for zeros T (points t, masses m) and frequencies N (points l, masses nu), spread s; coordinate v with v(l_*)=infinity
# x = v + sum a_j/(v-p_j), zeta = i l_* + sum b_k/(v-tau_k); continuation in the scale of N from 0
import numpy as np
def F(z,t,m,l,nu,ls):
    K=len(t); J=len(l); tau=z[:K]; b=z[K:2*K]; u=z[2*K:2*K+J]; c=z[2*K+J:]
    # p_j = 1/u_j, a_j = c_j/u_j^2 : a/(v-p) = c/(u(u v-1)) ; regular as u->0 after subtracting constant: use c/(u(uv-1)) = -c/u - c v/(1-u v)
    # so x = v - sum c_j v/(1-u_j v)  (constant absorbed in v)
    def x(v): return v-np.sum(c*v[...,None]/(1-u*v[...,None]),-1)
    def dx(v): return 1-np.sum(c/(1-u*v[...,None])**2,-1)
    # zeta(p_j) - i ls = sum b_k/(1/u-tau_k) = u sum b_k/(1-u tau_k)
    g=np.array([np.sum(b/(1-uu*tau)) for uu in u]); 
    # dzeta/dv at p = - sum b_k/(p-tau)^2 = -u^2 sum b_k/(1-u tau)^2 ; a*dzeta = -c sum b_k/(1-u tau)^2 = nu
    h=np.array([np.sum(b/(1-uu*tau)**2) for uu in u])
    return np.concatenate([x(tau)-t, b*dx(tau)-m, u*g-1j*(l-ls), -c*h-nu])
def solve(t,m,l,nu,ls,steps=20,tol=1e-12,z0=None,s0=0.):
    t=np.asarray(t,complex); m=np.asarray(m,complex); l=np.asarray(l,float); nu=np.asarray(nu,complex); K=len(t); J=len(l)
    # at scale 0 : u=0, c=-nu/sum(b) ; x = v(1-sum c) = v (1+ (1-nus)/B), B = sum b
    nus=1-np.sum(nu).real; 
    # sum b = nus ; b(1+(1-nus)/nus)=m -> b = m nus ; c=-nu/nus ; x= v/nus
    if z0 is None:
        tau=t*nus; b=m*nus; u=np.zeros(J,complex); c=-nu/nus; z=np.concatenate([tau,b,u,c]).astype(complex)
    else: z=z0
    n=len(z); s=s0; ds=(1-s0)/steps
    while s<1-1e-12:
        sn=min(1.,s+ds); w=z.copy(); ok=False
        for it in range(12):
            f=F(w,t,m,sn*l,nu,sn*ls); 
            Jm=np.zeros((n,n),complex)
            for i in range(n):
                e=1e-7*(1+abs(w[i])); wp=w.copy(); wp[i]+=e; wm=w.copy(); wm[i]-=e
                Jm[:,i]=(F(wp,t,m,sn*l,nu,sn*ls)-F(wm,t,m,sn*l,nu,sn*ls))/(2*e)
            try: d=np.linalg.solve(Jm,f)
            except np.linalg.LinAlgError: break
            w=w-d
            if np.max(abs(d))<tol*(1+np.max(abs(w))): ok=True; break
        if ok and np.max(abs(w-z))<.3*(1+np.max(abs(z))): z=w; s=sn; ds=min(ds*1.5,.2)
        else:
            ds/=2
            if ds<1e-5: return None,s
    return z,1.
class Curve:
    def __init__(self,t,m,l,nu,ls,**kw):
        self.K=len(t); self.J=len(l); self.t=np.asarray(t,float); self.m=np.asarray(m,float); self.l=np.asarray(l,float); self.nu=np.asarray(nu,float); self.ls=ls
        self.z,self.s=solve(t,m,l,nu,ls,**kw); self.ok=self.z is not None
        if self.ok: K=self.K; J=self.J; z=self.z; self.tau=z[:K]; self.b=z[K:2*K]; self.u=z[2*K:2*K+J]; self.c=z[2*K+J:]
    def x(self,v): return v-np.sum(self.c*v/(1-self.u*v))
    def dx(self,v): return 1-np.sum(self.c/(1-self.u*v)**2)
    def zeta(self,v): return 1j*self.ls+np.sum(self.b/(v-self.tau))
    def path(self,xs):
        # v along the real x-axis by continuation from the atom nearest to xs[0]; xs increasing or decreasing grid, starting at a zero
        k=int(np.argmin(abs(self.t-xs[0]))); v=self.tau[k]; x0=self.t[k]; out=[]
        for xx in xs:
            n=max(1,int(abs(xx-x0)/.01)+1)
            for i in range(1,n+1):
                y=x0+(xx-x0)*i/n
                for it in range(30):
                    d=(self.x(v)-y)/self.dx(v); v=v-d
                    if abs(d)<1e-13*(1+abs(v)): break
            x0=xx; out.append(v)
        return np.array(out)
