# Curated by Paata Ivanisvili
"""Section 6.2, Steps 2, 4, 5 on one block J=[2^j,2^{j+1}), |J|=L: heavy cells, partition, Lemma 6.1, (6.10), Omega_1>=<Omega>_I.

Omega is piecewise constant on the 2^K cells of the last generation.  Lemma 6.1 is solved exactly: the total mass mu_t(a) is a
piecewise linear function of t, given for a node by the parametrization t=u-S(u), z=S(u) of the proof.
"""
import numpy as np
rng=np.random.default_rng(3)
def tree(V):
    """V: values on 2^m leaves (dyadic order). Returns mu on the leaves for t=0."""
    m=int(np.log2(len(V))); lev=[[ (np.array([0.,v,v+1.]),np.array([v,0.,0.])) for v in V]]
    Ss=[]
    for g in range(m):
        cur=lev[-1]; new=[]; SS=[]
        for i in range(0,len(cur),2):
            (t1,z1),(t2,z2)=cur[i],cur[i+1]
            u=np.union1d(t1,t2); S=np.interp(u,t1,z1,right=0.)+np.interp(u,t2,z2,right=0.)
            SS.append((u,S)); t=u-S
            # restrict to t>=0
            if t[0]<0:
                k=np.searchsorted(t,0.); lam=(0-t[k-1])/(t[k]-t[k-1]); u0=u[k-1]+lam*(u[k]-u[k-1]); S0=S[k-1]+lam*(S[k]-S[k-1])
                t=np.r_[0.,t[k:]] if t[k]>0 else t[k:]; z=np.r_[S0,S[k:]] if len(t)==len(S)-k+1 else S[k:]
            else: z=S
            new.append((t,z))
        Ss.append(SS); lev.append(new)
    par=np.array([0.])
    for g in range(m-1,-1,-1):
        nx=np.empty(2*len(par))
        for i,t in enumerate(par):
            u,S=Ss[g][i]; tt=u-S; uu=np.interp(t,tt,u) if t<=tt[-1] else t
            nx[2*i]=nx[2*i+1]=uu
        par=nx
    return np.maximum(V-par,0.),(lev[-1][0][1][0])
def F(s): # int_0^s log(4/|y|) dy, odd in s
    a=np.abs(s); r=np.where(a>0,a*np.log(4/np.where(a>0,a,1))+a,0.); return np.sign(s)*r
def run(name,Om,L,eta,kap,K):
    M=[None]*(K+1); D=[None]*(K+1); e2=[None]*(K+2)
    M[K]=Om.copy()
    for q in range(K-1,-1,-1): M[q]=.5*(M[q+1][::2]+M[q+1][1::2])
    e2[K]=np.zeros(2**K); D[K]=np.zeros(2**K)
    for q in range(K-1,-1,-1):
        D[q]=.5*np.abs(M[q+1][::2]-M[q+1][1::2]); e2[q]=D[q]**2+e2[q+1][::2]+e2[q+1][1::2]
    n=int(np.ceil(np.log2((1+eta)*L/kap))); assert n<=K,(n,K)
    cov=np.zeros(1,bool); A=[]
    for q in range(0,n+1):
        if q: cov=np.repeat(cov,2)
        h=(M[q]+np.sqrt(e2[q])>=eta*L*2.0**-q)&~cov
        A+=[(int(p),q) for p in np.nonzero(h)[0]]; cov=cov|h
    light=np.nonzero(~cov)[0]; li=(M[n]+np.sqrt(e2[n]))[light]
    assert (li<eta*L*2.0**-n+1e-12).all()
    sJ=sum(4.0**-q for p,q in A); top=min([q for p,q in A]+[99])
    xc=np.array([L*(p+.5)*2.0**-q for p,q in A]); lc=np.array([L*2.0**-q for p,q in A])
    r=np.array([np.max(lc*(1+np.abs(x-xc)/lc)**-1.5) for x in xc])
    w64=0;eq=0;viol=0;mb=0;omin=9;mus=[];mm=0;eI=0;nle=0
    for (p,q),rc,l in zip(A,r,lc):
        # choose m
        m=0
        while True:
            s=sum((D[q+g][p*2**g:(p+1)*2**g]**2).sum() for g in range(m,K-q+1))
            if s<=kap**2 and l*2.0**-m<=kap: break
            m+=1
        mm=max(mm,m); V=M[q+m][p*2**m:(p+1)*2**m]; eI=max(eI,np.sqrt(e2[q+m][p*2**m:(p+1)*2**m]).max()); nle+=2**m
        mu,tot=tree(V); assert abs(mu.sum()-tot)<1e-8*max(1,tot)
        w=M[q][p]+np.sqrt(e2[q][p]); mb=max(mb,mu.sum()/w if w>0 else 0); w64=max(w64,w/(4*eta*l)) if q>0 else w64
        s=np.zeros(1); lvl=mu.copy(); sums=np.zeros_like(mu)
        for g in range(m+1): sums+=np.repeat(lvl,2**g); lvl=lvl[::2]+lvl[1::2] if len(lvl)>1 else lvl
        viol=max(viol,(V-sums).max()/max(1,V.max())); pos=mu>1e-9*max(1,mu.max()); eq=max(eq,np.abs(sums-V)[pos].max()/max(1,V.max()) if pos.any() else 0)
        # Omega_1 (only the term of c, exact) at random points of the leaves
        ed=np.arange(2**m+1)*l*2.0**-m; idx=rng.integers(0,2**m,min(400,2**m)); x=(idx+rng.random(len(idx)))*l*2.0**-m
        dens=mu/(l*2.0**-m); val=np.array([1+(rc*(F((ed[1:]-y)/rc)-F((ed[:-1]-y)/rc))@dens)/np.log(2) for y in x])
        omin=min(omin,(val-V[idx]).min()); mus.append(mu.sum())
    mus=np.array(mus); X=np.concatenate([xc,xc+lc,rng.random(300)*L]); T=max(np.sum(mus*r/(r**2+(x-xc)**2)) for x in X)/eta if len(A) else 0
    print('%-26s L=2^%d eta=%.3g cells=%4d scales %s s_J=2^%.1f leaves+light=%d | w(c)/(4 eta|c|)<=%.3f  max mass/w(c)=%.3f  V-sum<=%.0e  equality err %.0e  e_I<=%.3f kappa=%.3f  min(Om1-<Om>_I)=%.3f  sum mu r/(r^2+d^2)/eta=%.2f'%(
        name,int(np.log2(L)),eta,len(A),sorted(set(q for p,q in A)),np.log2(sJ) if A else -99,nle+len(light),w64,mb,viol,eq,eI,kap,omin,T),flush=True)
def main():
    K=15; L=2.0**10; N=2**K; x=(np.arange(N)+.5)*L/N
    lp=lambda z: np.maximum(np.log(np.maximum(z,1e-300)),0)
    run('one log spike',6*np.minimum(4,lp(4/np.abs(x-400.3))),L,2.0,.5,K)
    run('flat top, small width',60*(np.abs(x-300)<.8)*1.0,L,2.0,.5,K)
    s=np.zeros(N)
    for i in range(30): s+=rng.uniform(1,9)*np.minimum(rng.uniform(1,4),lp(2.0**rng.integers(-1,3)/np.abs(x-rng.uniform(0,L))))
    run('30 random log spikes',s,L,3.0,.5,K)
    s=np.zeros(N)
    for i in range(9): s+=np.minimum(3,lp(2.0**-i*6/np.abs(x-512-30*2.0**-i)))*3
    run('spikes accumulating at L/2',s,L,2.0,.5,K)
    s=np.zeros(N)
    for q in range(6,14): s+=rng.uniform(0,1.5,2**q).repeat(2**(K-q))*(rng.random(2**q)<.06).repeat(2**(K-q))*2
    run('random dyadic noise',s,L,2.0,.5,K)
    run('steep staircase',np.floor(np.maximum(0,12-np.abs(x-700)))*2.0,L,1.0,.5,K)
main()
