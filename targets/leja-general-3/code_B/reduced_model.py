# Curated by Paata Ivanisvili
# Reduced model for nested circles: circle i=1..R (1 = outermost), nu_i nodes, local depth log2*s2(nu_i),
# mean potentials F_i - F_{i-1} = a*(N_{>=i} - t*mu_{>=i}), a = log(rho_{i-1}/rho_i). Greedy: smallest F_i - depth.
import numpy as np, sys, math
L2=math.log(2)
def run(nuN, a=L2, verbose=False):
    nuN=np.array(nuN,dtype=float); R=len(nuN); N=int(nuN.sum()); mu=nuN/N
    tail=np.cumsum(mu[::-1])[::-1]         # mu_{>=i}
    nu=np.zeros(R,dtype=int)
    best=0; 
    s2=lambda n: bin(n).count('1')
    dep=np.zeros(R)
    # F relative to F_1
    F=np.zeros(R)
    # derivative of F per step from the expected part: -a*sum_{j=2..i} tail_j
    dr=np.zeros(R); dr[1:]=-a*np.cumsum(tail[1:])
    hist=[]
    for t in range(N):
        lev=F-dep
        i=int(np.argmin(lev))
        nu[i]+=1
        F+=dr
        # a node on circle i raises circles j=2..i..R: F_j - F_1 increases by a*(min(i,j)-1)
        F+=a*(np.minimum(i,np.arange(R)))
        dep[i]=L2*s2(int(nu[i]))
        lev=F-dep
        depth=F.max()-lev.min()
        if depth>best: best=depth; bt=t+1
        if t+1>=N-3: hist.append((t+1,depth,F-lev.min()))
    return N,nu,best,bt,hist
if __name__=="__main__":
    for (R,m0,k) in [(6,3,2),(8,3,2),(10,3,2),(8,4,2),(10,4,2),(8,3,3),(10,3,3),(8,4,3),(10,4,3),(12,3,2),(12,3,3)]:
        nuN=[2**(m0+R-i)+2**k-1 for i in range(1,R+1)]
        N,nu,best,bt,hist=run(nuN)
        print(R,m0,k,"N",N,"final depth %.2f"%hist[-1][1],"max %.2f at %d"%(best,bt),"logN %.2f"%math.log(N),"R*k*log2 %.2f"%(R*k*L2), "nu ok",list(nu)==[int(x) for x in nuN])
