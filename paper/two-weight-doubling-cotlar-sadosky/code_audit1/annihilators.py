# Curated by Paata Ivanisvili
# Dimension of the space of the polynomial annihilators N of degree <= d (Definition 1.4), from the criterion (4.3) of Lemma 4.2:
# for all r, x, xi:  sum_{|k|=r} 1/k! sum_{ij} conj(m_i(xi)) d^k m_j(xi) d^k N_ij(x) = 0.   Unknowns: the coefficients of N_ij, i<=j.
import sympy as sp, numpy as np, itertools, math
rng=np.random.default_rng(5)
def multi(n,r):
    if n==1: return [(r,)]
    return [(a,)+b for a in range(r+1) for b in multi(n-1,r-a)]
def dim(n,ms,d):
    X=sp.symbols('x1:%d'%(n+1)); M=len(ms)
    ks=[k for r in range(d+1) for k in multi(n,r)]
    D={}
    for j,m in enumerate(ms):
        for k in ks:
            e=m
            for v,a in zip(X,k):
                if a: e=sp.diff(e,v,a)
            D[j,k]=sp.lambdify(X,e,'numpy')
    mons=ks; unk=[(i,j,al) for i in range(M) for j in range(i,M) for al in mons]
    rows=[]
    for _ in range(6*len(unk)//(d+1)+20):
        xi=rng.normal(size=n); xi/=np.linalg.norm(xi); x=rng.normal(size=n)
        val={(j,k):complex(D[j,k](*xi)) for j in range(M) for k in ks}
        for r in range(d+1):
            row=np.zeros(len(unk),complex)
            for u,(i,j,al) in enumerate(unk):
                s=0
                for k in multi(n,r):
                    if all(a>=b for a,b in zip(al,k)):
                        c=1.0
                        for a,b,t in zip(al,k,x): c*=math.factorial(a)/math.factorial(a-b)*t**(a-b)/math.factorial(b)
                        z=np.conj(val[i,(0,)*n])*val[j,k]
                        if i!=j: z+=np.conj(val[j,(0,)*n])*val[i,k]
                        s+=c*z
                row[u]=s
            rows+= [row.real,row.imag]
    A=np.array(rows); s=np.linalg.svd(A,compute_uv=False); s=np.concatenate([s,np.zeros(max(0,len(unk)-len(s)))])
    rank=(s>1e-9*s[0]).sum(); gap=(s[rank-1]/s[0], (s[rank]/s[0]) if rank<len(s) else None)
    return len(unk)-rank,gap
def sy(n): 
    X=sp.symbols('x1:%d'%(n+1)); return X,sp.sqrt(sum(x*x for x in X))
def riesz(n):
    X,r=sy(n); return [sp.Integer(1)]+[-sp.I*x/r for x in X]
print('Riesz vector: expected (n+1)(n+2)/2 for d>=1')
for n,ds in ((2,(0,1,2,3)),(3,(0,1,2)),(4,(0,1))):
    for d in ds: print('  n=%d degree<=%d: dim %d  (last kept / first dropped singular value %s)'%(n,d,*dim(n,riesz(n),d)))
X,r=sy(2)
print('one operator, n=2:'); 
print('  R_1            ',[dim(2,[1+0*X[0],-sp.I*X[0]/r],d)[0] for d in (0,1,2,3)],'expected 1')
print('  R_1R_2         ',[dim(2,[1+0*X[0],-X[0]*X[1]/r**2],d)[0] for d in (0,1,2)],'expected 0')
print('  R_1^2          ',[dim(2,[1+0*X[0],-X[0]**2/r**2],d)[0] for d in (0,1,2)],'expected 0')
m=(X[0]**2-X[1]**2)/r**2
print('  exp(i x1x2/r^2 *something): unimodular, even: not real-valued operator; circle |z-1|=1: m=1+cos+ i sin(odd)')
c=1+sp.cos(X[0]/r)+sp.I*sp.sin(X[0]/r)
print('                 ',[dim(2,[1+0*X[0],c],d)[0] for d in (0,1,2)],'expected 1')
print('system Beurling-Ahlfors (cos2phi,-sin2phi):',[dim(2,[1+0*X[0],m,-2*X[0]*X[1]/r**2],d)[0] for d in (0,1,2,3)])
X,r=sy(3)
print('one operator, n=3: R_1',[dim(3,[1+0*X[0],-sp.I*X[0]/r],d)[0] for d in (0,1,2)],' R_1R_2',[dim(3,[1+0*X[0],-X[0]*X[1]/r**2],d)[0] for d in (0,1)])
print('two Riesz transforms (R_1,R_2) in R^3:',[dim(3,[1+0*X[0],-sp.I*X[0]/r,-sp.I*X[1]/r],d)[0] for d in (0,1,2)])
