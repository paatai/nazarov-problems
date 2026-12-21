"""Generator of certificate_n<NMAX>.json (floating point; nothing here is part of the proof, certificate_small_n.py verifies the output exactly).
Analytic centering with an infeasible start for the semidefinite system of Lemma 6 in the finite feature family.
usage: python3 generate_certificate.py 5 1,s,p 1,s,p 0   |   python3 generate_certificate.py 6 1,s,p,d 1,s,p,d 1"""
import os, sys, json, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certificate_small_n import *
import scipy.linalg as sl
def rnull(V,d):
    M=[list(v) for v in V];piv=[];r=0
    for c in range(d):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r];q=M[r][c];M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c];M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c);r+=1
    free=[c for c in range(d) if c not in piv];Z=np.empty((d,len(free)),dtype=object);Z[...]=Fr(0)
    for j,c in enumerate(free):
        Z[c,j]=Fr(1)
        for i,p in enumerate(piv): Z[p,j]=-M[i][c]
    return Z
def main(nmax,mk,mr,ext,rho=1e-3,iters=80,digits=14):
    t0=time.time();eqs,ineq=data(nmax,mk,mr,ext);fc=faces(mk,mr,ext);keys=list(eqs[-1][0].keys())
    fl=lambda M:np.array(M,dtype=float)
    print('data',round(time.time()-t0),flush=True)
    # gram of features for pruning: use diag blocks from pairs
    N=max(nmax,4);GR={}
    for t in tuples(nmax):
        S,S2,T,T2,n=sets(t)
        if not set(S)^set(S2): continue
        a=feat(J(S,N),J(T,N),'K',mk,ext);b=feat(J(S,N),J(S2,N),'R',mr,ext)
        for q in a: f=fl(a[q]);GR.setdefault(('K',q),[]).append(f@f.T)
        for q in b: f=fl(b[q]);GR.setdefault(('R',q),[]).append(f@f.T)
    Z={};Wh={}
    kk=[]
    for k in keys:
        G=sum(GR[k])/len(GR[k]);d=np.sqrt(np.diag(G));keep=[]
        for i in range(len(d)):
            if d[i]<1e-9: continue
            ix=keep+[i];Gn=G[np.ix_(ix,ix)]/np.outer(d[ix],d[ix])
            if np.linalg.eigvalsh(Gn)[0]>1e-6: keep.append(i)
        if not keep: continue
        V=[[v[i] for i in keep] for v in fc[k]];Z0_=rnull(V,len(keep))
        if Z0_.shape[1]==0: continue
        g=fl(Z0_).T@G[np.ix_(keep,keep)]@fl(Z0_);sc=[Fr(2)**int(round(-np.log2(np.sqrt(x)))) for x in np.diag(g)]
        ZZ=np.empty((len(d),Z0_.shape[1]),dtype=object);ZZ[...]=Fr(0)
        for a,i in enumerate(keep):
            for j in range(Z0_.shape[1]): ZZ[i,j]=Z0_[a,j]*sc[j]
        Z[k]=ZZ;g=fl(ZZ).T@G@fl(ZZ);L=np.linalg.cholesky(g+1e-13*np.trace(g)*np.eye(len(g)));Wh[k]=np.linalg.inv(L).T   # N = Wh M Wh^T
        kk.append(k)
    keys=kk
    T={k:np.array([Wh[k].T@fl(Z[k]).T@fl(d[k])@fl(Z[k])@Wh[k] for d,_,_ in eqs]+[ (Wh[k].T@fl(Z[k]).T@fl(d[k])@fl(Z[k])@Wh[k] if k in d else np.zeros((Z[k].shape[1],)*2)) for d,_,_ in ineq]) for k in keys}
    ne=len(eqs);b=np.array([float(p) for _,p,_ in eqs]);h=np.array([float(p) for _,p,_ in ineq]);lab=[l for _,_,l in ineq]
    A=np.hstack([T[k][:ne].reshape(ne,-1) for k in keys]);_,R_,piv=sl.qr(A.T,mode='economic',pivoting=True);dg=np.abs(np.diag(R_));r=(dg>1e-8*dg[0]).sum();rows=np.sort(piv[:r])
    Gm=np.hstack([T[k][ne:].reshape(len(h),-1) for k in keys]);oi=[i for i in range(len(h)) if np.abs(Gm[i]).max()>1e-12 and lab[i] not in ((1,2,0),(1,2,1))]
    Qr,Rr=np.linalg.qr(A[rows].T);A2=Qr.T;b2=np.linalg.solve(Rr.T,b[rows]);m1=len(b2);m2=len(oi);m=m1+m2;rhs=np.concatenate([b2,h[oi]])
    off=0;TT={}
    for k in keys:
        d=Z[k].shape[1];X=np.vstack([A2[:,off:off+d*d],Gm[oi][:,off:off+d*d]]).reshape(m,d,d);TT[k]=(X+X.transpose(0,2,1))/2;off+=d*d
    print('rank',r,'of',ne,'unknown',off,'dims',{':'.join(k):Z[k].shape[1] for k in keys},round(time.time()-t0),flush=True)
    M={k:np.eye(Z[k].shape[1]) for k in keys};s=np.ones(m2)*.1
    def op(M,s):
        v=sum(np.einsum('iab,ab->i',TT[k],M[k]) for k in keys);v[m1:]+=s;return v
    for it in range(iters):
        res=rhs-op(M,s);HH=np.zeros((m,m));gq=np.zeros(m)
        for k in keys:
            X=TT[k]@M[k];HH+=X.reshape(m,-1)@X.transpose(0,2,1).reshape(m,-1).T;gq+=np.einsum('iab,ab->i',TT[k],M[k]-rho*M[k]@M[k])
        HH[range(m1,m),range(m1,m)]+=s*s;gq[m1:]+=s;nu=np.linalg.lstsq(HH+1e-14*np.trace(HH)/m*np.eye(m),gq-res,rcond=None)[0];D={};l2=0;tm=1e9
        for k in keys:
            Y=np.tensordot(nu,TT[k],1);Dk=M[k]-rho*M[k]@M[k]-M[k]@Y@M[k];Dk=(Dk+Dk.T)/2;D[k]=Dk;Li=np.linalg.inv(np.linalg.cholesky(M[k]));w=np.linalg.eigvalsh(Li@Dk@Li.T);l2+=(w**2).sum()
            if w[0]<0: tm=min(tm,-1/w[0])
        ds=s-nu[m1:]*s*s;q=ds/s;l2+=(q**2).sum()
        if q.min()<0: tm=min(tm,-1/q.min())
        t=min(1.,.9*tm)
        for k in keys: M[k]=M[k]+t*D[k]
        s=s+t*ds;rn=np.abs(rhs-op(M,s)).max()
        if np.sqrt(l2)<1e-7 and rn<1e-10: break
    print('it',it,'newton %.1e res %.1e mineig %.1e minslack %.1e'%(np.sqrt(l2),rn,min(np.linalg.eigvalsh(M[k])[0] for k in keys),s.min()),round(time.time()-t0),flush=True)
    Nn={k:Wh[k]@M[k]@Wh[k].T for k in keys};print('mineig N',min(np.linalg.eigvalsh(Nn[k])[0] for k in keys),'max',max(np.abs(Nn[k]).max() for k in keys))
    out=dict(multK=mk,multR=mr,ext=ext,digits=digits,keys=[':'.join(k) for k in keys],rows=[int(i) for i in rows],Z={':'.join(k):[[[str(x.numerator),str(x.denominator)] for x in row] for row in Z[k]] for k in keys},
      N={':'.join(k):[[str(int(round(((Nn[k][i,j]+Nn[k][j,i])/2)*10**digits))) for j in range(len(Nn[k]))] for i in range(len(Nn[k]))] for k in keys})
    fn=os.path.join(os.path.dirname(os.path.abspath(__file__)),'certificate_n%d.json'%nmax);json.dump(out,open(fn,'w'));print('written',fn,round(time.time()-t0))
if __name__=='__main__':
    n=int(sys.argv[1]);main(n,sys.argv[2].split(','),sys.argv[3].split(','),bool(int(sys.argv[4])))
