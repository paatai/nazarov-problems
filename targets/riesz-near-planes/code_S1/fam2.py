# Curated by Paata Ivanisvili
# layered family for large k: nu=|x|^{-eps}[1+f(|x|)(psi(x_1)-1)]dx in R^k, s=k-eps, f=1-h, h supported in r<sqrt(k)+W
# psi: periodic, period l, uniform on intervals of width w (w=0: atoms)
import numpy as np, sys
from scipy.special import gammaln
from bess import logLam, ratLam
xg,wg=np.polynomial.legendre.leggauss(60)
def gas(k,eps,r,tau):
    # Theta0(r,tau)= b tau^{eps/2} E|x+sqrt(tau)N|^{-eps}, and x.grad Theta0 ; via |y|^{-eps}=c int a^{eps/2-1}e^{-a|y|^2/2}da, a=v^{2/eps}
    # scale a by 1/(k tau + r^2)
    r=np.atleast_1d(r)[:,None]; sc=1.0/(k*tau+r*r)
    # v in (0,vm), a=sc*v^{2/eps}, a upto 80*sc
    vm=(80.0)**(eps/2); v=vm*(xg+1)/2; ww=wg*vm/2
    a=sc*v**(2/eps)
    lg=-0.5*k*np.log1p(a*tau)-a*r*r/(2*(1+a*tau))
    val=(np.exp(lg)*ww).sum(1)*sc[:,0]**(eps/2)*(2/eps)
    dval=(np.exp(lg)*(-a*r*r/(1+a*tau))*ww).sum(1)*sc[:,0]**(eps/2)*(2/eps)
    # norm: 1/(2^{eps/2}Gamma(eps/2)) ; b = 1/E|N|^{-eps}=2^{eps/2}Gamma(k/2)/Gamma((k-eps)/2)
    ln=-gammaln(eps/2)+gammaln(k/2)-gammaln((k-eps)/2)+eps/2*np.log(tau)
    return val*np.exp(ln), dval*np.exp(ln)
def build(k,eps,taus,W=6.0,dr=0.03,dc=0.2):
    q=np.sqrt(k); s=k-eps
    rf=np.arange(max(dr,q-W),q+W,dr); rc=np.arange(rf[0],q+W+dc,dc)
    lw=(s-1)*np.log(rf)-rf**2/2; mu=np.exp(lw-lw.max()); mu/=mu.sum()
    B=np.zeros((len(rf),len(rc))); idx=np.clip(np.searchsorted(rc,rf)-1,0,len(rc)-2)
    t=np.clip((rf-rc[idx])/(rc[idx+1]-rc[idx]),0,1); B[np.arange(len(rf)),idx]=1-t; B[np.arange(len(rf)),idx+1]+=t
    logom=np.log(2)+0.5*k*np.log(np.pi)-gammaln(k/2)
    lb=eps/2*np.log(2)+gammaln(k/2)-gammaln((k-eps)/2)
    R=rf[:,None];Rp=rf[None,:]
    T0=[];D0=[];K0=[];K1=[]
    for tau in taus:
        g0,d0=gas(k,eps,rf,tau); T0.append(g0); D0.append(d0)
        w=R*Rp/tau
        lP=-0.5*k*np.log(2*np.pi*tau)-(R**2+Rp**2)/(2*tau)+logom+(k-1-eps)*np.log(Rp)+logLam(k,w)+lb+eps/2*np.log(tau)
        P=np.exp(lP)*dr
        K0.append(P @ B)                                   # P_tau(|y|^-eps h) normalized as Theta
        K1.append((P*(R*Rp*ratLam(k,w)-R**2)/tau) @ B)      # x.grad of it
    return dict(k=k,eps=eps,taus=taus,rf=rf,rc=rc,mu=mu,B=B,T0=np.array(T0),D0=np.array(D0),K0=np.array(K0),K1=np.array(K1))
def psi_stats(ell,w,taus,nq=4000):
    # sup P_tau psi and E_psi P_tau psi for periodic interval measure (mean 1)
    from scipy.special import erf
    j=np.arange(-40,41)*ell
    sup=[];av=[]
    for t in taus:
        if w<1e-9:
            v=(ell/np.sqrt(2*np.pi*t)*np.exp(-j**2/(2*t))).sum(); sup.append(v);av.append(v)
        else:
            s2=np.sqrt(2*t)
            F=lambda z:(0.5*(erf((z-j[:,None]+w/2)/s2)-erf((z-j[:,None]-w/2)/s2))).sum(0)*ell/w
            z=(np.arange(200)+0.5)/200*w-w/2
            sup.append(F(np.array([0.0]))[0]); av.append(F(z).mean())
    return np.array(sup),np.array(av)
def quadform(D,W):
    # G(h)= sum_tau W_tau H_f(tau), H=E_mu[(1-h)(D0-K1 h)], in the variables h on rc -> returns const, lin, S (sym)
    mu=D['mu'];B=D['B']
    c0=(W[:,None]*D['D0']*mu).sum(); 
    lin=-(np.einsum('t,tr,r->r',W,D['D0'],mu) @ B)-np.einsum('t,r,trc->c',W,mu,D['K1'])
    M=B.T @ np.einsum('t,r,trc->rc',W,mu,D['K1'])
    return c0,lin,(M+M.T)/2
def maxbox(lin,S,starts,it=6000):
    L=max(np.abs(np.linalg.eigvalsh(S)).max()*2,1e-12);best=(-1e9,None)
    for x in starts:
        for i in range(it):
            y=np.clip(x+(lin+2*S @ x)/L,0,1)
            if np.abs(y-x).max()<1e-9:break
            x=y
        v=lin @ x+x @ S @ x
        if v>best[0]:best=(v,x)
    return best
def Ipos(k,eps):
    s=k-eps;q=np.sqrt(s);r=np.linspace(max(1e-3,q-7),q+7,161);lw=(s-1)*np.log(r)-r*r/2;mu=np.exp(lw-lw.max());mu/=mu.sum()
    x,w=np.polynomial.legendre.leggauss(60); tot=0
    F=lambda v: 2*(1-mu @ gas(k,eps,r,v*v)[0])
    for a,b in ((0,.1),(.1,1),(1,5)):
        for xi,wi in zip(x,w): tot+=wi*(b-a)/2*F((b-a)/2*xi+(a+b)/2)
    for xi,wi in zip(x,w):
        u=(xi+1)/2*0.2; tot+=wi*0.1*F(1/u)/u**2
    return tot
def run(k,eps,params,verbose=True,W=6.0):
    taus=np.exp(np.linspace(np.log(0.0012),np.log(4),50));dl=np.log(taus[1]/taus[0])
    D=build(k,eps,taus,W=W); Ip=Ipos(k,eps); res=[]
    n=len(D['rc']);z=(D['rc']-np.sqrt(k))
    starts=[0.5*(z<a) for a in (-1,0,1,2)]+[np.clip(0.6-0.3*z,0,1)]
    for (ell,w) in params:
        sup,av=psi_stats(ell,w,taus)
        # small tau part below taus[0]: add local contribution by extending W of first point (tau^{1/2} law)
        Wt=np.sqrt(taus)*(av-1)*dl; Wt[0]+=2*np.sqrt(taus[0])*(av[0]-1)*(0.5/(0.5+eps/2) if w>0 else 1)-0.5*Wt[0]*0
        c0,lin,S=quadform(D,Wt)
        v,h=maxbox(lin,S,starts); G=c0+v
        f=1-h
        th=(D['T0']+(sup-1)[:,None]*(D['T0']-np.einsum('trc,c->tr',D['K0'],h)))
        # restrict the check to |x| in the window center (outer edge effects excluded)
        con=th[:, (D['rf']<np.sqrt(k)+W-1)].max()
        res.append((Ip-G,Ip,G,con,ell,w,h))
        if verbose: print(k,eps,'l=%.2f w=%.2f'%(ell,w),'Ipos=%.4f G=%.4f I/c=%.4f maxTheta=%.4f'%(Ip,G,Ip-G,con),flush=True)
    return res,D
if __name__=="__main__":
    ks=[int(float(v)) for v in sys.argv[1].split(',')]
    for k in ks:
        run(k,1.0,[(np.sqrt(2*np.pi)*m,0.0) for m in (0.5,0.6,0.7,0.8,0.9)])
