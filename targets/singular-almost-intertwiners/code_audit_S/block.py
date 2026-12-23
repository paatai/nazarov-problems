# Curated by Paata Ivanisvili
# one-block test: Steps C and D for random and quantile points, own code
import numpy as np, sys
from scipy.optimize import brentq
rng=np.random.default_rng(5)
def sample(n):
    out=np.empty(0)
    while out.size<n:
        c=np.tan(np.pi*(rng.random(2*n+10)-.5)); keep=rng.random(c.size)<c*c/(1+c*c); out=np.concatenate([out,c[keep]])
    return out[:n]
cdf=lambda b:.5+(np.arctan(b)-b/(1+b*b))/np.pi
def quant(n):
    x=np.array([brentq(lambda b:cdf(b)-(k+.5)/n,0,1e7,xtol=1e-13) for k in range(n//2,n)]); return np.concatenate([-x[::-1],x])
def run(D,name):
    n=len(D); vb=((D-1j)/(D+1j))**2; w=1/D
    M=np.outer(w,vb); np.fill_diagonal(M,0)          # M[b,a]
    B=D*vb; G=1/D; K=B[None,:]*(G[:,None]-G[None,:]); den=D[None,:]-D[:,None]; np.fill_diagonal(den,1); M2=K/den; np.fill_diagonal(M2,0)
    diff=np.max(abs(M-M2)/(1+abs(M))); one=np.ones(n)
    nrm=np.linalg.norm(M/n,2)
    d=(np.linalg.norm(M@one/n)+np.linalg.norm(M.conj().T@one/n))/np.sqrt(n)
    def e(x):
        ph=np.exp(1j*np.outer(x,D)); return np.sum(ph.conj()*(ph@M.T),axis=1)/n**2
    F=lambda x:np.exp(1j*np.outer(x,D))@vb/n
    H=lambda x:np.exp(-1j*np.outer(x,D))@w/n
    x=np.linspace(-8,20,561)
    err=np.max(abs(e(x)-F(x)*H(x)))
    Fl=np.where(x<0,2/3*(x**3+6*x**2+6*x)*np.exp(np.minimum(x,0)),0); Hl=-1j*x*np.exp(-abs(x)); sel=abs(x)<=8
    dev=np.max(abs(F(x)-Fl)[sel]+abs(H(x)-Hl)[sel])
    # averages by the closed form of the geometric sum
    y0=D[None,:]-D[:,None]
    def mean(l,N,s,mat):
        y=s*l*y0; q=np.exp(1j*y)-1; np.fill_diagonal(q,1); g=(np.exp(1j*N*y)-1)/q/N; np.fill_diagonal(g,1); return np.sum(mat*g)/n**2
    FF=np.outer(vb.conj(),vb)
    fut=0; f2=0
    for l in (1/(2*np.max(abs(D))),1/(50*np.max(abs(D)))):
        for N in np.unique(np.concatenate([[1,2,3,5,10],np.round(np.geomspace(20,1e7/ l*0+1e6,24))])).astype(float):
            fut=max(fut,abs(mean(l,N,+1,M))); f2=max(f2,abs(mean(l,N,+1,FF)))
    l=1e-3/np.max(abs(D)); past=[mean(l,round(r/l),-1,M) for r in (1,4)]
    print(name,n,'| two forms of M agree to %.1e'%diff,'| norm %.3f'%nrm,'| defect %.4f'%d,'| max|e-FH| %.1e (bound %.1e)'%(err,2/n),'| dev of F,H %.3f'%dev,'| sup_N |future mean of e| %.4f'%fut,'| sup_N mean |F|^2 %.4f'%f2,'| past means at rho=1,4:',np.round(past,4),'(limits %.4fi, 0)'%(-np.exp(-2)),'| int w^2 %.3f'%np.mean(w*w),flush=True)
for n in (60,240,960): run(quant(n),'quantile')
for n in (240,960): run(sample(n),'random')
