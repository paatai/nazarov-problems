# Lemma 5.2 for a compactly supported bump w = phi(y/lam) at the poles (own check, axially symmetric).
# (5.3) with H(alpha) = cos(4 alpha) predicts, for lam -> 0,  int_{C_theta} H b du = -(12/pi) (int over one cap of w) *2 / sin(r)^4 ,
# because A_{-4}[cos 4a](b) = 16 pi cos 4b  and c_0 = -3/(4 pi^2); both caps contribute.  H = 1 and H = cos(2 alpha) must give 0 off the support.
import numpy as np
from numpy.polynomial import legendre as L
def leg_expand(phi,lam,A,N):                           # Legendre coefficients (even degrees); quadrature on the support only
    x,wx=np.polynomial.legendre.leggauss(300); pm=np.arctan(A*lam); p=.5*pm*(x+1); wt=wx*.5*pm*np.sin(p); z=np.cos(p); v=phi(np.tan(p)/lam)
    c=np.zeros(N+1); p0=np.ones_like(z); p1=z.copy(); c[0]=(wt*v).sum()
    for k in range(1,N+1):
        if k%2==0: c[k]=(2*k+1)*(wt*v*p1).sum()
        p0,p1=p1,((2*k+1)*z*p1-k*p0)/(k+1)
    return c,4*np.pi*(wt*v).sum()                      # total integral over the sphere (two caps)
def b_coef(c):                                         # multiplier of C is mu_k(1)/2
    r=c.copy(); m=np.pi                                # mu_0(1)/2 = 4 pi /2 /2 = pi
    for k in range(0,len(c),2):
        if k>0: m*=(1-(k-2))/(k+2)
        r[k]=c[k]/m
    return r
def ev(c,x): return L.legval(x,c)
for lam in (.1,.05,.025,.0125):
    A=2.0
    def phi(t):
        o=np.zeros_like(t); i=t<A; o[i]=np.exp(4-4/(1-(t[i]/A)**2)); return o
    N=int(70/lam)//2*2; c,tot=leg_expand(phi,lam,A,N); b=b_coef(c); zz=np.linspace(0,1,801)
    print("lam=%.3f, degree %d, last coefficients %.1e;  lam^2 max|b| = %.3f"%(lam,N,abs(b[-7:]).max(),lam**2*abs(ev(b,zz)).max()))
    s=2*np.pi*np.arange(1024)/1024
    for r in (8*lam,16*lam,1.2):
        if r>1.25 or (r==1.2 and lam<.05): continue      # further out rounding errors dominate (alternating sums of size 1/lam^2)
        B=ev(b,np.sin(r)*np.sin(s)); I=[(B*np.cos(j*s)).mean()*2*np.pi for j in (0,2,4,6)]
        print("   r=%.3f: H=1 %.1e, H=cos2a %.1e, H=cos4a: %.6e, predicted %.6e, ratio %.4f;  H=cos6a * sin^4 r/lam^2 = %.4f"%(r,I[0],I[1],I[2],-12/np.pi*tot/np.sin(r)**4,I[2]/(-12/np.pi*tot/np.sin(r)**4),I[3]*np.sin(r)**4/lam**2))
