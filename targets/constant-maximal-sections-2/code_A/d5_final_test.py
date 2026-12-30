# Curated by Paata Ivanisvili
# pointwise test (no boxes) of  int_0^1 omega(s) max_sigma{...} ds < b sec(delta) Q(psi,delta)  with the rigorous upper bound of the kernel
import numpy as np, d5_phi as F, sys
na=160; ug=(np.arange(na)+0.5)/na
def agrid(Psi):   # a = arcsin s, graded near 0 and near Psi scale
    lo=min(1e-3,Psi/50); x=np.linspace(np.log(lo),np.log(np.pi/2),na+1); a=np.exp(x); return a
def LHS(Psi,Ts,beta,h,extra=True,nphi=240,withR=True):
    X=np.cos(Psi); b=3/16*np.sin(Psi); ed=agrid(Psi); a=0.5*(ed[1:]+ed[:-1]); s=np.sin(a); eps=a/3
    om=2+s**-2-3*s*s; w=np.diff(np.sin(ed))*om          # plus the part below ed[0]: E ~ s^2
    # sigma = -sin(phi), phi in [0, arcsin(2 sin eps)], graded quadratically
    q=np.linspace(0,1,nphi+1)**2; pm=np.arcsin(2*np.sin(eps)); L=np.zeros(len(Ts))
    for sgn in (-1,1):
        eta=sgn*pm[:,None]*q[None,:]; A=a[:,None]*np.ones_like(eta); f=F.Phi0(X,A,eta)
        if withR: f=f+F.v(1,X)*F.e(1,A,eta)+F.v(2,X)*F.e(2,A,eta)-sgn*F.Rbound(A,eta)
        sg=np.sin(np.abs(eta)); M=np.concatenate([np.zeros((na,1)),np.cumsum((f[:,1:]+f[:,:-1])/2*np.diff(sg,axis=1),1)],1)   # int_0^{|sigma|} Phi
        if sgn==-1: store=[]
        store.append((M,sg))
    for t,T in enumerate(Ts):
        E=np.zeros(na)
        for sgn,(M,sg) in zip((-1,1),store): E=np.maximum(E,(-sgn*T/2*M-(beta+2*h*T)*sg**2+b*sg**4).max(1))
        L[t]=np.sum(w*E)+E[0]/s[0]**2*np.sin(ed[0])
    return L
def Q(psi,d): return 319/320*(1-np.cos(d))-3/320*(np.cos(6*(psi+d))-np.cos(6*psi)*np.cos(d)+6*np.sin(6*psi)*np.sin(d))
def beta_h(psi,k): return 3/(4*np.pi)*(1-k*np.cos(6*psi)), (1-np.cos(3*psi))/8-3/(4*np.pi)*(psi-k/6*np.sin(6*psi))
if __name__=="__main__":
    np.set_printoptions(precision=3,suppress=True,linewidth=230); Ts=np.array([0.01,0.03,0.1,0.2,0.3,0.45,0.6,0.8,1.0,1.3,1.7])
    k=float(sys.argv[1]) if len(sys.argv)>1 else 0.4; mx=0
    for withR in (False,True):
        print("k",k,"with remainder bound",withR)
        for Psi in (0.02,0.05,0.1,0.2,0.35,0.5,0.7,0.9,1.1,1.3,1.5,1.7,1.9,2.1,2.3,2.5,2.7,2.9,3.0,3.08,3.12):
            psi=Psi/3; be,h=beta_h(psi,k); T=Ts[(np.arctan(Ts)<=np.pi/3-psi+1e-9)|(np.arange(len(Ts))==0)]; L=LHS(Psi,T,be,h,withR=withR); d=np.arctan(T); r=L/(3/16*np.sin(Psi)/np.cos(d)*Q(psi,d)); print("  Psi %.2f beta %.3f max %.3f"%(Psi,be,r.max()),r); mx=max(mx,r.max())
    print("max",mx)
