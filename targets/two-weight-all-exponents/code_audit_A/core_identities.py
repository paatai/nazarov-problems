# Curated by Paata Ivanisvili
# Hostile audit of n017_A: algebra of Section 5 (Steps A and B) on random data of the class C_m, n = 1, degree N.
# The functions F_{P,P'} are the true tails of the kernel 1/(x-y) for a random atomic measure; Taylor polynomials at c_S.
import numpy as np
from math import comb, factorial
rng=np.random.default_rng(1)
N=4; depth=5
# tree: nodes (j,i), 0<=j<=depth, interval [i 2^-j,(i+1)2^-j)
nodes=[(j,i) for j in range(depth+1) for i in range(2**j)]
par=lambda S:(S[0]-1,S[1]//2)
def anc(S,strict=False):
    out=[] if strict else [S]
    while S[0]>0:
        S=par(S); out.append(S)
    return out
def inside(S,T): return S[0]>=T[0] and (S[1]>>(S[0]-T[0]))==T[1]
cen=lambda S:(S[1]+.5)*2.0**-S[0]
# sigma: atoms at generic points, very non-doubling masses
m=200; xs=rng.random(m); ms=np.exp(rng.normal(0,3,m))
def idx(S): return (xs>=S[1]*2.0**-S[0])&(xs<(S[1]+1)*2.0**-S[0])
sig={S:ms[idx(S)].sum() for S in nodes}
def child_containing(P,S): return (P[0]+1,S[1]>>(S[0]-P[0]-1))
def dF(P,C,x,k): # k-th derivative of int_{P minus C} dsigma(y)/(x-y)
    q=idx(P)&~idx(C)
    return ((-1)**k*factorial(k)*ms[q]/(x-xs[q])**(k+1)).sum()
# pairs (S,P) are 'inside' at random (the algebra must not depend on the choice), but hereditary: (S1,P) inside if S1 in S, (S,P) inside
ins={}
for S in nodes:
    for P in anc(S,True):
        up=par(S)
        ins[(S,P)]= (up!=P and ins[(up,P)]) or (rng.random()<.6)
pol={}
for S in nodes:
    for P in anc(S,True):
        if ins[(S,P)]:
            c=cen(S); C=child_containing(P,S); co=np.zeros(N+1)
            for k in range(N+1):
                d=dF(P,C,c,k)/factorial(k)
                for j in range(k+1): co[j]+=d*comb(k,j)*(-c)**(k-j)
            pol[(P,S)]=co
        else: pol[(P,S)]=np.zeros(N+1)
f=rng.normal(size=m)*np.exp(rng.normal(0,1,m))
fav={}
for S in nodes: fav[S]=(f*ms)[idx(S)].sum()/sig[S] if sig[S]>0 else fav[par(S)]
def V_eval(L,fav,top=(0,0)):
    out=[]
    for l in L:
        Q=l['Q']; s=l['kap']*fav[Q]
        for P in anc(Q,True):
            if not inside(P,top): continue
            s+=fav[P]*(l['v'] @ pol[(P,Q)]+l['Xr'][P])
        out.append(s)
    return np.array(out)
def yS(l,S):
    s=l['kap']
    for P in anc(l['Q'],True):
        if inside(P,S): s+=l['v'] @ pol[(P,l['Q'])]+l['Xr'][P]
    return s
mm=1   # v in Q*_{m-1}: v(1)=0 and first mm-1 monomials vanish; e = mm
worst=0
for mm in (1,2,3):
    L=[]
    for _ in range(150):
        Q=nodes[rng.integers(len(nodes))]
        v=np.zeros(N+1); v[mm:]=rng.normal(size=N+1-mm)
        L.append(dict(Q=Q,r=rng.exponential(),v=v,kap=rng.normal(),Xr={P:rng.normal() for P in anc(Q,True)}))
    r=np.array([l['r'] for l in L]); g=np.array([l['v'][mm] for l in L]); a=r*g*g
    V=V_eval(L,fav)
    # second formula for V
    V_b=[]
    for l in L:
        s=0
        for S in anc(l['Q']): s+=(fav[S]-(fav[par(S)] if S[0]>0 else 0))*yS(l,S)
        V_b.append(s)
    e1=np.abs(V-np.array(V_b)).max()/np.abs(V).max()
    # Step B
    inS={S:[i for i,l in enumerate(L) if inside(l['Q'],S)] for S in nodes}
    nS={}
    for S in nodes:
        I=inS[S]; nS[S]=sum(a[i]*yS(L[i],S)/g[i] for i in I)/a[I].sum() if I else 0
    dl=lambda S:fav[S]-(fav[par(S)] if S[0]>0 else 0)
    V1=np.array([g[i]*sum(dl(S)*nS[S] for S in anc(L[i]['Q'])) for i in range(len(L))]); V2=V-V1
    newL=[];ac=[]
    for S1 in nodes:
        I=inS[S1]
        if not I: continue
        parts=[]
        if S1[0]<depth:
            for C in ((S1[0]+1,2*S1[1]),(S1[0]+1,2*S1[1]+1)):
                if inS[C]: parts.append(inS[C])
        parts+=[[i] for i in I if L[i]['Q']==S1]
        A=lambda phi,c: sum(a[i]*phi(i) for i in c)/a[c].sum()
        for c in parts:
            D=lambda phi: A(phi,c)-A(phi,I)
            vc=D(lambda i:L[i]['v']/g[i])
            kc=D(lambda i:yS(L[i],S1)/g[i])
            Xr={}
            for P in anc(S1,True):
                phi=lambda i:(L[i]['Xr'][P]+L[i]['v'] @ (pol[(P,L[i]['Q'])]-pol[(P,S1)]))/g[i]
                Xr[P]=D(phi)
            newL.append(dict(Q=S1,r=a[c].sum(),v=vc,kap=kc,Xr=Xr)); ac.append(a[c].sum())
    Vn=V_eval(newL,fav); ac=np.array(ac)
    lhs=(r*V2**2).sum(); rhs=(ac*Vn**2).sum()
    vkill=max(abs(l['v'][:mm+1]).max() for l in newL)
    # (K3) for the new data
    k3=0
    for S in nodes:
        J=[j for j,l in enumerate(newL) if inside(l['Q'],S)]
        if J:
            x=sum(ac[j]*yS(newL[j],S)**2 for j in J); y=sum(r[i]*(yS(L[i],S)-g[i]*nS[S])**2 for i in inS[S]); k3=max(k3,abs(x-y)/(abs(y)+1e-9))
    # Step A: stopped tree with random stops, V_T - E_T
    T=(0,0); stops=set()
    for S in nodes:
        if S[0]>0 and not any(inside(S,R) for R in stops) and rng.random()<.15: stops.add(S)
    ST=[S for S in nodes if not any(inside(S,R) and S!=R for R in stops)]
    def Qpp(Q):
        for S in anc(Q):
            if S in STs: return S
    STs=set(ST)
    VT=[];ET=[];data=[]
    for i,l in enumerate(L):
        Q=l['Q'];q2=Qpp(Q)
        VT.append(sum(dl(S)*yS(l,S) for S in anc(q2)))
        mP={P:pol_e for P in anc(q2,True) for pol_e in [ (dF(P,child_containing(P,Q),cen(Q),mm)/factorial(mm) if ins[(Q,P)] else 0.) ]}
        ET.append(g[i]*sum(fav[P]*mP[P] for P in anc(q2,True)))
        vp=l['v'].copy(); c=cen(Q)
        for k in range(mm,N+1): vp[k]-=g[i]*comb(k,mm)*c**(k-mm)   # g d^e x^k(c)/e!
        vp[0]=0
        Xr={P:l['Xr'][P]+vp @ (pol[(P,Q)]-pol[(P,q2)]) for P in anc(q2,True)}
        data.append(dict(Q=q2,r=l['r'],v=vp,kap=yS(l,q2),Xr=Xr))
    e3=np.abs(np.array(VT)-np.array(ET)-V_eval(data,fav)).max()/np.abs(VT).max()
    vk2=max(abs(l['v'][:mm+1]).max() for l in data)
    print('e =',mm,': two formulas for V',e1,'| ||V2||^2 vs sum a(c)|Vnat|^2',abs(lhs-rhs)/lhs,'| v_c kills degree <= e:',vkill,'| (K3) identity',k3,'| V_T-E_T is the operator of the new data',e3,'| v\' kills degree <= e:',vk2)
