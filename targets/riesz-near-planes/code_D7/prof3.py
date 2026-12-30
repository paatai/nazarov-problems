# Curated by Paata Ivanisvili
# Profile (de,dp,la): r=e^{de l}-(de/la)e^{la l} for l<lz (maximum at l=0, zero at lz), r=0 for l>lz.
# dJ/dl = r - rho*r - c r', rho=dp e^{-dp h}dh (h>0), c=1/(la+dp): dJ/dl=B e^{de l} (l<lz), -dp M e^{-dp l} (l>lz).
# W=(1/pi) int_{y<0}(1-e^y)^{-1/2} (dJ/dl)(l+y)dy: exactly a power e^{de l} for l<lz, ~e^{-dp l} at infinity.
import numpy as np
from scipy.special import beta,betainc
def betaincc(a,b,x): return betainc(b,a,1-x)
class Prof:
    def __init__(o,de,dp,la):
        o.de,o.dp,o.la=de,dp,la; o.lz=np.log(la/de)/(la-de); o.c=1/(la+dp); o.B=de*(1/(de+dp)-o.c)
        o.M=np.exp((de+dp)*o.lz)/(de+dp)-(de/la)*np.exp((la+dp)*o.lz)/(la+dp); o.b=beta(de,.5)/np.pi; o.mass=np.exp(de*o.lz)/de-(de/la)*np.exp(la*o.lz)/la
        o.x,o.w=np.polynomial.legendre.leggauss(80); o.x=(o.x+1)/2; o.w=o.w/2
    def r(o,l): L=np.minimum(l,o.lz); return np.where(l<o.lz,np.exp(o.de*L)-(o.de/o.la)*np.exp(o.la*L),0.)
    def W(o,l):
        l=np.atleast_1d(np.asarray(l,float)); out=o.B*o.b*np.exp(o.de*np.minimum(l,o.lz)); i=l>o.lz
        if i.any():                                                          # exact: incomplete Beta functions, x=e^y, x0=e^{lz-l}
            x0=np.exp(o.lz-l[i]); a=-o.dp; S=(-x0**a*np.sqrt(1-x0)+(a+.5)*beta(a+1,.5)*betaincc(a+1,.5,x0))/a
            out[i]=(o.B*np.exp(o.de*l[i])*beta(o.de,.5)*betainc(o.de,.5,x0)-o.dp*o.M*np.exp(-o.dp*l[i])*S)/np.pi
        return out
    def J(o,l): return np.where(l<o.lz,o.B*np.exp(o.de*np.minimum(l,o.lz))/o.de,o.M*np.exp(-o.dp*np.maximum(l,o.lz)))
if __name__=="__main__":
    for a in ((.9,.3,2.),(.9,.3,1.1),(.85,.2,3.),(.9,.1,2.)):
        p=Prof(*a); l=np.array([-2,-.5,0,.3,p.lz-.01,p.lz+.01,p.lz+.2,p.lz+.5,p.lz+1,p.lz+2,p.lz+4,p.lz+8]); W=p.W(l); print(a,"lz %.3f B %.4f; J continuous at lz: %.5f %.5f"%(p.lz,p.B,p.J(p.lz-1e-9),p.J(p.lz+1e-9))); print("   W",np.round(W,4).tolist(),"kappa far",round(float(np.log(p.W(p.lz+8.1)/p.W(p.lz+8))[0]/.1),3))
