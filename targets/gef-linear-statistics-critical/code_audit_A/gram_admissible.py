# Curated by Paata Ivanisvili
# Hostile audit A, evidence only: Lemma 16 / (3.2). log det Gamma(Lambda)/n^2 for admissible sets Lambda, random and clustered on purpose.
import numpy as np, math
rng=np.random.default_rng(3); a=math.sqrt(math.pi); eta=a/2
def gram(z):
    d=z[:,None]*np.conj(z)[None,:]; q=np.abs(z)**2/2; return np.exp(d-q[:,None]-q[None,:])
def tilepoints(n,off):
    # 2n x 2n grid y+eta Z^2; tile (i,j) owns the 2x2 block
    g=(np.arange(2*n)*eta-n*a/2+off); return g
for n in (4,6,8,10,12):
    res={}
    for name in ('random','pairs','quads','swap'):
        best=0
        for rep in range(6 if name in('random','swap') else 1):
            g=tilepoints(n,0.3*eta); idx=[]
            for i in range(n):
                for j in range(n):
                    if name in('random','swap'): p,q=rng.integers(0,2,2)
                    elif name=='pairs': p,q=(1 if i%2==0 else 0),0
                    else: p,q=(1 if i%2==0 else 0),(1 if j%2==0 else 0)
                    idx.append((2*i+p,2*j+q))
            S=set(idx)
            if name=='swap':  # the move of Lemma 17 along one matching (odd horizontal edges), endpoints replaced at random
                new=[]
                for (x,y) in idx:
                    x2=x+1 if x%2==1 else x-1
                    new.append((x2,y) if 0<=x2<2*n and (x2,y) not in S and rng.random()<.8 else (x,y))
                idx=new; assert len(set(idx))==n*n
            z=np.array([g[x]+1j*g[y] for x,y in idx]); s,l=np.linalg.slogdet(gram(z)); best=min(best,l/n**2)
        res[name]=round(best,3)
    print('n',n,'min log det/n^2:',res,flush=True)
