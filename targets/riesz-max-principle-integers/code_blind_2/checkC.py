# Curated by Paata Ivanisvili
# check: int G(|e-u|)|u|^{beta-A} P_k(u.e/|u|) du = C_k(beta)*P_k(1), G(r)=r^{1-s-2a}/(s-1+2a), A=d+1-s-2a (zonal harmonics)
import numpy as np
from scipy.special import gamma, eval_gegenbauer
from scipy.integrate import quad
def C(d,s,a,k,b):
    A=d+1-s-2*a
    gA=np.pi**(d/2)*2**A*gamma(A/2)/gamma((d-A)/2)
    return gA/(s-1+2*a)*2**(-A)*gamma((k+d+b-A)/2)*gamma((k-b)/2)/(gamma((k+A-b)/2)*gamma((k+d+b)/2))
def num(d,s,a,k,b,sub=False,XM=12):
    A=d+1-s-2*a; q=1-s-2*a; lam=(d-2)/2
    om=2*np.pi**((d-1)/2)/gamma((d-1)/2)
    n1=eval_gegenbauer(k,lam,1.0)
    def ang(r):
        f=lambda th: ((1+r*r-2*r*np.cos(th))**(q/2)-(r**q if sub else 0))*eval_gegenbauer(k,lam,np.cos(th))/n1*np.sin(th)**(d-2)
        return quad(f,0,0.1,limit=200)[0]+quad(f,0.1,np.pi,limit=200)[0]
    g=lambda x: ang(np.exp(x))*np.exp(x*(b-A+d))
    pts=[-50,-8,-1,-1e-2,0,1e-2,1,3,XM]
    return om/(s-1+2*a)*sum(quad(g,pts[i],pts[i+1],limit=200)[0] for i in range(8))
for (d,s,a,k,b,sub) in [(4,2,.3,2,.5,0),(5,3,.2,1,.6,0),(4,2,.3,0,-.4,0),(4,2,.3,0,.7,1),(5,2,.4,0,.6,1),(6,3,.1,3,.9,0)]:
    print((d,s,a,k,b),num(d,s,a,k,b,bool(sub)),C(d,s,a,k,b))
print("refined")
for (d,s,a,k,b,sub,XM) in [(4,2,.3,2,.5,0,9),(5,3,.2,1,.6,0,20),(4,2,.3,0,.7,1,9),(5,2,.4,0,.6,1,9),(6,3,.1,3,.9,0,6),(6,3,.1,2,.9,0,9)]:
    print((d,s,a,k,b),num(d,s,a,k,b,bool(sub),XM),C(d,s,a,k,b))
