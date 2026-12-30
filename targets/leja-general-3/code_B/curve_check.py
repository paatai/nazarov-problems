# Curated by Paata Ivanisvili
# Fourth report, Lemmas 1 and 2 on a non-convex smooth curve: gamma(t) = zeta + b zeta^{-2}, zeta = e^{it} (exterior map explicit; non-convex for b > 1/4). Interior map from a second kind integral equation.
# (0) identity int l_X j = -2 pi mu'(z); (1) max over X, z of A f_X(z); (2) max of int (|w-X|^e-|z-X|^e) a / (e |z-X|^e).
import numpy as np, sys
b=float(sys.argv[1]); c1=float(sys.argv[2]); ss=[float(x) for x in sys.argv[3].split(',')]; ee=float(sys.argv[4]); N=1024
t=2*np.pi*np.arange(N)/N; g=lambda t:np.exp(1j*t)+b*np.exp(-2j*t); dg=lambda t:1j*np.exp(1j*t)-2j*b*np.exp(-2j*t); d2=lambda t:-np.exp(1j*t)-4*b*np.exp(-2j*t)
z=g(t); dz=dg(t); T=z[None,:]-z[:,None]; np.fill_diagonal(T,1); K=np.imag(dz[None,:]/T)/(2*np.pi); np.fill_diagonal(K,np.imag(d2(t)/dz)/(4*np.pi)); W=2*np.pi/N
sig=np.linalg.solve(0.5*np.eye(N)+W*K,-np.log(np.abs(z)))                          # Re h = -log|z| on Gamma, h = Cauchy integral of sig; phi(z) = z exp(h(z)) maps the inside to the disc
fr=np.fft.fftfreq(N,1/N); dsig=np.real(np.fft.ifft(1j*fr*np.where(np.abs(fr)<N/2,1,0)*np.fft.fft(sig))); Q=(sig[None,:]-sig[:,None])*dz[None,:]/T; np.fill_diagonal(Q,dsig); h=sig+W*Q.sum(1)/(2j*np.pi)
print('b=%.2f: max |Re h + log|z|| = %.1e'%(b,np.max(np.abs(h.real+np.log(np.abs(z))))))
th=np.unwrap(np.angle(z))+h.imag; per=np.fft.fft(th-t)/N; k=fr
def thi(x): return x+np.real(np.exp(1j*np.outer(x,k)) @ per)
def dthi(x): return 1+np.real(np.exp(1j*np.outer(x,k)) @ (1j*k*per))
print('interior correspondence: min theta_i\' = %.3f, max = %.3f'%(dthi(t).min(),dthi(t).max()))
from scipy.interpolate import CubicSpline
M=1<<15; tt=2*np.pi*np.arange(M+1)/M; pp=np.zeros(M,complex); pp[k.astype(int)]=per; pv=np.real(np.fft.ifft(pp)*M); cs=CubicSpline(tt,np.append(pv,pv[0]),bc_type='periodic'); dcs=cs.derivative()
def pair(t0,d):
    # z = g(t0), X = g(t0+d), 0 < |d| <= pi. Offsets graded at 0 (used symmetrically: principal value) and at |d|.
    lo=1e-4*abs(d); e=np.exp(np.linspace(np.log(1e-9),np.log(0.5),500)); o=np.concatenate([np.exp(np.linspace(np.log(lo),np.log(np.pi),1500)),abs(d)*(1-e),abs(d)*(1+e)]); o=np.unique(o[(o>=lo)&(o<=np.pi)])
    x,wg=np.polynomial.legendre.leggauss(4); m=(o[1:]+o[:-1])/2; hh=np.diff(o)/2; off=(m[:,None]+hh[:,None]*x).ravel(); hv=(hh[:,None]*wg).ravel(); f=np.zeros(1+2*len(ss)); s0=abs(dg(t0)); q0=t0%(2*np.pi); di=1+dcs(q0); R=abs(g(t0+d)-g(t0))
    vals=0
    for sg in (1,-1):
        v=t0+sg*off; z0=g(t0); dzw=np.exp(1j*t0)*np.expm1(1j*sg*off)+b*np.exp(-2j*t0)*np.expm1(-2j*sg*off); r=np.abs(dzw); dX=np.exp(1j*(t0+d))*np.expm1(1j*(sg*off-d))+b*np.exp(-2j*(t0+d))*np.expm1(-2j*(sg*off-d)); l=np.log(np.maximum(np.abs(dX),1e-300)/R)
        vm=v%(2*np.pi); dth=sg*off+cs(vm)-cs(q0); J=(1/(4*np.pi*np.sin(off/2)**2)+di*(1+dcs(vm))/(4*np.pi*np.sin(dth/2)**2))/s0*hv; row=[np.sum(l*J)]
        for s in ss:
            a=J*np.where(r<c1,(r/c1)**(-s),1.0); row+=[np.sum(l*a),np.sum(np.expm1(ee*l)*a)/ee]
        vals=vals+np.array(row)
    vals[0]+=1/s0; return np.concatenate([[R],vals])
rng=np.random.default_rng(1); res=[]
for t0 in np.linspace(0,2*np.pi,48,endpoint=False)+0.013:
    for d in np.concatenate([rng.uniform(-np.pi,np.pi,30),np.exp(rng.uniform(np.log(2e-3),0,20)),-np.exp(rng.uniform(np.log(2e-3),0,20))]): res.append(pair(t0,d))
res=np.array(res); er=np.abs(res[:,1]); print('pairs (z,X): %d ; identity error: max abs %.1e, max of error*R %.1e, median %.1e'%(len(res),er.max(),(er*res[:,0]).max(),np.median(er)))
for i,s in enumerate(ss):
    A=res[:,2+2*i]; B=res[:,3+2*i]; ph=np.where(res[:,0]<c1,(res[:,0]/c1)**(-s),1)/res[:,0]
    print('c1=%.2f s=%.2f: max A f_X = %.4f ; e=%.3f: max of the e-version = %.4f ; positive: %d, %d ; smallest |drift|/(identity error) = %.1f ; R<2c1: max of A f_X/(s phi(R)/R) = %.3f'%(c1,s,A.max(),ee,B.max(),(A>0).sum(),(B>0).sum(),np.min(np.abs(A)/np.maximum(er,1e-15)),np.max((A/(s*ph))[res[:,0]<2*c1])))
