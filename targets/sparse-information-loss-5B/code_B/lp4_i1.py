# Curated by Paata Ivanisvili
# LP with exact Taylor data b_n(alpha) (m=2,n=1,i=1): p_n(v)=sum_j c_nj e^{-lam_j v}, n<=N; see ideas_B2.md
import numpy as np, sys
from math import lgamma, exp
from scipy.optimize import linprog
N=int(sys.argv[1]); slR=float(sys.argv[2]); lam=np.array([float(z) for z in sys.argv[3].split(',')]); Jn=len(lam); out=sys.argv[4]
def taylor(M=4096):
    yy=np.exp(2j*np.pi*np.arange(M)/M); y0=1.2+.4j; q=np.sqrt(5/4)*abs(y0)*np.sqrt(1-yy/y0)*np.sqrt(1-yy/np.conj(y0))
    rs=np.linspace(0,1,600)[:,None]; Y=rs*yy[None,:]; s=np.sqrt(5/4)*abs(y0)*np.sqrt(1-Y/y0)*np.sqrt(1-Y/np.conj(y0)); T=3-2*Y+2*s
    S=np.sqrt(np.abs(T[-1]))*np.exp(.5j*np.unwrap(np.angle(T),axis=0)[-1]); A=.5*S/q; C=(2-3*yy+2*q)/(4*q*S)
    th=np.array([exp(lgamma(.5+k)-lgamma(.5)-lgamma(k+1)) for k in range(N+2)])
    return [np.real(np.fft.fft(F)/M)[:N+2]/th for F in (A,C)]
bA,bC=taylor(); s2=np.sqrt(2)
nv=N*Jn+2; ia,ie=nv-2,nv-1; ix=lambda k,j:(k-1)*Jn+j
Aeq=[];beq=[]
for k in range(1,N+1):
    r=np.zeros(nv); r[(k-1)*Jn:k*Jn]=1; r[ia]=-(bA[k]-(1+s2)*bC[k]); Aeq.append(r); beq.append(2*s2*bC[k])
Aub=[];bub=[]; vg=np.concatenate([[0],np.geomspace(.003,300,55)])
for k in range(1,N+2):
    for v in vg:
        e=np.exp(-lam*v); r=np.zeros(nv); rhs=0.
        if k<=N: r[(k-1)*Jn:k*Jn]=e*(k+2*lam-v*lam*(1+4*lam))
        if k>1: r[(k-2)*Jn:(k-1)*Jn]-=k*e
        else: rhs+=1.
        if k<=N: rhs-=slR*0.93**k*(1+k*min(v,1))/(1+v)
        Aub.append(r); bub.append(rhs)
M=256; rr=0.97*np.exp(2j*np.pi*np.arange(M)/M)
def Sk(a,b):
    L2=(1+4*lam)[:,None]; f=(1-rr**2)*L2*(a*a-2*rr*a*b+b*b+(1-rr**2)*L2)**(-1.5); c=np.real(np.fft.fft(f,axis=1)/M)/0.97**np.arange(M); return c[:,:N+1]
for ph in np.linspace(-np.pi/4,np.pi/4,21):
    for R in np.geomspace(.1,60,20):
        Q=Sk(R*np.cos(ph),R*np.sin(ph)); w=(1+R*R)**1.5; r=np.zeros(nv); r[:N*Jn]=-(Q[:,1:].T*w).ravel(); r[ie]=1; Aub.append(r); bub.append(Q[0,0]*w)
c=np.zeros(nv); c[ie]=-1
res=linprog(c,A_ub=np.array(Aub),b_ub=np.array(bub),A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=[(-30,30)]*(nv-2)+[(.3,2.),(-9,9)],method='highs')
print(res.status,res.message)
if res.x is not None:
    print('alpha',res.x[ia],'eps',res.x[ie]); np.savez(out,x=res.x,lam=lam,bA=bA,bC=bC,N=N)
