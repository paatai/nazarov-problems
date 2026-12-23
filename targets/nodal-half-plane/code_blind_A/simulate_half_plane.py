# Test (not a proof): random plane wave in the half-plane {x_2>=0}, box [-L,L]x[0,L].
# p1(R): some zero arc attached to a unit interval of the line has diameter > R   (claim (i): <= C R^-c)
# p2(R): the domain of a boundary point has diameter > R                          (claim (ii): <= C (log R)^-c)
import numpy as np
from scipy.ndimage import label
rng=np.random.default_rng(5); L=64.; h=.5; x=np.arange(-L,L+h/2,h); y=np.arange(0,L+h/2,h); W=600
dirs=[(1,0),(0,1),(.7071,.7071),(.7071,-.7071),(.9239,.3827),(.3827,.9239),(.9239,-.3827),(.3827,-.9239)]
Rs=[4,8,16,32]; c1=np.zeros(4); c2=np.zeros(4); n1=n2=0; S=1500; same=np.zeros((3,3)); ns=0
X,Y=np.meshgrid(x,y,indexing='ij'); P=[X*a+Y*b for a,b in dirs]
for s in range(S):
    t=rng.uniform(0,2*np.pi,W); a=(rng.standard_normal(W)+1j*rng.standard_normal(W))/np.sqrt(W)
    f=((np.exp(1j*np.outer(x,np.cos(t)))*a)@np.exp(1j*np.outer(np.sin(t),y))).real
    A,na=label(f>0); B,nb=label(f<=0,structure=np.ones((3,3))); lab=np.where(A>0,A,B+na).ravel()
    o=np.argsort(lab,kind='stable'); st=np.flatnonzero(np.r_[True,np.diff(lab[o])>0]); D=np.zeros(na+nb)
    for p in P:
        v=p.ravel()[o]; D=np.maximum(D,np.maximum.reduceat(v,st)-np.minimum.reduceat(v,st))
    ids=np.unique(lab); full=np.zeros(na+nb+1); full[ids]=D[:len(ids)]
    row=lab.reshape(f.shape)[:,0]; mid=np.abs(x)<=16; d=full[row[mid]]
    for i,R in enumerate(Rs): c2[i]+=(d>R).mean()
    n2+=1
    # an arc between two neighbouring boundary points separates two domains; its diameter is at most min of the two, and the arc is long only if both are
    q=np.flatnonzero((f[:-1,0]>0)!=(f[1:,0]>0)); q=q[np.abs(x[q])<=16]; m=np.minimum(full[row[q]],full[row[q+1]])
    for i,R in enumerate(Rs): c1[i]+=(m>R).sum()/32.
print('R          ',Rs); print('p2: P(diam D(0)>R)                          ',(c2/n2).round(4)); print('mean number per unit length of zeros on the line',' with both adjacent domains > R (upper bound for p1):',(c1/n2).round(4))
print('local exponents p2:',np.round(-np.diff(np.log(c2))/np.log(2),2),' p1:',np.round(-np.diff(np.log(c1))/np.log(2),2))
