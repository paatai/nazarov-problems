# Curated by Paata Ivanisvili
# own random test of Lemma 4.1 (construction of the proof) and Lemma 4.2(b)
import numpy as np
rng=np.random.default_rng(7)
def dual(om,tau,B):
    q=len(om); N=4*q; z=np.exp(2j*np.pi*om*tau)
    V=np.vander(z,N,increasing=True)                       # rows: evaluation of z^i
    U,s,Vh=np.linalg.svd(V); r=(s>1e-10*s[0]).sum(); Z=Vh[r:].conj().T   # orthonormal basis of polynomials vanishing at z (V Z = 0)
    G=Z @ Z.conj().T                                          # sum_i v_i(x) conj v_i(y) coefficients
    F=np.array([np.trace(G,offset=-k) for k in range(-N+1,N)])/N          # F^(k), k=-(N-1)..N-1 : sum_i c_{i+k} conj c_i
    Fh=lambda k: F[k+N-1] if abs(k)<N else 0
    M=np.array([[Fh(j-i) for i in B] for j in B]); e=np.array([1.0 if j==0 else 0 for j in B]); h=np.linalg.solve(M,e)
    J=np.arange(min(B)-N+1,max(B)+N); a=np.array([sum(hi*Fh(j-i) for hi,i in zip(h,B)) for j in J]); return J,a
worst=0; w0=0; res=0; pt=0
for t in range(400):
    q=rng.integers(1,6); om=np.sort(rng.normal(size=q)*rng.choice([0.05,1,10])); tau=rng.uniform(0.05,1.5); nb=rng.integers(1,8)
    B=[0]+sorted(set(rng.integers(-12,13,size=nb-1).tolist())-{0}) if nb>1 else [0]
    J,a=dual(om,tau,B); y=rng.normal(); res=max(res,max(abs((a*np.exp(2j*np.pi*w*(y+J*tau))).sum()) for w in om)/np.abs(a).max())
    assert abs(a[J==0][0]-1)<1e-6 and all(abs(a[J==b][0])<1e-6 for b in B if b!=0)
    v=(np.abs(a)**2).sum(); worst=max(worst,np.log(v)/len(B))
    if B==[0]: w0=max(w0,v-1)
print('relation residual',res,' max log(sum|a|^2)/b =',round(worst,3),'(bound 20);  B={0}: max sum_{j!=0}|a_j|^2 =',round(w0,3),'(bound 0.444)')
bad=0; mx=0
for t in range(3000):
    q=rng.integers(1,9); om=rng.normal(size=q)*rng.choice([0.3,2,20]); c=rng.normal(size=q)+1j*rng.normal(size=q); s=rng.uniform(0.05,1); w1,w2=-rng.uniform(0,1),rng.uniform(0,1)
    g=np.linspace(w1-s,w2+s,6001); P=np.abs(np.exp(2j*np.pi*np.outer(g,om)) @ c)**2; d=g[1]-g[0]
    c0,len0=rng.uniform(w1,w2),rng.uniform(0,0.8)*(w2-w1); inB=(np.abs(g-c0)<len0/2)&(g>w1)&(g<w2); mB=inB.sum()*d
    rhs=np.log(48*q/s)+20+960*q*mB/s+np.log((P*~inB).sum()*d+1e-300); lhs=np.log(P[np.argmin(abs(g))]+1e-300); mx=max(mx,lhs-rhs); bad+=lhs>rhs
print('Lemma 4.2(b): violations',bad,' max(lhs-rhs) =',round(mx,2))
