# Curated by Paata Ivanisvili
# fast direct check of the multiplier formula 2Re[Q(k-i tau) M_l^{(k)}(tau)] for polynomial Q (derivative atoms at 1, mirrored at 0)
# direct: b_l(tau) = int beta_l(t) cos(tau t) dt,  beta_l(t)=|S^{d-2}| int_0^pi beta(t,cos ph) G_l(cos ph) sin^{d-2} ph dph
import numpy as np, math
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma, eval_gegenbauer
from mult import mult
LD=np.longdouble
xg,wg=leggauss(60)
def comp(f,edges):
    s=0
    for a,b in zip(edges[:-1],edges[1:]):
        x=(b-a)/2*xg+(a+b)/2; s=s+np.sum(wg*f(x),axis=-1)*(b-a)/2
    return s
def kern_half(p,q,c,s,k,q0,q1,q2):
    p=LD(p);q=LD(q);c=np.asarray(c,dtype=LD); g=LD(s-k)
    def f(la):
        la=LD(la)
        N=q*q+la*la*p*p-2*la*p*q*c; N1=2*la*p*p-2*p*q*c; N2=2*p*p; a=-g/2
        return N**a, a*N**(a-1)*N1, a*(a-1)*N**(a-2)*N1**2+a*N**(a-1)*N2
    u1,d1,dd1=f(1); u0,d0,dd0=f(0)
    # eta = sum_j a_j delta_1^{(j)} - reflected; q_j=j! a_j ; reflected coefficient (-1)^j
    return p**(-LD(s)-LD(k))*(q0*(u1-u0)+q1*(d1+d0)+q2/2*(dd1-dd0))
def G(l,c,d):
    lam=(d-2)/2
    return eval_gegenbauer(l,lam,np.asarray(c,float))/eval_gegenbauer(l,lam,1.0)
def direct(l,tau,k,qs,s,d,T=10.0,n=700):
    Sd2=2*math.pi**((d-1)/2)/gamma((d-1)/2)
    def beta_l(t):
        p,q=np.exp(t/2),np.exp(-t/2)
        def F(ph):
            c=np.cos(ph)
            v=(kern_half(p,q,c,s,k,*qs)+kern_half(q,p,c,s,k,*qs)).astype(float)
            return v*G(l,c,d)*np.sin(ph)**(d-2)
        a=min(abs(t),1.0)
        ed=np.concatenate([a*np.array([0,.02,.1,.3,.6,1.0]),np.linspace(a,math.pi,7)[1:]])
        return Sd2*comp(F,ed)
    # integrate over t with graded grid; symmetric in t
    ted=np.concatenate([[1e-7],np.geomspace(1e-4,0.3,14),np.linspace(0.3,T,24)[1:]])
    tot=0; vals=[]
    for a,b in zip(ted[:-1],ted[1:]):
        x=(b-a)/2*xg+(a+b)/2
        bv=np.array([beta_l(t) for t in x]); vals.append((x,bv))
        tot+=np.sum(wg*bv*np.cos(tau*x))*(b-a)/2
    # exponential tail fit from the last panel
    x,bv=vals[-1]
    r=np.log(abs(bv[-1]/bv[0]))/(x[-1]-x[0]) if bv[0]*bv[-1]>0 else -1.0
    # tail int_T^inf A e^{r(t-T)}cos(tau t)dt
    A=bv[-1]*np.exp(r*(T-x[-1]))
    tail=A*np.real(np.exp(1j*tau*T)/(-(r+1j*tau)))
    return 2*(tot+tail), 2*tail
if __name__=="__main__":
    for (d,s,k) in [(6,3.5,2.5),(7,4.0,2.5),(8,4.2,2.3)]:
        q2=-1.0; q0=q2*k*(k-1)/(k-2); qs=(q0,-q0/2,q2)
        Q=lambda w:q0*(1-w/2)+q2*w*(w-1)/2
        for l in (0,1,2,3,4):
            for tau in (0.5,2.0):
                a,tail=direct(l,tau,k,qs,s,d); e=float(mult(l,tau,k,Q,s,d))
                print(d,s,k,l,tau,round(a,5),round(e,5),'ratio',round(a/e,5),'tail',round(tail,5),flush=True)
