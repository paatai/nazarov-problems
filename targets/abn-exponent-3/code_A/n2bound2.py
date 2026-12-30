# Curated by Paata Ivanisvili
# N = 2: max_x min{(1+g)u_S, s2 u_S + P/2} against 1/2 (|S| = |Sigma| = 1); P from the symmetric system on S with hole g
import numpy as np, trop22 as T, sys
def cfg(Slist,n0):
    ends=[e for p in Slist for e in p]; ed=T.cells(ends,n0,60*(ends[-1]-ends[0]),1.3); x=(ed[1:]+ed[:-1])/2; s=np.zeros(len(x),bool)
    for l,r in Slist: s|=(x>l)&(x<r)
    K,q=T.gen(ed); return x,s,K,q
def val(Slist,s1,g,n0=40):
    x,s,K,q=cfg(Slist,n0); I=np.where(s)[0]; O=np.where(~s)[0]; Ai=np.linalg.inv(np.diag(q[I])-K[np.ix_(I,I)]); u=Ai @ np.ones(len(I))
    t,om=T.ghost(s,x,K,q,g,1.0); t=T.small(s,K,q,np.maximum(t,0),min(s1,1-s1)); P=Ai @ (K[np.ix_(I,O)] @ t[O]); a=(1+g)*u; b=(1-s1)*u+P/2; c=np.minimum(a,b); k=np.argmax(c); return c[k],u.max(),P[k],u[k],a[k],b[k],t.max()
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); W=[]
    for it in range(int(sys.argv[2])):
        M=int(rng.integers(1,4)); L=rng.dirichlet(np.ones(M)*rng.choice([.4,1,3])); h=10**rng.uniform(-2.5,.3,M); X=0; S=[]
        for i in range(M): S.append((X,X+L[i])); X+=L[i]+h[i]
        s1=10**rng.uniform(-2.5,-.30103); g=10**rng.uniform(-2.5,.5); v=val(S,s1,g); ref=val([(0,1)],.5,5.)[1] if it==0 else ref
        W.append((v[0]/ref/2*1.0,s1,g,S,v))
    W.sort(key=lambda w:-w[0])
    for w in W[:7]: print('ratio %.4f s1 %.4f g %.4f'%w[:3],[(round(l,3),round(r,3)) for l,r in w[3]],np.round(w[4],3))
    print('share > 1:',np.mean([w[0]>.5 for w in W]))
