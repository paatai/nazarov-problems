# Curated by Paata Ivanisvili
# Own check of the inequalities (a) and (b) of Lemma 5.2 in ball arithmetic (Arb), written from the text of the paper.
#   usage: python3 arb_check.py d q thresholds_file candidates_file
# The candidates (vectors v_k, underline x_{k+1}, overline x_k and the grid) are data; nothing is assumed about them.
# (a) is checked with (5.1): M(z,s)v <= M^+(overline x_k, t_k)v - M^-(underline x_{k+1}, t_{k+1})v, where both terms are evaluated at one point.
import sys,time
from math import comb
from flint import arb,fmpq,ctx
d,q=int(sys.argv[1]),int(sys.argv[2])
T=[int(x) for l in open(sys.argv[3]) if l[0]!='#' for x in l.split()]; J=T[0]; T=T[1:]; assert len(T)==J
ctx.prec=2000
Q=[None]+[[fmpq(min(1000,max(0,c-1000*i)),1000) for i in range(d+1)] for c in T]
p=[arb(0)]*d+[arb(1)]; P=[arb(1)]; al=[None];ga=[None];be=[None];de=[None];si=[None]; D=range(1,d+1); pz=[False]*d+[True]
one=arb(1)
for n in range(1,J+1):
    l=[x/P[-1] for x in p]; pi=[arb(x) for x in Q[n]]; co=[arb(1-x) for x in Q[n]]
    a=sum((l[i]*pi[i] for i in D),arb(0)); g=sum((l[i]*pi[i]*(1-a)**(i-1) for i in D),arb(0))
    b=sum((l[i]*pi[i]*(1-(1-a)**(i-1)) for i in D if i>1 and Q[n][i]!=0),arb(0)); s=sum((l[i]*co[i]*(1-g)**(i-1) for i in D),arb(0))
    r=sum((l[i]*co[i]*(1-(1-g)**(i-1)) for i in D if i>1 and Q[n][i]!=1),arb(0))
    assert s>0
    p=[arb(0)]+[sum((p[i]*co[i]*comb(i-1,k-1)*s**(k-1)*(b+r)**(i-k) for i in range(k,d+1)),arb(0)) for k in D]
    al.append(a);ga.append(g);be.append(b);de.append(r);si.append(s);P.append(P[-1]*s)
print('P_J =',P[-1].str(12),' widest radius of the numbers: 10^%.0f'%max(float(x.rad().log()/arb(10).log()) for L in (al,ga,be,de,si) for x in L[1:] if x.rad()>0),flush=True)
ctx.prec=120
rnd=lambda x:+x
al,ga,be,de,si=[[None]+[rnd(x) for x in L[1:]] for L in (al,ga,be,de,si)]; P=[rnd(x) for x in P]
pi=[None]+[[arb(x) for x in r] for r in Q[1:]]; co=[None]+[[arb(1-x) for x in r] for r in Q[1:]]
class E:                                     # a+b*eps
    __slots__=('a','b')
    def __init__(s,a,b=None): s.a=a; s.b=arb(0) if b is None else b
    def __add__(s,o): return E(s.a+o.a,s.b+o.b)
    def __mul__(s,o): return E(s.a*o.a,s.a*o.b+s.b*o.a)
def H(y,nu,L):
    """y: list of the values at the types r_n,b_n,c_n,s_n (index 4(n-1)+0..3) and e (index 4J); L lifts numbers"""
    z0=L(arb(0)); u=L(arb(1)); W=[[z0]*d+[u]]; W[0]=[z0]*d+[u]; e=[None]; h=[None]; R=[u]; out=[None]*(4*J+1)
    def pw(x,m):
        r=[u]
        for _ in range(m): r.append(r[-1]*x)
        return r
    def S(t):
        r=z0
        for x in t: r=r+x
        return r
    dif=lambda B,A,z,m: z*S(B[i]*A[m-1-i] for i in range(m))          # (A+z)^m-A^m, B the powers of A+z
    for n in range(1,J+1):
        c=4*(n-1); e.append(L(de[n])*y[c]+L(be[n])*y[c+1]); h.append(u if nu is None else L(1-nu[n])+L(nu[n])*y[c+3])
        ps=pw(L(si[n]),d); pe=pw(e[n],d); w=W[-1]
        W.append([z0]+[S(w[i]*L(co[n][i]*comb(i-1,k-1))*ps[k-1]*pe[i-k] for i in range(k,d+1) if Q[n][i]!=1) for k in D])
    R=pw(y[4*J],d); out[4*J]=S(W[J][i]*R[i-1] for i in D)
    for n in range(J,0,-1):
        c=4*(n-1); st=L(si[n])*h[n]; f=st+e[n]; m=st+L(de[n])*y[c]; z=L(al[n])*y[c+2]; g=L(ga[n]); w=W[n-1]
        pf=pw(f,d);pg=pw(f+g,d);pm=pw(m,d);pz=pw(m+z,d);ps=pw(L(si[n]),d);pe=pw(e[n],d)
        out[c+3]=S(W[n][i]*R[i-1] for i in D)
        out[c]=S(w[i]*L(co[n][i])*dif(pg,pf,g,i-1) for i in D if Q[n][i]!=1)
        out[c+1]=S(w[i]*L(pi[n][i])*dif(pz,pm,z,i-1) for i in D if Q[n][i]!=0)
        out[c+2]=S(w[i]*L(pi[n][i])*pz[i-1] for i in D if Q[n][i]!=0)
        N=[]
        for i in range(d+1):
            t=z0
            if Q[n][i]!=0: t=t+L(pi[n][i])*dif(pz,pm,z,i)
            if Q[n][i]!=1: t=t+L(co[n][i])*(dif(pg,pf,g,i)+S(L(arb(comb(i,k)))*ps[k]*pe[i-k]*R[k] for k in range(i+1)))
            N.append(t)
        R=N
    return out,R[d]
plain=lambda x:x
H1,R0=H([arb(1)]*(4*J+1),None,plain); nu=[None]+[H1[4*(n-1)+3]/P[n] for n in range(1,J+1)]
live=[i for i in range(4*J+1) if not (H1[i]==0)]; assert all(H1[i]>0 for i in live)
s=arb(0)
for n in range(J): r,b,c,t=H1[4*n:4*n+4]; s+=(r+b+t)**2-b**2-t**2+c**2
print('types',len(live),' density of I',(1-R0).str(12),' edge identity: difference',(s+H1[4*J]**2-(2*R0-1)).str(3),flush=True)
def part(x,s,js,v=None):
    """sum over j in js of (j-1)binom(q,j) s H(y^(j))/H(1); with v also the derivative in the direction v"""
    A=[arb(0)]*(4*J+1); B=[arb(0)]*(4*J+1)
    for j in js:
        c1=arb(fmpq(q-j,q))*s**3; c2=arb(fmpq(j,q))*s**3; f=(j-1)*comb(q,j)*s
        if v is None: o,_=H([c1+c2*x[i] for i in range(4*J+1)],nu,plain)
        else: o,_=H([E(c1+c2*x[i],c2*v[i]) for i in range(4*J+1)],nu,E)
        for i in live:
            if v is None: A[i]+=f*o[i]/H1[i]
            else: B[i]+=f*o[i].b/H1[i]
    return A if v is None else B
even=[j for j in range(2,q+1) if j%2==0]; odd=[j for j in range(2,q+1) if j%2==1]
F=open(sys.argv[4]).read().split('\n'); K=len(F)//4; hx=float.fromhex; t0=time.time(); worst=arb(0); prev=None; ok=True; tlast=0.0
zero=set(range(4*J+1))-set(live)
for k in range(K):
    tk,tn=[hx(z) for z in F[4*k].split()]; assert tk==tlast and tk<tn; tlast=tn
    v,lo,to=[[hx(z) for z in F[4*k+r].split()] for r in (1,2,3)]
    V,LO,TO=[[arb(0) if i in zero else arb(z) for i,z in enumerate(w)] for w in (v,lo,to)]
    last=(tn==1.0)
    if k==0: assert tk==0 and all(to[i]==1 for i in live)
    if last: assert all(z==0 for i,z in enumerate(lo) if i in live)
    assert all(v[i]>0 and lo[i]<=to[i] and 0<=lo[i] and to[i]<=1 for i in live)
    if prev is not None:                       # (b) for the index k: underline x_k <= overline x_k, G(lower)>=lower, G(upper)<=upper at t_k
        s=1-arb(tk); assert all(prev[i]<=to[i] for i in live); PL=[arb(0) if i in zero else arb(z) for i,z in enumerate(prev)]
        a,b=part(PL,s,even),part(PL,s,odd); ok&=all(a[i]-b[i]>=PL[i] for i in live)
        a,b=part(TO,s,even),part(TO,s,odd); ok&=all(a[i]-b[i]<=TO[i] for i in live)
    up=part(TO,1-arb(tk),even,V); dn=part(LO,1-arb(tn),odd,V)
    for i in live:
        r=(up[i]-dn[i])/V[i]
        if not r<arb('0.995'): 
            if not r<1: ok=False
        if r.upper()>worst: worst=r.upper()
    if not ok: print('FAILED at k =',k); break
    prev=lo
    if k%25==0: print('  k=%d t=%.6f worst %.6f (%.0f s)'%(k,tk,float(worst),time.time()-t0),flush=True)
print('RESULT:', 'VERIFIED' if ok and tlast==1.0 else 'NOT VERIFIED','for %d intervals that cover [0,1]; largest quotient %.6f (%.0f s)'%(K,float(worst),time.time()-t0))
