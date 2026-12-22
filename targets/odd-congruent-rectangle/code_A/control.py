# Curated by Paata Ivanisvili
# Control for the pentagon case: all angles that are multiples of 180/N degrees.  x = (x12,x23,x34,x45,x51) in units of 180/N.
import sys, cmath, math, numpy as np
from scipy.optimize import linprog
from fractions import Fraction as F
def reps(al,t):
    out=[]
    def rec(j,rem,m):
        if j==len(al)-1:
            if rem%al[j]==0: out.append(tuple(m+[rem//al[j]]))
            return
        for c in range(rem//al[j]+1): rec(j+1,rem-c*al[j],m+[c])
    rec(0,t,[]); return out
def v2(a):
    k=0
    while a%2==0: a//=2; k+=1
    return k
def sides(x,N,rel):                     # unique solution of the closing equations and the two relations; rel: list of coefficient vectors
    d=[0.0]
    for j in range(4): d.append(d[-1]+1-x[j]/N)
    M=np.array([[math.cos(math.pi*t) for t in d],[math.sin(math.pi*t) for t in d]]+rel)
    u,s,vt=np.linalg.svd(M); null=vt[np.sum(s>1e-9):]
    if len(null)==1:
        v=null[0]; v=v/v[np.argmax(abs(v))]
        return v if min(v)>1e-9 else None
    r=linprog([0]*5+[-1],A_ub=np.hstack([-np.eye(5),np.ones((5,1))]),b_ub=np.zeros(5),A_eq=np.hstack([M,np.zeros((len(M),1))]),b_eq=np.zeros(len(M)),bounds=[(0,1)]*5+[(0,1)],method='highs')
    return r.x[:5] if r.status==0 and -r.fun>1e-9 else None
def run(N,log):
    b=v2(N); m=N>>b; u=1<<b; st=dict(sets=0,geom=0,bal=0,left=0)
    odd=lambda a:(a//u)%2
    R={'543':[0,0,1,-1,1],'345':[0,0,1,-1,-1],'534':[0,0,1,1,-1]}
    def test(x,rel,tag):
        st['sets']+=1
        if min(x)*2>N: return
        C=reps(x,N//2)
        if not C: return
        HF=reps(x,N)+reps(x,2*N); T=C+HF; A=np.array(T).T
        r=linprog(-np.array([1.0]*len(C)+[0.0]*len(HF)),A_eq=A,b_eq=np.ones(5),bounds=(0,None),method='highs')
        if r.status!=0 or -r.fun<1e-9: return
        st['bal']+=1
        s=sides(x,N,rel); g=not(s is None)
        if g: st['geom']+=1
        H=reps(x,N); on=[any(t[j] for t in C+H) for j in range(5)]; nb=lambda j:[(j-1)%5,(j+1)%5]
        ok=False
        for t in C:
            if sum(t)==1: j=t.index(1); ok|=all(on[i] for i in nb(j))
            else: ok|=sum(1 for j in range(5) if t[j] and any(on[i] for i in nb(j)))>0 and sum(t[j] for j in range(5) if any(on[i] for i in nb(j)))>=2
        if log or (g and ok): print('  N',N,tag,[str(F(a,N)) for a in x],'sides possible' if g else 'no sides','boundary possible' if ok else 'no boundary',flush=True)
        if g and ok: st['left']+=1
    P=[k*u for k in range(1,m)]                       # 2-adic integers
    U=[k for k in range(1,N) if k%u]                  # the others
    # case I: x12 even, x34,x45 pure (not both odd), x23 = -x51 modulo pure
    for p in P:
        if odd(p): continue
        for q in P:
            for r in P:
                if odd(q) and odd(r): continue
                rel=R['543'] if not odd(q) and not odd(r) else R['345'] if odd(r) else R['534']
                for y in U:
                    z=3*N-p-q-r-y
                    if 0<z<N and z%u and (y+z)%u==0: test((p,z,q,r,y),[[1,-1,0,0,0],rel],'I')
    # case II: sides 1,3 equal; x45 pure; x12+x23 odd; class B = sides 2,4,5
    for r in P:
        for a in U:
            for b2 in U:
                if (a+b2)%u or not odd(a+b2): continue
                for c in U:
                    d=3*N-r-a-b2-c
                    if not(0<d<N) or d%u==0 or (b2+c)%u: continue
                    o1=odd(b2+c); o2=odd(r)
                    if o1 and not o2: rel=[0,1,0,-1,1]       # s4=s2+s5
                    elif o1 and o2: rel=[0,1,0,-1,-1]        # s2=s4+s5
                    elif not o1 and not o2: rel=[0,1,0,1,-1] # s5=s2+s4
                    else: continue
                    test((a,b2,c,r,d),[[1,0,-1,0,0],rel],'II')
    print('N',N,st,flush=True)
log='-v' in sys.argv
for N in [int(a) for a in sys.argv[1:] if a!='-v']: run(N,log)
