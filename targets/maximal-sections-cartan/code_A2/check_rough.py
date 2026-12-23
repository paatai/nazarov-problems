# Curated by Paata Ivanisvili
# Check of Lemma 7 and Lemma 9 of constructor_A2.md, m = 2, on invariant bodies with rough curvature (oscillating radius r0 between ~0 and ~2 at small scale), i.e. close to the ball only in the Hausdorff sense:
# (1) mean of P-A = (kap/n) int (1-cos alpha) S_K ; (2) int |grad Phi|^2 = int |x|^{n-2} sin^2/cos S_K ; (3) -A_tt(u,t)/kap >= 1 - small.
import numpy as np
exec(open('far_from_ball.py').read().split("if __name__=='__main__':")[0])
def body(amp,k):                 # h = 1 + amp*cos(3k theta)/(9k^2)*..., so that h'' = -amp cos(3k theta)+..., k odd or even
    a=np.zeros(k+1); a[0]=1.0; a[k]=amp/(9*k*k-1); return a
for amp,k in ((0.9,3),(0.9,7),(0.9,15),(0.9,16)):
    B=Body(body(amp,k)); g,w=np.polynomial.legendre.leggauss(600); th=np.pi/6*(1+g); wt=np.pi/6*w*np.sin(3*th)**m; Z=wt.sum(); wt=wt/Z
    h,hp,r0=B.h(th),B.hp(th),B.r0(th); x=np.hypot(h,hp); al=np.arctan2(hp,h); p=(x**3*np.sin(3*(th+al))/np.sin(3*th))
    S=r0*p**m
    meanS=(wt*S).sum(); I1=(wt*(1-np.cos(al))*S).sum(); I2=(wt*x**(n-2)*np.sin(al)**2/np.cos(al)*S).sum()
    # radial function integrals
    from scipy.interpolate import CubicSpline
    pos=th+al; o=np.argsort(pos); full=np.concatenate([[0],pos,[np.pi/3]]); rf=np.concatenate([[B.h(0.0)],x,[B.h(np.pi/3)]]); rho=CubicSpline(full,rf)
    rr=rho(th); rp=rho(th,1); J1=(wt*rr**n).sum(); J2=(wt*(rr**(n-2)*rp)**2).sum()
    out=[]
    ball=Body(np.array([1.0,0,0,0]))
    for tau in (0.02,0.2,0.35,0.5):
        k0=ball.moments(tau,0.0)[2]
        for t in (0.0,0.01,0.03): out.append(B.moments(tau,t,npan=160)[2]/k0)
    print('amp %.1f k %2d: r0 in [%.2f,%.2f], max|h-1| %.4f, max tan(alpha) %.3f | int rho^n %.8f = int cos(al) S %.8f | int|grad Phi|^2 %.3e = %.3e, vs 2 int(1-cos)S %.3e | -A_tt/kap: min %.4f max %.4f'%(amp,k,r0.min(),r0.max(),abs(h-1).max(),abs(np.tan(al)).max(),J1,meanS-I1,J2,I2,2*I1,min(out),max(out)))
