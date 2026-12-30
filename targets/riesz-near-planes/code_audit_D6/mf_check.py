# Curated by Paata Ivanisvili
# Mean field term with exact radial densities.  (1) check against the closed form for nu=|x|^{s-d}dx,
# (2) heuristic values T=J+MF for conical pieces (cap angle th0, a<|x|<b, unit density), J by Monte Carlo.
import numpy as np
from scipy.special import hyp1f1, ive, gammaln
from scipy.stats import chi2
from cone_mc import Jself, radial, capfrac
def MFg(s,d,rm,q,L=np.arange(-3,7,0.05)):
    """rm radii, q=weights of nu (not mu): nu-mass per bin, normalized so that sum q exp(-r^2/2)=1"""
    nd=d/2-1; a=rm[:,None];b=rm[None,:]; mu=q*np.exp(-rm*rm/2); val=0; h=L[1]-L[0]
    for l in L:
        t=np.exp(l); z=a*b/t
        lg=gammaln(d/2)+nd*np.log(2/z)+z-(a*a+b*b)/(2*t)-0.5*(s+1)*l
        val+=np.sum(mu[:,None]*q[None,:]*np.exp(lg)*(a*a*ive(nd,z)-a*b*ive(nd+1,z)))*h
    return val
if __name__=="__main__":
    for s,d in ((4,8),(6,20),(10,20)):
        e=np.exp(np.linspace(np.log(0.05),np.log(400),900)); rm=np.sqrt(e[1:]*e[:-1]); q=rm**s*np.log(e[1]/e[0]); q/=np.sum(q*np.exp(-rm**2/2))
        r2=chi2.ppf((np.arange(4000)+0.5)/4000,s); L=np.arange(-12,30,0.02); t=np.exp(L)
        th=np.array([hyp1f1((d-s)/2,d/2,-r2/2/x).mean() for x in t]); dth=np.gradient(th,L); k=(L>=-3)&(L<7)
        print('s',s,'d',d,'closed form %.4f   MF %.4f'%(np.sum(2*np.sqrt(t[k])*dth[k])*0.02,MFg(s,d,rm,q)),flush=True)
    for s in (15,16,18,20,24):
        for d in (60,):
            res=[]
            for deg in (35,45,55):
                for a in (np.sqrt(s)-2.5,np.sqrt(s)-2.0):
                    rr=radial(s,1.0,a,a+1e-9)
                    if rr is None: continue
                    b,m=rr; th0=np.deg2rad(deg)
                    e=np.linspace(a,b,161); rm=0.5*(e[1:]+e[:-1]); q=np.exp((s-1)*np.log(rm)-s/2*np.log(s)+s/2); q/=np.sum(q*np.exp(-rm**2/2))
                    J,er,_=Jself(s,th0,1.0,a,a+1e-9,b,n=60000)
                    M=MFg(s,d,rm,q); res.append((J+M,deg,a,b,J,er,M,1/(m*capfrac(s,th0))))
            res.sort(); print('s',s,'d',d,'T %.3f (angle %d a %.2f b %.2f J %.3f +- %.3f MF %.3f number of pieces %.2g)'%res[0],flush=True)
