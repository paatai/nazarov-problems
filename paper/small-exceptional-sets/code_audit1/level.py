# Curated by Paata Ivanisvili
# Independent test of Lemma 5.1 and of the bookkeeping of Prop. 6.1 on artificial sequences (z_j, lambda_j).
# For each sequence the three exceptional sets of mu are computed EXACTLY as unions of intervals (piecewise in j_*), then
# (a) each measure is compared with beta n/16; (b) at a random good mu all inequalities used in Section 6 are tested.
import random, math
from fractions import Fraction as Fr
random.seed(11)
A=2.0
C0=math.log(2*A); C1=math.log(32*A); C2=C1+2; C3=C1+C2+1
def consts(be):
    sg=be/(32*C2); ka=sg/8; H=2**18/ka**2; Q=128/ka; Ga=max(4*C0,2*math.log(2/ka)); N=16*C2*Ga/be; D=288*C1*(1+Ga)/be
    return sg,ka,H,Q,Ga,N,D
def measure(iv):
    iv=sorted((a,b) for a,b in iv if b>a); s=0; cur=None
    for a,b in iv:
        if cur is None or a>cur[1]:
            if cur: s+=cur[1]-cur[0]
            cur=[a,b]
        else: cur[1]=max(cur[1],b)
    if cur: s+=cur[1]-cur[0]
    return s
def sequence(kind,n,be):
    # returns z[0..J-1], lam[0..J]; sum z <= 2n, lam nonincreasing in j, lam[J]=0, beta n <= lam[0] <= C1 n
    J=random.choice([1,2,3,10,60,300])
    z=[0]*J
    budget=2*n
    if kind=='sparse':
        for j in random.sample(range(J),max(1,J//5)): z[j]=1
    elif kind=='ones': z=[1]*J
    elif kind=='geom':
        for j in range(J): z[j]=max(0,int(n*2.0**(-random.choice([j,J-1-j]))))
    elif kind=='random':
        for j in range(J): z[j]=random.choice([0,0,1,1,2,5,random.randint(0,max(1,n//max(1,J)))])
    elif kind=='onebig': z[random.randrange(J)]=n
    tot=0
    for j in range(J):
        z[j]=min(z[j],budget-tot); tot+=z[j]
    act=[j for j in range(J) if z[j]>0]
    if not act: z[0]=1; act=[0]
    top=random.choice([be*n, be*n*1.0001, min(C1*n,2*be*n), C1*n])
    w=[random.random()**random.choice([1,6,20]) for _ in act]
    if random.random()<.3: w=[1.0]*len(act)
    s=sum(w); jump={j:top*x/s for j,x in zip(act,w)}
    lam=[0.0]*(J+1)
    for j in range(J-1,-1,-1): lam[j]=lam[j+1]+jump.get(j,0.0)
    lam[0]=max(lam[0],be*n) if 0 in act else lam[0]
    return z,lam
worst=[0,0,0]; tests=0; bad=0; pathfail=0; maxcrit=0
for it in range(3000):
    be=random.choice([0.999,0.5,0.1,0.02,0.003]); n=random.choice([1,2,3,7,40,1000,10**5])
    sg,ka,H,Q,Ga,N,D=consts(be)
    z,lam=sequence(random.choice(['sparse','ones','geom','random','onebig']),n,be); J=len(z)
    if lam[0]<be*n: continue
    M=[max(z[j],lam[j]-lam[j+1]) if z[j]>0 else 0.0 for j in range(J)]
    assert sum(M)<=C2*n*(1+1e-9), (sum(M),C2*n)
    Th=[lam[j]+C0*z[j] for j in range(J)]
    lo,hi=be*n/2,be*n
    S=[0.0]
    for m in M: S.append(S[-1]+m)          # S[b]-S[a] = sum_{a<=i<b} M_i
    bad1=[];bad3=[];ev=[]
    for js in range(J):                    # j_* = js  iff lam[js+1] <= mu < lam[js]
        a=max(lo,lam[js+1]); b=min(hi,lam[js])
        if b<=a: continue
        # (i) fails: mu - lam_j < sg (S_j - S_js)
        t=max(lam[j]+sg*(S[j]-S[js]) for j in range(js+1,J+1))
        if t>a: bad1.append((a,min(b,t)))
        # (iii) fails for critical j (j=js or lam_j+Ga M_j>=mu)
        for j in range(js,J):
            if z[j]==0: continue
            up=b if j==js else min(b,lam[j]+Ga*M[j])
            if up<=a: continue
            if n>2.0**min(j,900)*D*M[j]: bad3.append((a,up)); continue
            # fails if Theta_{j-i} > mu + 2^{i-1} D M_j for some i
            thr=max(Th[j-i]-2.0**min(i-1,900)*D*M[j] for i in range(0,j+1) if True)
            if thr>a: bad3.append((a,min(up,thr)))
        ev.append((a,b,js))
    # (ii): measure of {number of critical j>j_* exceeds N}
    pts=[];
    for a,b,js in ev:
        cuts=sorted({a,b}|{min(b,max(a,lam[j]+Ga*M[j])) for j in range(js+1,J) if z[j]>0})
        for u,v in zip(cuts,cuts[1:]):
            mu=(u+v)/2; c=sum(1 for j in range(js+1,J) if z[j]>0 and mu-lam[j]<=Ga*M[j])
            maxcrit=max(maxcrit,c/N)
            if c>N: pts.append((u,v))
    ms=[measure(bad1),measure(pts),measure(bad3)]
    tests+=1
    for k in range(3): worst[k]=max(worst[k],ms[k]/(be*n/16))
    if max(ms)>be*n/16*(1+1e-9): bad+=1; print('VIOLATION',ms,be,n,J)
    # good mu: check the path
    B=bad1+pts+bad3
    for _ in range(5):
        mu=random.uniform(lo,hi)
        if any(a<=mu<=b for a,b in B): continue
        js=max(j for j in range(J+1) if lam[j]>mu)
        lev=mu
        for j in range(js,J):
            g=mu-lam[j]; assert abs(lev-(mu-ka*(S[j]-S[js])))<1e-6*max(1,n)
            if j>js and mu-lev>g/8*(1+1e-9)+1e-9: pathfail+=1
            if z[j]>0:
                if j>js and g>Ga*M[j]:   # harmless
                    if not Th[j]<=lev-g/2+1e-9*n: pathfail+=1
                    if not (1-math.exp(-g/2))>=math.exp(-ka*M[j]): pathfail+=1
                else:                    # critical: (4.1) for l = lev
                    if not all(Th[j-i]<=lev+2.0**min(i,900)*D*M[j]+1e-9*n for i in range(j+1)): pathfail+=1
                    if not n<=2.0**min(j,900)*D*M[j]: pathfail+=1
            lev-=ka*M[j]
        if not lev>0: pathfail+=1
print('sequences',tests,'violations',bad,'path failures',pathfail)
print('largest measure / (beta n/16) for (i),(ii),(iii):',[round(x,4) for x in worst],' largest number of critical steps / N:',round(maxcrit,4))
