# Curated by Paata Ivanisvili
"""Paper audit 2: numerical test of Proposition 4.3 with explicit numbers (evidence only; the proof was checked by hand).
   For n = 3, 4, 5, 8, 13: choose zeta, then N; smallest eigenvalues in (S) for even l <= 6000 and for the limit T^1; then the signs in (P') at (1,0,1) and the
   Hessian of Phi_0(rho,0,c) by finite differences (expected: -1/5 times the identity)."""
import numpy as np
for n in (3,4,5,8,13):
    for a2,a3 in ((-3,12),(0,0)):
        a=np.array([n-1,n+2,a2,a3],float); q=a@a; P=np.eye(4)-np.outer(a,a)/q; e=np.eye(4)[0]; zeta=1e-3 if n>3 else 5e-4; eta,Z=.9,zeta**2
        def mats(N): return np.outer(a,a)/q**2+N*P,zeta/2*np.outer(a,a)/q**2+P,a/q,n*zeta/2*a/q
        nu={0:1.}
        for l in range(2,6001,2): nu[l]=-nu[l-2]*(l-1)/(n+l-3)
        def M(l,T0,T1,s,t): lam=l*(l+n-2); v=nu[l]; return T0+lam*T1+v*(np.outer(e,s)+np.outer(s,e))+lam*v*(np.outer(e,t)+np.outer(t,e))+(eta-Z*lam)*v*v*np.outer(e,e)
        quad=min(a@M(l,*mats(0))@a for l in range(4,6001,2)); N=1.
        def smin(N):
            m=mats(N); d=lambda A,k:np.delete(np.delete(A,k,0),k,1); return min([np.linalg.eigvalsh(M(l,*m))[0] for l in range(4,6001,2)]+[np.linalg.eigvalsh(d(M(2,*m),1))[0],np.linalg.eigvalsh(d(m[0],0))[0],np.linalg.eigvalsh(m[1])[0]])
        while smin(N)<=0 and N<1e12: N*=4
        T0,T1,s,t=mats(N)
        def Phi(r,D,c):
            g=np.array([r**k-1 for k in a]); gd=np.array([k*r**k for k in a]); b=c*(1-D)/r; m1=6/(5*(n-1))*(c-1); m2=c-1
            return g@T0@g+2*(b-1)*(s@g)+eta*(b-1)**2-m1*g[0]-m2*(b-1)+(n-1)*zeta*D, gd@T1@gd+zeta*(D-(1-D)), -2*b*(t@gd)+zeta*(1-D), b
        p0,p1,p2,b=Phi(1.,0.,1.); h=1e-4/np.sqrt(N); th=(n-1)*zeta+.1*zeta**1.5; dD=(Phi(1.,1e-7,1.)[0]-Phi(1.,0.,1.)[0])/1e-7; F=lambda x,y:Phi(1+x*h,0.,1+y*h)[0]/h**2
        H=[F(1,0)-2*F(0,0)+F(-1,0),(F(1,1)-F(1,-1)-F(-1,1)+F(-1,-1))/4,F(0,1)-2*F(0,0)+F(0,-1)]
        print('n=%d a2,a3=%s zeta=%g: min a^T M_l a (N=0) %.3f; N=%g, smallest eigenvalue in (S) %.2e; Phi1+(..)=%.2e<0; dPhi0/dD-theta=%.1e<0; Hessian %.4f %.4f %.4f'%(n,(a2,a3),zeta,quad,N,smin(N),p1+(p2+th)**2/(4*Z*b*b),dD-th,*H))
