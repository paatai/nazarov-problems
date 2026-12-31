# Curated by Paata Ivanisvili
# Explicit finite trees (class *, multipliers +-1), checked directly from the definition.
# 1. finite-horizon iteration on a coarse grid with exact splits only (jumps over s=Q with a finite weight W), policies stored;
# 2. the tree is written out leaf by leaf (branches of small mass are closed by the two-leaf construction of Lemma 1(b));
# 3. from the leaves (prob, phi, psi, omega) alone: means, min omega, A_1 constant at every node, multipliers, gain.
import sys, numpy as np
from scipy.spatial import ConvexHull
sys.setrecursionlimit(10000)
Q=float(sys.argv[1]); hs=float(sys.argv[2]); n=int(sys.argv[3]); m=int(sys.argv[4]); stages=int(sys.argv[5]); bt=float(sys.argv[6]); at=float(sys.argv[7]); cut=float(sys.argv[8])
W=1e4*Q; g=hs*np.arange(n+1); s=1+(Q-1)*np.linspace(0,1,m+1); B=g[-1]
U=np.zeros((n+1,n+1,m+1)); U[:]=-(np.abs(g[:,None]-g[None,:])/2)[:,:,None]; U[0,:,:]=s[None,:]-g[:,None]/2; U[:,0,:]=s[None,:]-g[:,None]/2
AA,SS=np.meshgrid(g,s,indexing='ij'); Pn=np.stack([AA.ravel()/B,(SS.ravel()-1)/(Q-1)],1)
pol=[]          # pol[t][(i,j,k)] = list of (prob, i',j',k', weight factor) ; children refer to stage t-1
hist=[U.copy()]
def plane(z):
    fl=z.min()-10*(1+abs(z).max()); pts=np.concatenate([np.column_stack([Pn,z]),np.array([[0,0,fl],[1,0,fl],[0,1,fl],[1,1,fl]])])
    H=ConvexHull(pts); idx=np.where(H.equations[:,2]>1e-12)[0]; e=H.equations[idx]
    v=-(Pn@e[:,:2].T+e[:,3][None,:])/e[:,2][None,:]; f=v.argmin(1); return v.min(1),H.simplices[idx][f]
for t in range(stages):
    V=U.copy(); P={}
    trans=(t%2==1)
    X=U.transpose(1,0,2) if trans else U       # X[i,j,k]: moving coordinate i, fixed coordinate j
    Y=X.copy()
    for j in range(1,n+1):
        val,sim=plane(X[:,j,:].ravel()); val=val.reshape(n+1,m+1); sim=sim.reshape(n+1,m+1,3)
        ib=X[:,j,m].argmax(); G=X[ib,j,m]/Q
        for i in range(1,n+1):
            for k in range(m+1):
                best=X[i,j,k]; act=None
                if val[i,k]>best+1e-10:
                    q=sim[i,k]
                    if q.max()<(n+1)*(m+1):
                        A=np.vstack([Pn[q].T,np.ones(3)]); lam=np.linalg.lstsq(A,np.array([g[i]/B,(s[k]-1)/(Q-1),1]),rcond=None)[0]
                        if lam.min()>-1e-9:
                            lam=np.clip(lam,0,None); lam/=lam.sum()
                            best=val[i,k]; act=[(l,int(c)//(m+1),j,int(c)%(m+1),1.0) for l,c in zip(lam,q) if l>1e-13]
                for k2 in range(k):            # jump over s=Q with finite W
                    if ib==i: continue
                    nb=i+1 if ib<i else i-1
                    if nb<0 or nb>n: continue
                    l=(s[k]-s[k2])/(W-s[k2]); nu=l*abs(ib-i)/abs(nb-i)
                    c=l*W*G+(1-l-nu)*X[i,j,k2]+nu*X[nb,j,k2]
                    if c>best+1e-10: best=c; act=[(l,ib,j,m,W/Q),(1-l-nu,i,j,k2,1.0),(nu,nb,j,k2,1.0)]
                if act: Y[i,j,k]=best; P[(j,i,k) if trans else (i,j,k)]=[(l,jj,ii,kk,f) if trans else (l,ii,jj,kk,f) for (l,ii,jj,kk,f) in act]
    U=np.maximum(U,Y.transpose(1,0,2) if trans else Y); pol.append(P); hist.append(U.copy())
def ij(x): return int(round(x/hs))
root=(ij(at),ij(bt),m); print("Q=%g grid %g x %d, s-levels %d, stages %d: value at (a,b,s)=(%g,%g,%g): %.6f"%(Q,hs,n,m+1,stages,at,bt,Q,hist[-1][root]))
leaves=[]; worstA1=0; nodes=0; multerr=0
def grow(t,st,pr,fac,phi,psi):
    # returns (mean omega, min omega) of the subtree, relative to its own root (conditional), appends leaves
    global worstA1,nodes,multerr
    nodes+=1; i,j,k=st; a,b,S=g[i],g[j],s[k]; assert abs(phi-(b-a)/2)<1e-7*(1+B) and abs(psi+(a+b)/2)<1e-7*(1+B)
    while t>0 and st not in pol[t-1]: t-=1
    if t==0 or pr*fac*S<cut:
        eta=1e-6; x=phi
        if S==1.0: eta=1.0 if x==0 or min(a,b)>0 else eta
        if eta==1.0: leaves.append((pr,phi,psi,fac)); return fac,fac
        e=-np.sign(x) if min(a,b)==0 else 0.0
        leaves.append((pr*eta,x/eta,psi+e*(x/eta-x),fac)); w2=(S-eta)/(1-eta); leaves.append((pr*(1-eta),0.0,psi-e*x,fac*w2))
        return fac*S,fac
    me=0; mi=1e300; sg=None
    for (l,ii,jj,kk,f) in pol[t-1][st]:
        ph=(g[jj]-g[ii])/2; ps=-(g[ii]+g[jj])/2; d1,d2=ph-phi,ps-psi
        if abs(d1)>1e-12:
            sgn=1 if d1*d2>0 else -1; multerr=max(multerr,abs(abs(d1)-abs(d2)))
            if sg is None: sg=sgn
            assert sg==sgn
        w,mn=grow(t-1,(ii,jj,kk),pr*l,fac*f,ph,ps); me+=l*w; mi=min(mi,mn)
    worstA1=max(worstA1,me/mi); return me,mi
a,b,_=root; w,mn=grow(stages,root,1.0,1.0,(g[b]-g[a])/2,-(g[a]+g[b])/2)
L=np.array(leaves); p,ph,ps,om=L.T; gain=(p*om*(ps>=0)).sum(); cost=(p*np.abs(ph)*om).sum()
print("nodes %d leaves %d  sum p %.12f  E phi %.9f  E omega %.9f  min omega %.6f  max_J <w>_J/min_J w %.9f  multiplier error %.1e"%(nodes,len(L),p.sum(),(p*ph).sum(),(p*om).sum(),om.min(),worstA1,multerr))
print("E[w 1(psi>=0)] = %.6f  E|phi|w = %.6f  gain = %.6f  |x2|*B/x3 >= %.6f"%(gain,cost,gain-cost,(g[a]+g[b])/2*gain/cost))
