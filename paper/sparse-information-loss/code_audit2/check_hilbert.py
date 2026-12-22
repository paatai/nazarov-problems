# Theorem 6(b): evidence for ||H||_{L^2(w)} <= C N, and the zeros/bounds of H(gamma) from Section 9.
# Matrix of the bilinear form int int_{P_i x P_j} dx dy/(x-y) for piecewise constant functions (closed form),
# normalized by the weights: its largest singular value is a lower bound of the norm that increases with the mesh.
import numpy as np, sys
def pieces(N,m):
    eta=1/(32*np.sqrt(N)); I=[(0.0,0)]; cn=[]; Z=[]
    for k in range(N):
        nxt=[]
        for a,_ in I:
            l=16.0**-k; Z.append((a,k)); nxt+=[(a+l/4,k+1),(a+3*l/4,k+1)]
        I=nxt
    cn=np.array([a for a,_ in I]); LN=16.0**-N
    def Hg(x):  # potential of gamma, density 8^N on the intervals of C_N
        return 8.0**N*np.sum(np.log(np.abs((x-cn)/(x-cn-LN))))
    P=[]; info=[]
    for a,k in Z:
        l=16.0**-k; lo,hi=a+3*l/8,a+5*l/8; assert Hg(lo)>0>Hg(hi)
        for _ in range(200):
            c=(lo+hi)/2
            if Hg(c)>0: lo=c
            else: hi=c
        z=(lo+hi)/2; J=(z-eta*l,z+eta*l); info.append(max(abs(Hg(J[0])),abs(Hg(J[1])))/(eta*8.0**k))
        s=8.0**k
        def add(u,v,sg,q):
            t=np.linspace(0,1,q+1); g=(1-np.cos(np.pi*t))/2
            e=u+(v-u)*g
            for i in range(q): P.append((e[i],e[i+1],sg))
        add(a,a+l/4,s/N,m); add(a+5*l/16,J[0],s/N,m); add(J[0],J[1],eta*s/N**2,max(2,m//2)); add(J[1],a+3*l/4,s/N,m); add(a+13*l/16,a+l,s/N,m)
    for a in cn:
        for i in range(max(2,m//2)): q=max(2,m//2); P.append((a+LN*i/q,a+LN*(i+1)/q,8.0**N))
    for i in range(2*m): P.append((1+(2.0**i-1)/8,1+(2.0**(i+1)-1)/8,1/N)); P.append((-(2.0**(i+1)-1)/8,-(2.0**i-1)/8,1/N))
    return np.array(P),info
def norm(P):
    a,b,s=P[:,0],P[:,1],P[:,2]
    G=lambda t: np.where(t==0,0.0,t*np.log(np.abs(np.where(t==0,1,t)))-t)
    # int_{x in (a_i,b_i)} int_{y in (a_j,b_j)} dy dx/(x-y) = G2 differences with G2'=log, G2=t log|t|-t
    d=lambda u,v: G(u[:,None]-v[None,:])
    M=(d(b,a)-d(a,a)-d(b,b)+d(a,b)); w=1/s; L=b-a
    # f sigma = sum c_j sigma_j 1_{P_j}: normalize by sqrt(sigma_j |P_j|); output tested against w_i 1_{P_i}
    A=(np.sqrt(w/L))[:,None]*M*(np.sqrt(s/L))[None,:]
    return np.linalg.norm(A,2)
if __name__=='__main__':
    for N in range(1,8):
        r=[]
        for m in ([4,8] if N<=5 else [4]):
            P,info=pieces(N,m); r.append(norm(P)/N)
        print('N=%d pieces=%d  max|H gamma|/(eta 8^k) on J_I = %.2f   ||H||/N >= %s   (N^{3/2}/N = %.2f)'%(N,len(P),max(info),' '.join('%.3f'%x for x in r),N**0.5),flush=True)
