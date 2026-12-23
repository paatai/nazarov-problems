# Curated by Paata Ivanisvili
# addendum_density.md: exact integer test of the inequality  mu_{j-1}-mu_j <= rho_j (mu_k + 4|I| d_j/d_k)  for all 1<=k<j (and <= rho_j mu_0 for k=0),
# ratios 2 and 3, adversarial placements (holes placed so that they add as much new measure as possible, or next to end points of coarser holes).
# Also the measure that is left after L<=n scales with rho=1/(n+1), for the greedy adversary. Evidence only.
import random, bisect
from fractions import Fraction as F
def merge(iv):
    out=[]
    for a,b in sorted(iv):
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
def covered(U,keys,a,b):
    i=max(0,bisect.bisect_right(keys,a)-1); s=0
    while i<len(U) and U[i][0]<b: s+=max(0,min(b,U[i][1])-max(a,U[i][0])); i+=1
    return s
rnd=random.Random(2); tests=0; worst=F(0); left={}
for trial in range(120):
    Q=rnd.choice([2,2,2,3]); L=rnd.randint(4,11 if Q==2 else 7); M=rnd.choice([1,2,3]); n=rnd.choice([L,L,2*L,63]); unit=4*(n+1); d=[None]+[unit*Q**(L-j) for j in range(1,L+1)]
    I=M*d[1]; U=[]; mu=[I]; mode=trial%3
    for j in range(1,L+1):
        r=d[j]//(n+1); keys=[u[0] for u in U]; ends=sorted(e for u in U for e in u); new=[]
        for c in range(0,I,d[j]):
            lo,hi=c,c+d[j]-r; cand=[lo,hi,rnd.randint(lo,hi)]
            i=bisect.bisect_left(ends,c)
            for e in ends[i:i+4]:
                if e<=c+d[j]: cand+=[x for x in (e,e-r) if lo<=x<=hi]
            p=min(cand,key=lambda x:covered(U,keys,x,x+r)) if mode==0 else (rnd.choice(cand) if mode==1 else rnd.randint(lo,hi))
            new.append([p,p+r])
        U=merge([list(u) for u in U]+new); mu.append(I-sum(b-a for a,b in U)); rho=F(r,d[j])
        for k in range(j):
            bound=rho*(mu[k]+(F(4*I*d[j],d[k]) if k else 0)); tests+=1; assert mu[j-1]-mu[j]<=bound,(Q,L,j,k)
            worst=max(worst,(mu[j-1]-mu[j])/bound)
    if n==L: left[(Q,n,mode)]=min(left.get((Q,n,mode),1.0),mu[-1]/I)
print(tests,'inequalities hold; largest quotient %.4f'%float(worst)); print('measure left/|I| after n scales with rho=1/(n+1), greedy adversary (mode 0):',{k[:2]:round(v,3) for k,v in sorted(left.items()) if k[2]==0}); print('random positions (mode 2):',{k[:2]:round(v,3) for k,v in sorted(left.items()) if k[2]==2})
print('bound of the lemma for n>=63: exp(-1)-7/64-1/64 =',round(2.718281828459045**-1-0.125,4))
