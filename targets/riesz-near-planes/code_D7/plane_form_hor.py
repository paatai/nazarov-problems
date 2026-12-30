# Curated by Paata Ivanisvili
# l=0: density comparisons with neighbouring centres (z,1) instead of (0,t):  int [V(0,1)-V(z,1)] dsigma(z), sigma^ = Sigma = f^/phi^.
import numpy as np, sys
from scipy.special import gammainc, gamma, gammaln
import plane_form_delta as P
def Sigma_table(delta):
    ls=np.linspace(-30,30,601); s=np.exp(ls); lt=np.linspace(-34,34,1361); tau=np.exp(lt); dt=lt[1]-lt[0]
    fh=lambda x:np.where(x<1e-6,1-delta/(delta+1)*x,gamma(delta+1)*np.exp(-delta*np.log(np.maximum(x,1e-300)))*gammainc(delta,x))
    out=np.array([np.sum(tau**(-.5)*(1-fh(x*(1+tau))/fh(x)))*dt for x in s]); return ls,out
def Lfun(k,delta,tab):
    ls,Sg=tab; u,w=np.linspace(-14,np.log(k/2+60+8*np.sqrt(k)),700,retstep=True); G=np.exp(u); wt=np.exp(k/2*u-G-gammaln(k/2))*w; wt/=wt.sum()
    lg=np.linspace(-16,30,900); val=np.array([np.sum(wt*np.exp(np.interp(x+u,ls,np.log(np.maximum(Sg,1e-300))))) for x in lg])
    return lambda g:np.exp(np.interp(np.log(g),lg,np.log(val)))
def hor_form(k,delta,als,L):
    lv=np.linspace(-40,0,1601); v=np.exp(lv); dv=(lv[1]-lv[0])*np.r_[.5,np.ones(1599),.5]; n=len(als); H=np.zeros((n,n))
    for i in range(n):
        for j in range(i,n):
            a,b=als[i],als[j]; be=a+b
            t=(1+be*v)**(-k/2)*L(be/(1+be*v))-(1+b*v)**(-k/2)*L(a+b/(1+b*v))-(1+a*v)**(-k/2)*L(b+a/(1+a*v))+L(be)
            H[i,j]=H[j,i]=.5*delta*np.sum(v**(delta-1)*t*dv)
    return H/delta            # same normalization as W in plane_form_delta (factor delta^{-1})
def run(k,delta,als,show=False):
    Q,N=P.forms(k,0,delta,als)
    # split Q into self part and vertical density part: recompute with W only
    Qv=vert_form(k,delta,als); S=Q-Qv; H=hor_form(k,delta,als,Lfun(k,delta,Sigma_table(delta)))*norm(k)
    B=(np.eye(len(als))[:-1]-np.eye(len(als),k=1)[:-1]); out=[]
    for th in (1,.75,.5,.25,0):
        q=B @ (S+th*Qv+(1-th)*H) @ B.T; nn=B @ N @ B.T; d=1/np.sqrt(np.diag(nn)); q=d[:,None]*q*d; nn=d[:,None]*nn*d
        ev,U=np.linalg.eigh(nn); kp=ev>1e-7*ev.max(); U=U[:,kp]/np.sqrt(ev[kp]); w,Z=np.linalg.eigh(U.T @ q @ U); out.append((th,np.round(w[:2],3).tolist()))
        if show and th in (1,0):
            c=B.T @ (d*(U @ Z[:,0])); f=np.exp(-als[:,None]*P.r[None,:]**2/2); psi=c @ f; idx=[np.argmin(abs(P.r-x)) for x in (1e-4,1e-3,.01,.03,.1,.3,.6,1,1.5,2.5,4,8)]; print("   psi/max at r=1e-4,.001,.01,.03,.1,.3,.6,1,1.5,2.5,4,8:",np.round(psi[idx]/abs(psi).max(),3).tolist())
    return out
def norm(k):   # forms() uses p_v multiplied by (2 pi)^{k/2} 2^{-k/2}/Gamma(k/2), and measure r^{k-1}dr: int p_v |S| r^{k-1}dr=1 -> factor 1/2
    return .5
def vert_form(k,delta,als):
    lt=np.linspace(-18,30,1601); s=np.exp(lt); d2=lt[1]-lt[0]; z=(P.r*P.r)[:,None]/2/s[None,:]; ps=np.exp((k/2)*np.log(np.maximum(z,1e-300))-z-gammaln(k/2))*s**(delta-1)*d2
    V=.5*s**(-delta)*(np.cumsum(ps,1)-ps/2); V1=np.array([np.interp(0,lt,V[i]) for i in range(len(P.r))]); tt=np.exp(np.linspace(-22,29,1500)); lt1=np.log1p(tt)
    W=np.array([np.sum((V1[i]-np.interp(lt1,lt,V[i]))*tt**(-.5))*(51/1499) for i in range(len(P.r))]); f=np.exp(-als[:,None]*P.r[None,:]**2/2); return (f*(W*P.dl)) @ f.T
if __name__=="__main__":
    als=np.geomspace(3e-3,3e4,24)
    for k in [int(x) for x in sys.argv[1].split(',')]:
        for de in (.7,.8,.9): print("k",k,"delta",de,"(theta,[lowest two])",run(k,de,als,show=(de==.8)),flush=True)
