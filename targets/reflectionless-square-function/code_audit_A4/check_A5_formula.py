# Curated by Paata Ivanisvili
# Audit of constructor_A5.md, Theorem A5.1, and of the trace rule behind Proposition A4.3. Own code, evidence only.
# (1) I(c) = 2 int_0^oo K_kappa(r omega, omega') r dr straight from the kernel (no use of F_1, F_2, J) against Delta(kappa).
#     By K(1/r,c) = r^{2 sigma} K(r,c) only r >= 1 is used; differences are computed with expm1/log1p.
# (2) Trace rule, free of d: int_0^oo int_{-1}^1 K(r,c) r^{sigma-1} (1-c^2)^{(sigma-3)/2} dc dr = 0 for S + (any homogeneous null part).
import numpy as np
from math import gamma, pi
def setup(s,k):
    sg=s+k/2; tau=sg-2; e=1-s-k; ze=-e/2; psi0=(1-k/2)/(-e); B=gamma(sg-ze)*gamma(ze)/gamma(sg)
    v=np.arange(-700,700,.5); y=np.exp(v); V=np.log(abs(tau)/(-e*B)*np.abs(np.tanh(.5*tau*np.log1p(y)))*.5)+(sg-ze)*v     # log of V(y)dy (V has the sign of tau^2), y=e^v
    return dict(s=s,k=k,sg=sg,tau=tau,e=e,ze=ze,psi0=psi0,B=B,V=V,y=y)
def dh(P,x2,z2,d2):               # h(sqrt z2) - h(sqrt x2), z2 = x2 + d2, z2 and d2 both given accurately
    near=np.abs(d2)<.5*x2; L=np.where(near,np.log1p(np.where(near,d2/x2,0)),np.log(z2/x2))
    a=P['psi0']*x2**(P['e']/2)*np.expm1(P['e']/2*L); b=np.empty_like(x2)
    for i in range(0,x2.size,1500):
        X=P['y']+x2[i:i+1500,None]; Z=P['y']+z2[i:i+1500,None]; D=d2[i:i+1500,None]/X; n=np.abs(D)<.5
        b[i:i+1500]=np.where(n,np.exp(P['V']-P['sg']*np.log(X))*np.expm1(-P['sg']*np.log1p(np.where(n,D,0))),np.exp(P['V']-P['sg']*np.log(Z))-np.exp(P['V']-P['sg']*np.log(X))).sum(1)
    return a,b
def kernel(P,t,al):               # r=e^t>=1, angle al; returns S, null part of [A], additional null part of A5, and u
    s,e,sg=P['s'],P['e'],P['sg']; r=np.exp(t); m=np.expm1(t); v=2*np.sin(al/2)**2                # m=r-1, v=1-c
    u2=m*m+2*r*v; n=m*np.expm1(-s*t)+v*(r**-s+r); S=.5*np.sign(n)*np.exp(np.log(np.abs(n))+(e/2-1)*np.log(u2))
    a1,b1=dh(P,np.exp(-2*t),u2*np.exp(-2*t),(m*m-1+2*r*v)*np.exp(-2*t)); a2,b2=dh(P,r*r,u2,1-2*r*(1-v))
    q=lambda v: np.sign(v)*np.exp(-2*sg*t+np.log(np.abs(v)+1e-300))      # r^{-2 sigma} v without underflow
    return S,.5*(q(a1)+a2),.5*(q(b1)+b2),np.sqrt(u2)
def Delta(P):
    v=np.arange(-300,300,.05); y=np.exp(v); t=P['tau']; z=P['ze']; f=y**(1-z)*np.where(v>0,y**t*np.expm1(t*np.log1p(1/y)),(1+y)**t-y**t)/(1+(1+y)**t)
    y0=np.exp(-300.); tail=.5*(y0**(1-z)/(1-z)-y0**(1-z+t)/(1-z+t))
    return -t/((P['sg']-1)*(-P['e'])*P['B'])*(f.sum()*.05+tail)
def grid(al,T,h=.02):             # t = al*sinh(x) >= 0
    x=np.arange(h/2,np.arcsinh(T/al),h); return al*np.sinh(x),al*np.cosh(x)*h
if __name__=="__main__":
    print("(1) I(c) for c=-0.95,-0.3,0.2,0.6,0.95 against Delta(kappa); last column: relative spread of I(c) for the null part of [A] alone")
    for s,k in ((1.4,1.5),(1.4,1.25),(1.4,.8),(1.45,1.5),(1.2,1.7),(1.1,1.2),(1.35,1.45)):
        P=setup(s,k); D=Delta(P); full=[]; old=[]
        for c in (-.95,-.3,.2,.6,.95):
            # tails r^{-(2-s)}, r^{-(s-1)}, r^{-(s+k-2)}, r^{-(3-s-k)}; the last one is slow for s+k close to 3
            al=np.arccos(c); t,w=grid(al,75/min(2-s,s-1,s+k-2,3-s-k)); t,w=t[t<290],w[t<290]; S,N,N5,u=kernel(P,t,al)
            W=(np.exp(2*t)+np.exp((2*P['sg']-2)*t))*w; full.append(2*((S+N+N5)*W).sum()); old.append(2*((S+N)*W).sum())
        print("s=%.2f kappa=%.2f tau=%+.3f  Delta=%.8f  max rel. deviation %.1e   | [A] alone: I from %.4f to %.4f"%(s,k,P['tau'],D,max(abs(a/D-1) for a in full),min(old),max(old)),flush=True)
    print("(2) trace rule: integrals of S, null part of [A], extra null part of A5, a random null part; integrals of the absolute values in brackets")
    x=np.arange(-4.4,4.4,.1); E1=np.exp(-pi*np.sinh(x)); a=pi/(1+E1); b=pi*E1/(1+E1); wa=.1*pi*pi*np.cosh(x)*E1/(1+E1)**2; sa=np.sin(np.minimum(a,b))
    rng=np.random.default_rng(3)
    for s,k in ((1.4,1.5),(1.4,.8),(1.2,1.7),(1.8,.9)):
        P=setup(s,k); sg=P['sg']
        while True:
            al_,be_=rng.uniform(.3,sg-.2,2); ga_=2*sg-al_-be_
            if .3<ga_<sg-.2: break
        tot=np.zeros(4); ab=np.zeros(4); E=lambda p,q,r: r**-ga_*(p**-al_*q**-be_+p**-be_*q**-al_)
        for ai,wi,si in zip(a,wa,sa):
            t,w=grid(ai,40/min(k/2,1-k/2,.2),.1); t,w=t[t<150],w[t<150]; S,N,N5,u=kernel(P,t,ai); r=np.exp(t)
            R=2*E(r,1.,u)-E(r,u,1.)-E(1.,u,r); fac=2*np.exp(sg*t)*w*wi*si**(sg-2)
            for j,K in enumerate((S,N,N5,R)): tot[j]+=(K*fac).sum(); ab[j]+=(abs(K)*fac).sum()
        print("s=%.2f kappa=%.2f exps (%.2f,%.2f,%.2f): "%(s,k,al_,be_,ga_)+", ".join("%.1e [%.2g]"%(tot[j],ab[j]) for j in range(4)),flush=True)
