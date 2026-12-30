# Curated by Paata Ivanisvili
# l=0 with the centred test field X = X_delta - v eta, v=int X_delta dnu/int eta dnu  (int X dnu=0, as needed for a zero field).
# Correction in the second order form: -2 sqrt(pi/2) (int h psi/int eta) <Lambda psi, eta>.
import numpy as np, sys
import plane_form_delta as P
from plane_form_hor import hor_form,vert_form,Lfun,Sigma_table,norm
from scipy.special import gammaln
def hfun(k,delta):
    lv=np.linspace(-40,0,2001); v=np.exp(lv); dv=(lv[1]-lv[0])*np.r_[.5,np.ones(1999),.5]; z=(P.r**2)[:,None]/(2*v[None,:])
    return (np.exp((k/2)*np.log(np.maximum(z,1e-300))-z-gammaln(k/2))*v**(delta-.5)*dv).sum(1)     # times r^k
def run(k,delta,als,etas):
    Q,N=P.forms(k,0,delta,als); f=np.exp(-als[:,None]*P.r[None,:]**2/2); L1=np.array([P.lam_pair(a,k)[1] for a in als]); h=hfun(k,delta)
    B=(np.eye(len(als))[:-1]-np.eye(len(als),k=1)[:-1]); out=[]
    for e in etas:
        et=h if e=='h' else P.r**k*np.exp(-P.r**2/2/e**2)/e**k
        u=(f*h*P.dl).sum(1); w=(L1*et*P.dl).sum(1)/(et*P.dl).sum(); Co=-2*np.sqrt(np.pi/2)*np.outer(u,w); q=B @ (Q+(Co+Co.T)/2) @ B.T
        nn=B @ N @ B.T; d=1/np.sqrt(np.diag(nn)); q=d[:,None]*q*d; nn=d[:,None]*nn*d; ev,U=np.linalg.eigh(nn); kp=ev>1e-7*ev.max(); U=U[:,kp]/np.sqrt(ev[kp]); W,Z=np.linalg.eigh(U.T @ q @ U); out.append((e,np.round(W[:2],3).tolist()))
    return out
if __name__=="__main__":
    als=np.geomspace(3e-4,3e4,28)
    for k in [int(x) for x in sys.argv[1].split(',')]:
        for de in (.55,.65,.7,.8,.9,.98): print("k",k,"delta",de,"(width of eta,[lowest two])",run(k,de,als,('h',.3,.6,1.,1.7,3.)),flush=True)
