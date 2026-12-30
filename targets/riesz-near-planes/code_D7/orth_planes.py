# Curated by Paata Ivanisvili
# M orthogonal s-planes, density 1 on J^s (all signs) in each; M (real) minimal such that the centre has the maximal density D (faces have density 1).
# Own part and cross part of I(nu;X_W) for the profile prof3; comparison with the Gaussian trace.  s=k, d=sM.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, faces as f
from prof3 import Prof
from scipy.optimize import minimize_scalar
ft=np.exp(np.linspace(-20,9,421)); hh=29/420
def parts(o,s,l):          # own and cross part at centre scale e^l per plane (tau-integrated), unit plane density
    t=np.exp(l); X=o.X; w=2*o.W*np.exp(-X**2/2/t)/np.sqrt(2*np.pi*t); T=ft[:,None]; P=f.P; ph=lambda u:np.exp(-u*u/2/T)/np.sqrt(2*np.pi*T); a,b=o.a,o.b
    A=(P(a,b,X[None],T)+P(-b,-a,X[None],T)) @ w; A1=(T*(ph(b-X)-ph(a-X)+ph(a+X)-ph(b+X))) @ (w*X); C=np.exp(-X[None]**2/2/T) @ w; C1=(np.exp(-X[None]**2/2/T)) @ (w*X*X); G=2*P(a,b,0,ft)
    lg=lambda x:np.log(np.maximum(x,1e-300)); k=ft**(-.5)*hh/np.sqrt(t); return (s*A1/A*np.exp(s*lg(A))*k).sum(),(s*C1/np.maximum(C,1e-300)*np.exp(s*(lg(C)+lg(G)))*k).sum()
def test(s,a,pr,step=.06,lo=-3.6,hi=3.6):
    o=f.F1(1,2,a,0.); y=np.arange(lo,hi,step); pa=np.array([parts(o,s,l) for l in y]); lu=s*np.log(np.array([2*f.P(o.a,o.b,0,np.exp(l)) for l in y])); yy=np.linspace(lo,hi,4001); U=np.exp(np.interp(yy,y,lu)); dy=yy[1]-yy[0]
    g0=parts(o,s,0.); e=np.exp(np.interp(0,y,lu)); M=1/e; G=(g0[0]+(M-1)*g0[1])/(abs(g0[0])+(M-1)*g0[1]); res=[("Gauss",round(np.log10(M),2),round(G,4))]
    for p in pr:
        x=minimize_scalar(lambda x:-(p.r(yy-x)*U).sum(),bounds=(-1.5,1.5),method='bounded').x; e=(p.r(yy-x)*U).sum()*dy/p.mass; M=1/e; W=p.W(y-x); own=(W*pa[:,0]).sum(); cr=(W*pa[:,1]).sum(); res.append(((p.de,p.dp,p.la),round(np.log10(M),2),round((own+(M-1)*cr)/(abs(own)+(M-1)*cr),4)))
    return res
if __name__=="__main__":
    pr=[Prof(.9,.3,2.),Prof(.97,.3,2.),Prof(.97,.1,1.3)]
    for s in (8,14,20,30,50,80):
        for a in (.1,.2,.35,.5,.7): print("s",s,"a",a,test(s,a,pr),flush=True)
