# Curated by Paata Ivanisvili
# blind_reconstruction_A.md, Section 6: exact integer test (own code) of (6.1) m*_j <= 2 mu_{j-1}/d_j, (6.2) mu_j >= (1-2 rho_j) mu_{j-1},
# (6.3) 1+sum_{k<=j} m*_k <= 3 mu_j/d_j, and of the inequality mu_{j-1}-mu_j >= (kappa/4) rho_j mu_{j-1} behind the Corollary.
# rho_j<=1/64, ratios >=8, M>=4. Placements: random; at cell walls; next to or across the end points of coarser holes (adversarial for m*_j).
import random, bisect
from fractions import Fraction as F
def merge(iv):
    out=[]
    for a,b in sorted(iv):
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
rnd=random.Random(5); tot=0; w=[F(0)]*4; big=0
for trial in range(160):
    L=rnd.choice([2,3,4,5]); Qs=[rnd.choice([8,8,9,12]) if L<5 else 8 for _ in range(L-1)]; M=rnd.choice([4,4,5,7]) if L<5 else 4
    d=[0]*(L+1); d[L]=128
    for j in range(L-1,0,-1): d[j]=d[j+1]*Qs[j-1]
    I=M*d[1]; U=[]; mu=[I]; ms=[]; mode=trial%4; kap=rnd.choice([F(1),F(1,2)])
    for j in range(1,L+1):
        rmax=d[j]//64; r=max(2,rmax if rnd.random()<.7 else rnd.randint(1,rmax)); new=[]; ends=sorted(e for u in U for e in u); keys=[u[0] for u in U]; cnt=0
        for k in range(I//d[j]):
            c=k*d[j]; ln=r if kap==1 else rnd.randint((r+1)//2,r); lo,hi=c,c+d[j]-ln; p=rnd.randint(lo,hi)
            if mode==1: p=hi if k%2==0 else lo
            if mode>=2:
                i=bisect.bisect_left(ends,c)
                if i<len(ends) and ends[i]<=c+d[j]:
                    e=ends[i]; q=[e-ln//2,e-1,e-ln+1,e,e-ln]; q=[x for x in q if lo<=x<=hi]
                    if q: p=rnd.choice(q)
            i=bisect.bisect_right(keys,p)-1
            if not(i>=0 and U[i][1]>=p+ln): cnt+=1
            new.append([p,p+ln])
        U=merge([*map(list,U)]+new); mu.append(I-sum(b-a for a,b in U)); ms.append(cnt); rho=F(r,d[j]); tot+=1; big=max(big,I//d[j])
        assert cnt*d[j]<=2*mu[j-1],'(6.1)'; assert mu[j]>=(1-2*rho)*mu[j-1],'(6.2)'; assert (1+sum(ms))*d[j]<=3*mu[j],'(6.3)'
        assert mu[j-1]-mu[j]>=kap/4*rho*mu[j-1],'Corollary'
        w[0]=max(w[0],F(cnt*d[j],mu[j-1])); w[1]=max(w[1],(1-F(mu[j],mu[j-1]))/rho); w[2]=max(w[2],F((1+sum(ms))*d[j],mu[j])); w[3]=max(w[3],kap*rho*mu[j-1]/(mu[j-1]-mu[j]))
print(tot,'levels in 160 sets, up to',big,'cells; largest: m*_j d_j/mu_{j-1} = %.3f (allowed 2); (1-mu_j/mu_{j-1})/rho_j = %.3f (allowed 2); (1+sum m*)d_j/mu_j = %.3f (allowed 3); kappa rho_j mu_{j-1}/(mu_{j-1}-mu_j) = %.3f (allowed 4)'%tuple(map(float,w)))
