# Numerical test of Section 9.2 of the draft (evidence only): the multiplier V, (9.18), and the
# functions T_k for residues in an arc of length eta < 1/2. No truncation: all but finitely many zeta_n are integers,
# so the function S of Kadec's lemma has finitely many Fourier coefficients S^(n), n in {n_j}.
import numpy as np
rng=np.random.default_rng(3)
def V(y,D):
    """the multiplier of Section 9.2: two sums with the weights w_m = 1-|m|/D, shifted by 2D and 5D"""
    y=np.asarray(y,float); m=np.arange(-D+1,D); w=1-np.abs(m)/D; out=1.0
    for sh in (2*D,5*D):
        s=np.zeros(y.shape)
        for a in range(0,len(m),512): s+=(w[None,a:a+512]/(y[...,None]+sh+m[None,a:a+512])).sum(-1)
        out=out*s
    return out
def lam(kind,eta,top):
    """1-separated set in [1,top) with min 1 and residues in an arc of length eta containing 0; returns n_j, f_j"""
    n=[1]; f=[0.0]
    if kind.startswith('runs'):
        L=int(kind[4:]); c=0; cnt=1
        while n[-1]<top:
            if cnt==L: c=1-c; cnt=0; step=1 if c==1 else 2     # gap 1+eta upwards, 2-eta downwards
            else: step=1
            n.append(n[-1]+step); f.append(eta*c); cnt+=1
    else:                                                       # random residues in [-eta/2,eta/2], random gaps
        while n[-1]<top:
            g=rng.uniform(-eta/2,eta/2); step=1+(rng.random()<.3)*rng.integers(1,4)
            while step+g-f[-1]<1: step+=1
            n.append(n[-1]+step); f.append(g)
    n=np.array(n); f=np.array(f); assert np.all(np.diff(n+f)>=1-1e-12); return n,f
for K in (1,2,4,16,128,1024):
    y=np.concatenate([np.arange(0,40*K)+.5,np.arange(0,12)*4*K]); v=V(y,K)
    assert np.all(v>=(K/(y+6*K))**2*(1-1e-12)) and np.all(v<=(K/(y+K))**2*(1+1e-12))
    z=-np.arange(0,40*K)-.5; a=np.abs(V(z,K)); q=a*(1+np.abs(z)/K)**2
    print(f'D={K:5d}  (9.18) for y>=0 holds;  y in 1/2+Z, y<0: max |V| = {a.max():.3f} (bound 36), max |V|(1+|y|/D)^2 = {q.max():.3f}')
print('T_k: 2^{k/2}||T_k||, sum over 1/2+Z of |E| (bounds sup|T_k|), decay constant, interpolation error, Parseval on 0.3+Z')
for eta in (.25,.4,.48):
    for kind in ('runs4','runs64','random'):
        for k in (5,7,9):
            K=2**k; n,f=lam(kind,eta,2*K+200); z=n+f; J=(z>=K)&(z<2*K)
            A=np.sinc(z[:,None]-n[None,:]); best=[0]*5
            # flat data: random, and adapted by a few steps of ascent for the L2 norm
            Y=np.arange(-40*K,40*K)+.5; M=V(Y,K)[:,None]*np.sinc(Y[:,None]-n[None,:])
            Ainv=np.linalg.inv(A)[:,J]/V(z[J],K)[None,:]; MM=M@Ainv
            b=np.exp(2j*np.pi*rng.random(J.sum()))
            for it in range(15):
                v=MM.conj().T@(MM@b); b=v/np.maximum(np.abs(v),1e-300)
            b=b/K; s=Ainv@b; E=lambda y: V(y,K)*(np.sinc(np.asarray(y)[:,None]-n[None,:])@s)
            e=MM@b; l2=np.linalg.norm(e); Y3=np.arange(-40*K,40*K)+.3
            tail=max(np.linalg.norm(E(y0+np.arange(0,30*K)))*y0**2/K**1.5 for y0 in (4.*K,8.*K,16.*K+.37))
            Ez=E(z+1e-9); Ez[J]-=b
            print(f'eta={eta} {kind:7s} k={k}: {l2*K**.5:7.2f} {np.abs(e).sum():7.2f} {tail:7.2f}   {np.abs(Ez).max()*K:.1e}   {np.linalg.norm(E(Y3))/l2:.4f}',flush=True)
