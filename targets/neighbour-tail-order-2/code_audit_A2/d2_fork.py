# Curated by Paata Ivanisvili
# Theorem 5, full picture with moderate constants: f = A + e^l B_+ + e^-l B_- + delta, delta an asymmetric perturbation on the crest.
# For the tuned parameter l* the inner descending separatrix of the fork saddle ends at the zero a near 0, the outer one at a zero b with |b-a| >= R.
import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp
from d2_crest import Crest, Phi, r_
S,R,g=3.0,20.0,1.0
c=Crest(S,R,g,4.0,2.0,9.0)
print("S",S,"R",R,"slope",g,"l",c.l,"p",c.p,"depth D %.2f"%c.D)
kap=2e-2; w0=12.0+0.4j
def parts(z,lam):
    e,lE=c.E(z); lA=-c.D+np.log(z/c.p)+z*z/2+lE; dA=1/z+z+e; tot=1+0j; dt=dA
    for sg in (1,-1):
        w=-1j*sg*(z-c.L); br=Phi(c.l0-w)-Phi(-3*S-w); dbr=(np.exp(-0.5*(-3*S-w)**2)-np.exp(-0.5*(c.l0-w)**2))/np.sqrt(2*np.pi)
        lB=3.5*S*S-2j*sg*S*c.g0+w*w/2+c.g0*w+z*c.L-c.L**2/2+np.log(br); dB=(w+c.g0+dbr/br)*(-1j*sg)+c.L
        f=np.exp(lB-lA+sg*lam); tot+=f; dt+=f*dB
    ld=np.log(kap)+(np.interp(w0.real,c.v,c.ph)-c.D)+z*np.conj(w0)-abs(w0)**2/2; f=1j*np.exp(ld-lA); tot+=f; dt+=f*np.conj(w0)
    return tot,dt,lA
def X(z,lam):
    t,d,_=parts(z,lam); return z-np.conj(d/t)          # descending field -grad U
def newton(F,z,h=1e-6):
    for _ in range(60):
        v=F(z); a=(F(z+h)-F(z-h))/(2*h); b=(F(z+1j*h)-F(z-1j*h))/(2*h)
        M=np.array([[a.real,b.real],[a.imag,b.imag]]); s=np.linalg.solve(M,[-v.real,-v.imag]); z=z+complex(*s)
        if abs(complex(*s))<1e-13: break
    return z,M
def zero(lam,z):                                       # zero of tot*(z/p) ~ f/A * z : use f'/f
    for _ in range(80):
        t,d,_=parts(z,lam); st=t/d; z-=st
        if abs(st)<1e-14: break
    return z
def run(z0,lam,targets,tmax=80):
    ev=[]
    for q in targets:
        e=lambda t,y,q=q: abs(complex(*y)-q)-2e-3
        e.terminal=True; ev.append(e)
    e=lambda t,y: 3.0-abs(y[1]); e.terminal=True; ev.append(e)
    sol=solve_ivp(lambda t,y:(lambda v:[v.real,v.imag])(X(complex(*y),lam)),(0,tmax),[z0.real,z0.imag],method='DOP853',rtol=1e-12,atol=1e-14,events=ev)
    k=[i for i,q in enumerate(sol.t_events) if len(q)]; return sol.t[-1],complex(sol.y[0,-1],sol.y[1,-1]),(k[0] if k else -1)
S0=[None]
def picture(lam):
    s,M=newton(lambda z:X(z,lam),S0[0] if S0[0] is not None else c.p+1.42/S+0j)
    if S0[0] is None: S0[0]=s
    a=zero(lam,0.01+0.001j); b=zero(lam,c.p+1.9/S+0j)
    ew,V=np.linalg.eig(M); v=V[:,np.argmax(ew.real)].real; u=complex(*v); u=u if u.real<0 else -u
    return s,a,b,ew.real,u
s,a,b,ew,u=picture(0.0); print("lambda=0: saddle %s, zero a %s, zero b %s, eigenvalues of DX %s"%(np.round(s,5),np.round(a,5),np.round(b,5),np.round(ew,3)))
def side(lam):
    s,a,b,ew,u=picture(lam); t,z,k=run(s+1e-5*u,lam,[a,b]); return (0 if k==0 else np.sign(z.imag)),t,z
lo,hi=-0.01,0.01; print("end of the inner separatrix for lambda=-0.01, 0.01:",side(lo),side(hi)); slo=side(lo)[0]
for it in range(60):
    mid=(lo+hi)/2; q=side(mid)
    if q[0]==0: break
    if q[0]==slo: lo=mid
    else: hi=mid
s,a,b,ew,u=picture(mid); ti,zi,ki=run(s+1e-5*u,mid,[a,b]); to,zo,ko=run(s-1e-5*u,mid,[a,b])
print("lambda* = %.12f after %d bisections; inner separatrix: time %.2f, end %s (0 = zero a: %d)"%(mid,it,ti,np.round(zi,4),ki)); print("outer separatrix: time %.2f, end %s (1 = zero b: %d); |b-a| = %.3f >= R = %.1f"%(to,np.round(zo,4),ko,abs(b-a),R))
# width of the set of good lambda: from the hit window
w=1e-16
import itertools
for k in range(2,16):
    d=10.0**(-k)
    if side(mid+d)[0]==0 and side(mid-d)[0]==0: print("inner separatrix still ends at a for |lambda-lambda*| = 1e-%d; exp(-2T) = %.1e"%(k,np.exp(-2*ti))); break
