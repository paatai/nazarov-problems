# Curated by Paata Ivanisvili
# Lemma 3 (filling): (a) filled gaps of different options can be NESTED (so "equal or disjoint" is false); (b) what the proof needs is true:
# for i' <= i-p-1, G in X(i,p), G' in X(i',p) at the same level: dist(G,G') >= s ; (c) the sum bound: sum_i F_i/t_i against n_1 A
import random
def fill(fam,s,t):
    L=[m for m in fam if m[1]-m[0]>=s]; gaps=[]
    for a,b in zip(L[:-1],L[1:]):
        if b[0]-a[1]<=t*s: gaps.append((a[1],b[0]))
    if not gaps: return fam,[]
    out=[];fam=sorted(fam);i=0
    cov=sorted(fam+gaps); cur=list(cov[0])
    for a,b in cov[1:]:
        if a<=cur[1]: cur[1]=max(cur[1],b)
        else: out.append(tuple(cur)); cur=[a,b]
    out.append(tuple(cur)); return out,gaps
def run(fam,h,n1,theta,K):
    G={};F=[]
    for i in range(K+1):
        f=list(fam);tot=0
        for j in range(1,n1+1):
            s=2**j*h; f,g=fill(f,s,theta/2**i); G[i,j]=g; tot+=sum(b-a for a,b in g)
        F.append(tot)
    return G,F
def dist(g,k): return max(g[0]-k[1],k[0]-g[1])

if __name__=="__main__":
    import math
    # explicit example: h=1, theta=2^-12, n_1=40 (theta n_1<1/100): two members of length 2^30, between them a member of length 2^13 at distance 1.5 from the first one
    L=2.**30; fam=[(0,L),(L+1.5,L+1.5+2**13),(L+1.5+2**13+2**16,2*L+1.5+2**13+2**16)]
    G,F=run(fam,1.,40,2.**-12,3)
    for i in range(3): print('option',i,'filled gaps (level, start-L, length):',[(j,g[0]-L,g[1]-g[0]) for j in range(1,41) for g in G[i,j]])
    random.seed(5); nested=viol=pairs=0; worst=0
    for tr in range(3000):
        n1=40; theta=2.**-12; K=6; x=0.; fam=[]
        for _ in range(random.randint(3,40)):
            l=2.**random.uniform(0,41); r=random.random(); gap=2.**random.uniform(0,41) if r<.3 else max(1.,l*2.**random.uniform(-20,-8)); fam.append((x,x+l)); x+=l+gap
            if random.random()<.5:   # small companion next to a long member
                m=l*2.**random.uniform(-22,-12); 
                if m>1: g=max(1.,m*2.**random.uniform(-16,-10)); fam.append((x-gap+g,x-gap+g+m)); x=x-gap+g+m+max(1.,l*2.**random.uniform(-20,-11))
        A=sum(b-a for a,b in fam); G,F=run(fam,1.,n1,theta,K); worst=max(worst,sum(f/(theta/2**i) for i,f in enumerate(F))/(n1*A)); allg=[(i,j,g) for (i,j),v in G.items() for g in v]
        for a in range(len(allg)):
            for b in range(a):
                i,j,g=allg[a]; i2,j2,k=allg[b]
                if g!=k and ((g[0]>=k[0] and g[1]<=k[1]) or (k[0]>=g[0] and k[1]<=g[1])): nested+=1
                if j==j2 and i!=i2:
                    if i2>i: (i,g),(i2,k)=(i2,k),(i,g)
                    s=2.**j; p=math.floor(-math.log2((g[1]-g[0])/(theta/2**i*s))+1e-9); p2=math.floor(-math.log2((k[1]-k[0])/(theta/2**i2*s))+1e-9)
                    if p==p2 and i2<=i-p-1:
                        pairs+=1; viol+= dist(g,k)<s*(1-1e-9)
    print('random families, 40 levels: nested pairs',nested,'; tested pairs',pairs,'violations of dist(G,G\')>=s:',viol,'; largest sum F_i/t_i/(n_1 A) = %.3f'%worst)
