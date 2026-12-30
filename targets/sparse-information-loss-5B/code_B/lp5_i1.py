# Curated by Paata Ivanisvili
# LP for the certificate (m=2,n=1,i=1): p_n(v)=b_n+sum_j c_nj(1-e^{-lam_j v}), n<=N, tail c_n = kappa r1^n at index jt; R_n>=margin, S>=eps(1+r^2)^{-3/2}
import numpy as np, sys, json
from math import lgamma, exp
from scipy.optimize import linprog
N=int(sys.argv[1]); lam=np.array([float(z) for z in sys.argv[2].split(',')]); al=float(sys.argv[3]); epsS=float(sys.argv[4]); mR=float(sys.argv[5]); kappa=float(sys.argv[6]); r1=float(sys.argv[7]); jt=int(sys.argv[8]); out=sys.argv[9]
J=len(lam); s2=np.sqrt(2)
def taylor(NN,M=4096):
    yy=np.exp(2j*np.pi*np.arange(M)/M); y0=1.2+.4j; q=np.sqrt(5/4)*abs(y0)*np.sqrt(1-yy/y0)*np.sqrt(1-yy/np.conj(y0))
    rs=np.linspace(0,1,600)[:,None]; Y=rs*yy[None,:]; s=np.sqrt(5/4)*abs(y0)*np.sqrt(1-Y/y0)*np.sqrt(1-Y/np.conj(y0)); T=3-2*Y+2*s
    S=np.sqrt(np.abs(T[-1]))*np.exp(.5j*np.unwrap(np.angle(T),axis=0)[-1]); A=.5*S/q; C=(2-3*yy+2*q)/(4*q*S)
    th=np.array([exp(lgamma(.5+k)-lgamma(.5)-lgamma(k+1)) for k in range(NN+1)])
    return [np.real(np.fft.fft(F)/M)[:NN+1]/th for F in (A,C)]
NT=90; bA,bC=taylor(NT); be=2*s2-(1+s2)*al; b=al*bA+be*bC
nv=N*J; ix=lambda k,j:(k-1)*J+j
ctail=lambda k:kappa*r1**k
vg=np.concatenate([[0],np.geomspace(.004,400,70)])
Aub=[];bub=[]
for k in range(1,N+2):
    for v in vg:
        e=np.exp(-lam*v); r=np.zeros(nv); g=k*(b[k-1]-b[k])           # R = g + sum_j k(c_{k-1}-c_k)(1-e)+c_k lam e(2-v(1+4lam))
        cof=-k*(1-e)+lam*e*(2-v*(1+4*lam))
        if k<=N: r[(k-1)*J:k*J]+=cof
        else: g+=ctail(k)*cof[jt]
        if k>1: r[(k-2)*J:(k-1)*J]+=k*(1-e)
        Aub.append(-r); bub.append(g-mR*(r1**k)*(1+k*min(v,1.))/(1+.1*v))
M=512; rad=0.985; rr=rad*np.exp(2j*np.pi*np.arange(M)/M)
def Sk(a,bb,L2,K):
    f=(1-rr**2)*L2[:,None]*(a*a-2*rr*a*bb+bb*bb+(1-rr**2)*L2[:,None])**(-1.5); return np.real(np.fft.fft(f,axis=1)/M)[:,:K]/rad**np.arange(K)
L2=np.concatenate([[1.],1+4*lam]); pts=[]
for ph in np.linspace(-np.pi/4,np.pi/4,25):
    for R in np.concatenate([np.geomspace(.1,40,18),[1e3]]): pts.append((R*np.cos(ph),R*np.sin(ph)))
SS=[]
for a,bb in pts:
    w=(1+a*a+bb*bb)**1.5; Q=Sk(a,bb,L2,NT+1)*w; d=Q[0][None,:]-Q[1:]   # d[j,n]
    base=(b*Q[0]).sum()+(ctail(np.arange(N+1,NT+1))*d[jt,N+1:NT+1]).sum()
    r=np.zeros(nv); r[:]=d[:,1:N+1].T.ravel(); Aub.append(-r); bub.append(base-epsS); SS.append((r,base))
# minimise l1 norm of c (split variables)
c=np.ones(2*nv); Au=np.array(Aub); Au=np.hstack([Au,-Au])
res=linprog(c,A_ub=Au,b_ub=np.array(bub),bounds=[(0,30)]*(2*nv),method='highs')
print(res.status,res.message, 'beta',be)
if res.x is not None:
    x=res.x[:nv]-res.x[nv:]; Cc=x.reshape(N,J); print('l1',np.abs(x).sum(),'nonzeros',(np.abs(x)>1e-7).sum(),'max',np.abs(x).max())
    np.set_printoptions(linewidth=200,suppress=True); print(np.round(Cc,3)); np.savez(out,C=Cc,lam=lam,al=al,kappa=kappa,r1=r1,jt=jt,N=N)
