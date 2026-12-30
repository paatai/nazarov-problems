# Curated by Paata Ivanisvili
# s=13 (intervals .24,.671,2.295): the own part split by "coordinate flipped / not flipped"; anisotropy of the block diag(alpha x12, beta); the constants Q and A_in of the repair with two families of planes.
import sys, numpy as np
from math import comb
from s14_own import *
from scipy.linalg import hadamard
s=13; F=np.load(V+'F_s13.npy'); z=Ex(s,[0,.24,.671,2.295],F); e=z.Ef(1.); M=round(1/(32*e))
H=hadamard(16)[:,1:s+1]; C=np.concatenate([H,-H]); assert len({tuple(c) for c in C})==32
fl=(C!=C[0]); h=fl.sum(1); x,w=np.polynomial.legendre.leggauss(8); segs=[0,.02,.05,.1,.2,.35,.55,.8,1.1,1.5,2.,2.8,4.,6.,10.,20.,60.]
U=np.zeros(s+1); Fl=np.zeros(s+1); J=s+1; Q=Ain=oth=0.
for lo,hi in zip(segs,segs[1:]):
    for v,wv in zip((hi-lo)/2*x+(hi+lo)/2,(hi-lo)/2*w):
        t,d=z.mats(v); a=[]; b=[]
        for j in range(J):
            ep=np.exp(2j*np.pi*j/J); T=t[0]+ep*t[1]; a.append(z.SD(T,d[0]+0*d[1])[1]); b.append(z.SD(T,d[1]+0*d[0])[1])
        ca=(np.fft.fft(a)/J).real; cb=(np.fft.fft(b)/J).real
        for k in range(s):
            U[k]-=2*wv*ca[k]/(s*comb(s-1,k))/e; Fl[k+1]-=2*wv*cb[k]/(s*comb(s-1,k))/e
x,w=np.polynomial.legendre.leggauss(24)
for lo,hi in zip([0,.1,.2,.35,.55,.8,1.1,1.5,2.,2.8,4.,6.,10.,20.,60.,200.,1e3,1e4],[.1,.2,.35,.55,.8,1.1,1.5,2.,2.8,4.,6.,10.,20.,60.,200.,1e3,1e4,1e5]):
    for v,wv in zip((hi-lo)/2*x+(hi+lo)/2,(hi-lo)/2*w):
        tau=v*v; sig=1/np.sqrt(1+1/tau); u=z.e/sig; f0=np.diff(Phi(u)); uu=np.where(np.isfinite(u),u,0); f2=f0-np.diff(uu*ph(uu)); pa=sig*f0; qa=sig**3*f2/tau
        m=2*wv*(z.mult*F*np.prod(pa[None,:]**z.n,1)*(z.n*np.divide(qa,pa,out=np.zeros(4),where=pa>0)[None,:]).sum(1)).sum()/e; r=z.Ef(tau)/e; Q+=m; oth+=m*r; Ain+=2*wv/tau*r*(tau/(1+tau))**(s/2+1)
print('per coordinate, one word at distance h: not flipped',{k:'%.3e'%U[k] for k in sorted(set(h))},' flipped',{k:'%.3e'%Fl[k] for k in sorted(set(h)) if k})
B=np.array([sum(Fl[h[c]] if fl[c,i] else U[h[c]] for c in range(32)) for i in range(s)])
print('own diagonal by coordinate:',np.round(B,7)); print('sum own=%.5f'%B.sum())
sp=[i for i in range(s) if np.sum(np.abs(B-B[i])<1e-9)==1]; print('special coordinate(s):',sp); sp=sp[0]; od=(sp+1)%s
ot=(1-1/M)*oth/s; Nsp=B[sp]+ot; Nod=B[od]+ot; a0=Nsp-Nod
print('M=%d other=%.5f trace=%.5f; block entries N_sp=%.7f N_ord=%.7f a0=N_sp-N_ord=%.3e'%(M,(1-1/M)*oth,B.sum()+s*ot,Nsp,Nod,a0)); print('Q=%.6f (Q/13=%.6f) A_in=%.6f'%(Q,Q/s,Ain))
