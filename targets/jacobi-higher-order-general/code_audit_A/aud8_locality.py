# Curated by Paata Ivanisvili
# Index claims in "From blocks to J", Lemma 7 and Step 1 of Theorem B: which coefficients enter the blocks of T_m(J) (half line), and that for i>=1 they are the same
# polynomials as for the two-sided matrix; A_i lower triangular with diagonal p_{n+1}...p_{n+m}.  Exact (sympy).
import sympy as sp
def TmJ(m,N,two):                      # sites 0..N-1 (half line) or -off..N-1 (two-sided)
    off=2*m if two else 0; n=N+off; p=lambda k:sp.Symbol(f"p{k}" if k>=0 else f"pm{-k}",positive=True); q=lambda k:sp.Symbol(f"q{k}" if k>=0 else f"qm{-k}",real=True)
    J=sp.zeros(n,n)
    for a in range(n):
        J[a,a]=q(a-off)
        if a+1<n: J[a,a+1]=J[a+1,a]=p(a+1-off)
    T0,T1=2*sp.eye(n),J
    for _ in range(m-1): T0,T1=T1,(J*T1-T0).applyfunc(sp.expand)
    return T1,off
for m in (1,2,3,4):
    N=5*m; H,_=TmJ(m,N,False); G,off=TmJ(m,N,True); ok=True; rng={}
    for i in (1,2):
        A=H[i*m:i*m+m,(i+1)*m:(i+2)*m]; B=H[i*m:i*m+m,i*m:i*m+m]
        ok&=(A==G[off+i*m:off+i*m+m,off+(i+1)*m:off+(i+2)*m]) and (B==G[off+i*m:off+i*m+m,off+i*m:off+i*m+m])
        for a in range(m):
            ok&=all(A[a,b]==0 for b in range(a+1,m)) and sp.expand(A[a,a]-sp.prod([sp.Symbol(f"p{i*m+a+j}",positive=True) for j in range(1,m+1)]))==0
        for nm,X in (('A',A),('B',B)):
            idx=[int(str(s)[1:]) for s in X.free_symbols]; rng[(nm,i)]=(min(idx)-i*m,max(idx)-i*m)
    print(f"m={m}: structure and equality with the two-sided matrix: {ok}; indices minus i*m: A_i {rng[('A',1)]}, {rng[('A',2)]}; B_i {rng[('B',1)]}, {rng[('B',2)]}  (claimed within [-m,2m-1]: {all(-m<=a and b<=2*m-1 for a,b in rng.values())})")
