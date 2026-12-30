# Curated by Paata Ivanisvili
# Enemy "truncated cones": M orthogonal s-planes, in each the density f=1{x_1 x_2>0} prod_{i>=3} 1{|x_i|<b} (double quadrant, vertex = centre, cut off far away).
# D(0,t) is constant (=M/2) for small t.  M=3 (centre density 3/2 > 1).  I(nu;X_W) at maximum points t* on the plateau; also the Gaussian trace.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.special import erf,erfc
from prof3 import Prof
gx,gw=np.polynomial.legendre.leggauss(12); lt=np.linspace(-24,14,571); ta=np.exp(lt); ht=lt[1]-lt[0]
def pieces(b,t):
    P=lambda lo,hi,m:.5*(erf((hi-m)/np.sqrt(2*T))-erf((lo-m)/np.sqrt(2*T))); T=ta[:,None]; ph=lambda u:np.exp(-u*u/2/T)/np.sqrt(2*np.pi*T)
    # centres: half line and interval, graded grids
    g=np.r_[0,np.geomspace(1e-6,9*np.sqrt(t),60)]; X=np.concatenate([(g[i+1]-g[i])/2*gx+(g[i+1]+g[i])/2 for i in range(60)]); W=np.concatenate([(g[i+1]-g[i])/2*gw for i in range(60)])*np.exp(-X*X/2/t)/np.sqrt(2*np.pi*t)
    F=.5*erfc(-X[None]/np.sqrt(2*T)); As=F @ W; As1=(T*(0-ph(-X))) @ (W*X)*1.0; Ao=(1-F) @ W; Ao1=(T*ph(-X)) @ (W*X)
    B=min(b,9*np.sqrt(t)); q=np.r_[0,np.geomspace(1e-6,B,60)]; q=B-q[::-1] if b<9*np.sqrt(t) else q; Y=np.concatenate([(q[i+1]-q[i])/2*gx+(q[i+1]+q[i])/2 for i in range(60)]); V=2*np.concatenate([(q[i+1]-q[i])/2*gw for i in range(60)])*np.exp(-Y*Y/2/t)/np.sqrt(2*np.pi*t)
    Ab=P(-b,b,Y[None]) @ V; Ab1=(T*(ph(b-Y)-ph(-b-Y))) @ (V*Y); cb=np.exp(-Y[None]**2/2/T) @ V; cb1=np.exp(-Y[None]**2/2/T) @ (V*Y*Y); gb=erf(b/np.sqrt(2*ta)); v=1/(1/t+1/ta); amp=np.sqrt(v/t)
    return As,-As1*-1,Ao,Ao1,Ab,Ab1,cb,cb1,gb,v,amp
def parts(s,b,l):
    t=np.exp(l); As,As1,Ao,Ao1,Ab,Ab1,cb,cb1,gb,v,amp=pieces(b,t); k=ta**(-.5)*ht/np.sqrt(t); L=lambda x:np.log(np.maximum(x,1e-300)); n=s-2
    q=2*(As**2+Ao**2); own=(4*(As*As1+Ao*Ao1)*np.exp(n*L(Ab))+q*n*Ab1*np.exp((n-1)*L(Ab)))
    e1=.5*amp**2; m1=2*v*e1                                             # E f e^{-(x1^2+x2^2)/2tau}, and with x1^2+x2^2
    cr=(m1*np.exp(n*L(cb))+e1*n*cb1*np.exp((n-1)*L(cb)))*.5*np.exp(n*L(gb)); return (own*k).sum(),(cr*k).sum()
def run(s,b,pr,M=3.,step=.08):
    y=np.arange(-9.,4.,step); pa=np.array([parts(s,b,l) for l in y]); u=lambda x:.5*np.exp((s-2)*np.log(np.maximum(erf(b/np.sqrt(2*np.exp(x))),1e-300))); out=[]
    for p in pr:
        res=[]; yy=np.linspace(-40,4,8801); Dm=lambda x:(p.r(yy-x)*u(yy)).sum()*(yy[1]-yy[0])/p.mass
        for x in (-5,-3,-2,-1.,-.6,-.3,0.): W=p.W(y-x); o=(W*pa[:,0]).sum(); c=(M-1)*(W*pa[:,1]).sum(); res.append((x,round(M*Dm(x),3),round((o+c)/(abs(o)+abs(c)),3)))
        out.append(((p.de,p.dp,p.la),res))
    j=[np.argmin(abs(y-x)) for x in (-3,-2,-1,-.5,0)]; return out,[(round(y[i],2),round(M*u(y[i]),3),round((pa[i,0]+(M-1)*pa[i,1])/(abs(pa[i,0])+(M-1)*pa[i,1]),3)) for i in j]
if __name__=="__main__":
    pr=[Prof(.9,.3,2.),Prof(.98,.3,2.)]
    for s in (14,20,30,60,120):
        b=np.sqrt(2*np.log(s))+1.; o,g=run(s,b,pr); print("s",s,"b %.2f"%b,"Gaussian (log t, density, ratio):",g)
        for q in o: print("    ",q[0],"(log t*, D, ratio):",q[1],flush=True)
