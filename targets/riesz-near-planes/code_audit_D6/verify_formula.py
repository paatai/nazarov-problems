# Curated by Paata Ivanisvili
# Independent test of the product formula tr I = c_K Theta_0^2 n2 int M1 w1^{n2-1} dtau/tau by direct quasi Monte Carlo with K itself.
# Factor: p=2 orthogonal k-planes, cubes {a<|x_i|<b}^k. Cases (k,n2)=(1,3): s=3,d=6; (2,1): s=2,d=4; (2,2): s=4,d=8.
import numpy as np
from scipy.special import gamma, erf
from scipy.stats import qmc, norm
from codes import funs, L, DL, h
from scipy.optimize import brentq
from math import erf as e1
a=0.3; b=brentq(lambda b:h(b)-h(a),1,40)
Phi=lambda u:0.5*(1+e1(u/np.sqrt(2))); g=Phi(b)-Phi(a)
print('a',a,'b %.12f'%b,'g %.10f'%g,'2(2g)^2=%.8f'%(2*(2*g)**2))
S,D,Sm,Dm,So,Do=funs(a,b)
def formula(k,n2,p=2):
    s=k*n2; eta=1/(p*(2*g)**k)
    A=S+Sm;B=2*So
    w=eta*(A**k+(p-1)*B**k); M=eta*(k*(D+Dm)*A**(k-1)+(p-1)*k*2*Do*B**(k-1))
    cK=1/(2**((s+1)/2)*gamma((s+1)/2))
    return cK*n2*np.sum(M*w**(n2-1))*DL      # = E_{mu}[..]/Theta_0 : tr I/Theta_0^2
def direct(k,n2,N=2**21,p=2,seed=0,reps=8):
    # x ~ mu (mass exp(-|x|^2/2)dnu/Theta_0), y ~ mu, weight e^{|y|^2/2}; symmetrized: 1/2 (x e^{|y|^2/2}-y e^{|x|^2/2}).(x-y)|x-y|^{-s-1}
    s=k*n2; est=[]
    for r in range(reps):
        U=qmc.Sobol(4*s,scramble=True,seed=seed+r).random(N) if 4*s<=40 else np.random.default_rng(r).random((N,4*s))
        def pt(V,V2):
            mag=norm.ppf(Phi(a)+g*V[:,:s]); sg=np.where(V2[:,:s]<0.5,-1.0,1.0)
            return mag*sg
        xs=pt(U[:,:s],U[:,s:2*s]); ys=pt(U[:,2*s:3*s],U[:,3*s:4*s])
        # planes: per factor, x in plane 0, y in plane j (prob 1/p each)
        rng=np.random.default_rng(100+r); same=rng.integers(0,p,size=(N,n2))==0
        sm=np.repeat(same,k,axis=1)
        dist2=np.sum(np.where(sm,(xs-ys)**2,xs**2+ys**2),1); dot=np.sum(np.where(sm,xs*ys,0),1)
        x2=np.sum(xs**2,1); y2=np.sum(ys**2,1)
        val=0.5*(np.exp(y2/2)*(x2-dot)+np.exp(x2/2)*(y2-dot))*dist2**(-(s+1)/2)
        est.append(val.mean())
    est=np.array(est); return est.mean(),est.std()/np.sqrt(reps-1)
for k,n2 in ((1,2),(1,3),(2,1),(2,2),(1,5)):
    f=formula(k,n2); d,e=direct(k,n2,N=2**19)
    print('k',k,'n2',n2,'s',k*n2,'formula %.6f direct %.6f +- %.6f'%(f,d,e))
for k,n2 in ((2,14),(2,15),(2,16),(2,20)):
    s=k*n2; print('k',k,'n2',n2,'s',s,'d',2*s,'T=%.6f'%(formula(k,n2)*(2**((s+1)/2)*gamma((s+1)/2))))
