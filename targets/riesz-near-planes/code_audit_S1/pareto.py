# Curated by Paata Ivanisvili
from scan_codim import *
res=[]; Ns=list(range(1,41))
for j in range(1,13):
    for co in range(1,41):
        k=j+co
        try: q=brentq(lambda q:lc(k,j)+j*log(par(q)[2]),1.02,3000)
        except ValueError: continue
        T=trs(j,k,Ns,q); neg=[N for N,x in zip(Ns,T) if x<-2e-5]
        if neg:
            c,(t,m,G,R)=crit(j,k,q) if j>1 else (0.,(0,0,0,0)); N=neg[0]; res.append((j*N,co*N,j,k,N,round(float(T[N-1]),5),round(c,4)))
ok=[r for r in res if r[6]<1]; front=[]
for r in sorted(ok): 
    if all(not (x[0]<=r[0] and x[1]<=r[1] and x!=r) for x in ok): front.append(r)
print('Pareto front (s,codim,j,k,N,trace,criterion) with provable maximum condition:'); [print(r) for r in front]
al=[r for r in sorted(res) if r[6]>=1 and all(not (x[0]<=r[0] and x[1]<=r[1]) for x in ok)]; print('not covered by the criterion but better:',al[:12])
