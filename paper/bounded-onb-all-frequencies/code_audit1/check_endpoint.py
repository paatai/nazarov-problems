# Curated by Paata Ivanisvili
# sanity checks for the optional additions (evidence only)
import mpmath as mp, random
mp.mp.dps=60
random.seed(1)
def gram(lams,a,b,sig=0):
    n=len(lams); G=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            s=2*sig+1j*(lams[i]-lams[j])   # <e_i,e_j> with weight e^{2 sig x}
            G[i,j]=(mp.exp(s*b)-(mp.exp(s*a) if a!=-mp.inf else 0))/s if s!=0 else b-a
    return G
def K(lams,x,a,b,sig=0):
    G=gram(lams,a,b,sig); n=len(lams)
    e=mp.matrix([mp.exp(1j*l*x) for l in lams])
    # K(x,x)= e^* G^{-T} e ; use conj conventions
    y=mp.lu_solve(G,e)
    return mp.re(sum(mp.conj(e[i])*y[i] for i in range(n)))
for n in (1,3,6):
    l=[mp.mpf(random.uniform(-20,20)) for _ in range(n)]
    s=mp.mpf(2.5)
    print('trace identity',n, mp.nstr(K(l,0,-mp.inf,0,s),15), 2*n*s)
for n in (2,4,8,12,16):
    l=[mp.mpf(j)/50 for j in range(n)]
    l2=[mp.mpf(random.uniform(-5*n,5*n)) for _ in range(n)]
    print('end point kernel / n^2 on [-1,2]',n, mp.nstr(K(l,2,-1,2)/n**2,8), mp.nstr(K(l2,2,-1,2)/n**2,8))
