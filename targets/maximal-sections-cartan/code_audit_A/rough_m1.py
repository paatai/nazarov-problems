# Curated by Paata Ivanisvili
# Attack on Lemma 9 and Lemma 7 of constructor_A2.md (evidence only), m = 1 (d = 5, n = 4), the case with the least averaging: h_K = 1 + c cos(3 k theta), k = 2, 4, 8, 14, with
# c = 0.95/(9k^2-1), so the radius of curvature r_0 = h + h'' oscillates between 0.05 and 1.95.  A(u,t) = (1/n) int_{C_u} X^n, X by Newton's method on each fibre; C_u = S^3 with a fine product rule.
# Printed: min and max over u (s = F(u) in a list with the focal value 1 and with 0) of  -A_tt(u,0)/kappa by second differences (step t0), and the same for the ball, for which it is 1 - O(t0^2).
import numpy as np
from math import pi
from scipy.interpolate import CubicSpline
from bodies import dirs, sph
from scipy.special import roots_jacobi
n=4; kap=sph(3)
Ny,Na,Nb=90,48,48
y,wy=roots_jacobi(Ny,.5,.5); wy/=wy.sum(); xa,wa=roots_jacobi(Na,0,-.5); a=(1+xa)/2; wa/=wa.sum(); xb,wb=roots_jacobi(Nb,-.5,-.5); b=(1+xb)/2; wb/=wb.sum()
Y,A,B,R=np.meshgrid(y,a,b,[-1.,1.],indexing='ij'); W=np.einsum('i,j,k,l->ijkl',wy,wa,wb,[.5,.5]).ravel(); Y,A,B,R=[v.ravel() for v in (Y,A,B,R)]; r2=1-Y**2; q=np.array([r2*A,r2*(1-A)*B,r2*(1-A)*(1-B)])/2; p=np.sqrt(q[0]*q[1]*q[2])*R
print('check of the rule: mean of y^2 = %.12f (1/4), mean of q0 = %.12f (1/8)'%((W*Y*Y).sum(),(W*q[0]).sum()))
def F(tau,al):
    u=dirs(tau); e=dirs(tau+pi/2); c,S=np.cos(al),np.sin(al); d=[c*u[i]+S*Y*e[i] for i in range(3)]; return np.sqrt(6)*(d[0]**3+d[1]**3+d[2]**3+3*S*S*((d[0]+d[1])*q[0]+(d[0]+d[2])*q[1]+(d[1]+d[2])*q[2])+6*S**3*p)
for k in (0,2,4,8,14):
    c=0 if k==0 else .95/(9*k*k-1); th=np.linspace(0,pi/3,60001); h=1+c*np.cos(3*k*th); h1=-3*k*c*np.sin(3*k*th); al=th+np.arctan(h1/h); rho=CubicSpline(al,np.hypot(h,h1),bc_type='clamped'); G=np.linspace(-1,1,400001); T=rho(np.arccos(G)/3); d1=rho(np.arccos(G)/3,1)
    out=[]
    for s in (1.0,.97,.7,.4,.15,0.0):
        tau=np.arccos(s)/3; e=1e-5
        def Aof(t):
            x=np.full(W.size,pi/2-t)
            for _ in range(30):
                f=np.clip(F(tau,x),-1,1); r=np.interp(f,G,T); fp=np.clip(F(tau,x+e),-1,1); dr=(np.interp(fp,G,T)-r)/e; g=r*np.cos(x)-t; st=np.clip(-g/(dr*np.cos(x)-r*np.sin(x)),-.1,.1); x=x+st
                if abs(st).max()<1e-9: break
            r=np.interp(np.clip(F(tau,x),-1,1),G,T); return kap/n*(W*(r*np.sin(x))**n).sum()
        t0=.04; a0=Aof(0.0); out.append(-(Aof(t0)-2*a0+Aof(-t0))/t0**2/kap)
    print('k=%2d: r_0 in [%.2f,%.2f], max|h-1| = %.4f, max tan(alpha) = %.3f | -A_tt/kappa for s = 1, .97, .7, .4, .15, 0: %s'%(k,1-c*(9*k*k-1),1+c*(9*k*k-1),c,abs(h1/h).max(),' '.join('%.4f'%v for v in out)),flush=True)
