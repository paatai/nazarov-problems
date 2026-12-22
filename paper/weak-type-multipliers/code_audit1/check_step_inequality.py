# Independent numerical test of the two key inequalities (evidence only).
# Value functions V_J on a lattice of the square / half-plane; J: root with halves J+ (weight wp) and J- (weight wm), leaves; T random.
import numpy as np, sys
rng=np.random.default_rng(7)
def two_sided(ws,T,n):
    # lattice p,q in {-n..2n}/n ; R outside (0,1)^2
    g=np.arange(-n,2*n+1)/n; P,Q=np.meshgrid(g,g,indexing='ij'); xi=np.abs(Q-P); inS=(P>1e-12)&(P<1-1e-12)&(Q>1e-12)&(Q<1-1e-12)
    def bic(F0,fixed,it=4000):
        V=F0.copy()
        for k in range(it):
            old=V.copy()
            for ax in (0,1):
                # concave envelope along each line by upper hull
                A=V if ax==0 else V.T
                for j in range(A.shape[1]):
                    y=A[:,j]; hull=[]
                    for i in range(len(y)):
                        while len(hull)>=2 and (y[hull[-1]]-y[hull[-2]])*(i-hull[-2])<=(y[i]-y[hull[-2]])*(hull[-1]-hull[-2]): hull.pop()
                        hull.append(i)
                    A[:,j]=np.interp(np.arange(len(y)),hull,y[hull])
            if np.max(np.abs(V-old))<1e-12: break
        return V
    leaves=[]
    for w,t in zip(ws,T):
        if not t: leaves.append(-w*xi)
        else:
            low=np.where(inS,-1e3,-w*xi); leaves.append(bic(low,None))
    mn=min(ws)
    N=len(g); idx=lambda a:a
    # split: W(P)=max over axis-parallel pairs of (V+(P+d)+V-(P-d))/2
    Vp,Vm=leaves
    W=np.full_like(Vp,-1e9)
    for d in range(-N,N+1):
        for ax in (0,1):
            A,B=(Vp,Vm) if ax==0 else (Vp.T,Vm.T); Wt=W if ax==0 else W.T
            i=np.arange(max(0,-d,d),min(N,N-d,N+d))
            if len(i): Wt[i]=np.maximum(Wt[i],(A[i+d]+B[i-d])/2)
    low=np.where(inS,W,-mn*xi) if any(T) else -mn*xi
    V=bic(np.maximum(low,W),None) if any(T) else low
    # test all admissible pairs with midpoint in S
    bad=0; worst=0; cnt=0
    I=np.argwhere(inS)
    for (i,j) in I[rng.permutation(len(I))[:400]]:
        for a in range(-n,n+1):
            for b in range(-n,n+1):
                if a*b<0:
                    ip,jp,im,jm=i+a,j+b,i-a,j-b
                    if min(ip,jp,im,jm)>=0 and max(ip,jp,im,jm)<N:
                        cnt+=1; e=(Vp[ip,jp]+Vm[im,jm])/2-V[i,j]; worst=max(worst,e)
    return cnt,worst
for n in (12,24):
    for ws,T in (((1.,2.),(1,1)),((1.,5.),(1,0)),((3.,1.),(1,0)),((1.,1.),(1,1)),((2.,7.),(1,1))):
        c,w=two_sided(ws,T,n); print('n=%d w=%s T=%s pairs=%d largest violation of the key inequality=%.2e'%(n,ws,T,c,w),flush=True)
