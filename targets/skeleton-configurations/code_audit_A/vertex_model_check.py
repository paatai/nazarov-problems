# Curated by Paata Ivanisvili
# Audit check of Section 3-4 (vertex model, sublevel set, gluing zone). Floating point, evidence only.
#   P_d = (1+xi^d)^(2/d), m_d = |xi|^2 - Re P_d, theta/delta^2 = (1/2-eps) m_d near a vertex.
import numpy as np
eps=0.05
def P(x,d): return np.exp((2.0/d)*np.log(1+x**d)) if d>2 else 1+x**2
print(" d   mu_d   min m_d at the cuts  | in {m_d<mu/3}: min angular gap to a cut (|xi|>=1), max |Im xi_k| (|xi|<=60) | max(q'-2x), min q''  | sup|D^j(P-xi^2)|, j=0..3 on the half strip")
for d in list(range(2,13))+[20,40]:
    mu=min(1.0,1-np.cos(2*np.pi/d)) if d>2 else 1.0
    # polar grid of one half sector 0<=arg<=pi/d
    a=np.linspace(0,np.pi/d*(1-1e-9) if d>2 else np.pi/2,1501)
    s=np.concatenate([np.linspace(1e-3,3,3000),np.linspace(3,60,3000)])
    A,S=np.meshgrid(a,s); Z=S*np.exp(1j*A); M=S**2-P(Z,d).real
    low=M<mu/3
    cut=np.min(M[S[:,0]>=1.0,-1]) if d>2 else np.nan
    gap=np.min((np.pi/d-A)[low&(S>=1)]) if d>2 else np.nan
    im=np.max(np.abs(Z.imag)[low])
    # ray
    x=np.linspace(0,30,300001); y=x**d/(1+x**d) if d*np.log10(30)<300 else np.where(x>1,1/(1+x**(-d*1.0)),x**d/(1+x**d))
    q1=2*x*y**((d-2)/d); q2=2*y**((d-2)/d)*((d-1)-(d-2)*y)
    # derivatives of P-xi^2 in the strip x>=0, |eta|<=kappa (kappa=0.5 sin(pi/d)) by Cauchy differences
    kap=0.5*np.sin(np.pi/d) if d>2 else 0.5
    xs=np.linspace(0,12,2401); sup=[]
    et=np.linspace(-kap,kap,21); X,E=np.meshgrid(xs,et); W=X+1j*E; rad=0.2*np.sin(np.pi/d) if d>2 else 0.3
    th=2*np.pi*np.arange(16)/16
    vals=np.array([P(W+rad*np.exp(1j*t),d)-(W+rad*np.exp(1j*t))**2 for t in th])
    from math import factorial
    for j in range(4):
        dj=np.mean(vals*np.exp(-1j*j*th)[:,None,None],axis=0)*factorial(j)/rad**j; sup.append(np.max(np.abs(dj)))
    print("%2d  %.4f  %8.4f | gap %.4f of %.4f, |Im| %.3f | %.1e, %.4f | %s"%(d,mu,cut,gap,np.pi/d,im,np.max(q1-2*x),np.min(q2),np.array2string(np.array(sup),precision=2)))
# gluing zone: u_1(t,0) and d_n^2 u_1 on the ray, delta small; r=1/8
r=0.125
def sm(t):
    t=np.clip(t,0,1); f=lambda u: np.where(u>0,np.exp(-1/np.maximum(u,1e-300)),0); return f(t)/(f(t)+f(1-t))
chi=lambda s: 1-sm((s-1.25)/0.5)
for d in (2,3,4,7,12):
    for de in (r/5,r/20,r/100):
        rho=np.linspace(1e-6,3*r,400001); x=rho/de
        q=np.where(x>1,x**2*np.exp((2/d)*np.log1p(np.minimum(x,1e8)**(-1.0*d))),np.exp((2/d)*np.log1p(np.minimum(x,1)**d)))
        u=-eps*rho**2+(0.5-eps)*chi(rho/r)*(de**2*q-rho**2)
        du=np.gradient(u,rho)[10:-10]
        # normal second derivative by finite differences across the ray
        n=1e-3*de; z=(rho+1j*n)/de
        uv=lambda z: de**2*(-0.5*np.abs(z)**2+(0.5-eps)*(np.where(np.abs(z)>1,(z**2*np.exp((2/d)*np.log1p(1/np.where(np.abs(z)>1,z,2)**d))).real,np.exp((2/d)*np.log1p(np.where(np.abs(z)>1,0,z)**d)).real)))
        ue=lambda nn: -eps*rho**2-(1-eps)*nn**2
        f=lambda nn: ue(nn)+chi(rho/r)*(uv((rho+1j*nn)/de)-ue(nn))
        nn2=(f(n)-2*f(0)+f(-n))/n**2
        k=slice(2000,-10)
        print("d=%2d delta=r/%-3d  max of (d_rho u_1 + 2 eps rho): %.2e (must be <=0)   max d_n^2 u_1 on the ray: %.3f (must be <= -1 up to O(delta^2))"%(d,round(r/de),np.max(du+2*eps*rho[10:-10]),np.max(nn2[k])))
