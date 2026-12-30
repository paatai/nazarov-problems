# Curated by Paata Ivanisvili
# stress test of the 1D lemmas: random and annealed sets A (unions of grid cells), exact A_delta for unions of cells
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); n=60
h=1.0/n; grid=np.arange(n+1)*h
def Adelta_measure(A,W,delta):
    # C(y)=|[0,y]\A| piecewise linear. x in A_delta (x in A) iff for all y: |C(y)-C(x)|<=delta|y-x|.
    # since C piecewise linear, enough to test y at grid nodes; feasible x inside each cell of A: C(x)=const on the cell -> interval of x
    C=np.concatenate([[0],np.cumsum(np.where(A,0,h))])
    tot=0
    for i in np.where(A)[0]:
        c=C[i]; lo,hi=grid[i],grid[i+1]
        yr=grid[i+1:]; need=(C[i+1:]-c)/delta      # y-x>=need -> x<=y-need
        hi=min(hi,(yr-need).min())
        yl=grid[:i+1]; need=(c-C[:i+1])/delta       # x>=y+need
        lo=max(lo,(yl+need).max())
        if hi>lo: tot+=W(hi)-W(lo)
    return tot
def mk(kind):
    # returns W (distribution function) for density w
    t=np.linspace(0,1,4001)
    if kind=='conc':
        g=rng.uniform(0,6); k=rng.integers(1,4); a=rng.normal(size=k)*rng.choice([1,5]); b=-a.min()*0+rng.uniform(0,1,size=k)
        psi=np.min([bb+aa*(t-0.5)+abs(aa)/2 for aa,bb in zip(a,b)],axis=0)*1.0; psi=np.maximum(psi,0)
        w=psi**g; al=g+1
    cum=np.concatenate([[0],np.cumsum((w[1:]+w[:-1])/2)])*(t[1]-t[0]); tot=cum[-1]
    return (lambda x:np.interp(x,t,cum/tot)),al
worst=9
for trial in range(int(sys.argv[2])):
    W,al=mk('conc'); delta=rng.uniform(0.05,0.95); mA=np.diff(W(grid))
    def val(A):
        b=Adelta_measure(A,W,delta)
        if b<=1e-9: return 9
        a=mA[A].sum(); return a**(1/al)-(delta*b**(1/al)+(1-delta))
    # start: random union, cap, or two sided
    s=rng.integers(0,3)
    if s==0: A=rng.uniform(size=n)<rng.uniform(0.6,0.98)
    elif s==1: A=np.arange(n)<rng.integers(n//3,n)
    else:
        A=np.ones(n,bool); i=rng.integers(0,n-5); A[i:i+rng.integers(1,n//3)]=False
    v=val(A); T=0.02
    for it in range(400):
        B=A.copy(); k=rng.integers(1,3); 
        for _ in range(k): j=rng.integers(0,n); B[j]=~B[j]
        if rng.uniform()<0.3: B=np.roll(B,rng.choice([-1,1]))
        vb=val(B)
        if vb<v or rng.uniform()<np.exp(-(vb-v)/T): A,v=B,vb
        T*=0.985
        if v<worst: worst=v; best=(al,delta,''.join('#' if x else '.' for x in A)); 
print("seed",sys.argv[1],"min of mu(A)^(1/al)-RHS: %.6f"%worst,"alpha %.3f delta %.3f"%best[:2],best[2])
