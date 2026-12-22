# (1) cones over homogeneous curves in S^3 (n=2, d=4), sum of the link = 0:
#     (a) int B(x,z) dmu(z) = 0;   (b) Lemma 7.2:  J = (n-1) int (u(w)-u(0)) dsigma, with u(w)-u(0) = int_0^infty k(w/s) ds.
# (2) Kowalski-Preiss cone (n=3, d=4), uniform and not flat: Laplacian identity in the proof of Theorem B for s>0.
import numpy as np
from numpy.polynomial.legendre import leggauss
gx,gw=leggauss(60)
def quad(a,b): return (a+b)/2+(b-a)/2*gx,(b-a)/2*gw
n=2
def halfA(t,m1):     # A(x,z)*(|x||z|)^n with |x|=e^{t/2}, |z|=e^{-t/2}; m1 = 1 - cos(angle), computed without cancellation
    p=np.exp(t/2); q=np.exp(-t/2); r=np.sqrt(4*np.sinh(t/2)**2+2*m1)
    KK=(np.expm1(t)+m1)/(p**(n+1)*r**(n+1))
    return p**(-n-1)*(r**(1-n)-q**(1-n))+(n-1)*KK
def corner(f,T,TH):
    # int_0^T int_0^TH f(t,th), singular at the corner: Duffy on the square [0,h]^2 with geometric grading outside
    tot=0; h=min(T,TH,1.0)
    x,wx=quad(0,1); y,wy=quad(0,1); X,Y=np.meshgrid(x,y,indexing='ij'); WW=np.outer(wx,wy)
    # graded in radius
    edges=h*np.array([0]+[2.0**-k for k in range(24,-1,-1)])
    for a,b in zip(edges[:-1],edges[1:]):
        r=a+(b-a)*X; W=WW*(b-a)*r
        tot+=np.sum(W*f(r,r*Y))+np.sum(W*f(r*Y,r))
    for (a,b,c,d) in ((h,T,0,h),(0,T,h,TH)):
        if b<=a or d<=c: continue
        ts=np.concatenate([[a],np.arange(np.floor(a)+1,b),[b]]); ths=np.linspace(c,d,5)
        for t0,t1 in zip(ts[:-1],ts[1:]):
            if t1<=t0: continue
            t,w=quad(t0,t1)
            for s0,s1 in zip(ths[:-1],ths[1:]):
                s,v=quad(s0,s1); TT,SS=np.meshgrid(t,s,indexing='ij'); tot+=np.sum(np.outer(w,v)*f(TT,SS))
    return tot
print('(1) cones over (cos a cos th, cos a sin th, sin a cos m th, sin a sin m th)')
for al,m in ((.6,2),(1.0,2),(.7,3),(.9,5)):
    sp=np.sqrt(np.cos(al)**2+m*m*np.sin(al)**2); c=lambda th: 2*np.cos(al)**2*np.sin(th/2)**2+2*np.sin(al)**2*np.sin(m*th/2)**2   # 1-cos(angle)
    beta=lambda t,th: halfA(t,c(th))+halfA(-t,c(th)); bt=lambda t,th: halfA(t,c(th))-halfA(-t,c(th))   # B and b, t=t_x-t_z
    IB=4*sp*corner(beta,24.,np.pi)
    absIB=4*sp*corner(lambda t,th:np.abs(beta(t,th)),24.,np.pi)
    # J/|link| = int dsigma(w') int_0^inf tau * btilde(-tau) dtau
    Jl=2*sp*corner(lambda t,th: t*bt(-t,th),24.,np.pi)
    # u(w)-u(0) = int_0^inf ds int dsigma(w') [g(w/s-w')-g(w')],  s=e^{v}
    def kk(v,th,sg):
        # x=w/s, |x|=1/s: |x-w'|^2 = (1-1/s)^2 + 2(1-cos)/s ; -1/r+1 = (r^2-1)/(r(1+r)), r^2-1 = 1/s^2 - 2cos/s
        s=np.exp(sg*v); i=np.exp(-sg*v); r=np.sqrt(np.expm1(-sg*v)**2+2*c(th)*i); return (i*i-2*(1-c(th))*i)/(r*(1+r))*s
    U=2*sp*(corner(lambda v,th:kk(v,th,1),24.,np.pi)+corner(lambda v,th:kk(v,th,-1),24.,np.pi))
    print(f'   alpha={al} m={m}: int B = {IB:.2e} (int |B| = {absIB:.3f});  J/|link| = {Jl:.8f}   (n-1)(u(w)-u(0)) = {(n-1)*U:.8f}')
print('(2) Kowalski-Preiss cone: C_1(x,s) constant, and (n-1)kappa/|x| = (n+1) int |(x-y).nu|^2 rho^-6 + H.grad U')
def kp(x_r,s,N=400):
    a=1/np.sqrt(2); th,w=leggauss(N); # th=cos(phi)
    edges=np.concatenate([[0],x_r*2.0**np.arange(-12,0),x_r*np.array([.7,.85,.95,1,1.05,1.15,1.4]),x_r*2.0**np.arange(1,26)]); edges=np.unique(edges)
    C1=0;I2=0;R=np.zeros(4);kap=0
    x=x_r*np.array([a,0,0,a]); nu=np.array([-a,0,0,a])
    for t0,t1 in zip(edges[:-1],edges[1:]):
        t,wt=quad(t0,t1); T,C=np.meshgrid(t,th,indexing='ij'); W=np.outer(wt*t*t*.5,w*2*np.pi)
        for sg in (1,-1):
            y1=T*a*C; y4=sg*T*a; d2=x_r**2+T**2-2*(x[0]*y1+x[3]*y4); rho2=d2+s*s
            C1+=np.sum(W*s*rho2**-2); nn=(x[0]-y1)*nu[0]+(x[3]-y4)*nu[3]; I2+=np.sum(W*nn**2*rho2**-3)
            R[0]+=np.sum(W*(x[0]-y1)*rho2**-2); R[3]+=np.sum(W*(x[3]-y4)*rho2**-2)
            kap+=np.sum(W*(-.5/rho2+.5/T**2))
    H=2/x_r*nu; return C1,I2,R,kap,H
for x_r,s in ((1.,1.),(1.,.5),(2.,.7),(.5,1.)):
    C1,I2,R,k,H=kp(x_r,s); kappa=(k-C1*s)/x_r
    print(f'   |x|={x_r} s={s}: C_1={C1:.8f}  kappa={kappa:.8f}  2kappa/|x|={2*kappa/x_r:.8f}   4 I_2 + H.grad U = {4*I2+H@R:.8f}')
