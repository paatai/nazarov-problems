# Curated by Paata Ivanisvili
# Test 1: atom at 0 and density on one or two intervals of the line, F = (1/z)(prod)^{1/2}; the comb has one level, tau(v) = -v.
import numpy as np, time
from scipy.integrate import quad
from scipy.optimize import brentq
from combdisc import solve
pi=np.pi
def two(a,b,d):
    """intervals [a,b], [-d,-c] with equal potential; returns c, m1, masses, scale A, C(nu)(0)"""
    def F(z,c): return (1/z)*np.sqrt((z-a)*(z+c)/((z-b)*(z+d)))
    def diff(c):
        # Re int from -c to a over the upper half circle and segments
        r=min(a,c)/2
        g1=quad(lambda x: 1/x*np.sqrt((a-x)*(x+c)/((b-x)*(x+d))),r,a)[0]           # F>0 on (0,a)
        g2=quad(lambda x: 1/x*np.sqrt((a+x)*(c-x)/((b+x)*(d-x))),r,c)[0]           # |F| on (-c,0)
        m1=np.sqrt(a*c/(b*d))
        f=lambda t: (np.sqrt((r*np.exp(1j*t)-a)*(r*np.exp(1j*t)+c)/((r*np.exp(1j*t)-b)*(r*np.exp(1j*t)+d)))*1j)
        g3=quad(lambda t: f(t).real,0,pi)[0]    # from r to -r: change of U
        return g1-(g3+g2)                        # U(a)-U(-c)
    c=brentq(diff,1e-6*d,d*(1-1e-9))
    m1=np.sqrt(a*c/(b*d))
    m=(a+b)/2; rr=(b-a)/2
    mr=quad(lambda t: abs(1/(m+rr*np.cos(t))*np.sqrt((m+rr*np.cos(t)-a)*(m+rr*np.cos(t)+c)/((b-m-rr*np.cos(t))*(m+rr*np.cos(t)+d))))*rr*np.sin(t),0,pi)[0]/pi
    ml=1-m1-mr
    # log A = lim log z - (1/m1) int_a^z F
    I=quad(lambda x: (np.sqrt((a-x)*(x+c)/((b-x)*(x+d)))/m1-1)/x,0,a)[0]   # int_0^a (F/m1-1/x)
    # (1/m1) int_z^a F = log(a/z)+I ; q(z)=exp(-that)= (z/a) e^{-I}; Z = A q => A = a e^{I}
    A=a*np.exp(I)
    C1=m1*0.5*(-1/a+1/c+1/b-1/d)
    return c,m1,mr,ml,A,C1
if __name__=="__main__":
    for (a,b,d) in ((1.,2.,2.),(1.,2.,3.),(1.,4.,2.),(1.,1.3,5.)):
        c,m1,mr,ml,A,C1=two(a,b,d)
        c0=-A*C1/m1
        segs=[('A',pi-pi*mr-pi*ml),('F',2*pi*ml),('A',pi-pi*mr-pi*ml),('F',2*pi*mr)]
        t=time.time()
        p,pp=solve(segs,m1,nmid=24,ratio=0.6,hmin=1e-7,verbose=True)
        print("a,b,c,d = %.3f %.3f %.6f %.3f  m1 %.6f"%(a,b,c,d,m1)," c(Z_0) = -A C(nu)(0)/m1 = %.7f"%c0," -(p+p') = %.7f%+.1ej"%(-(p+pp).real,-(p+pp).imag)," p-p' = %.2e%+.1ej"%((p-pp).real,(p-pp).imag)," %.1fs"%(time.time()-t),flush=True)
