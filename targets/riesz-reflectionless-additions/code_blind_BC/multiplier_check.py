# Curated by Paata Ivanisvili
# Direct quadrature of q_l^(xi) = int_R e^{-i xi t} |S^{d-2}| int_{-1}^1 q(t,c) P_l(c) (1-c^2)^{(d-3)/2} dc dt against the closed formula
#   (1/tau) Re[(tau-b+i xi) g_l(xi+ib)],  g_l(z)=C_tau G((l+tau+iz)/2)G((l+tau-iz)/2)/(G((l+d-tau+iz)/2)G((l+d-tau-iz)/2)).
import numpy as np
from scipy.special import gamma, eval_gegenbauer, loggamma
gx,gw=np.polynomial.legendre.leggauss(24)
def comp(pts):
    xs=[];ws=[]
    for a,b in zip(pts[:-1],pts[1:]):
        xs.append((a+b)/2+(b-a)/2*gx); ws.append((b-a)/2*gw)
    return np.concatenate(xs),np.concatenate(ws)
def Pl(l,d,c):
    nu=(d-2)/2
    return eval_gegenbauer(l,nu,c)/eval_gegenbauer(l,nu,1.0)
def ghat(z,l,d,tau):
    G=lambda w: np.exp(loggamma(w))
    C=np.pi**(d/2)*gamma(d/2-tau)/gamma(tau)
    return C*G((l+tau+1j*z)/2)*G((l+tau-1j*z)/2)/(G((l+d-tau+1j*z)/2)*G((l+d-tau-1j*z)/2))
def formula(xi,l,d,s,a):
    tau=(s-1)/2;b=a/2
    return ((tau-b+1j*xi)*ghat(xi+1j*b,l,d,tau)).real/tau
def direct(xi,l,d,s,a):
    area=2*np.pi**((d-1)/2)/gamma((d-1)/2)
    th,wth=comp(np.concatenate([[0.0],np.pi*2.0**(-np.arange(40,-1,-1.0))]))
    tt,wt=comp(np.concatenate([[0.0],2.0**(-np.arange(40,-1,-1.0)),np.arange(1.5,60,0.5)]))
    ang=wth*np.sin(th)**(d-2)*Pl(l,d,np.cos(th))
    tot=0.0
    for t,w in zip(tt,wt):
        D=4*np.sinh(t/2)**2+4*np.sin(th/2)**2
        # numerator 2cosh((1-a/2)t)-2c cosh(at/2), written without cancellation near (0,1)
        num=2*np.cosh((1-a/2)*t)-2*np.cosh(a*t/2)+4*np.sin(th/2)**2*np.cosh(a*t/2)
        if t>30: num=2*np.cosh((1-a/2)*t)-2*np.cos(th)*np.cosh(a*t/2)
        tot+=w*2*np.cos(xi*t)*area*np.sum(ang*num*D**(-(s+1)/2))
    return tot
if __name__=="__main__":
    for (d,s,a) in [(3,1.6,0.4),(5,3.2,1.7),(6,4.5,3.3),(9,5.3,4.2)]:
        for l,xi in [(0,0.7),(1,0.0),(1,1.3),(3,2.1),(6,4.0)]:
            x,y=direct(xi,l,d,s,a),formula(xi,l,d,s,a)
            print(d,s,a,l,xi,"direct %.10g formula %.10g  rel.diff %.1e"%(x,y,abs(x-y)/abs(y)))
