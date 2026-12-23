"""Scaling check of Lemma 5.6 and Lemma 6.1 on the sphere with a Gaussian version of v:
  v(a) = (1/eps) exp(-a_0^2/(2 eps^2) - |a_1|^2/(2 eps)) g(a_2,a_3),  g = -Re(a_2^3 conj(a_3)^2)/((1+|a_2|^2)^{3/2}(1+|a_3|^2)),  eps = delta/n.
Omega = half sphere around p.  Printed:
  E_p[V_far^2]/(eps n), V_far = integral over x in Omega, d(x,p) > 2 pi (one wave length), f conditioned on f(p)=0, grad f(p)=0;
  eps E[T^2]/|Omega|, T = integral of theta over Omega, f unconditioned.
  S_loc = (1/eps) * (integral of E[v(A(x))v(A(y))] over y in the square |y-x|_inf < 1.2), f unconditioned, the diagonal contribution;
  ratio = E_p[V_far^2]/(eps * int K(x,p)^2 dx * S_loc): close to 1 if the pairs of points at large distance are negligible.
All of them should stay bounded as n grows.   Usage: check_second_moments.py samples delta seed n1 n2 ..."""
import numpy as np, sys, time
from scipy.ndimage import uniform_filter
S,delta,rng=int(sys.argv[1]),float(sys.argv[2]),np.random.default_rng(int(sys.argv[3]))
for n in map(int,sys.argv[4:]):
    t0=time.time(); eps=delta/n; nu2=n*(n+1); nu=nu2**.5; h=.3*eps**.5                   # grid step in units where the eigenvalue is 1
    Nt=2*int(np.ceil(np.pi*nu/h/2))+1; Np=int(2**np.ceil(np.log2(2*np.pi*nu/h))); th=np.pi*np.arange(Nt)/(Nt-1); ks=np.arange(-n,n+1)
    Jp=np.diag(np.sqrt(n*(n+1)-ks[:-1]*(ks[:-1]+1.)),-1); ew,U=np.linalg.eigh((Jp-Jp.T)/2j)
    E=np.exp(-1j*th[:,None]*ew[None,:]); D=[((E*U[n+m].conj()[None,:])@U.T).real for m in (0,1,2,3)]; Dm1=((E[(Nt-1)//2]*U[n-1].conj())@U.T).real
    w=np.sin(th)*(np.pi/(Nt-1))*(2*np.pi/Np)*nu2; i0=(Nt-1)//2; ph=2*np.pi*np.arange(Np)/Np
    ct=np.sin(th)[:,None]*np.cos(ph)[None,:]                                              # cos of the angle to p=(pi/2,0)
    half=ct>0; far=half&(ct<np.cos(2*np.pi/nu))
    def field(c,m):
        z=np.zeros((Nt,Np),complex); z[:,ks%Np]=c[None,:]*D[m]; r=np.fft.ifft(z,axis=1)*Np
        return r.real if m==0 else r
    def sample():
        c=(rng.normal(size=2*n+1)+1j*rng.normal(size=2*n+1))/2**.5; c[n]=rng.normal()
        for k in range(1,n+1): c[n-k]=(-1)**k*np.conj(c[n+k])
        return c
    def v_of(c):
        a0=field(c,0); e=np.exp(-a0**2/(2*eps**2)); a1=field(c,1); e*=np.exp(-(a1.real**2+a1.imag**2)/(2*eps)); a2=field(c,2); a3=field(c,3)
        return a0,-e/eps*(a2**3*a3.conj()**2).real/((1+abs(a2)**2)**1.5*(1+abs(a3)**2))
    j0=max(1,int(.45/(np.pi/(Nt-1)))); band=slice(i0-j0,i0+j0+1); st=th[band]; ha,hb=int(round(1.2/(nu*np.pi/(Nt-1)))),int(round(1.2/(nu*2*np.pi/Np)))
    K=field(D[0][i0].astype(complex),0); W=w[:,None]; ik=(K**2*W)[far].sum(); VF=[]; TT=[]; SL=[]
    for _ in range(S):
        c=sample(); a0,v=v_of(c); TT.append((a0*(1+1/eps**2)*v*W)[half].sum())
        vb=v[band]; loc=uniform_filter(vb*np.sin(st)[:,None],size=(2*ha+1,2*hb+1),mode=('constant','wrap'))*(2*ha+1)*(2*hb+1)*(np.pi/(Nt-1))*(2*np.pi/Np)*nu2
        q=slice(ha,len(st)-ha); ww=np.sin(st)[q][:,None]; SL.append((vb[q]*loc[q]*ww).sum()/(ww.sum()*Np)/eps)
        c=c-(c@D[0][i0])*D[0][i0]-(c@D[1][i0])*D[1][i0]-(c@Dm1)*Dm1; a0,v=v_of(c); VF.append((v*K*W)[far].sum())
    VF,TT=np.array(VF),np.array(TT); q=VF**2/(eps*n); s=TT**2*eps/(2*np.pi*nu2)
    SL=np.array(SL); r=(VF**2).mean()/(eps*ik*SL.mean()); re=r*((VF**2).std()/(VF**2).mean()/S**.5)
    print("n=%d eps=%.4f grid %dx%d int K^2/n=%.3f | E_p V_far^2/(eps n)=%.4f+-%.4f  (mean of V_far %.4f+-%.4f) | eps E T^2/|Omega|=%.4f+-%.4f | S_loc=%.4f+-%.4f ratio=%.2f+-%.2f | %.0fs"%(n,eps,Nt,Np,ik/n,q.mean(),q.std()/S**.5,VF.mean(),VF.std()/S**.5,s.mean(),s.std()/S**.5,SL.mean(),SL.std()/S**.5,r,re,time.time()-t0),flush=True)
