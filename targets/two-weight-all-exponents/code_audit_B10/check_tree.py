# Curated by Paata Ivanisvili
# n017 B10, configuration of B10.1 for p<2. (A) J=1, K=4, n=2: exact kernel of R_1 against the main part T# (norm of the error matrix |A-A#| on l^p); eps=2^-9 is too large for H=2^7 on purpose, see (A') in check_growth.py. (B) norm of T# (nonlinear power iteration, lower bounds) for J=1,K=4 and J=2,K=5.
# (C) quadratic tests on 1_R|y1-c|^a (sgn), all intervals (contiguous ranges of points) and points c: best ratio found over FAMILIES (weights mu_nu>=0 on a dictionary, greedy ascent from several starts), for a=0,.5,1,q-1,3.
import numpy as np, sys, time
rng=np.random.default_rng(5)
class Tree:
    def __init__(s,J,K,p,eps=None):
        s.J,s.K,s.p=J,K,p; s.q=p/(p-1); s.dig=np.array([-2.**i for i in range(J,-1,-1)]+[2.**i for i in range(J+1)]); d=s.d=len(s.dig); s.eps=eps or 2.**(-J-5)
        s.lev=[np.ones(1)]; cnt=np.zeros((1,J+1)); s.c=[np.zeros(1)]; s.pi=[]
        idx=np.log2(abs(s.dig)).astype(int)
        for k in range(K):
            al=cnt[:,1:]<2*K*4.**-np.arange(1,J+1); pr=np.zeros((len(cnt),d))
            for j,i in enumerate(idx): pr[:,j]=.5*4.**-i*al[:,i-1] if i>0 else .5*(1-(al*4.**-np.arange(1,J+1)).sum(1))
            s.pi.append(pr); s.lev.append((s.lev[-1][:,None]*pr).ravel()); s.c.append((s.c[-1][:,None]+s.eps**k*s.dig[None]).ravel()); cnt=(cnt[:,None,:]+np.eye(J+1)[idx][None]).reshape(-1,J+1)
        s.sig=s.lev[K]; s.y=s.c[K]; s.th=(K*J)**-(1/p-.5); s.ok=s.sig>0
        X=np.zeros(1)
        for k in range(K): X=(X[:,None]+s.dig[None]**2).ravel()
        s.X=X
    def V(s,F):                         # F: (B, d^K) -> list over levels of theta sigma(S)^(-1/q) int_S t_k f dsigma, concatenated
        B=F.shape[0]; G=F*s.sig[None]; out=[]
        for k in range(s.K):
            g=G.reshape(B,s.d**k,s.d,-1).sum(3) @ s.dig; sg=s.lev[k]; out.append(np.where(sg>0,g*np.where(sg>0,sg,1)**(-1/s.q),0)*s.th)
        return np.concatenate(out,1)
    def Vt(s,g):                        # adjoint with respect to l^2 sum and dsigma
        out=np.zeros(s.d**s.K); o=0
        for k in range(s.K):
            m=s.d**k; sg=s.lev[k]; a=np.where(sg>0,g[o:o+m]*np.where(sg>0,sg,1)**(-1/s.q),0)*s.th; o+=m; out+=np.repeat((a[:,None]*s.dig[None]).ravel(),s.d**(s.K-k-1))
        return out
    def norm(s,it=400):
        best=0; p,q=s.p,s.q
        t=np.zeros(1)
        for k in range(s.K): t=(t[:,None]+s.dig[None]).ravel()
        for st in range(6):
            f=t.copy() if st==0 else (np.sign(t)*abs(t)**(q-1) if st==1 else rng.normal(size=len(t))*(1+abs(t))**rng.uniform(0,2)); f/=(s.sig @ abs(f)**p)**(1/p)
            for _ in range(it):
                g=s.V(f[None])[0]; r=(abs(g)**p).sum()**(1/p); h=s.Vt(np.sign(g)*abs(g)**(p-1)); f=np.sign(h)*abs(h)**(q-1); f/=(s.sig @ abs(f)**p)**(1/p)
            best=max(best,r)
            if st==0: r0=(abs(s.V(t[None])[0])**p).sum()**(1/p)/(s.sig @ abs(t)**p)**(1/p)
        return r0,best
def dictionary(T,al,nr):
    d,K=T.d,T.K; n=d**K; L=[];
    for k in range(K+1):                # all words S with c=c_S, and with c at the centre of a child
        m=n//d**k; ids=np.where(T.lev[k]>0)[0]; ids=ids if len(ids)<700 else rng.choice(ids,700,replace=False)
        for a in ids: L.append((a*m,(a+1)*m,T.c[k][a]))
        for a in ids[:200]: L.append((a*m,(a+1)*m,T.y[rng.integers(a*m,(a+1)*m)]))
    for _ in range(nr):                 # arbitrary intervals that cut the clusters, c anywhere
        k=rng.integers(0,K+1); a=rng.integers(0,d**k)*(n//d**k); m=n//d**k; i,j=np.sort(rng.integers(a,a+m+1,2)); j=max(j,i+1); kk=rng.integers(0,K+1); c=T.c[kk][rng.integers(len(T.c[kk]))] if rng.random()<.7 else T.y[rng.integers(n)]+rng.normal()*T.eps**rng.integers(0,K); L.append((i,min(j,n),c))
    A=[];G=[]
    for b in range(0,len(L),400):
        F=np.zeros((2*len(L[b:b+400]),n))
        for r,(i,j,c) in enumerate(L[b:b+400]):
            z=T.y[i:j]-c; u=np.where(z==0,1. if al==0 else 0.,abs(z)**al); F[2*r,i:j]=u; F[2*r+1,i:j]=u*np.sign(z)
        nn=(F**2*T.sig[None]).sum(1); g=nn>0
        if not g.any(): continue
        F=F[g]/np.sqrt((F[g]**2*T.sig[None]).sum(1))[:,None]; A.append((T.V(F)**2).astype(np.float32)); G.append((F[:,T.ok]**2).astype(np.float32))
    return np.concatenate(A),np.concatenate(G)
def quad(T,A,G,starts,it):
    s=T.sig[T.ok]; p=T.p; single=((A**(p/2)).sum(1)/((G**(p/2)) @ s))**(1/p); best=single.max(); n=len(A)
    for st in range(starts):
        m=np.zeros(n)
        if st==0: m[:]=1.
        else: j=rng.integers(0,n,rng.integers(2,400)); m[j]=np.exp(rng.normal(size=len(j))*2)
        for _ in range(it):
            a=m @ A; h=m @ G; na=(a**(p/2)).sum(); nh=s @ h**(p/2); ga=A @ np.where(a>0,np.where(a>0,a,1)**(p/2-1),0)/na; gh=G @ (s*np.where(h>0,np.where(h>0,h,1)**(p/2-1),0))/nh
            best=max(best,(na/nh)**(1/p)); rat=np.where(gh>0,ga/np.where(gh>0,gh,1),0); m=m*np.clip(rat,1e-3,1e3)**.7+(1e-3*m.max()*(rat>=np.sort(rat)[-5]) if _%5==0 else 0); m/=m.max()
    return single.max(),best
if __name__=='__main__':
    for p in (() if len(sys.argv)>1 else (1.5,1.2)):
        T=Tree(1,4,p,2.**-9); q=T.q; H=2.**7; N=3; rows=[];rs=[]
        ys=T.y[T.ok]; sy=T.sig[T.ok]
        for k in range(4):
            sk=T.eps**k; blk=T.d**(4-k)
            for a in np.where(T.lev[k]>0)[0]:
                D=2*H*sk; z=T.c[k][a]-ys; r=np.sqrt(D*D+z*z); rows.append(T.th*T.lev[k][a]**(-1/q)*(D/r)**N*z/sk*sy**(1/q)); e=np.zeros(len(T.y)); e[a*blk:(a+1)*blk]=np.repeat(T.dig,blk//T.d); rs.append(-T.th*T.lev[k][a]**(-1/q)*e[T.ok]*sy**(1/q))
        A=np.array(rows); As=np.array(rs); E=abs(A-As); f=np.ones(E.shape[1])
        for _ in range(300): g=E @ f; h=E.T @ g**(p-1); f=h**(q-1); f/=(f**p).sum()**(1/p)
        print('(A) p=%.1f J=1 K=4 eps=2^-9 H=2^7 (M=1): %d x %d matrix; l^p norm of |R_1 - T#|: %.4f'%(p,*A.shape,((E @ f)**p).sum()**(1/p)),flush=True)
    for J,K in [tuple(int(x) for x in a.split(',')) for a in (sys.argv[1:] or ['1,4','2,5'])]:
        for p in (1.5,1.2):
            T=Tree(J,K,p); t0=time.time(); r0,nb=T.norm(150 if J==2 else 400); print('(B) J=%d K=%d p=%.1f: points %d, max X/(KJ)=%.2f, E X/(KJ)=%.2f, |T#f|/|f| for f=sum t_k: %.3f, best found %.3f'%(J,K,p,T.ok.sum(),T.X[T.ok].max()/(K*J),(T.sig @ T.X)/(K*J),r0,nb),flush=True)
            for al in (0.,.5,1.,T.q-1,3.):
                A,G=dictionary(T,al,1500 if J==1 else 500); a,b=quad(T,A,G,6 if J==1 else 3,60 if J==1 else 40); print('    alpha=%.1f: dictionary %5d, one function at a time %.3f, quadratic (families) %.3f'%(al,len(A),a,b),flush=True)
