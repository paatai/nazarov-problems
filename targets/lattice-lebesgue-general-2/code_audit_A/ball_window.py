# Theorem S, Step 4 for n=2: the tree sum T(S)=sum 1/(r_1 r_2) for the exact disc in a small window B(q,r), lattice almost orthogonal to an irrational direction.
# It must grow like ln^2(lam) for r much smaller than 1, as long as r^2 lam is large. Curated by Paata Ivanisvili
import numpy as np, math
def tree(lam,r,ang,b):
    xi=np.array([math.cos(ang),math.sin(ang)]); O=np.array([[xi[0],-xi[1]],[xi[1],xi[0]]]); A=np.rint(lam*O); N1=lam*lam        # columns near lam*O
    # points m with (A m - b)/N1 = x, |x|<r/4 cap: xi.x > |x|^2/2, depth < r^2/64 (low part)
    hs=r*r/64; K=int(lam*(hs+4/lam))+3; W=int(lam*r/2)+3; b=np.array(b); c=np.linalg.solve(A,b)
    m1=np.arange(-3,K)+int(np.floor(c[0])); m2=np.arange(-W,W+1)+int(np.floor(c[1])); T=0.; j=0
    for a in m1:
        x=(A[:,0:1]*a+A[:,1:2]*m2[None,:]-b[:,None])/N1; d=xi@x; ok=(d>np.sum(x*x,0)/2)&(d<hs)
        n=int(ok.sum())
        if n: j+=1; T+=(math.log(n)+.5772 if n>50 else np.sum(1/np.arange(1,n+1)))/j
    return T
for r in (1.,.2,.05):
    print("r=%.2f:"%r,", ".join("lam=2^%d: T/ln^2(lam)=%.3f"%(e,tree(2.**e,r,1.2345,(.37,.61))/(e*math.log(2))**2) for e in (10,13,16,19)))
