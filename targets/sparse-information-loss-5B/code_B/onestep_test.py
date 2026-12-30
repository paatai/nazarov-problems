# Curated by Paata Ivanisvili
# numerics (m=2, n=1): is E Re(f^2+i(V[f]+h))^q >= Re(1+ih)^q for all f>=0 with mean 1 ?
# V[f]^(k) = i sum_{k2+k3=k} mult(k2,k3) f^(k2) f^(k3);  mode 'M': mult=k/sqrt(k2^2+k3^2);  mode number alpha: mult=(alpha k+beta k2)/sqrt(k^2+k2^2)
import numpy as np, sys
from scipy.optimize import minimize
seed=int(sys.argv[1]); N=int(sys.argv[2]); q=float(sys.argv[3]); modes=int(sys.argv[4]); trials=int(sys.argv[5]); amodes=sys.argv[6:]
rng=np.random.default_rng(seed)
K=N//2-1; ks=np.arange(-K,K+1); L=ks[:,None]-ks[None,:]; ok=np.abs(L)<=K; Li=np.where(ok,L,0)+K
k=ks[:,None]; k2=ks[None,:]; k3=L
def mult(mode):
    if mode=='M': D=k2**2+k3**2; num=k*np.ones_like(D)
    else:
        al=float(mode); be=2*np.sqrt(2)-al*(np.sqrt(2)+1); D=k**2+k2**2; num=al*k+be*k2
    return np.where(ok&(D>0),num/np.sqrt(np.maximum(D,1)),0.0)
x=np.arange(N)/N
def hat(f): fh=np.fft.fft(f)/N; return np.concatenate([fh[-K:],fh[:K+1]])
def ihat(c): z=np.zeros(N,complex); z[:K+1]=c[K:]; z[-K:]=c[:K]; return np.fft.ifft(z)*N
Phi=np.concatenate([[np.cos(2*np.pi*j*x) for j in range(1,modes+1)],[np.sin(2*np.pi*j*x) for j in range(1,modes+1)]])
def J(v,A,full=False):
    h=v[-1]; th=v[:-1] @ Phi; e=np.exp(th-th.max()); f=e/e.mean()+1e-9; fh=hat(f)
    V=np.real(ihat(1j*(A*fh[None,:]*fh[Li]).sum(1))); w=f*f+1j*(V+h); w0=1+1j*h
    val=np.real(w**q).mean()-np.real(w0**q); dw=q*w**(q-1); Bs=np.real(dw); BV=-np.imag(dw); nrm=((np.sqrt(f)-1)**2).mean()+1e-6; W=(1+h*h)**((1-q)/2)
    if full: return val*W,nrm,f
    lh=np.conj(hat(BV)); c1=1j*((lh[:,None]*A)*fh[Li]).sum(0); T=1j*(lh[:,None]*A)*fh[None,:]; c2=np.zeros(2*K+1,complex); np.add.at(c2,Li[ok],T[ok])
    g=np.real(ihat(np.conj(c1)))+np.real(ihat(np.conj(c2)))
    gf=(2*f*Bs+g)/N; gh=BV.mean()+np.imag(q*w0**(q-1))
    gf=gf/nrm-val/nrm**2*(1-1/np.sqrt(f))/N
    return W*val/nrm,np.concatenate([W*(Phi @ (f*gf-(gf @ f)*f/N)),[W*gh/nrm+val/nrm*(1-q)*h*W/(1+h*h)]])
for mode in amodes:
    A=mult(mode); v0=rng.normal(size=2*modes+1)*.5; g=J(v0,A)[1]; d=rng.normal(size=2*modes+1); e=1e-5
    chk=(g @ d,(J(v0+e*d,A)[0]-J(v0-e*d,A)[0])/(2*e)); best=(9,None)
    for _ in range(trials):
        v=np.concatenate([rng.normal(size=2*modes)*rng.choice([0.3,1,2,3])/np.tile(np.arange(1,modes+1),2)**rng.choice([0.5,1]),[rng.normal()*rng.choice([0.2,1,4])]])
        r=minimize(J,v,args=(A,),jac=True,method='L-BFGS-B',options=dict(maxiter=200))
        val,nrm,f=J(r.x,A,True); tail=np.abs(hat(f)[:K//2]).max()
        if r.fun<best[0]: best=(r.fun,round(val,5),round(nrm,4),'h',round(r.x[-1],3),'f',round(f.min(),4),round(f.max(),2),'tail',round(tail,5))
    print('mode',mode,'gradcheck',np.round(chk,5),'min ratio',np.round(best[0],5),best[1:],flush=True)
