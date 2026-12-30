# Curated by Paata Ivanisvili
# Interval arithmetic (Arb balls, 300 bits) for the claims (C1), (C3) in the proof of Lemma 14 of constructor_B.md; writes the table for verify_iv.c (claim (C2)).
# Usage: python3 verify_iv.py ; gcc -O2 -frounding-math -o /tmp/verify_iv verify_iv.c -lm ; /tmp/verify_iv iv_table.txt
import json
from fractions import Fraction
from flint import arb, arb_series, fmpq, ctx
ctx.prec=300; NT=200; ctx.cap=NT+1
z=json.load(open('cert_i1.json')); lam=[Fraction(1,4),1,3,9]; N=24; R9=fmpq(9,10)
q=lambda t: fmpq(Fraction(t).numerator,Fraction(t).denominator)
# b_n: Theta = alpha Sig/(2 sqrtPi) + beta (2-3y+2 sqrtPi)/(4 sqrtPi Sig), Pi = (5y^2-12y+8)/4, Sig = (3-2y+2 sqrtPi)^{1/2}; Theta = sum (1/2)_n/n! b_n y^n
P=arb_series([arb(2),arb(-3),arb(5)/4]); rP=P.sqrt(); Sig=(arb_series([3,-2])+2*rP).sqrt(); al=arb(7)/5; be=2*arb(2).sqrt()-(1+arb(2).sqrt())*al
Th=al*Sig/(2*rP)+be*(arb_series([2,-3])+2*rP)/(4*rP*Sig); th=arb(1); b=[]
for n in range(NT+1):
    if n: th=th*(2*n-1)/(2*n)
    b.append(Th[n]/th)
print('b_0 =',b[0].str(20),' largest radius of b_n, n <= 200: %.1e'%max(float(x.rad()) for x in b)); assert b[0].contains(1); ok=True
w=arb(0)
for n in range(26,NT+1):
    t=n*abs(b[n-1]-b[n])/arb(R9**n); w=max(w,t.upper()) if n>26 else t.upper()
print('(C3) max of n|b_{n-1}-b_n|(10/9)^n, 26 <= n <= 200:',w.str(8)); ok&=bool(w<arb(1)/2)
c=[[fmpq(0)]*4 for _ in range(N+2)]
for n in range(1,N+1): c[n]=[q(Fraction(z['gamma'][n-1][j]))*R9**n for j in range(4)]
c[N+1]=[R9**(N+1),fmpq(0),fmpq(0),fmpq(0)]
L=[q(x) for x in lam]
def check(n):    # R_n(v) = A0 + sum_j e^{-lam_j v}(A_j + B_j v) >= 0 on [0,oo)
    D=[n*(c[n-1][j]-c[n][j]) for j in range(4)]; A0=n*(b[n-1]-b[n])+sum((arb(x) for x in D),arb(0)); A=[-D[j]+2*L[j]*c[n][j] for j in range(4)]; B=[-L[j]*(1+4*L[j])*c[n][j] for j in range(4)]
    f=lambda v: A0+sum(((-L[j]*v).exp()*(A[j]+B[j]*v) for j in range(4)),arb(0)); f1=lambda v: sum(((-L[j]*v).exp()*(B[j]-L[j]*A[j]-L[j]*B[j]*v) for j in range(4)),arb(0))
    tail=A0-sum(((-L[j]*arb(120)).exp()*(abs(arb(A[j]))+120*abs(arb(B[j]))) for j in range(4)),arb(0))   # e^{-lam v}(|A|+|B|v) decreases for v >= 4
    if not tail>0: return False,0,None
    low=tail; st=[(Fraction(k,2),Fraction(k+1,2)) for k in range(240)]; cells=0
    while st:
        u,v=st.pop(); m=(u+v)/2; h=(v-u)/2; X=arb(arb(q(m)),arb(q(h))); e=f(arb(q(m)))+f1(X)*arb(0,arb(q(h))); cells+=1
        if e>0: low=min(low,e.lower())
        elif v-u<Fraction(1,2**40): return False,cells,(float(u),float(v))
        else: st+=[(u,m),(m,v)]
    return True,cells,low/arb(R9**n)
mn=None; tot=0
for n in range(1,N+2):
    g,k,l=check(n); ok&=g; tot+=k; mn=l if mn is None or (l is not None and l<mn) else mn
    if not g: print('(C1) fails for n =',n,l)
print('(C1) R_n > 0 on [0,oo) for 1 <= n <= 25: ',ok,' cells',tot,' (lower bound of R_n (10/9)^n over all cells: %s)'%mn.str(5))
# table for (C2): intervals of doubles for co_0[n] (n <= 100), co_j[n] (n <= 24), and the tail bound
def iv(x):
    x=arb(x); lo=float(x.lower()); hi=float(x.upper()); import math; return math.nextafter(lo,-math.inf).hex()+' '+math.nextafter(hi,math.inf).hex()
co0=[b[n]+(sum((arb(c[n][j]) for j in range(4)),arb(0))-arb(R9**n) if n<=N else 0) for n in range(101)]
co=[[(-arb(c[n][j]) if n else arb(0))+(arb(R9**n) if j==0 else 0) for n in range(N+1)] for j in range(4)]
P32=[arb(1)]
for n in range(1,NT+1): P32.append(P32[-1]*(2*n+1)/(2*n))
x=arb(5)/6; tail=sum((abs(b[n])*2*P32[n] for n in range(101,NT+1)),arb(0))+220/arb.pi().sqrt()*x**201*(403/(1-x)+2*x/(1-x)**2)
with open('iv_table.txt','w') as F:
    F.write('# Curated by Paata Ivanisvili. Table for verify_iv.c: tail bound; co_0[0..100]; co_j[0..24], j=1..4 (lower and upper bounds, hexadecimal doubles)\n'); F.write(iv(tail).split()[1]+'\n')
    for t in co0: F.write(iv(t)+'\n')
    for j in range(4):
        for t in co[j]: F.write(iv(t)+'\n')
print('tail bound for n > 100: %.2e'%float(tail.upper())); print('(C1), (C3):','VERIFIED' if ok else 'NOT VERIFIED')
