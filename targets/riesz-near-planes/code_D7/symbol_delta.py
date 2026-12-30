# Curated by Paata Ivanisvili
# Local (scale invariant) second order form at the centre of a k-plane for the field x|x|^{-a-1}, a=k-2 delta, and the density A_delta.
# psi=r^beta Y_l, beta=1-delta+i lam. Symbol divided by N_1 sqrt(pi/2). Check of the Fourier kernel S for k=1 by direct integration.
import numpy as np
from scipy.special import loggamma, gamma
def c(k,l,b):      # Lambda r^b Y_l = c r^(b-1) Y_l
    b=np.asarray(b,dtype=complex)
    return 2*np.exp(loggamma((l+1-b)/2)+loggamma((k+l+b)/2)-loggamma((k+l+b-1)/2)-loggamma((l-b)/2))
def symbol(k,l,delta,lam):
    a=k-2*delta; b=1-delta+1j*lam; bb=np.conj(b); d=lambda x:l*(l+k-2)-x*(x+k-2)
    t1=(1.5-delta)*2*c(k,l,b).real
    t2=-(d(b)*(c(k,l,b-2)-c(k,l,bb))).real/(a-1)
    t3=(2*delta-1)*2*gamma(1+a/2)*gamma(delta-.5)/gamma(delta-1)/gamma((a+1)/2) if abs(delta-.5)>1e-12 else 2*2*gamma(1+a/2)/gamma(-.5)/gamma((a+1)/2)
    t4=2*np.sqrt(np.pi)*gamma(delta+.5)/gamma(delta)*np.exp(loggamma(k/2+1-delta)-loggamma(k/2+.5-delta)).real/np.sqrt(2)/np.sqrt(np.pi/2)
    return t1+t2+t3+t4,(t1,t2,t3,t4)
def direct_check():
    al=0.7; g=lambda x:np.exp(-x*x/2)
    for name,psi in (("even",lambda x:np.exp(-al*x*x/2)),("odd",lambda x:x*np.exp(-al*x*x/2))):
        n=2400; L=12.; x=(np.arange(n)+.5)/n*2*L-L; h=x[1]-x[0]; w=(np.arange(20*n)+.5)*h/2; tot=0
        for sg in (1,-1):
            for ww in np.array_split(w,60):
                X,W=np.meshgrid(x,ww); Y=X-sg*W; dp=psi(X)-psi(Y)
                tot+=np.sum(.5*dp*(psi(X)*g(X)-psi(Y)*g(Y))/W**2-.5*dp**2*sg*W*(X*g(X)-Y*g(Y))/W**4)*h*h/2
        xi=np.linspace(-9,9,901)+1e-9; H=xi[1]-xi[0]; f=(np.exp(-xi**2/2/al)/np.sqrt(2*np.pi*al))*(1 if name=="even" else xi/al)
        A,B=np.meshgrid(xi,xi); q=np.abs(A-B); S=np.sqrt(np.pi/2)*np.exp(-q*q/2)*((abs(A)+abs(B))*(1-q*q/2-(abs(A)-abs(B))**2/2)+q**3)
        cst=2**(-1.)/gamma(1.)*(2*np.pi); print("k=1",name,"direct %.5f"%tot,"Fourier %.5f"%(cst*f @ S @ f*H*H))
if __name__=="__main__":
    direct_check()
    lam=np.r_[np.linspace(0,10,201),np.geomspace(10,300,60)]
    for k in (2,3,4,6,10,20,40,80):
        row=[]
        for de in (.05,.2,.35,.49,.6,.7,.8,.9,.97):
            v=[symbol(k,l,de,lam)[0]/(1+np.abs(b0)) for l in range(0,40) for b0 in [np.hypot(lam,l)]]
            v=np.array(v); i=np.unravel_index(v.argmin(),v.shape); row.append("%.3f(l%d,%.1f)"%(v.min(),i[0],lam[i[1]]))
        print("k",k,"min symbol/(1+|(lam,l)|) for delta=.05,.2,.35,.49,.6,.7,.8,.9,.97:"," ".join(row),flush=True)
