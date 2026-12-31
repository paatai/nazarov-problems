# Curated by Paata Ivanisvili
# "True" objects for Sigma = [-(1-q)-k/2,-k/2] u [k/2,q+k/2]: Martin function u_Sigma, harmonic measure of the gap,
# H_*, and comparison with every bound of Section 6 and with (FI) itself.  Floating point, no use of cert_FI.py.
import numpy as np
from scipy.fft import dct
from scipy.optimize import minimize_scalar

def a(D): return 2*np.sqrt(D*(1+D))/(1+2*D)

class Two:
    def __init__(s,q,k,n=None):
        s.q,s.k=q,k
        p=[-(1-q)-k/2,-k/2,k/2,q+k/2]; s.p=p; s.R=p[3]
        if n is None:
            eps=k/max(1-q,q); n=int(min(60000,max(400,60/np.sqrt(8*eps))))
        s.n=n
        th=(np.arange(n)+0.5)*np.pi/n; s.th=th
        c1,h1=(p[0]+p[1])/2,(p[1]-p[0])/2; c2,h2=(p[2]+p[3])/2,(p[3]-p[2])/2
        # distance forms avoid cancellation near the gap: 1-cos = 2 sin^2(th/2)
        s.x1=c1+h1*np.cos(th); s.x2=c2+h2*np.cos(th)
        d1=2*h1*np.sin(th/2)**2                     # p1-x1
        d2=2*h2*np.cos(th/2)**2                     # x2-p2
        s.d2=d2
        w1=1/np.sqrt((k+d1)*(k+q+d1)); w2=1/np.sqrt((k+d2)*(1-q+k+d2)); s.w1,s.w2=w1,w2
        # monic quadratic with zero integral over both components (variable = distance t from the centre of the gap)
        M=np.array([[np.mean(w1*s.x1),np.mean(w1)],[np.mean(w2*s.x2),np.mean(w2)]])
        r=-np.array([np.mean(w1*s.x1**2),np.mean(w2*s.x2**2)])
        s.b,s.c=np.linalg.solve(M,r)
        f1=-(s.x1**2+s.b*s.x1+s.c)*w1; f2=(s.x2**2+s.b*s.x2+s.c)*w2
        s.u1=s.integ(f1); s.u2=s.integ(f2)
        # harmonic measure of the gap: derivative const/sqrt|P|
        g=w2/np.mean(w2)/np.pi; s.om=s.integ(g,True)
        s.per=np.mean(w1)/np.mean(w2)               # must be 1
    def integ(s,f,lin=False):
        n=s.n; c=dct(f,type=2)/n; c[0]/=2; m=np.arange(1,n)
        # u(theta)=c0*theta+sum c_m sin(m theta)/m at theta=(j+1/2)pi/n
        from scipy.fft import dst
        coef=np.zeros(n); coef[:n-1]=c[1:]/m
        v=dst(coef,type=3)/2+coef[n-1]*0
        return c[0]*s.th+v
def U(q,k,x): return np.sqrt(np.maximum((1-q+k/2+x)*(q+k/2-x),0))
def Hstar(q,k):
    rho=np.sqrt((q+k)/(1+k)); 
    f=lambda L: (0.5-(1-q)/(np.exp(L)+np.exp(-L)))/(2/np.pi*np.arctan(rho*np.exp(L)))
    L=np.linspace(-3,25,5601); v=f(L); i=int(np.argmin(v)); lo,hi=L[max(i-1,0)],L[min(i+1,len(L)-1)]
    r=minimize_scalar(f,bounds=(lo,hi),method='bounded',options=dict(xatol=1e-12)); return min(v[i],r.fun,0.5)
def Hlow(q,k):
    be=1-q if q<=0.1 else 1-q/2
    return np.pi/4*be*q/np.arctan(np.sqrt((q+k)/(1+k)))
def Dtab(t): return .36 if t<=.5 else .2 if t<=1 else .12 if t<=3 else .1 if t<=30 else .03
if __name__=="__main__":
    # controls: one interval limit and sum rule
    T=Two(.3,1e-3); print('period quotient (must be 1):',T.per, ' u<=1/2:',T.u1.max(),T.u2.max())
    S=Two(.5,.7); print('equal lengths symmetric:',S.u1.max()-S.u2.max())
    # control for the Martin function: for equal intervals z->z^2 gives u explicitly
    k=.7;q=.5; al,be=(k/2)**2,(k/2+q)**2; ex=np.sqrt(np.maximum((S.x2**2-al)*(be-S.x2**2),0))
    # u'(x)=... : for equal intervals theta'=(z^2-c)/sqrt((z^2-al)(z^2-be)), checked through period condition
    rng=np.random.default_rng(1)
    mn=dict(n1=9,n2=9,pt=9,om=9,om2=9,H=9,FI1=9,FI2=9,FI1low=9,FI2low=9,three=9); arg={}
    def upd(key,val,at):
        if val<mn[key]: mn[key]=val; arg[key]=at
    taus=np.concatenate([np.geomspace(1e-3,1000,97),[.5,1,3,30,1000,.499999,.999999,2.99999,29.9999]])
    qs=np.concatenate([np.geomspace(1e-5,.5,60),np.linspace(.02,.5,49),[.1,.1000001]])
    cnt=0
    for t in taus:
        for q in qs:
            k=q/t
            if k>=.5: continue
            cnt+=1
            T=Two(q,k); R=T.R; Us=np.sqrt(q*(1-q+k)); Lam=2*np.arcsinh(np.sqrt(2*t+1)); lg=np.log(8*t+4)
            n=T.u2.max(); x=T.x2; ac=np.arccosh(np.maximum(R/x,1))
            n1=q/(2*a(k)); s=np.concatenate([np.geomspace(1/(2*t+1),1,2000)]); n2=(U(q,k,s*R)-Us/Lam*np.arccosh(1/s)).max()
            upd('three',(1-2*T.u1.max()-2*a(k)*n)/q,(q,t)); upd('n1',n1/n-1,(q,t)); upd('n2',n2/n-1,(q,t))
            upd('pt',((U(q,k,x)-Us/Lam*ac-T.u2)/Us).min(),(q,t)); upd('om',(T.om-ac/lg).min(),(q,t)); upd('om2',(T.om-ac/Lam).min(),(q,t))
            Hs=Hstar(q,k); Hl=Hlow(q,k); upd('H',Hs/Hl-1,(q,t))
            D=Dtab(t); l=1+2*D; aD=a(D); d=np.linspace(0,k/(1+k),401)
            for (H,nn,s1,s2) in ((Hs,n,'FI1','FI2'),(Hl,min(n1,n2) if t>1 else n1,'FI1low','FI2low')):
                Z=np.maximum(H,q+(1-q)*d); upd(s1,(Z.min()-l*nn)/q**.5,(q,t)); upd(s2,((aD*np.minimum(2*Z,4*(Z-l*nn))-(1+k)*d)/(k*1.0)).min(),(q,t))
    print('points',cnt)
    for key in mn: print(key,'min margin',mn[key],'at (q,tau)=',arg[key])
