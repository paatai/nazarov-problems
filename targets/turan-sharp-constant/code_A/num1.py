# Curated by Paata Ivanisvili
# L2 version: V(Lambda,R)=sup |p(R)|/||p||_{L2(-1,1)} for exponential sums; compare with polynomials
import mpmath as mp, random, sys
mp.mp.dps=60
def V(lam,R):
    n=len(lam)
    G=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            d=lam[j]-lam[i]
            G[i,j]=2*(mp.sin(d)/d if d!=0 else mp.mpf(1))
    v=mp.matrix([mp.e**(1j*l*R) for l in lam])
    # sup |sum c_j e^{i l_j R}|^2/ c^* G c ; G_ij=int e^{i(l_j-l_i)t}
    x=mp.lu_solve(G,mp.matrix([mp.conj(z) for z in v]))
    s=sum(v[i]*x[i] for i in range(n))
    return mp.sqrt(abs(s))
def Vpol(n,R):
    s=mp.mpf(0)
    for k in range(n):
        s+=mp.mpf(2*k+1)/2*mp.legendre(k,R)**2
    return mp.sqrt(s)
random.seed(1)
for n in (3,6,10):
    for R in (mp.mpf('1.2'),mp.mpf(2),mp.mpf(5),mp.mpf(20)):
        E0=mp.log(R+mp.sqrt(R*R-1))
        base=Vpol(n,R)
        best=(mp.mpf(0),None)
        for sc in (0.1,0.5,1,2,4,8,16):
            for tr in range(12):
                kind=tr%3
                if kind==0: lam=[mp.mpf(random.random())*sc*n/2 for _ in range(n)]
                elif kind==1: lam=[mp.mpf(k+1e-3*random.random())*sc/2 for k in range(n)]
                else:
                    cs=[random.random()*sc*n/2 for _ in range(2)]
                    lam=[mp.mpf(random.choice(cs)+0.05*random.random()) for _ in range(n)]
                lam=sorted(lam)
                if min(lam[i+1]-lam[i] for i in range(n-1))<1e-9: continue
                val=V(lam,R)
                if val>best[0]: best=(val,sc)
        print(n,mp.nstr(R,4),'poly',mp.nstr(base,8),'best other/poly',mp.nstr(best[0]/base,6),'at spread',best[1],' (1/n)log:',mp.nstr(mp.log(best[0])/(n-1),5),'E0',mp.nstr(E0,5)); sys.stdout.flush()
