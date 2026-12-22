# Curated by Paata Ivanisvili
# Test E: direct computation of M_lambda f in dimensions 1 and 2 (p=4 and p=2): G = ||M_lambda f - f||_p/||f||_p, R = ||M_lambda f||_p^p/||f||_p^p.
# Averages by FFT (large zero padding), centres by a maximum filter with footprint lambda r K.  f >= 0 is rough or has many scales.
import numpy as np
from scipy.ndimage import maximum_filter, maximum_filter1d
from scipy.signal import fftconvolve
rng=np.random.default_rng(11)
# --- dimension 1
N=2**14; x=(np.arange(N)-N/2)/256.0
F1={'interval':(np.abs(x)<1)*1.0,'two intervals':((np.abs(x)<.2)|(np.abs(x-3)<.6))*1.0,'power':np.minimum(1,(np.abs(x)+1e-9)**-.35),
    'cantor':np.prod([(np.floor((x+8)*3**k)%3!=1)*1.0 for k in range(-1,4)],axis=0)*(np.abs(x)<8),'noise':(rng.random(N)<.3)*(np.abs(x)<4)*1.0,'gauss':np.exp(-x**2)}
def M1d(f,lam):
    best=f.copy(); c=np.concatenate([[0],np.cumsum(np.pad(f,N))]); i=np.arange(3*N)
    for r in np.unique(np.round(np.exp(np.linspace(0,np.log(N*.9),130))).astype(int)):
        A=(c[np.minimum(i+r+1,3*N)]-c[np.maximum(i-r,0)])/(2*r+1); w=int(lam*r); 
        best=np.maximum(best,maximum_filter1d(A,2*w+1)[N:2*N])
    return best
for lam in (.05,.2,.5,1.):
    out=[]
    for k,f in F1.items():
        m=M1d(f,lam); out.append('%s: '%k+' '.join('p%d R-1=%.3f G/lam^2=%.2f'%(p,(m**p).sum()/(f**p).sum()-1,(((m-f)**p).sum()/(f**p).sum())**(1/p)/lam**2) for p in (2,4)))
    print('n=1 lam',lam,' | '.join(out),flush=True)
# --- dimension 2
N=192; g=(np.arange(N)-N/2)/12.0; X,Y=np.meshgrid(g,g,indexing='ij'); R2=X**2+Y**2
F2={'disc':(R2<4)*1.0,'square':((np.abs(X)<2)&(np.abs(Y)<2))*1.0,'power':np.minimum(1,(R2+1e-9)**-.3),'noise':(rng.random((N,N))<.25)*(R2<16)*1.0,
    'carpet':np.prod([1-((np.floor((X+4.5)*3**k/1.0)%3==1)&(np.floor((Y+4.5)*3**k/1.0)%3==1))*1.0 for k in (-1,0,1)],axis=0)*(np.abs(X)<4.5)*(np.abs(Y)<4.5)}
nK={'square':lambda a,b:np.maximum(np.abs(a),np.abs(b)),'disc':lambda a,b:np.hypot(a,b),'l1':lambda a,b:np.abs(a)+np.abs(b)}
def M2d(f,lam,K):
    best=f.copy(); fp=np.pad(f,N//2)
    for r in np.unique(np.round(np.exp(np.linspace(0,np.log(N*.45),16))).astype(int)):
        t=np.arange(-r,r+1); ker=(nK[K](*np.meshgrid(t,t,indexing='ij'))<=r)*1.0; A=np.maximum(fftconvolve(fp,ker/ker.sum(),mode='same'),0)
        w=int(lam*r)
        if w>0:
            t=np.arange(-w,w+1); A=maximum_filter(A,footprint=nK[K](*np.meshgrid(t,t,indexing='ij'))<=lam*r) if K!='square' else maximum_filter(A,size=2*w+1)
        best=np.maximum(best,A[N//2:N//2+N,N//2:N//2+N])
    return best
for K in nK:
    for lam in (.2,1.):
        out=[]
        for k,f in F2.items():
            m=M2d(f,lam,K); out.append('%s: '%k+' '.join('p%d R-1=%.3f G/lam^2=%.2f'%(p,(m**p).sum()/(f**p).sum()-1,(((m-f)**p).sum()/(f**p).sum())**(1/p)/lam**2) for p in (2,4)))
        print('n=2',K,'lam',lam,' | '.join(out),flush=True)
