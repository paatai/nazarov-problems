# Curated by Paata Ivanisvili
# Lemma 7.3 and Lemma 7.2 (floating point): random G_0 with the properties (A), (B), many of them nearly zero on large sets; and sharpness for q=2.
import numpy as np, itertools
rng=np.random.default_rng(3); G=4096; x=np.arange(G)/G
def Z(q,S):
    w=np.exp(2j*np.pi/q)
    for r in range(q,0,-1):
        for J in itertools.combinations(range(q),r):
            M=np.array([[w**(j*s) for s in S] for j in J]); c=np.linalg.lstsq(M,-np.ones(r),rcond=None)[0]
            if np.abs(M @ c+1).max()<1e-9: return r
    return 0
bad=0; mn=9
for t in range(300):
    n=int(rng.integers(1,3)); q=[int(rng.choice([2,3,4])) for _ in range(n)]; S=[sorted(rng.choice(np.arange(1,a),int(rng.integers(1,a)),replace=False).tolist()) for a in q]; Q=np.concatenate([[1],np.cumprod(q)])
    def ok(k):
        for i in range(1,n+1):
            if k%Q[i-1]==0 and k%Q[i]!=0: return (k//Q[i-1])%q[i-1] in S[i-1]
        return k>0
    K=[k for k in range(-60,61) if k!=0 and ok(k)]
    # choose coefficients that make G_0 small on a set A of measure about theta: least squares on A
    th=1-np.prod([1-Z(q[i],tuple(S[i]))/q[i] for i in range(n)]); A=np.zeros(G,bool); m=int(G*min(.95,th*rng.uniform(.6,1.15))); per=int(Q[-1]); blk=rng.permutation(64)[:max(1,m*64//G)]
    A[np.isin((np.arange(G)*64)//G,blk)]=True
    F=np.exp(2j*np.pi*np.outer(x,K)); c=np.linalg.lstsq(np.vstack([F[A],1e-3*np.eye(len(K))*np.sqrt(G)]),np.concatenate([-np.ones(A.sum()),np.zeros(len(K))]),rcond=None)[0]; g=1+F @ c; nr=np.sqrt(np.mean(abs(g)**2))
    if nr>4: g=1+(g-1)*3.8/nr
    # descent identity: G_{i-1} at x+j/Q_i, number of small values at most Z
    for i in range(n,0,-1):
        def avg(h,Qi): return sum(np.roll(h,-(G*j)//Qi) for j in range(Qi))/Qi
        if G%Q[i]: continue
        Gi,Gm=avg(g,int(Q[i])),avg(g,int(Q[i-1])); vals=np.array([np.abs(np.roll(Gm,-(G*j)//int(Q[i]))) for j in range(q[i-1])]); r=np.sort(vals/np.maximum(np.abs(Gi),1e-300),axis=0); zi=Z(q[i-1],tuple(S[i-1])); big=np.abs(Gi)>1e-3
        mn=min(mn,r[zi][big].min() if zi<q[i-1] else 9)
print('smallest value of the (Z+1)-st smallest quotient |G_{i-1}(x+j/Q_i)|/|G_i(x)|: %.4f (must be >= eta > 0)'%mn)
s=np.where(x<.5,1.,-1.); k=np.fft.fft(1+s)/G; print('q=2, S={1}: G_0=1+sgn has even coefficients (k != 0) at most %.1e and vanishes on measure %.2f = theta'%(np.abs(k[2::2]).max(),np.mean(1+s==0)))
