# Section 7.3 of the paper: sup of ||int F_x||^2/(|X| ||F_x||^2) over isotropic F_x in the chaos of order 4.
# Order 4 <-> SYMMETRIC tensors on V=span(|k|<=M).  P = projection of H^{(x)4} onto SO(3)-invariants = sum_J iota_J iota_J^T.
# Compared: top eigenvalue of P restricted to all of V^{(x)4} (program check_order4.py) and to the symmetric part.
import numpy as np, itertools
def iotas(n,M):
    N=2*n+1; d=2*M+1; c=n*(n+1.0); T=np.zeros((N,d,d,d,d)); B={}
    top=2*M if M<n else 2*n
    for m in range(top,-top-1,-1):
        m1=np.arange(max(-n,m-n),min(n,m+n)+1); m2=m-m1
        off=np.sqrt(c-m1[:-1]*(m1[:-1]+1.))*np.sqrt(c-m2[:-1]*(m2[:-1]-1.))
        A=np.diag(2*c+2.*m1*m2)+np.diag(off,1)+np.diag(off,-1); ev,Q=np.linalg.eigh(A)
        J=np.arange(abs(m),2*n+1)
        if m<top:
            # phases: the vector with (J,m) is a positive multiple of the lowering operator applied to the vector with (J,m+1)
            k1,k2,JJ,QQ=B[m+1]; V=np.zeros((2*n+1,len(JJ))); w1=np.sqrt(np.maximum(c-k1*(k1-1.),0)); w2=np.sqrt(np.maximum(c-k2*(k2-1.),0))
            for a in range(len(k1)):
                if k1[a]-1>=-n: V[k1[a]-1+n]+=w1[a]*QQ[a]
                if k2[a]-1>=-n: V[k1[a]+n]+=w2[a]*QQ[a]
            V=V[m1+n]
            for b,j in enumerate(J):
                if j>=abs(m+1):
                    o=Q[:,b]@V[:,j-JJ[0]]; x=np.linalg.norm(V[:,j-JJ[0]]); assert abs(abs(o)-x)<1e-6*x; Q[:,b]*=np.sign(o)
        B[m]=(m1,m2,J,Q)
    for m in range(-top,top+1):
        m1,m2,J,Q=B[m]; n1,n2,J2,Q2=B[-m]
        s=(abs(m1)<=M)&(abs(m2)<=M); t=(abs(n1)<=M)&(abs(n2)<=M)
        for a in np.where(s)[0]:
            for b in np.where(t)[0]:
                T[J,m1[a]+M,m2[a]+M,n1[b]+M,n2[b]+M]=(-1.0)**(J-m)*Q[a]*Q2[b]/np.sqrt(2*J+1)
    return T
def test_invariance(n):
    # full space M=n: the iota_J must be orthonormal and span permutation-invariant space
    T=iotas(n,n).reshape(2*n+1,-1); G=T@T.T; e1=abs(G-np.eye(2*n+1)).max()
    U=np.transpose(T.reshape(2*n+1,*(2*n+1,)*4),(0,1,3,2,4)).reshape(2*n+1,-1); C=U@T.T; e2=abs((U**2).sum(1)-(C**2).sum(1)).max()
    return e1,e2
print("orthonormality, invariance under permutations of the factors (n=2,3):",test_invariance(2),test_invariance(3))
print(" n  M | 4 pi n^2 lambda: all tensors, symmetric tensors | divided by M^3(1+log+(n/M^2)): all, symmetric")
for n in (40,80,160):
    for M in (1,2,3,4,5,6,8):
        if M*M>n or (2*M+1)**4*(2*n+1)>3e7: continue
        T=iotas(n,M); N=2*n+1
        la=np.linalg.eigvalsh(np.tensordot(T,T,axes=([1,2,3,4],[1,2,3,4])))[-1]
        S=np.zeros_like(T)
        for p in itertools.permutations(range(4)): S+=np.transpose(T,(0,)+tuple(q+1 for q in p))
        S/=24; ls=np.linalg.eigvalsh(np.tensordot(S,S,axes=([1,2,3,4],[1,2,3,4])))[-1]
        l=M**3*(1+np.log(max(n/M**2,1))); f=4*np.pi*n*n
        print("%3d %2d | %10.2f %10.2f | %7.3f %7.3f"%(n,M,f*la,f*ls,f*la/l,f*ls/l),flush=True)
