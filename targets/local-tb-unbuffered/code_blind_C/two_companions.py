# Two companions of the modified walk (extra steps with total variance tau^2 D^2 at the start of each phase, tau=pi^theta).
# b^1 side: noise A += g*tau*D*Z, no steering; cost E|g_end|^p+|A_end|^p.  b^2 side: B steered to 0 by h += (sigma w/tau) Z; cost E|h_end|^q+|B_end|^q.
# Z approximated by a standard normal (many small extra steps); exact recursion in the depth n, quadrature in Z, F_n homogeneous on the (v,w)-plane.
import numpy as np
zs,ws=np.polynomial.hermite_e.hermegauss(41); ws=ws/ws.sum()
def run(p,q,theta,nu,N,m=4001):
    pi=2.0**-nu; tau=pi**theta; r=4/pi; d=lambda j,n: 2.0**(N-n)*r**(-j)
    th=np.linspace(-np.pi/2,np.pi/2,m)                        # direction of (v,w), F even and homogeneous
    def ev(tab,v,w):
        R=np.hypot(v,w)+1e-300; t=np.arctan2(w,v); t=np.where(t>np.pi/2,t-np.pi,np.where(t<-np.pi/2,t+np.pi,t)); return R**p*np.interp(t,th,tab)
    T=N+2; F=np.zeros((T+2,m)); F1=np.zeros(T+3); g1=np.zeros((T+2,T+3)); G=np.zeros(T+3); g2=np.zeros((T+2,T+3))
    c2=float((ws*np.abs(1+2*zs/tau)**q).sum())
    V,W=np.cos(th),np.sin(th)
    for n in range(T,-1,-1):
        D=d(0,n)
        for j in range(T,-1,-1):
            Dj=d(j,n)
            if Dj<=1: g1[j,n]=1+Dj**p; g2[j,n]=1+Dj**q
            else:
                g1[j,n]=(1-pi)*g1[j+1,n+1]+pi*(g1[j-1,n+1] if j>=1 else F1[n+1])
                g2[j,n]=(1-pi)*g2[j+1,n+1]+pi*(g2[j-1,n+1] if j>=1 else G[n+1])
        if D<=1: F[n]=np.abs(V+W)**p+np.abs(D*V)**p; G[n]=3**q+1
        else:
            tot=np.zeros(m)
            for z,wt in zip(zs,ws):
                g=V+W; vn=V+tau*z*g; wn=W-tau*z*g
                tot+=wt*((1-pi)*np.abs(vn)**p*g1[1,n+1]+pi*ev(F[n+1],wn/pi-vn,2*vn))
            F[n]=tot; G[n]=c2*((1-pi)*g2[1,n+1]+pi*G[n+1])
        F1[n]=float(ev(F[n],np.array([-1.0]),np.array([2.0]))[0])
    phi=np.abs(V)**p+2.0**p*pi**(1-p)*np.abs(W)**p             # weight of the Lyapunov function
    return F[0].max()/1.0,(F[0]/phi).max(),G[0]
if __name__=='__main__':
    for p,q,theta in ((1.1,2.2,.25),(1.1,2.2,.35),(1.2,2.5,.3)):
        print('p=%.2f q=%.2f 1/p+1/q=%.3f theta=%.2f (allowed (%.3f,%.3f))'%(p,q,1/p+1/q,theta,1-1/p,1/q))
        for nu in (10,20,40,60):
            r=[run(p,q,theta,nu,N,2001) for N in (40,120,240)]
            print('   nu=%2d: sup F/Phi (b^1, L^p): '%nu+'  '.join('%.3g'%x[1] for x in r)+'   |   cost of an exit phase (b^2, L^q): '+'  '.join('%.3g'%x[2] for x in r),flush=True)
