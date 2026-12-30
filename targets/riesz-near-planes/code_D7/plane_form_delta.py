# Curated by Paata Ivanisvili
# Full second order form at a k-plane (s=k), field X_delta (no matrix B), density A_delta, normal displacement psi, worst density correction.
# Position space, basis Y_l(x) exp(-al_j r^2/2). For delta<=1: psi(0)=0. Eigenvalues relative to N=int h(1/r+1)|psi|^2.
import numpy as np, sys
from scipy.linalg import eigh
lr=np.linspace(np.log(1e-4),np.log(60.),900); r=np.exp(lr); dl=lr[1]-lr[0]
ltau=np.linspace(-26,26,1041); tau=np.exp(ltau); dt=ltau[1]-ltau[0]
def lam_pair(al,K):                      # f, Lf, L^2 f, L^3 f for f=exp(-al r^2/2) in dimension K
    e=np.exp(-al*r*r/2); L2=(K*al-al**2*r*r)*e; T=1+al*tau[None,:]; R2=(r*r)[:,None]
    P=T**(-K/2)*np.exp(-al*R2/(2*T)); PL2=P*(K*al-al**2*(K*tau[None,:]/T+R2/T**2)); w=tau**(-.5)*dt/np.sqrt(2*np.pi)
    return e,((e[:,None]-P)*w).sum(1),L2,((L2[:,None]-PL2)*w).sum(1)
def forms(k,l,delta,als):
    K=k+2*l
    lv=np.linspace(-40,0,2001); v=np.exp(lv); dv=(lv[1]-lv[0])*np.r_[.5,np.ones(1999),.5]; z=(r*r)[:,None]/(2*v[None,:])
    # everything multiplied by r^k and by 2^(-k/2)/Gamma(k/2) to avoid overflow
    from scipy.special import gammaln
    lp=(k/2)*np.log(np.maximum(z,1e-300))-z-gammaln(k/2); p=np.exp(lp)
    h=(p*v**(delta-.5)*dv).sum(1); h2=(p*v**(delta+.5)*dv).sum(1); p1=p[:,-1]; Dh2=2*(p1-(delta-.5)*h)
    # Lambda^3 h2: 2 r^{2d-2-k} int_r^oo rho^{-2d+1+k} L3p1 d rho
    rr=np.exp(np.linspace(np.log(1e-4),np.log(1e5),3000)); T=1+tau[None,:]; R2=(rr*rr)[:,None]
    e=np.exp(-R2/2); PL=T**(-k/2)*np.exp(-R2/(2*T))*(k-(k*tau[None,:]/T+R2/T**2)); L3=((e*(k-R2)-PL)*tau**(-.5)*dt/np.sqrt(2*np.pi)).sum(1)
    nk=np.exp(-(k/2)*np.log(2)-gammaln(k/2)+k*np.log(rr)); g=nk*L3*rr**(2-2*delta)*np.log(rr[1]/rr[0]); cum=np.cumsum(g[::-1])[::-1]-g/2
    L3h2=2*r**(2*delta-2)*np.interp(lr,np.log(rr),cum)
    # W
    lt=np.linspace(-18,30,1601); s=np.exp(lt); d2=lt[1]-lt[0]; z=(r*r)[:,None]/2/s[None,:]; ps=np.exp((k/2)*np.log(np.maximum(z,1e-300))-z-gammaln(k/2))*s**(delta-1)*d2
    cumu=np.cumsum(ps,1)-ps/2; V=.5*s**(-delta)*cumu; i1=np.searchsorted(lt,0); V1=np.array([np.interp(0,lt,V[i]) for i in range(len(r))])
    tt=np.exp(np.linspace(-22,29,1500)); W=np.zeros(len(r)); lt1=np.log1p(tt)
    for i in range(len(r)): W[i]=np.sum((V1[i]-np.interp(lt1,lt,V[i]))*tt**(-.5))*(51/1499)
    m=r**(2*l)*dl; F=[lam_pair(a,K) for a in als]; f,L1,L2,L3f=[np.array([x[i] for x in F]) for i in range(4)]
    c=np.sqrt(np.pi/2); G=lambda A,B,w:(A*(w*m)) @ B.T
    Q=c*(2*G(L1,f,h)+G(L1,f,Dh2)-G(L3f,f,h2)+G(L2,L1,h2)+G(f,f,L3h2))+G(f,f,W); N=G(f,f,h*(1/r+1)); return (Q+Q.T)/2,(N+N.T)/2
def lowest(k,l,delta,als,nev=2):
    Q,N=forms(k,l,delta,als); d=1/np.sqrt(np.diag(N)) if l>0 else None
    if l==0: P=(np.eye(len(als))[:-1]-np.eye(len(als),k=1)[:-1]); Q=P @ Q @ P.T; N=P @ N @ P.T; d=1/np.sqrt(np.diag(N))
    Q=d[:,None]*Q*d; N=d[:,None]*N*d; ev,U=np.linalg.eigh(N); keep=ev>1e-7*ev.max(); U=U[:,keep]/np.sqrt(ev[keep]); return np.linalg.eigvalsh(U.T @ Q @ U)[:nev]
if __name__=="__main__":
    als=np.geomspace(3e-3,3e5,30)
    for k in [int(x) for x in sys.argv[1].split(',')]:
        for de in (.6,.7,.8,.9,1.0):
            print("k",k,"delta",de,"two lowest eigenvalues, l=0..4:",[np.round(lowest(k,l,de,als),3).tolist() for l in range(5)],flush=True)
