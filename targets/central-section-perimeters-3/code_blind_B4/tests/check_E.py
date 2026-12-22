# test (floating point) of the integration by parts used in Section 6:  int F(y)[X tr N - N(v,v)] = int f [ 2 F X - F' H(Jv,Jv) - 2 F det H ],  N = Hess f + f g
import numpy as np
exec(open('check_id.py').read().split("u=rng.normal(size=3)")[0])
from numpy.polynomial.legendre import leggauss
gx,gw=leggauss(60); ph=np.arange(120)*2*np.pi/120
P=np.array([[np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z] for z in gx for t in ph]); W=np.repeat(gw,120)*2*np.pi/120
y,v,H=y_all(P); X=np.einsum('ij,ij->i',v,v); g=np.eye(3)-P[:,:,None]*P[:,None,:]
B2=rng.normal(size=(3,3)); B2=(B2+B2.T)/2; f=np.einsum('ij,jk,ik->i',P,B2,P)**2; h=np.einsum('ij,jk,ik->i',P,B2,P)
gh=2*P@B2; r=np.einsum('ij,ij->i',gh,P); ght=gh-r[:,None]*P; Hh=np.einsum('ijk,kl,ilm->ijm',g,2*B2,g)-r[:,None,None]*g; Hf=2*h[:,None,None]*Hh+2*ght[:,:,None]*ght[:,None,:]
N=Hf+f[:,None,None]*g; F=np.exp(1.7*y); F1=1.7*F; Jv=np.cross(P,v); tr=lambda A:np.einsum('ijj->i',A); q=lambda A,a:np.einsum('ij,ijk,ik->i',a,A,a); dH=(tr(H)**2-np.einsum('ijk,ikj->i',H,H))/2
print(np.sum(W*F*(X*tr(N)-q(N,v))),np.sum(W*f*(2*F*X-F1*q(H,Jv)-2*F*dH)))
