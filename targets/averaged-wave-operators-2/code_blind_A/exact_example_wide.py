# Curated by Paata Ivanisvili
# One generation with 4 clusters of equal weight, positions t_i, n_ij = a_i-a_j+h_j(g_i-g_j), K_ij=n_ij/(t_i-t_j) (i != j).
# For given integers t,g the conditions "all row and column sums of K vanish" are linear in (a,h).  Search for integer t,g with a
# nontrivial solution, S = sum_{i,j} n_ij/|t_i-t_j| != 0; then exact verification with rational numbers.
import numpy as np, itertools, sympy as sp
def rows(t,g):
    # returns 8x8 coefficient matrix for (a0..a3,h0..h3)
    b=4; M=np.zeros(g.shape[:1]+(8,8))
    for i in range(b):
        for j in range(b):
            if i==j: continue
            c=1.0/(t[i]-t[j])
            for e in (i,4+j):
                M[:,e,i]+=c; M[:,e,j]-=c; M[:,e,4+j]+=c*(g[:,i]-g[:,j])
    return M
R=16; G=np.array([(0,)+p for p in itertools.product(range(-R,R+1),repeat=3) if any(p) and np.gcd.reduce(p)==1 and next(x for x in p if x)>0],float)
sols=[]
for tt in itertools.combinations(range(1,14),3):
    t=np.array((0,)+tt,float); M=rows(t,G)
    # trivial kernel: a const; (h=c, a=-c g) ; so kernel dimension >=2 ; want >=3
    sv=np.linalg.svd(M,compute_uv=False); idx=np.where(sv[:,5]<1e-9)[0]
    for i in idx: sols.append((tuple(int(x) for x in t),tuple(int(x) for x in G[i])))
print("Curated by Paata Ivanisvili"); print("candidates:",len(sols))
k=0
for t,g in sorted(sols,key=lambda s:max(map(abs,s[0]+s[1]))):
    a=sp.symbols('a0:4'); h=sp.symbols('h0:4'); gg=sp.symbols('g0:4')
    n=lambda i,j,G: a[i]-a[j]+h[j]*(G[i]-G[j])
    eq=lambda G:[sum(n(i,j,G)/sp.Integer(t[i]-t[j]) for j in range(4) if j!=i) for i in range(4)]+[sum(n(i,j,G)/sp.Integer(t[i]-t[j]) for i in range(4) if i!=j) for j in range(4)]
    A=sp.Matrix(eq(g)).jacobian(list(a)+list(h)); ker=A.nullspace()
    if len(ker)<3: continue
    for v in ker:
        sub=dict(zip(list(a)+list(h),v)); S=sum(n(i,j,g).subs(sub)/abs(t[i]-t[j]) for i in range(4) for j in range(4) if i!=j)
        if S!=0:
            J=sp.Matrix(eq(gg)).jacobian(list(a)+list(gg)+list(h)).subs({**sub,**dict(zip(gg,g))}); r=J.rank()
            print("t=",t,"g=",g,"a,h=",list(v),"S=",S,"rank of derivative",r); k+=(r==7); break
    if k>=3: break
