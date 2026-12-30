# Curated by Paata Ivanisvili
# N054, audit of text 6A, Theorem 3(a). Test on examples: N = disc and N = segment [-2,2] (same capacity 1), same gluing data.
# The exterior of the unit disc is glued along the complementary intervals I_k (levels 1..n) of a Cantor set of the circle, each folded at
# its centre; the 2^n intervals of level n that remain are sent to the boundary of N. (n -> oo: the surface X of Theorem 3.)
# Welding by straight slit maps f(z) = (z-x1)^a (z-x2)^(1-a) of the upper half-plane (x1, x2 -> same point, old base c -> tip).
import numpy as np, sys
def cantor(ratios):
    """intervals of [0,1]: list of removed (centre, half length) and of the remaining ones (left, right)"""
    keep=[(0.0,1.0)]; rem=[]
    for r in ratios:                      # every interval keeps two end pieces of relative length r
        new=[]
        for (p,q) in keep:
            l=(q-p)*r; new+=[(p,p+l),(q-l,q)]; rem.append(((p+q)/2,(q-p)/2-l))
        keep=new
    return rem,keep
def weld(ratios,M,mN=4):
    rem,keep=cantor(ratios); cot=lambda s: 1/np.tan(np.pi*s)             # v = 2 pi s, w = cot(v/2) = i(b+1)/(b-1)
    K=len(rem); d=(np.arange(1,M+1)/M)                                   # pairs centre +- d*half
    # equal steps in v (so equal masses) on every hair
    XL=np.array([[cot(c-h*t) for t in d] for c,h in rem]); XR=np.array([[cot(c+h*t) for t in d] for c,h in rem]); XC=np.array([cot(c) for c,h in rem])
    XN=np.array([[cot(p+(q-p)*(i+.5)/mN) for i in range(mN)] for p,q in keep])
    Z=np.zeros((K,M),complex); done=np.zeros((K,M),bool)                 # Z[k,j]: point of hair k at distance d_j (j = 0: tip)
    P=1j; dP=1.0+0j; XB=np.zeros(K); fin=np.zeros(K,bool)                # XB: base points of the finished hairs (on N)
    for k in np.argsort([-h for c,h in rem]):
        base=XC[k]
        for j in range(M):
            x2,x1=XL[k,j],XR[k,j]                                       # cot is decreasing
            a=(base-x1)/(x2-x1); g=lambda z: np.exp(a*np.log(z-x1)+(1-a)*np.log(z-x2))
            tip=abs(base-x1)**a*abs(base-x2)**(1-a)*np.exp(1j*np.pi*(1-a))
            fr=lambda x: np.where(x>x2,1.0,-1.0)*np.abs(x-x1)**a*np.abs(x-x2)**(1-a)
            Z[done]=g(Z[done]); q=g(P); dP*=q*(a/(P-x1)+(1-a)/(P-x2)); P=q
            Z[k,j]=tip; done[k,j]=True
            XN=fr(XN); XC=fr(XC); XL=fr(XL); XR=fr(XR); XB[fin]=fr(XB[fin]); base=0.0
        XB[k]=0.0; fin[k]=True
    disc=lambda w: (w-np.conj(P))/(w-P)
    hm=np.array([2*h/M for c,h in rem])                                  # mass per step d on hair k (both sides)
    mN_=np.array([(q-p)/mN for p,q in keep])
    return np.hstack([disc(Z),disc(XB.astype(complex))[:,None]]),hm,disc(XN.astype(complex)),mN_,abs(P.imag/dP)
def test(Z,hm,XN,mN,k,j):
    """principal value at the point j of hair k: masses hm at the nodes j = 0..M (trapezoidal rule: weight 1/2 at the tip j = 0 and at the base j = M)"""
    w=np.ones(Z.shape[1]); w[0]=w[-1]=.5; x=Z[k,j]
    D=x-Z; D[k,j]=1; T=w/D; T[k,j]=0; s=(T.sum(1)*hm).sum()
    z1=(Z[k,j+1]-Z[k,j-1])/2; z2=Z[k,j+1]-2*Z[k,j]+Z[k,j-1]
    s+=hm[k]*z2/(2*z1**2)                                               # omitted node of the trapezoidal rule
    sN=(1/(x-XN)*mN[:,None]).sum()
    return s,sN
if __name__=="__main__" and sys.argv[1:2]==["zero"]:
    c=0.7; r=[np.exp(-2*c)]+[np.exp(-c*2**(j-1)) for j in range(2,6)]     # l_n = exp(-c 2^n): capacity 0
    print("cap(N u arcs)/cap(N) for a Cantor set of capacity 0, n = 1,...,5:",["%.4f"%weld(r[:n],24)[4] for n in range(1,6)])
elif __name__=="__main__":
    r=float(sys.argv[1]) if len(sys.argv)>1 else .25; M=int(sys.argv[2]) if len(sys.argv)>2 else 24; nmax=int(sys.argv[3]) if len(sys.argv)>3 else 7
    print("ratio %.3f, steps per hair %d; columns: n, charge left on N, cap(N u arcs)/cap(N), then for N = disc and N = segment: |C(nu on arcs)| and |C(total)| at the middle of the longest arcs (max of 3 arcs)"%(r,M))
    for n in range(1,nmax+1):
        Z,hm,XN,mN,c=weld([r]*n,M); J=lambda z: np.exp(.4j)*z+1/(np.exp(.4j)*z); out=[]
        for (A,B) in ((Z,XN),(J(Z),J(XN))):
            v=[test(A,hm,B,mN,k,M//2) for k in range(min(3,len(hm)))]
            out+=[max(abs(s) for s,t in v),max(abs(s+t) for s,t in v)]
        print("%2d  %.4f  %.5f   disc %.4f %.4f   segment %.4f %.4f"%(n,mN.sum()*XN.shape[1],c,*out))
