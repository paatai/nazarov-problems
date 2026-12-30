# Curated by Paata Ivanisvili
# Optional improvement (e): Newton tensor N2(G)=sigma2(G) 1-(tr G)G+G^2 in R^n; divergence free for G=D^2g (symbolic check),
# and the lower bound of -|x|^a E:N2(G) on trace-free G, E=|x|^{-a}(1-a e e^T): positive exactly for -n<a<n-2.
import numpy as np, sympy as sp, itertools
for n in (3,4,5):
    X=sp.symbols('x1:%d'%(n+1)); g=sum((i+1)*X[i]**3*X[(i+1)%n]**2 for i in range(n))+X[0]*X[1]*X[2]**3+sp.exp(X[0]+2*X[1])
    G=sp.hessian(g,X); s2=(G.trace()**2-(G*G).trace())/2; N2=s2*sp.eye(n)-G.trace()*G+G*G
    print(n,'div N2 = 0:',all(sp.simplify(sum(sp.diff(N2[i,j],X[j]) for j in range(n)))==0 for i in range(n)), end='; ')
    if n==3: print('N2=cof:',sp.simplify(N2-G.adjugate().T)==sp.zeros(3), end='; ')
    idx=[(i,j) for i in range(n) for j in range(i,n)]
    B=[]
    for i,j in idx:
        M=np.zeros((n,n)); 
        if i==j: M[i,i]=1
        else: M[i,j]=M[j,i]=2**-.5
        B.append(M)
    T=np.array([np.trace(b) for b in B]); U=np.linalg.svd(T[None,:])[2][1:]          # trace-free, orthonormal for |G|
    def low(a):
        e=np.eye(n)[0]; E=np.eye(n)-a*np.outer(e,e)
        def q(G): return -np.sum(E*((np.trace(G)**2-np.sum(G*G))/2*np.eye(n)-np.trace(G)*G+G @ G))
        Gs=[sum(c*b for c,b in zip(u,B)) for u in U]; m=len(Gs)
        Q=np.array([[ (q(Gs[i]+Gs[j])-q(Gs[i])-q(Gs[j]))/2 for j in range(m)] for i in range(m)]); return np.linalg.eigvalsh(Q)[0]
    print('lowest eigenvalue at a =',{round(a,3):round(low(a),4) for a in (-n-.1,-n+.1,-1,0,.5,n-2-.1,n-2+.1)})
