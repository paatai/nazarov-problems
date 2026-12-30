# Curated by Paata Ivanisvili
# Second order form at a k-plane (s=k) for a general scale profile: field weight W(l), density part 2 int F dJ, F_sigma=E_sigma psi^2/(2 sigma).
# Validation: rotated planes (l=1, psi=x_1 exp(-al r^2/2), al->0) must give 0.
import numpy as np, sys
from scipy.special import gammaln
import plane_form_delta as P
from prof3 import Prof
r=P.r; dl=P.dl
def pre(k,pr):
    lv=np.linspace(-38,26,2561); d=lv[1]-lv[0]; v=np.exp(lv); W=pr.W(lv); Wp=np.gradient(W,d); Jl=np.where(lv<pr.lz,pr.B*np.exp(pr.de*np.minimum(lv,pr.lz)),-pr.dp*pr.M*np.exp(-pr.dp*np.maximum(lv,pr.lz)))
    i=np.searchsorted(lv,pr.lz); fr=(pr.lz-lv[i-1])/d; w=np.ones(len(lv)); wJ=w.copy()                                   # jump of Jl at lz: weight correction
    Jl[i-1]=pr.B*np.exp(pr.de*lv[i-1]); corr=np.zeros(len(lv)); corr[i-1]=(fr-.5)*Jl[i-1]*1.0; corr[i]=(.5-fr)*Jl[i]; Jl=Jl+corr
    z=(r*r)[:,None]/(2*v[None]); p=np.exp((k/2)*np.log(np.maximum(z,1e-300))-z-gammaln(k/2))
    h=(p*W*v**-.5).sum(1)*d; h2=(p*W*v**.5).sum(1)*d; Dh2=-2*(p*(Wp-.5*W)*v**-.5).sum(1)*d; Wd=(p*Jl/v).sum(1)*d
    rr=np.exp(np.linspace(np.log(1e-5),np.log(1e6),3400)); tau=P.tau; T=1+tau[None]; R2=(rr*rr)[:,None]; e=np.exp(-R2/2); PL=T**(-k/2)*np.exp(-R2/(2*T))*(k-(k*tau[None]/T+R2/T**2))
    L3=((e*(k-R2)-PL)*tau**(-.5)*P.dt/np.sqrt(2*np.pi)).sum(1); M3=np.exp(-(k/2)*np.log(2)-gammaln(k/2)+k*np.log(rr))*L3
    big=rr>60; M3[big]=M3[np.argmax(big)]*(rr[big]/rr[np.argmax(big)])**-3
    L3h2=np.array([(np.interp(np.log(x)-lv/2,np.log(rr),M3)*W/v).sum()*d for x in r]); return h,h2,Dh2,L3h2,Wd
def forms(k,l,fields,als,centred=True):
    h,h2,Dh2,L3h2,Wd=fields; m=r**(2*l)*dl; F=[P.lam_pair(a,k+2*l) for a in als]; f,L1,L2,L3f=[np.array([x[i] for x in F]) for i in range(4)]
    c=np.sqrt(np.pi/2); G=lambda A,B,w:(A*(w*m)) @ B.T; Q=c*(2*G(L1,f,h)+G(L1,f,Dh2)-G(L3f,f,h2)+G(L2,L1,h2)+G(f,f,L3h2))+G(f,f,Wd); N=G(f,f,h*(1/r+1))
    if l==0 and centred: u=(f*h*dl).sum(1); w=(L1*h*dl).sum(1)/(h*dl).sum(); Q=Q-2*c*np.outer(u,w)
    return (Q+Q.T)/2,(N+N.T)/2
def low(k,l,fields,als,nev=2):
    Q,N=forms(k,l,fields,als)
    if l==0: B=(np.eye(len(als))[:-1]-np.eye(len(als),k=1)[:-1]); Q=B @ Q @ B.T; N=B @ N @ B.T
    d=1/np.sqrt(np.diag(N)); Q=d[:,None]*Q*d; N=d[:,None]*N*d; ev,U=np.linalg.eigh(N); kp=ev>1e-7*ev.max(); U=U[:,kp]/np.sqrt(ev[kp]); return np.linalg.eigvalsh(U.T @ Q @ U)[:nev]
if __name__=="__main__":
    als=np.geomspace(1e-3,3e5,30); pr=Prof(.9,.3,2.); fl=pre(3,pr); a=np.array([1.,.1,.01,.001,1e-4]); Q,N=forms(3,1,fl,a); print("rotation check k=3:",np.round(np.diag(Q)/np.diag(N),4).tolist())
    for k in [int(x) for x in sys.argv[1].split(',')]:
        for q in ((.9,.3,2.),(.9,.1,1.2),(.97,.3,2.),(.97,.1,4.),(.8,.3,2.)):
            fl=pre(k,Prof(*q)); print("k",k,"(de,dp,la)",q,"lowest two, l=0..3:",[np.round(low(k,l,fl,als),3).tolist() for l in range(4)],flush=True)
