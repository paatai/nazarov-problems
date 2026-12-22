# Numerical test of Lemma 9.4 and Proposition 9.5 of the draft (evidence only), kappa = 1.
import numpy as np, sys, time
sys.path.insert(0,'code_check')
from check_chain import *
def chain(mode,k0,s,rng):
    """runs p_1=2^k0 < p_2 < ... ; returns the run starts, the g_i (i>=2) and the largest frequency"""
    p=[2.0**k0]; gs=[]
    for i in range(1,s):
        base=2.0**(k0+i)*(1.0 if mode!='jitter' else 1+0.0*rng.random())+ (0 if mode!='jitter' else 0)
        jump={'half':0.5,'random':rng.random(),'jitter':rng.random(),'threequarter':0.74}[mode]
        prev=p[-1]; m=np.ceil(base-prev-jump); start=prev+m+jump     # start in prev+jump+Z, >= base
        D0=jump%1.0; g=D0 if D0>0.25 else D0+1.0                     # g in (1/4,5/4], g = start-prev mod 1
        p.append(start); gs.append(g)
    return p,gs
def run(mode,s,k0,ks,rng,iters=12):
    p,gs=chain(mode,k0,s,rng); pj=list(zip(p[1:],gs)); top=2*p[-1]
    res=[]
    for k in ks:
        q,g=junctions(pj,p[0],k); lo=-3*max(top,2.0**(k+2)); hi=3*top
        Z=zeros(q,g,lo,hi)
        # Lemma 9.4
        y=np.concatenate([rng.uniform(-2**(k+3),2**(k+3),20000),rng.uniform(-top,top,20000),
             (q[:,None]+np.concatenate([-np.logspace(-1,3,60),np.logspace(-1,3,60)])[None,:]).ravel()])
        y=y[(y>lo/1.5)&(y<hi/1.5)]; d,w=dw(y,q,g); L=k*np.log(4)+logPhi(y,q,g)
        dz=dist(y,Z); ok=dz>1e-3
        r=L[ok]-np.log(dz[ok])-np.log(w[ok])+2*np.log1p(np.abs(y[ok])/2.0**k)
        # block
        J=Z[(Z>=2.0**k)&(Z<2.0**(k+1))]
        eps=1e-4; dPhi=np.exp(k*np.log(4)+logPhi(J+eps,q,g))/eps*sign(J+eps,Z)      # derivative with sign
        out=[]
        starts=[q[np.searchsorted(q,0)-1] if pj else q[-1]]+p[1:]
        edges=[starts[0]]+p[1:]+[1e18]
        for i in range(len(edges)-1):
            a,b=edges[i],edges[i+1]
            P=np.where((J>=a-1e-9)&(J<b-1e-6))[0]
            if len(P)==0: continue
            lam=J[P]; c=lam[0]%1.0
            def mat(coset,R):
                Y=np.arange(np.floor(-R),np.ceil(R))+coset
                F=np.exp(k*np.log(4)+logPhi(Y,q,g))*sign(Y,Z)
                near=dist(Y,Z)<1e-7; F=np.where(near,0,F)
                D=Y[:,None]-lam[None,:]; z=np.abs(D)<1e-6
                M=F[:,None]/np.where(z,1,D)/dPhi[P][None,:]; M=np.where(z,1,M); return Y,M
            R=min(2.0**(k+4),1.4*top) if False else 2.0**(k+4)
            Y,M=mat(c,R)
            b0=np.exp(2j*np.pi*rng.random(len(P)))
            for _ in range(iters):
                v=M.conj().T@(M@b0); b0=v/np.maximum(np.abs(v),1e-300)
            n1=np.linalg.norm(M@b0)*2.0**-k*2**(k/2)
            Y2,M2=mat(c+0.37,R); n2=np.linalg.norm(M2@b0)*2.0**-k*2**(k/2)
            sup=np.abs(M2@b0).sum()*2.0**-k          # sum over a coset of |E|, a bound for sup|T|
            tail=np.abs((M@b0)[Y>=2.0**(k+2)])*2.0**-k; Yt=Y[Y>=2.0**(k+2)]
            tl=np.sqrt((tail**2).sum())/(4.0**k*2.0**(-2.5*(k+2)))
            out.append((n1,n2,sup,tl))
        o=np.array(out)
        print(f'{mode:12s} s={s} k={k:2d} log-ratio Lemma 9.4: [{r.min():6.2f},{r.max():6.2f}]  pieces={len(out)}  2^(k/2)||T||: max {o[:,0].max():9.3g} (other coset {o[:,1].max():9.3g})  sum|E| {o[:,2].max():9.3g}  tail const {o[:,3].max():9.3g}',flush=True)
if __name__=='__main__':
    t=time.time()
    for mode in ('half','threequarter','random'):
        run(mode,6,7,range(7,12),rng)
    print('time %.0f s'%(time.time()-t))
