# Curated by Paata Ivanisvili : check of C3: M(x) = (x-p+d)^{1/2} - int_E (t-p+d)^{1/2} d omega_x(t), compared with the formula f'=(1/2)q/prod^{1/2}; one gap E=(e0,e1) in the window, p=1, d=1 (p-d=0)
import numpy as np
from tt1 import integ
# D = C without (-inf,0] u [e0,e1]. Boundary values on E of the bounded function B: t^{1/2}; compute B at x by the Green/flux representation: B = x^{1/2}-M ; test: M from the exact formula, is B bounded, harmonic, and = t^{1/2} on E?
e0,e1=.3,.55; ends=[0.,e0,e1]; mid=(0+e0)/2
A=integ(0,e0,ends,lambda x:np.ones_like(x)); c=-integ(0,e0,ends,lambda x:x-mid)/A; q=lambda x:.5*(x-mid+c)
M=lambda x:abs(integ(e1,x,ends,q)) if x>e1 else abs(integ(0,x,ends,q)) if 0<x<e0 else 0.
for x in (.6,1.,3.,30.,3e3,3e5): print('x=%g  M=%.6f  x^{1/2}-M=%.6f'%(x,M(x),np.sqrt(x)-M(x)))
# harmonic measure part by a random walk-free method: solve the boundary integral equation on E for the potential B(x)=int_E g(t) G0(x,t) dt, G0 = Green function of the plane without (-inf,0]: G0(x,t)=log|(sqrt x+sqrt t)/(sqrt x-sqrt t)|
n=4000; th=(np.arange(n)+.5)/n*np.pi; t=(e0+e1)/2-(e1-e0)/2*np.cos(th); w=np.pi/n*(e1-e0)/2*np.sin(th); r=np.sqrt(t)
m=200; th2=(np.arange(m)+.5)/m*np.pi; tt=(e0+e1)/2-(e1-e0)/2*np.cos(th2); rr=np.sqrt(tt); R0,R1=np.sqrt(e0),np.sqrt(e1); s2=(R0+R1)/2-(R1-R0)/2*np.cos(th2)      # unknown density in r=sqrt t with Chebyshev weight: log kernel in r
K=np.zeros((m,m)); k=np.arange(1,m); T=lambda k,x:np.cos(k*np.arccos(np.clip(x,-1,1))); xi=-np.cos(th2)
# density sum_k a_k T_k(xi)/sqrt(1-xi^2) d xi ; int log|xi-eta| T_k/sqrt = -pi/k T_k(eta) (k>=1), -pi log2 (k=0)
hl=(R1-R0)/2; c0=(R0+R1)/2; mat=np.zeros((m,m)); eta=xi; S=c0+hl*eta
for j in range(m):
    minus=(np.pi*np.log(2)-np.pi*np.log(hl)) if j==0 else np.pi/j*T(j,eta)
    plus=np.array([(np.log(s+c0+hl*xi)*T(j,xi)).mean()*np.pi for s in S]); mat[:,j]=minus+plus
a=np.linalg.solve(mat,S)
B=lambda x:sum(a[j]*(np.log(np.abs((np.sqrt(x)+c0+hl*xi)/(np.sqrt(x)-c0-hl*xi)))*T(j,xi)).mean()*np.pi for j in range(m))
for x in (1.,3.,30.): print('x=%g harmonic measure integral %.6f'%(x,B(x)))
