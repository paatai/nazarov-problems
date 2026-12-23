# Curated by Paata Ivanisvili
# Lemma 4.2: moments (4.3) of the kernel K, formula (4.6), d = 3, 4, 5, 6, 7, 8, 11. Evidence only; no proof in the paper uses it.
# test of the positive kernel: moments (4.3), formula for d_beta U, identity for the variance
import numpy as np, mpmath as mp
from scipy.special import gamma, roots_legendre
from scipy.integrate import quad, dblquad
def cd(d): return 2*gamma((d-1)/2)/(np.sqrt(np.pi)*gamma((d-2)/2))
def mu(d,a): return cd(d)*.5*gamma((a+1)/2)*gamma((d-2)/2)/gamma((a+d-1)/2)
print("norm check", [round(mu(d,0),12) for d in (3,4,5,7,10)])
xg,wg=roots_legendre(60)
def nodes(a,b): return .5*(b-a)*xg+.5*(a+b), .5*(b-a)*wg
def r_big(d,al,be):    # closed formula, d>=4
    rho=lambda u: cd(d)*np.maximum(1-u*u,0)**((d-4)/2)
    ps,w=nodes(0,np.pi); c=np.sqrt((1-al**2)*(1-be**2))
    u=al*be+c*np.cos(ps); return np.sum(w*rho(u)*(1-be*np.sqrt(1-al**2)/(al*np.sqrt(1-be**2))*np.cos(ps)))/np.pi
for d in (4,5,6,7,8,11):
    X,W=nodes(0,np.pi/2); A=np.sin(X); WA=W*np.cos(X)
    R=np.array([[r_big(d,a,b) for b in A] for a in A]); mn=R.min()
    out=[]
    for a,b in ((1,0),(2,0),(1,1),(2,1),(1,3),(3,2),(4,4)):
        num=np.sum(WA[:,None]*WA[None,:]*R*A[:,None]**a*A[None,:]**b); ex=(mu(d,a)*mu(d,b)/mu(d,a+b)-mu(d,a))/a
        out.append(abs(num-ex))
    # derivative of U
    F=lambda a,b: np.sum((lambda pw: pw[1]*cd(d)*np.maximum(1-(a*b+np.sqrt((1-a*a)*(1-b*b))*np.cos(pw[0]))**2,0)**((d-4)/2))(nodes(0,np.pi)))/np.pi
    U=lambda a,b: (lambda pw: np.sum(pw[1]*np.array([F(t,b) for t in pw[0]])))(nodes(0,a))
    a0,b0,h=.37,.71,1e-4; dU=(U(a0,b0+h)-U(a0,b0-h))/(2*h); c=np.sqrt((1-a0**2)*(1-b0**2)); pw=nodes(0,np.pi/2); rho=lambda u: cd(d)*np.maximum(1-u*u,0)**((d-4)/2)
    fo=np.sqrt((1-a0**2)/(1-b0**2))/np.pi*np.sum(pw[1]*(rho(a0*b0-c*np.cos(pw[0]))-rho(a0*b0+c*np.cos(pw[0])))*np.cos(pw[0]))
    print("d=%2d min r %.4f, moment errors max %.1e, dU %.8f formula %.8f, U(1,b)=%.8f"%(d,mn,max(out),dU,fo,U(1.,b0)))
# d=3: moments of the image measure
for a,b in ((1,0),(2,1),(1,3),(3,3)):
    k=lambda t: t*(1-t*t)**-1.5
    v=quad(lambda t: t**b*(1-t**a)/a*k(t),0,1,limit=200)[0]*mu(3,a)*mu(3,b); print("d=3 a,b",a,b,v-(mu(3,a)*mu(3,b)/mu(3,a+b)-mu(3,a))/a)
