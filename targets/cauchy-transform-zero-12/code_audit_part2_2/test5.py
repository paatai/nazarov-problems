# Curated by Paata Ivanisvili
# Test 5: no symmetry. One atom at 0 (A = two arcs of lengths l1, l2) and densities on two curved arcs, F = (1/z)((z-a)/(z-c))^{1/2}((z-b)/(z-d))^{1/2},
# a = 1, complex b, c, d found by Newton from the comb (masses, equal level, l1). Direct: c(Z_0) = -A C(nu)(0)/m1. Comb: -(p+p').
import numpy as np, time
from scipy.optimize import fsolve
from combdisc import solve
pi=np.pi
xg,wg=np.polynomial.legendre.leggauss(60)
def root(z,a,c):      # ((z-a)/(z-c))^{1/2}, cut on the segment [a,c], -> 1 at oo
    return np.sqrt((z-a)/(z-c)+0j)
def F(z,a,b,c,d): return root(z,a,c)*root(z,b,d)/z
def path(f,pts,n=4):
    s=0j
    for p,q in zip(pts[:-1],pts[1:]):
        for k in range(n):
            u=p+(q-p)*k/n; v=p+(q-p)*(k+1)/n
            z=(u+v)/2+(v-u)/2*xg; s+=(v-u)/2*np.sum(wg*f(z))
    return s
def endsub(f,p,e):   # integral from p to e with a square root behaviour at e: z = e+(p-e)t^2
    t=(xg+1)/2; w=wg/2
    z=e+(p-e)*t**2
    return -np.sum(w*f(z)*(p-e)*2*t)
def eqs(x,m1,mr,l1):
    a=1.; b=x[0]+1j*x[1]; c=x[2]+1j*x[3]; d=x[4]+1j*x[5]
    f=lambda z:F(z,a,b,c,d)
    r=min(abs(a),abs(b))*0.4
    t0=0.; t1=np.angle(b)%(2*pi)
    th=np.linspace(t0,t1,9); s=0j
    for p,q in zip(th[:-1],th[1:]):
        tt=(p+q)/2+(q-p)/2*xg; s+=(q-p)/2*np.sum(wg*f(r*np.exp(1j*tt))*1j*r*np.exp(1j*tt))
    I=-endsub(f,r+0j,a+0j)+s+endsub(f,r*b/abs(b),b)      # from a down to radius r, around 0, up to b
    # residue at 0
    ph=2*pi*(np.arange(200)+.5)/200
    res=np.mean(f(0.2*r*np.exp(1j*ph))*0.2*r*np.exp(1j*ph))
    # mass of the arc a-c: ellipse around the segment
    ce=(a+c)/2; ha=(c-a)/2; R=1.25
    n=400; ph=2*pi*(np.arange(n)+.5)/n; ze=R*np.exp(1j*ph); el=ce+ha*(ze+1/ze)/2; del_=ha*(1-1/ze**2)/2*1j*ze
    mass=np.sum(f(el)*del_)*2*pi/n/(2j*pi)
    e1=I-1j*l1; e2=res-m1; e3=mass-mr
    return [e1.real,e1.imag,e2.real,e2.imag,e3.real,e3.imag]
if __name__=="__main__":
    from test1 import two
    for (a0,b0,d0,dl) in ((1.,2.,3.,0.0),(1.,2.,3.,0.25),(1.,2.,3.,0.5),(1.,4.,2.,0.4)):
        c,m1,mr,ml,A,C1=two(a0,b0,d0); LA=pi*(1-mr-ml)
        x=np.array([-c,1e-9,b0,0.,-d0,0.]); ok=True
        for s in np.linspace(0,1,11):
            sol,info,ier,msg=fsolve(eqs,x,args=(m1,mr,LA*(1-dl*s)),full_output=True,xtol=1e-13); x=sol
        b=x[0]+1j*x[1]; cc=x[2]+1j*x[3]; d=x[4]+1j*x[5]; f=lambda z:F(z,1.,b,cc,d)
        g=lambda z:f(z)/m1-1/z
        I=endsub(g,1e-12+0j,1.+0j)
        AA=np.exp(I); C1=m1*0.5*(-1-1/b+1/cc+1/d); c0=-AA*C1/m1
        l1=LA*(1-dl); l2=2*LA-l1
        p,pp=solve([('A',l1),('F',2*pi*ml),('A',l2),('F',2*pi*mr)],m1,nmid=24,ratio=0.6,hmin=1e-7)
        q,qq=solve([('A',l1),('N',2*pi*ml),('A',l2),('N',2*pi*mr)],m1,nmid=24,ratio=0.6,hmin=1e-7)
        cs=-(q+qq)
        print("l1/l2=%.3f res %.0e  b=%.4f%+.4fj c=%.4f%+.4fj d=%.4f%+.4fj: direct c(Z_0)=%.6f%+.6fj, comb -(p+p')=%.6f%+.6fj, p-p'=%.0e%+.0ej"%(l1/l2,np.max(np.abs(info['fvec'])),b.real,b.imag,cc.real,cc.imag,d.real,d.imag,c0.real,c0.imag,-(p+pp).real,-(p+pp).imag,(p-pp).real,(p-pp).imag))
        print("      free holes: centre %.5f%+.5fj, p-p'=%.5f%+.0ej, |c(Z_0)-centre|=%.5f, criterion %s"%(cs.real,cs.imag,(q-qq).real,(q-qq).imag,abs(c0-cs),abs(cs)<=(q-qq).real),flush=True)
