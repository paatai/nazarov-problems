# Curated by Paata Ivanisvili
import numpy as np, sys
from symbody import Sym
S=Sym('I',60,N=60)           # large basis for analysis
print('degrees',S.deg,'nb',S.nb,flush=True)
def analyse(c,label):
    cc=np.zeros(S.nb); cc[:len(c)]=c
    geo=S.geom(cc); h,x,f,lam=geo; a0,a,_=S.section(cc,-1.,geo); A=a0+a@S.B; w=S.w
    psi=np.log(h); al=np.log(A); r=np.linalg.norm(x,axis=1); Bw=S.basis_at(x/r[:,None]); m=w*h*f/r**3
    ph=np.log(r); E=lambda g:w@g
    pk=S.B@(w*(psi-E(psi))); fk=Bw@(m*(ph-m@ph)); ak=S.B@(w*(al-E(al)))
    g1,g2=(cc@S.G1)/h,(cc@S.G2)/h; Dpsi=E(g1**2+g2**2); Dphi=m@(g1**2+g2**2)
    Ek=S.deg*(S.deg+1.); mk=2*S.mult(-1.)
    T1=Dpsi+np.sum(Ek*pk*ak); r1=np.sum(Ek*pk*fk)/Dpsi
    print(label,'lam %.3f |phi| %.4f h %.3f-%.3f'%(lam.min(),(m@(ph-m@ph)**2)**.5,h.min(),h.max()),'Dpsi %.5f Dphi/Dpsi %.3f r1(series) %.3f T1/Dpsi %.3f linear T1 %.3f'%(Dpsi,Dphi/Dpsi,r1,T1/Dpsi,1+np.sum(Ek*mk*pk*fk)/Dpsi))
    print('   k: E_k psi_k^2/Dpsi, E_k psi_k phi_k/Dpsi, ratio psi_k/phi_k, -m_k')
    print('  ',[(int(k),round(float(e*p*p/Dpsi),3),round(float(e*p*q/Dpsi),3),round(float(p/q),2) if abs(q)>1e-7 else None,round(float(-mm),2)) for k,e,p,q,mm in zip(S.deg,Ek,pk,fk,mk) if k<=36],flush=True)
# recompute near-solution from minres seeds
import subprocess
from scipy.optimize import least_squares
b=np.load('best_I_24.npy'); S24=Sym('I',24,N=26)
# transfer coefficients between bases (sign conventions): evaluate h at points of S
h=1+b@S24.basis_at(S.u); c=S.B@(S.w*h); c0=S.w@h; c=c/c0; c[np.abs(c)<1e-12]=0
analyse(c,'near-solution')
for t in (.25,.5,.75): analyse(t*c,'scaled %.2f'%t)
