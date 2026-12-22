"""Hostile audit A, check 3e, continued: bulbs with one zero.  Maximise v_rr(s) subject to the sign conditions on q on a grid, for
|Phi'|^2 itself (rank one), for increasing degree d, starting from the solution of the relaxation (one_zero_sdp.py).
Arguments: emax y0 d0 d1,d2,... [emax' list] [d' list].  Run used in the report: 1.0 .75 8 12,20,28 0.95,0.9 34, then continued
to emax = 0.75, 0.6, 0.5 (d = 34) and emax = 0.5 (d = 42).  Numerics only: the grid does not exclude sign changes between its points."""
import sys, numpy as np, time
sys.path.insert(0,'.')
import warnings; warnings.filterwarnings('ignore')
import cvxpy as cp
from scipy.optimize import minimize
import one_zero_sdp as o
emax=float(sys.argv[1]); y0=float(sys.argv[2]); d0=int(sys.argv[3]); dl=[int(v) for v in sys.argv[4].split(',')]
src=open(o.__file__).read().replace("return pr.status, pr.value, e.value, ev[-3:]","return pr.status, pr.value, e.value, XR.value+1j*XI.value")
ns={'__name__':'x'}; exec(compile(src,'m','exec'),ns)
st,v,e,X=ns['solve']([1j*y0],d0,emax=emax); w,V=np.linalg.eigh(X); c=V[:,-1]*np.sqrt(w[-1]); print('SDP d=%d y=%.3f emax=%.2f: %.5f e=%.3f'%(d0,y0,emax,v,e),flush=True)
def setup(d):
    t=np.unique(np.concatenate([np.logspace(-2.5,0,60),np.linspace(1,np.pi-.02,60),np.pi/2+np.linspace(-.6,.6,61)])); t=t[(t>1e-3)&(t<np.pi-1e-2)]
    th=np.concatenate([np.pi-t,np.pi+t]); sg=np.concatenate([np.ones(len(t)),-np.ones(len(t))]); tt=np.concatenate([t,t]); W=np.minimum(1/tt,5)*np.minimum(1,np.tan((np.pi-tt)/2)+.02)
    m=np.arange(1,d); return th,sg*W,np.exp(1j*np.outer(th,m)),m
def funcs(p,d,S):
    th,sW,EM,m=S; c=p[:d]+1j*p[d:2*d]; e=p[2*d]; y=p[2*d+1]
    k=np.arange(d); n1=np.sum(np.abs(c)**2/(k+1)); c=c*np.sqrt((1+e)/n1)
    cm=np.array([np.sum(c[l:]*np.conj(c[:d-l])/(np.arange(l,d)+1)) for l in m])
    z=np.exp(1j*th); b=1j*y; kk=((1+np.conj(b)*z)/(1-np.conj(b)*z)).imag
    q=e/np.tan(th/2)-2*(EM@cm).imag+kk
    alt=(-1.0)**m; q0=-2*np.sum(alt*cm).imag+2*y/(1+y*y); rho=abs(np.sum(c*(-1.0)**k))**2
    vrr=e/2+2*np.sum(m*alt*cm).real+4*y*y/(1+y*y)**2-2*rho
    return sW*q,q0,vrr,c
for d in dl:
    S=setup(d); c2=np.zeros(d,complex); c2[:min(d,len(c))]=c[:d]; p0=np.concatenate([c2.real,c2.imag,[min(e,emax)],[y0]]); t0=time.time()
    r=minimize(lambda p:-funcs(p,d,S)[2],p0,constraints=[dict(type='ineq',fun=lambda p:funcs(p,d,S)[0]),dict(type='eq',fun=lambda p:np.array([funcs(p,d,S)[1]]))],bounds=[(None,None)]*(2*d)+[(0,emax),(.4,.97)],method='SLSQP',options=dict(maxiter=300,ftol=1e-10))
    g,q0,vrr,cc=funcs(r.x,d,S); c=cc; e=r.x[2*d]; y0=r.x[2*d+1]
    print('rank one d=%d emax=%.2f: v_rr=%.6f  e=%.3f y=%.4f  min constraint %.1e  q(pi) %.1e  |tail coefficient| %.1e  %s [%.0fs]'%(d,emax,vrr,e,y0,g.min(),q0,abs(c[-1]),r.message[:30],time.time()-t0),flush=True)
def univ(c):
    d=len(c); phi=c/np.arange(1,d+1); dr=np.roots(c[::-1]); mr=np.min(np.abs(dr))
    z=np.exp(1j*np.linspace(0,2*np.pi,1201)); w=np.polyval(np.concatenate([[0],phi])[::-1],z)[:-1]; N=len(w); a=w; b=np.roll(w,-1); cr=lambda u,v:(np.conj(u)*v).imag
    for i in range(N):
        h=(cr(b-a,a[i]-a)*cr(b-a,b[i]-a)<0)&(cr(b[i]-a[i],a-a[i])*cr(b[i]-a[i],b-a[i])<0); h[[i,(i+1)%N,(i-1)%N]]=False
        if h.any(): return mr,False
    return mr,mr>1
print('univalence: smallest zero of Phi\' has modulus %.4f, boundary simple: %s'%univ(c)); np.save('one_%.2f.npy'%emax,np.concatenate([c,[e,y0]]))
for em in [float(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 else []:
    for d in [int(v) for v in sys.argv[6].split(',')]:
        S=setup(d); c2=np.zeros(d,complex); c2[:min(d,len(c))]=c[:d]; p0=np.concatenate([c2.real,c2.imag,[min(e,em)],[y0]]); t0=time.time()
        r=minimize(lambda p:-funcs(p,d,S)[2],p0,constraints=[dict(type='ineq',fun=lambda p:funcs(p,d,S)[0]),dict(type='eq',fun=lambda p:np.array([funcs(p,d,S)[1]]))],bounds=[(None,None)]*(2*d)+[(0,em),(.4,.97)],method='SLSQP',options=dict(maxiter=200,ftol=1e-10))
        g,q0,vrr,cc=funcs(r.x,d,S); c=cc; e=r.x[2*d]; y0=r.x[2*d+1]
        print('rank one d=%d emax=%.2f: v_rr=%.6f  e=%.3f y=%.4f  min constraint %.1e  q(pi) %.1e  |tail| %.1e [%.0fs]'%(d,em,vrr,e,y0,g.min(),q0,abs(c[-1]),time.time()-t0),'univ',univ(c),flush=True); np.save('one_%.2f.npy'%em,np.concatenate([c,[e,y0]]))
