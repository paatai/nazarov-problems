# Curated by Paata Ivanisvili
# Numerical test (not a proof) of Lemma 4(R) and 4(D), Step 2-5, in dimension d: bodies conv({-e or 0} + thick cap) in the slab |x_v|<=w/2.
import numpy as np
from math import *
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(1)
def c(m): return gamma(m/2)/(sqrt(pi)*gamma((m-1)/2))
def S(p,x,y): return quad(lambda t:sin(t)**p,x,y)[0]
def dF(m,a): return cos(a/2)**m-sin(a)*S(m-2,a,(pi+a)/2)
def F(m,a): t=(pi+a)/2; return 1+c(m)*(sin(a)**(m-1)/(m-1)+cos(a)*S(m-2,a,t)-S(m-2,t,pi))
def dP(m,a): return cos(a)**(m-1)-sin(a)*S(m-2,a,a+pi/2)
def Pi(m,a): return c(m)*(sin(a)**(m-1)/(m-1)+cos(a)*S(m-2,a,a+pi/2))
def test(d,ws,n=400000):
    m=d-1; a0=brentq(lambda x:dF(m,x),1e-9,pi/2); E=F(m,a0); th=(pi+a0)/2
    K=c(m)*(quad(lambda t:cos(t)*sin(t)**(m-2),0,a0)[0]+S(m-2,a0,th)); gd=2*c(d)/(d-1)
    g=rng.standard_normal((n,d)); g/=np.linalg.norm(g,axis=1)[:,None]
    ue=g[:,0]; uv=np.abs(g[:,1]); up=np.sqrt(np.maximum(1-uv**2,1e-300)); t=np.arccos(np.clip(ue/up,-1,1))
    for w in ws:
        best=-9
        for a in np.linspace(a0*0.6,min(pi/2,a0*1.4),17):
            # points x=(rho*direction, z), z<=w/2, rho^2+z^2<=1, angle of x' to e <= a : maximize rho*q+z*uv
            q=np.where(t<=a,1.0,np.cos(t-a))*up
            nrm=np.sqrt(q*q+uv*uv); zopt=np.where(q>0,np.minimum(uv/nrm,w/2),w/2); rho=np.where(q>0,np.sqrt(1-zopt**2),0.0)
            hc=rho*q+zopt*uv
            he=-ue; pick=hc>=he
            xe=np.where(pick,rho*np.where(t<=a,np.cos(t),np.cos(a)),-1.0)
            # control variate: E xe = d E h u_e
            best=max(best,1+0.5*(xe.mean()+d*(np.maximum(hc,he)*ue).mean()))
        print('d=%d w=%.3f value=%.4f  E_{d-1}=%.4f  bound=%.4f'%(d,w,best,E,E+0.5*gd*w*K))
for d in (3,5,9,17): test(d,(0.0,0.1,0.3,0.8))
