# Curated by Paata Ivanisvili
# Test of Lemma 5.1 (choice of the level) and of the induction in Proposition 6.1 on artificial sequences (z_j, jumps).
# The paper does not depend on this program.
import random, math
random.seed(12345)
def run(J, n, C1, C0, beta, kind):
    # z_j >= 0 integers with sum <= 2n, jumps T_j>=0 (only where z_j>=1), lambda_0 >= beta n, lambda_0<=C1 n
    z=[0]*(J+1); T=[0.0]*(J+1)
    act=[j for j in range(J) if random.random()<(0.3 if kind!=2 else 1.0)]
    if not act: act=[0]
    budget=2*n
    if kind==0:
        for j in act: z[j]=1
        for _ in range(max(0,budget-len(act))):
            if random.random()<0.5: z[random.choice(act)]+=1
    elif kind==1:
        k=random.choice(act)
        for j in act: z[j]=1
        z[k]+=max(0,budget-len(act)-1)
    else:
        for j in act: z[j]=1
    while sum(z)>budget:
        j=random.choice([j for j in act if z[j]>0]); z[j]-=1
    act=[j for j in act if z[j]>0]
    tot=random.uniform(beta*n, C1*n)
    if kind==2:
        w=[random.uniform(0.5,1.5) for _ in act]
    else:
        w=[random.expovariate(1)**random.choice([1,3]) for _ in act]
    s=sum(w)
    for a,b in zip(act,w): T[a]=tot*b/s
    lam=[0.0]*(J+1)
    for j in range(J-1,-1,-1): lam[j]=lam[j+1]+T[j]
    M=[max(z[j],T[j]) for j in range(J+1)]
    return z,T,lam,M
bad=0; paths=0; mx=[0,0,0]
for trial in range(500):
    C0=random.uniform(1.1,3); C1=C0+math.log(16); C2=C1+2
    beta=random.choice([0.9,0.5,0.2]); n=random.choice([5,20,60,200]); J=random.choice([3,10,40,120])
    J=min(J,2*n)
    kind=random.choice([0,1,2])
    z,T,lam,M=run(J,n,C1,C0,beta,kind)
    assert sum(M)<=C2*n+1e-9
    # free parameters: test with much smaller Gamma, D, sigma^-1 than in the paper and compare with the bounds of the proof
    sig=beta/(32*C2)*random.choice([1,4,10]); Gam=random.choice([1.0,4*C0,max(4*C0,2*math.log(16/sig))])
    D=288*C1*(1+Gam)/beta*random.choice([1,0.1,0.01])
    N=16*C2*Gam/beta*random.choice([1,0.2])
    K=600; f=[0,0,0]
    for k in range(K):
        mu=beta*n/2+(k+0.5)*beta*n/2/K
        js=max(j for j in range(J+1) if lam[j]>mu)
        S=0.0; ok1=True
        g=[mu-l for l in lam]
        Sb={}
        for b in range(js+1,J+1):
            S+=M[b-1] if z[b-1]>=1 else 0
            Sb[b]=S
            if g[b]<sig*S-1e-12: ok1=False
        crit=[b for b in range(js,J) if z[b]>=1 and g[b]<=Gam*M[b]]
        ok2=len(crit)<=1+N
        ok3=True
        for b in crit:
            if n>2**min(b,60)*D*M[b]: ok3=False
            for i in range(b+1):
                if z[b-i]>=1 and lam[b-i]+C0*z[b-i]>mu+2**min(i,60)*D*M[b]/2: ok3=False
        f[0]+=not ok1; f[1]+=not ok2; f[2]+=not ok3
        if ok1 and k%10==0 and Gam>=max(4*C0,2*math.log(16/sig))-1e-9:
            kap=sig/8; S=0.0; paths+=1
            for b in range(js,J):
                if z[b]>=1 and g[b]>Gam*M[b]:
                    lossb=kap*S            # mu - l_b
                    th=mu-g[b]+C0*z[b]     # Theta_b
                    if th>mu-lossb-g[b]/2+1e-9: bad+=1
                    if 2*math.exp(-g[b]/2)>kap*M[b]+1e-12: bad+=1
                S+=M[b] if z[b]>=1 else 0
                if kap*S>g[b+1]/8+1e-9: bad+=1
    L=beta*n/2/K
    bound=[2*sig*C2*n, C2*Gam*n/N, (1+Gam)*(8*C1+8*C0+2)*n/D]
    for i in range(3):
        if bound[i]<beta*n/2: mx[i]=max(mx[i], f[i]*L/bound[i])
print("paths",paths,"violations in Section 6:",bad,"  largest measured/bound for (i),(ii),(iii):",[round(v,3) for v in mx])
