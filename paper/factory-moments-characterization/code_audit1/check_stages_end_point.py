# Curated by Paata Ivanisvili
# Theorem 6.1 near an end point with beta>0, in the Poisson limit p->0 (evidence only, small parameters instead of those of the proof).
# T = S_{beta,gamma}: M_k(x)=k^-gamma min(k,1/x)^(gamma-beta), g_0(p)=p^beta exp(-p).  Stage i stops at lam*k when cM*M_k(X)<u_i, u_i=kap*A_i, A_i=A*B^-i,
# and leaves g_{i+1}(p)=sum_k P_p(T=lam k)(I-P_N)^nu g_i(p), N=K lam k, where P_N h(p)=E h(Pois(Np)/N).  Claim of the theorem: |g_i|<=A_i.
import numpy as np, sys
from scipy.stats import poisson
from scipy.interpolate import CubicSpline
from scipy.signal import fftconvolve
def run(beta,gam,nu,lam,K,B,kap,cM,stages=4,G=700,smax=2.0):
    x=np.linspace(0,1,G); s=smax*x**2; p=s**2; A=0.5
    g=p**beta*np.exp(-p); out=[np.max(np.abs(g))/A]
    M=lambda k,z:k**-gam*np.minimum(k,1/np.maximum(z,1e-300))**(gam-beta)
    for i in range(stages):
        u=kap*A*B**-i; sp=CubicSpline(x,g)
        ks=[]; k=1.0
        while cM*k**-beta>=u: ks.append(k); k*=2
        ks.append(k)                                  # at the last k the rule stops always
        J=[]
        for k in ks:
            xk=(cM*k**-gam/u)**(1/(gam-beta)); J.append(int(np.floor(lam*k*xk)) if cM*k**-beta>=u else -1)
        # law of T for all p
        PT=np.zeros((len(ks),G))
        for a in range(G):
            n=lam*ks[0]; mass=1.0; jm=J[0]
            st=poisson.pmf(np.arange(jm+1),n*p[a]) if jm>=0 else np.zeros(0)
            new=st.sum(); PT[0,a]=mass-new; mass=new
            for t in range(1,len(ks)):
                if mass<1e-13: break
                if J[t]<0: PT[t,a]=mass; mass=0; break
                inc=poisson.pmf(np.arange(J[t]+1),n*p[a]); st=fftconvolve(st,inc)[:J[t]+1]; st=np.maximum(st,0)
                new=st.sum(); PT[t,a]=mass-new; mass=new; n*=2
        new=np.zeros(G)
        for t,k in enumerate(ks):
            need=PT[t]>1e-13
            if not need.any(): continue
            N=K*lam*k; hi=np.nonzero(need)[0].max(); pm=(np.sqrt(p[hi])+9*nu/np.sqrt(N))**2; top=min(G,np.searchsorted(p,pm)+2)
            rows=[]
            for a in range(top):
                mu=N*p[a]; sd=np.sqrt(mu); lo=max(0,int(mu-9*sd-12)); up=int(mu+9*sd+12); st=max(1,int(sd/12))
                j=np.arange(lo,up+1,st); w=poisson.pmf(j,mu); w/=w.sum(); rows.append((j/N,w))
            h=g.copy(); acc=g.copy(); from math import comb
            for l in range(1,nu+1):
                f=CubicSpline(x,h); h2=h.copy()
                for a,(z,w) in enumerate(rows): h2[a]=np.dot(w,f(np.minimum(1,np.sqrt(np.sqrt(z)/smax))))
                h=h2; acc=acc+(-1)**l*comb(nu,l)*h
            new+=PT[t]*np.where(need,acc,0)
        g=new; use=p<=1.0; out.append(np.max(np.abs(g[use]))/(A*B**-(i+1)))
        print(f"  stage {i+1}: sup|g|/A_{i+1} = {out[-1]:.3f}  at p={p[use][np.argmax(np.abs(g[use]))]:.2e}; largest k {ks[-1]:.0f}",flush=True)
    return out
if __name__=="__main__":
    for par in [(0.5,2.5,4,32,2,4,0.1,2.0),(0.5,2.5,4,64,4,4,0.05,2.0),(0.8,2.5,4,32,2,4,0.1,2.0)]:
        print("beta,gamma,nu,lam,K,B,kappa,cM =",par,flush=True); run(*par)
