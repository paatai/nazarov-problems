# Curated by Paata Ivanisvili
# Pieces = cubes [a,b]^n on coordinate n-planes of R^{pn} (letters: 2p half axes per factor), only a subset C of the (2p)^n cubes, |C|=R^n, g=gamma_1([a,b])=1/R.
# T = self + mean over independent letters.  (exact average over random codes)
import numpy as np
from scipy.special import erf
from scipy.optimize import brentq
from math import erf as e1
h=lambda x:x*np.exp(-x*x/2)
rt=np.sqrt(2*np.pi)
Gc=lambda u:0.5*(1+e1(u/np.sqrt(2)))
def gl(n,a,b):
    x,w=np.polynomial.legendre.leggauss(n); return 0.5*(b-a)*x+0.5*(a+b),0.5*(b-a)*w
L=np.linspace(-20,14,1100); DL=L[1]-L[0]
def ab(R):
    f=lambda a:Gc(brentq(lambda b:h(b)-h(a),1.0,45))-Gc(a)-1.0/R
    a=brentq(f,1e-7,0.99999); return a,brentq(lambda b:h(b)-h(a),1.0,45)
def funs(a,b):
    e=a+(b-a)*np.sin(0.5*np.pi*np.linspace(0,1,41))**2
    X=[];W=[]
    for i in range(40):
        x,w=gl(12,e[i],e[i+1]);X.append(x);W.append(w)
    X=np.concatenate(X);W=np.concatenate(W);G=W*np.exp(-X*X/2)/rt; g=G.sum(); G=G/g
    out=[]
    for l in L:
        t=np.exp(l); r=np.sqrt(2*t)
        def PD(lo,hi):
            P=0.5*(erf((hi-X)/r)-erf((lo-X)/r)); D=X*np.sqrt(t)*(np.exp(-(hi-X)**2/(2*t))-np.exp(-(lo-X)**2/(2*t)))/rt/np.sqrt(t)
            return np.sum(G*P),np.sum(G*D)
        S,D=PD(a,b); Sm,Dm=PD(-b,-a)
        y=0.5*(erf(b/r)-erf(a/r)); ex=np.exp(-X*X/(2*t))
        So=np.sum(G*ex)*y; Do=np.sum(G*X*X*ex)*y/np.sqrt(t)
        out.append((S,D,Sm,Dm,So,Do))
    return np.array(out).T
def T(R,p,n,F):
    S,D,Sm,Dm,So,Do=F
    self_=n*np.sum(D*S**(n-1))*DL
    ws=(R/(2*p))*(S+Sm+2*(p-1)*So); Ms=(R/(2*p))*(D+Dm+2*(p-1)*Do)
    return self_, n*np.sum(Ms*ws**(n-1))*DL
if __name__=="__main__":
    Fs={}
    for R in (2.02,2.05,2.1,2.2,2.35,2.5,2.75,3.0,3.5,4.0,5.0):
        a,b=ab(R); Fs[R]=(a,b,funs(a,b))
    for n in (15,20,28,40):
        for p in (2,3,4):
            if n*p<40: pass
            r=[]
            for R in Fs:
                if R>2*p: continue
                a,b,F=Fs[R]; s_,m_=T(R,p,n,F); r.append((s_+m_,R,a,b,s_,m_))
            r.sort(); q=r[0]
            print('n',n,'p',p,'d',n*p,'best T %.4f at R %.2f a %.4f b %.4f self %.4f MF %.4f | '%q,' '.join('%.2f:%.3f'%(x[1],x[0]) for x in sorted(r,key=lambda z:z[1])))
