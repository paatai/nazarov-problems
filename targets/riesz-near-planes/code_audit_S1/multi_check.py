# Curated by Paata Ivanisvili
# spot check of Section 5 (several scales at one centre), s=20: density F found with the author's multi.py, traces recomputed with my own program at t = .9, 1, 1.1; (max) through Lemma E: rho(t)<=1 on a fine grid
import sys, time
from s14_own import *
s=20; F=np.load('out/F_multi_20.npy'); st=[tuple(r) for r in np.load('out/st_multi_20.npy').tolist()]; idx={n:i for i,n in enumerate(st)}; E=[0,.24,.67,2.3]
F=np.clip(np.array([F[idx[n]] for n in states(s)]),0,1); z=Ex(s,E,F); e=z.Ef(1.); p=2*e
g=np.exp(np.linspace(np.log(1e-3),np.log(1e3),20001)); R=np.array([z.Ef(t) for t in g])/e; print('1/p=%.4f F in [%.3g,%.3g], share of 0<F<1: %.3f; max rho-1=%.2e at t=%.4f'%(1/p,F.min(),F.max(),float((z.mult*F*np.prod(z.q(1.)[None,:]**z.n,1))[(F>1e-6)&(F<1-1e-6)].sum()/e),R.max()-1,g[R.argmax()]),flush=True)
x,w=np.polynomial.legendre.leggauss(8); segs=[0,.05,.1,.2,.35,.55,.8,1.1,1.5,2.,2.8,4.,6.,10.,20.,60.]
for t in (1.,.9,1.1):
    t0=time.time(); y=Ex(s,[a/np.sqrt(t) for a in E],F); own=oth=0.
    for lo,hi in zip(segs,segs[1:]):
        for v,wv in zip((hi-lo)/2*x+(hi+lo)/2,(hi-lo)/2*w):
            T,D=y.mats(v); own-=2*wv*y.SD(T[0],D[0])[1].real/e
            tau=v*v; sig=1/np.sqrt(1+1/tau); u=y.e/sig; f0=np.diff(Phi(u)); uu=np.where(np.isfinite(u),u,0); f2=f0-np.diff(uu*ph(uu)); pa=sig*f0; qa=sig**3*f2/tau
            oth+=2*wv*(y.mult*F*np.prod(pa[None,:]**y.n,1)*(y.n*np.divide(qa,pa,out=np.zeros(4),where=pa>0)[None,:]).sum(1)).sum()/e*y.Ef(tau)/e
    print('t=%.2f own=%.6f other=%.6f trace/c=%.2e (%.0f s)'%(t,own,(1-p)*oth,own+(1-p)*oth,time.time()-t0),flush=True)
