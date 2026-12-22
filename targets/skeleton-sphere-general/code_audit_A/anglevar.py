# Curated by Paata Ivanisvili
# Audit: test of the first variation of an arrival angle at a point (used in the supplement):
#   v_1 * d(theta)/d(delta) = + int_gamma w(x) d_nu W_b |dx|,  w = exp(-int_x^{a_1} Lap U dtau),  W_b = log|x-b| - log(1+|x|^2)/2,  nu = left normal of the direction of motion
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
rng=np.random.default_rng(5)
def pot(A,W):
    n=W.sum()
    def g(p):
        z=complex(p[0],p[1]); s=np.sum(W/(z-A)); return np.array([s.real,-s.imag])-n*np.array(p)/(1+abs(z)**2)
    def lap(p): return -2*n/(1+p[0]**2+p[1]**2)**2
    def hess(p):
        z=complex(p[0],p[1]); s=-np.sum(W/(z-A)**2); q=1+abs(z)**2; H=np.array([[s.real,-s.imag],[-s.imag,-s.real]])-n*(np.eye(2)/q-2*np.outer(p,p)/q**2); return H
    return g,lap,hess
def angle(A,W,s0,sgn,ref,b=None):
    g,lap,hess=pot(A,W); s=fsolve(g,s0,xtol=1e-14); ev,V=np.linalg.eigh(hess(s)); d=V[:,0]*sgn
    if np.dot(d,ref)<0 and ref is not None: d=-d
    def rhs(l,y):
        p=y[:2]; G=g(p); N=np.hypot(*G); u=-G/N; out=[u[0],u[1],lap(p)/N]
        if b is not None:
            nu=np.array([-u[1],u[0]]); z=complex(p[0],p[1]); q=1/(z-b); dW=np.array([q.real,-q.imag])-p/(1+abs(z)**2); out.append(np.exp(y[2])*float(nu@dW))
        return out
    y0=[*(s+1e-6*d),0.]+([0.] if b is not None else [])
    hit=lambda l,y: min(abs(complex(y[0],y[1])-A))-1e-5
    hit.terminal=True
    sol=solve_ivp(rhs,[0,20],y0,method='DOP853',rtol=1e-12,atol=1e-14,events=hit,max_step=.05); y=sol.y[:,-1]; z=complex(y[0],y[1]); j=int(np.argmin(abs(z-A)))
    return j,np.angle(z-A[j]),y,s,d
ok=[]
for tr in range(8):
    A=rng.normal(size=4)+1j*rng.normal(size=4); W=rng.uniform(.5,2,4); g,lap,hess=pot(A,W)
    for k in range(200):
        s,inf,ier,_=fsolve(g,rng.normal(size=2)*1.2,full_output=True)
        if ier==1 and np.linalg.det(hess(s))<-1e-2 and np.hypot(*g(s))<1e-10: break
    else: continue
    b=complex(*rng.normal(size=2))
    j,th,y,s,d=angle(A,W,s,1,None,b) if False else angle(A,W,s,1,np.linalg.eigh(hess(s))[1][:,0],b)
    # w(x)=exp(-int_x^end)=exp(I(x)-I(end)) with I=int_0^x Lap U dtau (negative), hence integral = y[3]*exp(-y[2])
    pred=y[3]*np.exp(-y[2])/W[j]
    h=1e-5; r=[angle(np.append(A,b),np.append(W,e),s,1,d)[1] for e in (h,-h)]; num=np.angle(np.exp(1j*(r[0]-r[1])))/(2*h); ok.append((pred,num)); print('point %d weight %.3f: formula %.6f, difference quotient %.6f'%(j,W[j],pred,num))
