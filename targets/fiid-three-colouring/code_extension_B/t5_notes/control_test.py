# Curated by Paata Ivanisvili
"""Sanity test of Theorem C (floating point, not part of the proof): random piecewise constant mixtures w of activated types.
Checks h(z(s)) <= phi(s) as long as h >= 0, and B(z(s)) >= b(s)."""
import sys, numpy as np
from scipy.linalg import expm
def system(d,k):
    types=[(d,k)]; i=0
    while i<len(types):
        a,c=types[i]; i+=1
        if a==0: continue
        for u in ([(a-1,c)] if k>c else [])+([(a-1,c-1)] if c>=3 else []):
            if u not in types: types.append(u)
    types=[t for t in types if t[0]>=1]; n=len(types); ix={t:i for i,t in enumerate(types)}; E=np.zeros((n,n))
    for (a,c),j in ix.items():
        E[j,j]-=a
        for u,p in (((a-1,c),(k-c)/k),((a-1,c-1),c/k if c>=3 else 0)):
            if p>0 and u in ix: E[ix[u],j]+=a*p
    A=np.array([t[0] for t in types],float); h=np.array([t[0]-(2/k)*t[0]*(t[0]-1)*(t[1]==2) for t in types]); B=np.array([t[0]*(t[0]-2) for t in types],float)
    return types,E,A,h,B
if __name__ == "__main__":
    rng=np.random.default_rng(0)
    for d,k in ((5,3),(7,4),(10,5)):
        types,E,A,h,B=system(d,k); n=len(types); i0=0; ds=2e-3; N=int(1.2/ds)
        P=expm(E*ds).T; G=[h]; L=[B]
        for _ in range(N): G.append(P@G[-1]); L.append(P@L[-1])
        G=np.array(G); L=np.array(L); K=np.maximum(-G/A,0).max(1); La=np.maximum(L/A,0).max(1)
        phi=np.zeros(N+1); phi[0]=G[0,i0]
        for i in range(1,N+1):
            w=np.full(i,ds); w[0]=ds/2; phi[i]=(G[i,i0]+np.dot(w*phi[:i],K[i:0:-1]))/(1-ds/2*K[0])
        b=np.array([L[i,i0]-ds*np.dot(np.maximum(phi[:i],0),La[i:0:-1]) for i in range(N+1)])
        worst_h=-9; worst_b=9; smax=0
        for trial in range(400):
            z=np.zeros(n); z[i0]=1; blocks=int(rng.integers(1,9)); W=rng.dirichlet(np.full(n,rng.choice([0.05,0.3,1.0])),blocks)
            if trial%4==0: W=np.eye(n)[rng.integers(0,n,blocks)]
            steps=[expm((E-np.outer(w/A,h))*ds) for w in W]              # exact step for constant w (each block)
            for i in range(N):
                hz=h@z
                if hz<0: break
                worst_h=max(worst_h,hz-phi[i]); worst_b=min(worst_b,B@z-b[i]); smax=max(smax,i*ds)
                z=steps[min(blocks-1,int(i*ds*blocks/0.3))]@z
        print(f"({d},{k}): 400 random controls: max(h-phi) = {worst_h:.2e}, min(B-b) = {worst_b:.3f}, longest survival s = {smax:.3f} (phi<0 from {ds*np.argmax(phi<0):.3f})")
