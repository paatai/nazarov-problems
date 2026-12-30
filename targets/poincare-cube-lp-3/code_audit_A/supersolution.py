# Curated by Paata Ivanisvili
# Certificate for the other side of the threshold: Lam(p1) >= 1.  Let psi be a positive nondecreasing step function, psi=S_j on [x_j,x_{j+1}), psi=S_J on [x_J,inf),
#   u(x)=e^{x^2/2} int_x^inf e^{-t^2/2} psi dt  (so x u-u'=psi),   w(x)=int_0^x u^{q-1}.   If psi >= w^{p-1} on (0,inf), then -(rho (w')^{p-1})' = rho psi >= rho w^{p-1},
# w is a supersolution and Picone's inequality gives int|phi'|^p dgamma >= int|phi|^p dgamma for all odd phi, i.e. Lam(p) >= 1.
# Upper bounds used: int_{x_j}^{x_{j+1}} e^{-t^2/2} <= e^{-x_j^2/2} h(1-y/2+y^2/6), y=x_j h (tangent line of t^2/2, 1-e^{-y}<=y-y^2/2+y^3/6);
#   int_x^inf e^{-t^2/2} <= e^{-x^2/2}(x^2+2)/(x^3+3x) and <= e^{-x^2/2}/x (Mills ratio);
#   int over a cell of u^{q-1} <= trapezoid if x_{j+1}<=2 sqrt(q-2) (convex, since u'<0), else <= h u_j^{q-1}; u'<0 on the cell if x_{j+1} u_j <= S_j.
import sys, numpy as np
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx
ctx.prec=80
def mesh(r,h,X):
    g=[0.0,1e-7]
    while g[-1]<X: g.append(g[-1]+min(max(g[-1]*r,1e-8),h))
    return np.array(g)
def upper(x,S,p):                       # floating version, returns upper bounds W_{j+1} and W_inf
    q=p/(p-1); h=np.diff(x); y=x[:-1]*h; E=np.exp(-x[:-1]**2/2)*h*(1-y/2+y*y/6)
    I=np.empty(len(x)); I[-1]=S[-1]*np.exp(-x[-1]**2/2)*(x[-1]**2+2)/(x[-1]**3+3*x[-1]); I[:-1]=I[-1]+np.cumsum((S[:-1]*E)[::-1])[::-1]
    u=np.exp(x**2/2)*I; v=u**(q-1); W=np.cumsum(np.where(x[1:]<2*np.sqrt(q-2),h*(v[:-1]+v[1:])/2,h*v[:-1]))
    return W,W[-1]+S[-1]**(q-1)*x[-1]**(2-q)/(q-2)
def find(p,r,h,X=7.0,it=400):
    x=mesh(r,h,X); S=np.minimum(x+1e-6,.2)**(p-1); lam=0
    for k in range(it):
        W,Wi=upper(x,S,p); T=np.append(W,Wi)**(p-1); l=(S/T).min(); L=(S/T).max(); S=T/T[-1]
        if L-l<1e-10: break
    return x,S,l,L
def verify(p,x,S):                      # ball arithmetic; x,S floats taken as exact dyadic numbers
    P=arb(fmpq(p.numerator,p.denominator)); q=P/(P-1); one=arb(1); J=len(x)-1; X=[arb(float(t)) for t in x]; s=[arb(float(t)) for t in S]
    assert x[0]==0 and np.all(np.diff(x)>0) and np.all(np.diff(S)>=0) and S[0]>0
    ub=lambda b: arb(b.upper()); v=[None]*(J+1); I=ub(s[J]*(-X[J]**2/2).exp()*(X[J]**2+2)/(X[J]**3+3*X[J])); lim=2*(q-2).sqrt()
    for j in range(J,-1,-1):
        if j<J:
            h=X[j+1]-X[j]; y=X[j]*h; I=ub(I+s[j]*(-X[j]**2/2).exp()*h*(1-y/2+y*y/6))
        u=ub((X[j]**2/2).exp()*I)
        if j<J and not (X[j+1]*u<=s[j]): return False,j
        v[j]=ub(((q-1)*u.log()).exp())
    W=arb(0); worst=None
    for j in range(J):
        h=X[j+1]-X[j]; W=ub(W+(h*(v[j]+v[j+1])/2 if X[j+1]<lim else h*v[j]))
        if not (((P-1)*W.log()).exp()<=s[j]): return False,j
    W=W+((q-1)*s[J].log()).exp()*((2-q)*X[J].log()).exp()/(q-2)
    return bool(((P-1)*W.log()).exp()<=s[J]),J
if __name__=="__main__":
    p=Fr(sys.argv[1]) if len(sys.argv)>1 else Fr(11157,10000); r=float(sys.argv[2]) if len(sys.argv)>2 else 2e-4; h=float(sys.argv[3]) if len(sys.argv)>3 else 1e-4
    x,S,l,L=find(float(p),r,h); print(f"p={float(p)}: {len(x)-1} cells, discrete eigenvalue between {l:.8f} and {L:.8f} (a lower approximation of Lam(p))",flush=True)
    ok,j=verify(p,x,S) if l>1 else (False,-1); print("Lam(p) >= 1 PROVED (ball arithmetic)" if ok else f"not proved (index {j})")
