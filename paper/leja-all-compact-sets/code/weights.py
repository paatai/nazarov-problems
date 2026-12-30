# Curated by Paata Ivanisvili
# N162, paper leja-all-compact-sets, Section 6: check of the two examples of weighted Leja sequences.
# For the points and the numbers g_t of Proposition 6.3: the inequality (6.1), the size of the loss, the smallest distance, and the exact minimum over all paths.
import numpy as np
def rev(m):
    r=np.zeros(1)
    while len(r)<m: r=np.concatenate([r,r+1/(2*len(r))])
    return r
def example(radii,m,A):
    e=np.exp(2j*np.pi*rev(m)); sig=np.array([bin(q).count('1') for q in range(m)]); I=len(radii)-1; x=[0j]; g=[0.]; base=np.log(radii[0])
    for i in range(I):
        x+=list(radii[i]*e); g+=list(base+np.arange(m)*np.log(radii[i])+sig*np.log(2)); base+=m*np.log(radii[i])+A*np.log(2)
    x.append(radii[I]); g.append(base); return np.array(x),np.array(g)
def check(name,x,g):
    n=len(x)-1; d=np.abs(x[:,None]-x[None,:])+np.eye(n+1); lg=np.log(d); worst=9e9; best=np.zeros(n+1)
    for t in range(1,n+1):
        tail=np.cumsum(lg[t,:t][::-1])[::-1]; worst=min(worst,(tail-(g[t]-g[:t])).min()); best[t]=(best[:t]+tail).min()
    loss=g[n]-lg[0,1:n].sum(); exact=best[n]-lg[0,1:n].sum()
    print(f"{name}: n={n}, smallest distance {(d+9*np.eye(n+1)).min():.3e}, smallest margin in (6.1) {worst:.1e}, log of the loss at x_0: {loss:.3f} (minimum over all paths {exact:.3f}), /sqrt(n) {loss/np.sqrt(n):.3f}, /log^2 n {loss/np.log(n)**2:.3f}",flush=True)
for R in (2,3,5,8,12):
    m=2**int(np.ceil(np.log2(4*R))); r=[(R+i)/2 for i in range(R+1)]; check(f"disc R={R}",*example(r,m,1))
for p in (3,5,7,8):
    check(f"continuum p={p}",*example([4.**(-2*p+i) for i in range(p+1)],2**p,p))
