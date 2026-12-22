# Curated by Paata Ivanisvili
# Paper audit 3, addition A1 (Proposition 4.4). Written from the statement of the proof, not from any existing program. Exact rational arithmetic (Fraction).
# For unions E of k <= m intervals in [0,1] with m|E| <= 1/16 the program computes exactly
#  (a) the two exceptional sets of starting points (marked points with lambda = 8m; |E n .| with lambda = 8x) and compares their measures with 1/4 each,
#  (b) for starting points t0 outside these sets the chain J_0, J_1, ... for four rules of choosing the next component, and every inequality of the proof:
#      i+1 <= 8m|K_i|, |J_i| >= (i+1)/(16m), |J_i| >= x >= |E^(i)|, #A_l <= 16m 2^-l, |E in A_l| <= 16x 2^-l, |K_i| <= 2|J_i|, and the sum <= 78 (mx)^(1/2).
from fractions import Fraction as Fr
import random, math, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1); TRIALS=int(sys.argv[2]) if len(sys.argv)>2 else 300
def union(iv):                                        # measure and merged list of a union of open intervals
    iv=sorted((a,b) for a,b in iv if b>a); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return sum((b-a for a,b in out),Fr(0)),out
def bad_marked(p,lam):                                # {t: some interval K with t in K, |K|>0, #(K)>lam|K|}: K contains p_i..p_j, |K|<(j-i+1)/lam
    iv=[]
    for i in range(len(p)):
        for j in range(i,len(p)):
            c=Fr(j-i+1)/lam
            if p[j]-p[i]<c: iv.append((max(Fr(0),p[j]-c),min(Fr(1),p[i]+c)))
    return union(iv)
def bad_measure(E,lam):                               # {t: exists a<=t<=b, F(b)>F(a)}, F(u)=|E n [0,u]|-lam*u piecewise linear, slope 1-lam>0 on E, -lam off E
    pts=sorted({Fr(0),Fr(1)}|{u for ab in E for u in ab}); F=[Fr(0)]
    for u,v in zip(pts,pts[1:]):
        inE=any(a<=u and v<=b for a,b in E); F.append(F[-1]+(v-u)*((1-lam) if inE else -lam))
    n=len(pts); mn=[F[0]]
    for f in F[1:]: mn.append(min(mn[-1],f))
    mx=[F[-1]]
    for f in reversed(F[:-1]): mx.append(max(mx[-1],f))
    mx.reverse(); iv=[]
    for q in range(n-1):                              # on (pts[q],pts[q+1]) m(t)=min(mn[q],F(t)), M(t)=max(mx[q+1],F(t)); bad iff M>m
        u,v,fu,fv=pts[q],pts[q+1],F[q],F[q+1]; lo,hi=mn[q],mx[q+1]
        if hi>lo: iv.append((u,v)); continue          # hi<=lo: bad iff F(t)>lo or F(t)<hi
        s=(fv-fu)/(v-u)
        for cond in ('gt','lt'):
            c=lo if cond=='gt' else hi; t=u+(c-fu)/s
            up=(s>0)==(cond=='gt'); a,b=(max(u,t),v) if up else (u,min(v,t))
            if b>a: iv.append((a,b))
    return union(iv)
def random_set(kind,m):
    k=random.randint(1,m); x=Fr(random.randint(1,1000),1000)/(16*m)
    if kind=='edge': k=m; x=Fr(1,16*m)
    if kind=='uniform' or kind=='edge': c=sorted(Fr(random.randint(0,10**6),10**6) for _ in range(k))
    elif kind=='geometric': z=Fr(random.randint(0,1000),1000); c=sorted({max(Fr(0),min(Fr(1),z+random.choice((1,-1))*Fr(1,2)**random.randint(0,18)*Fr(random.randint(500,1000),1000))) for _ in range(k)})
    elif kind=='cluster': z=Fr(random.randint(0,1000),1000); w=Fr(1,2)**random.randint(1,14); c=sorted(max(Fr(0),min(Fr(1),z+w*Fr(random.randint(-1000,1000),1000))) for _ in range(k))
    elif kind=='equal': c=[Fr(2*j+1,2*k) for j in range(k)]
    c=sorted(set(c)); k=len(c); wt=[Fr(random.choice((1,1,3,10,100,1000)) if kind!='equal' else 1) for _ in range(k)]; S=sum(wt); E=[]; pos=Fr(0)
    for ci,w in zip(c,wt):                            # interval of length x*w/S to the right of max(ci,pos); shift to the left if it leaves [0,1]
        L=x*w/S; a=max(ci,pos); E.append([a,a+L]); pos=a+L+Fr(random.randint(0,3),10**7)
    sh=max(Fr(0),E[-1][1]-1); E=[[a-sh,b-sh] for a,b in E]
    if E[0][0]<0: return None
    M=[E[0]]
    for a,b in E[1:]:
        if a==M[-1][1] and random.random()<.5: M[-1][1]=b     # touching intervals: merged, or kept as two components separated by a single point
        else: M.append([a,b])
    return M
stat=dict(sets=0,starts=0,chains=0); w1=w2=w12=Fr(0); wsum=0.; wJ=Fr(10**9); wA=wE=Fr(0); wK=Fr(0)
def rule_next(r,J,E,i,j,x):                           # components i-1 (left) and j (right) are the candidates
    L=i>0; R=j<len(E)
    if L and R:
        if r=='left': return 'L'
        if r=='right': return 'R'
        if r=='random': return random.choice('LR')
        return 'L' if E[i-1][1]-E[i-1][0]>=E[j][1]-E[j][0] else 'R'        # the longer component first
    return 'L' if L else 'R'
for tr in range(TRIALS):
    m=random.choice((1,2,3,5,8,13,20,34)); kind=random.choice(('uniform','geometric','cluster','equal','edge')); E=random_set(kind,m)
    if E is None: continue
    k=len(E); x=sum(b-a for a,b in E); assert k<=m and 0<m*x<=Fr(1,16); stat['sets']+=1
    marked=[a+(b-a)*Fr(random.randint(0,10),10) for a,b in E]
    b1,U1=bad_marked(marked,Fr(8*m)); b2,U2=bad_measure(E,8*x); w1=max(w1,4*b1); w2=max(w2,4*b2); b12,U12=union([tuple(u) for u in U1+U2]); w12=max(w12,b12)
    assert b1<=Fr(1,4) and b2<=Fr(1,4)
    gaps=[(Fr(0),E[0][0])]+[(E[j][1],E[j+1][0]) for j in range(k-1)]+[(E[-1][1],Fr(1))]         # component j of I\E lies between E_{j-1} and E_j
    good=[]
    for g,(a,b) in enumerate(gaps):
        if b<=a: continue
        cut=[(max(a,u),min(b,v)) for u,v in U12 if v>a and u<b]; free=(b-a)-union(cut)[0]
        if free>0: good.append(g)
    assert good
    for g in random.sample(good,min(4,len(good))):
        stat['starts']+=1
        for r in ('left','right','random','long'):
            i=j=g; J=list(gaps[g]); T=[]; stat['chains']+=1
            while i>0 or j<k:
                s=rule_next(r,J,E,i,j,x); e=E[i-1] if s=='L' else E[j]; le=e[1]-e[0]; lJ=J[1]-J[0]; K=[min(J[0],e[0]),max(J[1],e[1])]; lK=K[1]-K[0]; idx=len(T)
                assert e[1]==J[0] or e[0]==J[1]                                                     # adjacent
                nm=sum(K[0]<=p<=K[1] for p in marked); assert nm>=idx+1 and nm<=8*m*lK
                assert sum(max(Fr(0),min(b,K[1])-max(a,K[0])) for a,b in E)<=8*x*lK
                assert lJ>=Fr(idx+1,16*m) and lJ>=x>=le and lK<=2*lJ; wJ=min(wJ,lJ*16*m/(idx+1)); wK=max(wK,lK/lJ)
                T.append((le,lJ))
                if s=='L': J[0]=gaps[i-1][0]; i-=1
                else: J[1]=gaps[j+1][1]; j+=1
            assert J==[0,1] and len(T)==k
            S=sum(math.sqrt(le/lJ) for le,lJ in T); wsum=max(wsum,S/math.sqrt(m*x)); assert S<=78*math.sqrt(m*x)
            for l in range(0,60):
                A=[(le,lJ) for le,lJ in T if Fr(1,2**(l+1))<lJ<=Fr(1,2**l)]
                if A:
                    assert len(A)<=Fr(16*m,2**l) and sum(a for a,_ in A)<=16*x/2**l; wA=max(wA,Fr(len(A)*2**l,16*m)); wE=max(wE,sum(a for a,_ in A)*2**l/(16*x))
print('%(sets)d sets, %(starts)d starting intervals, %(chains)d chains: all inequalities of the proof hold'%stat)
print('largest values: measure of the exceptional set / (1/4): marked points %.4f, |E n .| %.4f; measure of the union %.4f (<= 1/2)'%(w1,w2,w12))
print('largest sum/(mx)^(1/2) = %.4f (<= 78); smallest 16m|J_i|/(i+1) = %.4f (>= 1); largest |K_i|/|J_i| = %.4f (<= 2); largest #A_l 2^l/(16m) = %.4f, |E in A_l| 2^l/(16x) = %.4f (<= 1)'%(wsum,wJ,wK,wA,wE))
print('constants: 16 sqrt2 sum_l 2^(-l/2) = 32(sqrt2+1) = %.4f <= 78; exponent constant 6*78 = %d; 4 C_0 = 4 log(632) = %.2f'%(32*(math.sqrt(2)+1),6*78,4*math.log(632)))
