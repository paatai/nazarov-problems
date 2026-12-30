# Curated by Paata Ivanisvili
# Independent check of the exponent bookkeeping in B2 (Theorem 4, Corollary 1), exact rational arithmetic.
from fractions import Fraction as F
from itertools import combinations
import random
random.seed(1)
half=F(1,2)
def rand_exps(M,mode):
    # M positive rationals x_k=1/p_k with sum 1, all <1
    while True:
        if mode==0: a=[random.randint(1,60) for _ in range(M)]
        elif mode==1: a=[random.randint(1,8)**3 for _ in range(M)]
        else: a=[random.randint(20,30) for _ in range(M)]
        s=sum(a); x=[F(t,s) for t in a]
        if max(x)<1: return sorted(x,reverse=True)   # x[0]=1/q_1 largest
def eL(M,xs):
    k=len(xs); S=sum(xs); B=k-S; return (M-k)+B/min(S,half)
bad=0; cnt=0
for trial in range(20000):
    m=random.randint(2,9); M=m+1
    x=rand_exps(M,trial%3)
    q=[1/t for t in x]
    eps={k:eL(M,x[:k]) for k in range(1,m+1)}
    # (1.3)
    bmin=1-x[0]
    assert eps[1]==(m+2*bmin if q[0]<=2 else m-1+q[0])
    assert eps[m]==2*m-1+2/q[-1]
    # e(L)>=eps_|L|
    if M<=7:
        for k in range(1,m+1):
            for L in combinations(range(M),k):
                assert eL(M,[x[i] for i in L])>=eps[k]
    last=2*m-2+2/q[-1]
    lead=min(eps[k] for k in range(1,m)); frak=min(lead,last)
    allmin=min(eps.values())
    if m>=5: assert lead<=last and frak==allmin
    if m==3: assert (lead<=last)==(q[0]<=2+2/q[-1]); 
    if m==4 and (q[0]<=3+2/q[-1] or x[0]+x[1]>=half): assert lead<=last
    if lead<=last: assert frak==allmin
    if q[0]<=2 and m>=3: assert allmin==eps[1]
    cnt+=1
print("random exponent tests passed:",cnt)
for m in range(3,8):
    M=m+1; x=[F(1,M)]*M
    eps={k:eL(M,x[:k]) for k in range(1,m+1)}
    kmin=min(eps,key=lambda k:eps[k]); p=F(M,m)
    print("m",m,"min eps",eps[kmin],"k",kmin,"2m-2+2/q_M",2*m-2+F(2,M),"1/(p min)",1/(p*eps[kmin]),"1/(p*last)",1/(p*(2*m-2+F(2,M))))
# Proposition 5: worst case of the balance  prod t_k^{beta_k}>=1/a, cost = min over available gains
# maximise over (tau_k=log_a 1/t_k>=0): value = min( min_{k in I} beta_k tau_k , s_L*min_l tau_l ), sum beta_k tau_k <=1
for trial in range(3000):
    m=random.randint(2,7); M=m+1; x=rand_exps(M,trial%3); random.shuffle(x)
    k=random.randint(1,m-1); L=x[:k]; I=x[k:]
    S=sum(L); s=min(S,half); BL=k-S
    e=eL(M,L)
    v=1/e
    # feasibility of the optimum: beta_k tau_k = v for k in I, tau_l=v/s
    assert v*len(I)+BL*v/s==1
print("Proposition 5 balance ok")
# exact description of the undecided exponents for m = 3, 4 (used for the wording on the sheet)
und3=und4=extra=0
for trial in range(200000):
    m=3 if trial%2 else 4; M=m+1; x=rand_exps(M,trial%3); q=[1/t for t in x]
    lead=min(eL(M,x[:k]) for k in range(1,m)); last=2*m-2+2/q[-1]; undecided=lead>last
    if m==3:
        assert undecided==(q[0]>2+2/q[-1]); und3+=undecided
    else:
        assert undecided==(q[0]>3+2/q[-1] and 1/(x[0]+x[1])>2+1/q[-1]); und4+=undecided
        extra+=(not undecided) and not (q[0]<=3+2/q[-1] or x[0]+x[1]>=half)
print('m=3: undecided iff q_1>2+2/q_4; m=4: undecided iff q_1>3+2/q_5 and 1/(1/q_1+1/q_2)>2+1/q_5: confirmed (%d and %d undecided samples; decided but not covered by the condition in Corollary 1(ii): %d)'%(und3,und4,extra))
