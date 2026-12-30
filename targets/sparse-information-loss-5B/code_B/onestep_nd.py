# Curated by Paata Ivanisvili
# numerics for n >= 2 (m = 2, field of i = M): one scale-separated step. Is E|(f^2, h+V[f])|^q >= |(1,h)|^q (q>0), resp. E log|.| >= log|(1,h)| (q=0), for all f>=0, mean 1, on the n-torus?
# V[f] = grad int_0^infty (P_tau f)^2 dtau/sqrt(tau), normalised so that the linear part of V is 2 x (vector Riesz transform).
import numpy as np, sys
from scipy.optimize import minimize
n=int(sys.argv[1]); N=int(sys.argv[2]); q=float(sys.argv[3]); kmax=int(sys.argv[4]); trials=int(sys.argv[5]); rng=np.random.default_rng(int(sys.argv[6])); m=int(sys.argv[7]) if len(sys.argv)>7 else 2
k1=np.fft.fftfreq(N,1/N); KK=np.meshgrid(*[k1]*n,indexing='ij'); k2=sum(k*k for k in KK); KD=[np.where(np.abs(k)==N//2,0,k) for k in KK]
z,w=np.polynomial.legendre.leggauss(36); a0,a1=np.log(2e-3/N*8),np.log(8.); s=np.exp(a0+(z+1)/2*(a1-a0)); ws=w/2*(a1-a0)*s*2/np.sqrt(np.pi)      # 1/|k| = (2/sqrt pi) int_0^infty exp(-s^2k^2) ds
E=np.exp(-s.reshape((-1,)+(1,)*n)**2*k2); ax=tuple(range(1,n+1)); wsr=ws.reshape((-1,)+(1,)*n)
def field(f):
    U=np.real(np.fft.ifftn(E*np.fft.fftn(f),axes=ax)); G=np.fft.fftn((wsr*(U**m-1)).sum(0)); return [np.real(np.fft.ifftn(1j*k*G)) for k in KD],U
def fgrad(U,lams):
    dl=sum(np.real(np.fft.ifftn(-1j*k*np.fft.fftn(l))) for k,l in zip(KD,lams)); R=np.fft.fftn(wsr*m*U**(m-1)*dl,axes=ax); return np.real(np.fft.ifftn((E*R).sum(0)))
X=np.meshgrid(*[np.arange(N)/N]*n,indexing='ij'); ph=[]
rg=range(-kmax,kmax+1)
import itertools
for kv in itertools.product(rg,repeat=n):
    if kv>(0,)*n and sum(c*c for c in kv)<=kmax**2: t=2*np.pi*sum(c*x for c,x in zip(kv,X)); ph+= [np.cos(t)/np.sqrt(sum(c*c for c in kv)),np.sin(t)/np.sqrt(sum(c*c for c in kv))]
Phi=np.array([p.ravel() for p in ph]); D=len(Phi); T=N**n
def J(v,full=False):
    th=(v[:D] @ Phi); h=v[D:]; e=np.exp(th-th.max()); f=e/e.mean()+1e-7; F=f.reshape((N,)*n); V,U=field(F); V=[a+b for a,b in zip(V,h)]
    s=F**m; r2=s*s+sum(a*a for a in V); h2=1+(h @ h); W=h2**((2-q)/2)
    if q>0: val=(r2**(q/2)).mean()-h2**(q/2); c=q*r2**(q/2-1); gh=np.array([(c*a).mean() for a in V])-q*h*h2**(q/2-1)
    else: val=.5*np.log(r2).mean()-.5*np.log(h2); c=1/r2; gh=np.array([(c*a).mean() for a in V])-h/h2
    nr=((np.sqrt(f)-1)**2).mean()+1e-6
    if full: return val*W/nr,nr,f
    gf=((c*s*m*F**(m-1)).ravel()+fgrad(U,[c*a for a in V]).ravel())/T; gf=gf/nr-val/nr**2*(1-1/np.sqrt(f))/T
    return W*val/nr,np.concatenate([W*(Phi @ (f*gf-(gf @ f)*f/T)),W*gh/nr+val/nr*(2-q)*h*W/h2])
if __name__=='__main__':
    v=rng.normal(size=D+n)*.4; d=rng.normal(size=D+n); g=J(v)[1]; e=1e-5; print('grad',g @ d,(J(v+e*d)[0]-J(v-e*d)[0])/(2*e),'D',D,flush=True)
    best=[]
    for tr in range(trials):
        v=np.concatenate([rng.normal(size=D)*rng.choice([.3,1,2]),rng.normal(size=n)*rng.choice([0,.3,1.5])]); r=minimize(J,v,jac=True,method='L-BFGS-B',options=dict(maxiter=150)); R,nr,f=J(r.x,True); fh=np.abs(np.fft.fftn(f.reshape((N,)*n)))/T; tail=fh[np.sqrt(k2)>N/3].max()
        best.append((R,nr,np.linalg.norm(r.x[D:]),f.min(),f.max(),tail)); print('trial',tr,np.round(best[-1],4),flush=True)
