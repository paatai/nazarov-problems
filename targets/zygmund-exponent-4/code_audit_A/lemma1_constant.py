# Curated by Paata Ivanisvili
# Lemma 1 of constructor_A.md: exact worst constant sup sum_G|u|^2 / (sum_W|g|^2+(n+1) sum_dG|u|^2) for given a and G
# (largest generalised eigenvalue, 60 digits), for adversarial coefficient vectors a and arrangements G. Evidence only.
import mpmath as mp, random, itertools
mp.mp.dps=60; random.seed(5)
C0=64*mp.e/mp.pi
def poly(roots):
    p=[mp.mpc(1)]
    for r in roots:
        q=[mp.mpc(0)]*(len(p)+1)
        for i,c in enumerate(p): q[i+1]+=c; q[i]-=r*c
        p=q
    return p
def unit(a): s=mp.sqrt(sum(abs(x)**2 for x in a)); return [x/s for x in a]
def vectors(n):
    yield 'one pole order n',unit(poly([mp.mpf(1)]*n))
    yield 'roots of unity',unit(poly([mp.expjpi(2*mp.mpf(k)/n) for k in range(n)]))
    yield 'all but one root of unity',unit(poly([mp.expjpi(2*mp.mpf(k)/(n+1)) for k in range(1,n+1)]))
    yield 'cluster',unit(poly([mp.expjpi(mp.mpf(k)/(10*n)) for k in range(n)]))
    yield 'two clusters',unit(poly([mp.expjpi((k%2)+mp.mpf(k)/(20*n)) for k in range(n)]))
    yield 'first and last',unit([mp.mpc(1)]+[mp.mpc(0)]*(n-1)+[mp.mpc(1)])
    for s in range(3): yield 'random %d'%s,unit([mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(n+1)])
def const(a,G):
    n=len(a)-1; Gs=set(G); W=sorted({g-k for g in G for k in range(n+1)}); dG=sorted({l for g in G for l in range(g-n,g+n+1)}-Gs)
    S=sorted(Gs)+dG; N=len(G); P=len(S); idx={s:i for i,s in enumerate(S)}; A=mp.zeros(P,P)
    for l in W:
        r=[(idx[l+k],a[k]) for k in range(n+1)]          # all l+k lie in G u dG
        for i,x in r:
            for j,y in r: A[i,j]+=mp.conj(x)*y
    for i in range(N,P): A[i,i]+=n+1
    # sup over u of |u_G|^2/<Au,u> = 1/lambda_min(Schur complement on G)
    A11=A[0:N,0:N]; A12=A[0:N,N:P]; A22=A[N:P,N:P]; Sc=A11-A12*(A22**-1)*A12.H
    return 1/min(mp.eigh((Sc+Sc.H)/2,eigvals_only=True))
worst=0; rows=[]
for n in (1,2,3,5,8):
    for N in (1,2,3,4,5):
        arr={'consecutive':list(range(N)),'step n':[n*i for i in range(N)],'step n+1':[(n+1)*i for i in range(N)],'far':[(3*n+7)*i for i in range(N)],'random':sorted(random.sample(range(N*n+N),N))}
        best=(0,)
        for nm,G in arr.items():
            for va,a in vectors(n):
                c=const(a,G); r=c/(C0*(n+1))**(2*N-1); assert r<=1,(n,N,nm,va)
                if c>best[0]: best=(c,nm,va)
        rows.append((n,N,best)); worst=max(worst,best[0]/(C0*(n+1))**(2*N-1))
        print(f'n={n} N={N}: worst constant {mp.nstr(best[0],4)} ({best[1]}, {best[2]}); (constant)^(1/2N)/(n+1) = {mp.nstr(best[0]**(mp.mpf(1)/(2*N))/(n+1),4)}; bound {mp.nstr((C0*(n+1))**(2*N-1),4)}',flush=True)
print('largest ratio constant/bound:',mp.nstr(worst,4))
