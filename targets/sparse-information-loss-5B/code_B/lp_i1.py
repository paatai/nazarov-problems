# Curated by Paata Ivanisvili
# LP (heuristic search): extension w = sum_n int p_n(t^2/tau) e^{-t^2/4tau} ((2tau)^n/n!) |d^n u|^2 dtau/sqrt(tau), p_0=1, p_n(0)=b_n(alpha), with D>=0 termwise and s-kernel >=0 (m=2, n=1, i=1)
import numpy as np, sys
from scipy.optimize import linprog
Nn=int(sys.argv[1]) if len(sys.argv)>1 else 26
lam=np.array([0,.1,.25,.5,1,2,4,8,16.]); Jn=len(lam)
r0=.75+.25j
n=np.arange(0,Nn+1)
# b_n(alpha)=2Re(K rho0^n), K=.5+i(1.3286-1.2074 alpha); exact: ImK=(0.75-b_1)/.5
bA1=0.5*(2.4142135623730951*0+0) # placeholder
def Kcoef():
    # b_1(alpha)=alpha*bA1+beta*bC1 from closed formulas (derivatives at y=0)
    # Theta_A=.5*Sig/sqrtPi, Theta_C=(2-3y+2sqrtPi)/(4 sqrtPi Sig); numerically differentiate with complex step
    def Th(y):
        P=(5*y*y-12*y+8)/4; q=np.sqrt(P); S=np.sqrt(3-2*y+2*q); return .5*S/q,(2-3*y+2*q)/(4*q*S)
    h=1e-20; A,C=Th(1j*h); A0,C0=Th(0j); return A0.real,C0.real,2*A.imag/h,2*C.imag/h   # b_n=theta_n^{-1} coefficient, theta_1=1/2
A0,C0,A1,C1=Kcoef()
# beta=2sqrt2-(1+sqrt2)alpha ; b_1=alpha A1+beta C1 ; ImK=(0.75-b_1)/0.5
s2=np.sqrt(2); b1c=2*s2*C1; b1a=A1-(1+s2)*C1    # b_1=b1c+b1a*alpha
def b_aff(k):  # returns (const, coefficient of alpha)
    z=r0**k; # b_k=2Re(K z)= z.real - 2 ImK z.imag, ImK=1.5-2 b_1
    return z.real-2*z.imag*(1.5-2*b1c), 4*z.imag*b1a
nv=(Nn)*Jn+2  # c_{nj} n=1..Nn, alpha, eps
ia=nv-2; ie=nv-1
idx=lambda k,j:(k-1)*Jn+j
Aeq=[];beq=[]
for k in range(1,Nn+1):
    row=np.zeros(nv); row[[idx(k,j) for j in range(Jn)]]=1; c,a=b_aff(k); row[ia]=-a; Aeq.append(row); beq.append(c)
Aub=[];bub=[]
vg=np.concatenate([[0],np.geomspace(.01,200,60)])
for k in range(1,Nn+2):
    for v in vg:
        row=np.zeros(nv); rhs=0; e=np.exp(-lam*v)
        if k<=Nn:
            for j in range(Jn): row[idx(k,j)]-= -e[j]*(k+2*lam[j]-v*lam[j]*(1+4*lam[j]))*(1)
        # R = sum e[n c_{n-1}-c_n(...)] >=0  -> -R<=0
        if k-1>=1:
            for j in range(Jn): row[idx(k-1,j)]-=k*e[j]
        if k==1: rhs+=1*1.0   # n p_0 with p_0=1
        Aub.append(row); bub.append(rhs)
M=128; rr=0.93*np.exp(2j*np.pi*np.arange(M)/M)
def Sk(a,b):
    out=np.zeros((Nn+1,Jn))
    for j in range(Jn):
        L2=1+4*lam[j]; f=(1-rr**2)*L2*(a*a-2*rr*a*b+b*b+(1-rr**2)*L2)**(-1.5); c=np.real(np.fft.fft(f)/M)/0.93**np.arange(M); out[:,j]=c[:Nn+1]
    return out
phis=np.linspace(-np.pi/4,np.pi/4,25); rs=np.geomspace(.1,60,22)
for ph in phis:
    for r in rs:
        Q=Sk(r*np.cos(ph),r*np.sin(ph)); w=(1+r*r)**1.5; row=np.zeros(nv)
        for k in range(1,Nn+1): row[(k-1)*Jn:k*Jn]=-Q[k]*w
        row[ie]=1; Aub.append(row); bub.append(Q[0,0]*w)
c=np.zeros(nv); c[ie]=-1
bounds=[(-50,50)]*(nv-2)+[(.3,2.0),(-10,10)]
res=linprog(c,A_ub=np.array(Aub),b_ub=np.array(bub),A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=bounds,method='highs')
print('check b', [round(b_aff(k)[0]+1.1716*b_aff(k)[1],4) for k in range(1,9)])
print(res.status,res.message); 
if res.x is not None:
    print('alpha',res.x[ia],'eps',res.x[ie]); np.save('/tmp/lp_i1.npy',res.x)
    C=res.x[:-2].reshape(Nn,Jn); print(np.round(C[:12],3))
