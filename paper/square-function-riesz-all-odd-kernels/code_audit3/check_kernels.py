# Curated by Paata Ivanisvili
"""Paper audit 3: own exact check of the certificates (nothing is imported from the other programs; only the numbers in ../anc/certificates.json are read).
Differences to the other programs: multipliers from products of the linear factors of the Gamma quotients (no A_j); (C2) through Taylor coefficients of the Laurent
polynomials; positivity on [0,oo) by Descartes' rule of signs with bisection; sums of rational functions with polynomial gcd and lcm.
Rational arithmetic only (python-flint).
 K  Proposition 4.2 and the printed example (parsed from ../main.tex): (C1), (C2), h<=K<d/2, divisibility by T, positivity for l<80 and for l=80+u.
 F  Proposition 4.4: divisibility of N by T, (i), (ii), the simple factor T for n=1, and the negative values for n=3,...,12.
 D  Proposition 5.5: the two dual certificates.
usage: python3 check_kernels.py [K] [F] [D]"""
import json, os, re, sys, time
from fractions import Fraction as Fr
from math import factorial
from flint import fmpq, fmpq_poly, fmpz_poly, fmpq_mpoly_ctx, Ordering
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=json.load(open(os.path.join(HERE,'..','anc','certificates.json')))
q_=lambda x: fmpq(Fr(x).numerator,Fr(x).denominator); T0=time.time()
# ---- positivity on [0,oo) for one variable
def var(c):
    s=[1 if x>0 else -1 for x in c if x!=0]; return sum(1 for a,b in zip(s,s[1:]) if a!=b)
def positive(p):                         # p>0 on [0,oo), p in Q[T]; exact, no floating point numbers
    if p.degree()<0 or p[0]<=0 or p[p.degree()]<=0: return False
    z=p.numer(); n=z.degree(); B=1
    if all(c>=0 for c in z.coeffs()): return True
    while not all(c>=0 for c in z(fmpz_poly([B,1])).coeffs()):                       # no zero in [B,oo)
        B*=2
        if B>2**400: return False
    st=[(fmpz_poly([c*B**i for i,c in enumerate(z.coeffs())]),0)]                    # P on (0,1); Descartes for (1+x)^n P(1/(1+x)); bisection at 1/2
    while st:
        P,dep=st.pop(); c=P.coeffs()+[0]*(n-P.degree()); v=var(fmpz_poly(c[::-1])(fmpz_poly([1,1])).coeffs())
        if v==0: continue
        if v==1 or dep>300: return False
        L=fmpz_poly([a*2**(n-k) for k,a in enumerate(c)]); R=L(fmpz_poly([1,1]))     # 2^n P(x/2), 2^n P((x+1)/2)
        if R[0]<=0: return False
        st+=[(L,dep+1),(R,dep+1)]
    return True
# ---- complex products: a pair (A,B) means A+i*eta*B, T=eta^2
def cmul(p,q,T): return (p[0]*q[0]-T*p[1]*q[1],p[0]*q[1]+p[1]*q[0])
def tower(lo,hi,fac,T,one,zero):         # prod_{lo<=j<a} fac(j) for a=lo,...,hi
    P={lo:(one,zero)}
    for j in range(lo,hi):
        x=P[j]
        for f in fac(j): x=cmul(x,f,T)
        P[j+1]=x
    return P
def real_sum(terms,P,wt,T,zero):
    tot=zero
    for a,b,c,x in terms:
        if c<0: tot+=(P[a][0]*P[b][0]+T*P[a][1]*P[b][1])*q_(x*wt(c)/factorial(-c-1))
    return tot
def divT(p):
    assert p[0]==0; return fmpq_poly(p.coeffs()[1:])
MC=fmpq_mpoly_ctx.get(('u','T'),Ordering.lex); U,TT=MC.gens(); MONE,MZERO=MC.constant(1),MC.constant(0); PT=fmpq_poly([0,1]); ONE,ZERO=fmpq_poly([1]),fmpq_poly([0])
def poch(d,K,c):                         # Gamma(d/2+c)/Gamma(d/2-K)
    r=Fr(1)
    for i in range(K+c): r*=Fr(d,2)-K+i
    return r
def poly_l(sig,d,terms,K,l):             # P(Lambda_l,T), from phi_a/phi_{-K}=prod ((l+sig)/2+j+i eta)((l+d-sig)/2-j-1-i eta)
    L=tower(-K,max(max(t[0],t[1]) for t in terms),lambda j:[(fmpq_poly([q_(Fr(l+sig,2)+j)]),ONE),(fmpq_poly([q_(Fr(l+d-sig,2)-j-1)]),-ONE)],PT,ONE,ZERO); return real_sum(terms,L,lambda c:poch(d,K,c),PT,ZERO)
def poly_u(sig,d,terms,K,l0):            # the same for l=l0+u, polynomial in u and T
    h=U*fmpq(1,2); L=tower(-K,max(max(t[0],t[1]) for t in terms),lambda j:[(h+q_(Fr(l0+sig,2)+j),MONE),(h+q_(Fr(l0+d-sig,2)-j-1),-MONE)],TT,MONE,MZERO); return real_sum(terms,L,lambda c:poch(d,K,c),TT,MZERO)
def nonneg(p,shift=0):                   # all coefficients >=0, constant term (after division by T^shift) >0
    D={tuple(m):c for m,c in p.terms()}; return all(c>=0 for c in D.values()) and all(m[1]>=shift for m in D) and D.get((0,shift),0)>0
# ---- (C1), (C2)
def forms(s,terms):
    h=(s+1)//2; assert s==2*h-1 and s>1; S={}
    for a,b,c,x in terms:                # Cyc B = half of the sum over the six permutations
        assert a+b+c==-s
        for k in ((a,b,c),(b,a,c),(a,c,b),(b,c,a),(c,a,b),(c,b,a)): S[k]=S.get(k,0)+x/2
    W={}
    for a,b,c,x in ((1-h,-h,0,Fr(1)),(-h,-h,1,Fr(-1,2))):
        for k in ((a,b,c),(b,a,c),(a,c,b),(b,c,a),(c,a,b),(c,b,a)): W[k]=W.get(k,0)+x/2
    assert {k:v for k,v in S.items() if v}=={k:v for k,v in W.items() if v},'Cyc B=Cyc T_s'
    binom=lambda c,n: Fr(1) if n==0 else binom(c,n-1)*Fr(c-n+1,n)
    lo=min(min(t[:3]) for t in terms)
    for e in range(lo,1-h):              # coefficient of P^e: g_e(xi)=O(xi^{2(1-h-e)}), R=Q(1+xi); coefficient of R^e: h_e(xi) likewise, Q=P(1+xi)
        for n in range(2*(1-h-e)):
            assert sum(x*binom(c,n)*((a==e)+(b==e)) for a,b,c,x in terms)==0 and sum(x*(binom(a,n)+binom(b,n)) for a,b,c,x in terms if c==e)==0,'(C2)'
    return h,-lo
def load(r): return r['s'],r['d'],[(a,b,c,Fr(x)) for a,b,c,x in r['terms']]
def kernel(s,d,terms,l0=80):
    h,K=forms(s,terms); assert h<=K and 2*K<d and s<d
    for l in range(l0): assert positive(divT(poly_l(s,d,terms,K,l))),(s,l)
    p=poly_u(s,d,terms,K,l0); assert nonneg(p,1); 
    # the two polynomials agree (l=l0+3), and Lambda is the right variable: value at l and at 2-d-l coincide
    assert p.compose(MC.constant(3),TT,ctx=MC)==sum((TT**i*c for i,c in enumerate(poly_l(s,d,terms,K,l0+3).coeffs())),MZERO) and poly_l(s,d,terms,K,5)==poly_l(s,d,terms,K,2-d-5)
    return h,K
def partK():
    exp={15:(95,11),17:(77,11),19:(86,12),21:(95,13),23:(106,14),25:(117,15),27:(127,16),31:(152,18)}; seen=[]
    for r in DATA['positive']:
        s,d,t=load(r); h,K=kernel(s,d,t); assert d==60 and (len(t),K)==exp[s]; seen.append(s); print(f'K ({s},{d}): {len(t)} terms, K={K}: (C1), (C2), (C3) OK  [{time.time()-T0:.0f}s]',flush=True)
    assert seen==sorted(exp)
    tex=open(os.path.join(HERE,'..','main.tex')).read(); pr=re.findall(r'\\langle(-?\d+),(-?\d+);(-?\d+)\\rangle\\colon(?:\{-\})?(-?)(\d+)/(\d+)',tex); neg=re.findall(r'\\langle(-?\d+),(-?\d+);(-?\d+)\\rangle\\colon(\{-\})?(\d+)/(\d+)',tex)
    T=sorted((int(a),int(b),int(c),Fr(int(n),int(m))*(-1 if sg else 1)) for a,b,c,sg,n,m in neg); s,d,t=load(DATA['example']); assert T==sorted(t) and len(T)==26 and (s,d)==(15,56),(len(T),len(t))
    h,K=kernel(s,d,T); assert K==8; print(f'K printed example (15,56), read from main.tex: 26 terms, K=8, equal to the file; (C1), (C2), (C3) OK  [{time.time()-T0:.0f}s]',flush=True)
# ---------------------------------------------------------------- Proposition 4.4
def partF():
    s,d,t=load(DATA['positive'][0]); h,K=forms(s,t); assert (s,K)==(15,11); hi=max(max(a,b) for a,b,c,x in t)
    def N1(x): L=tower(-K,hi,lambda r:[(fmpq_poly([q_(x+r)]),ONE)],PT,ONE,ZERO); return divT(real_sum(t,L,lambda c:Fr(1),PT,ZERO))
    def Dn(x):
        p=ONE
        for r in range(1,K+1): p*=fmpq_poly([q_((x-r)**2),1])
        return p
    xi=lambda n:Fr(n+15,2); lcm=lambda p,q: p*(q//p.gcd(q))
    for n in range(13):
        ks=[k for k in range(40) if xi(n)+k<=20]; L=ONE
        for k in ks: L=lcm(L,Dn(xi(n)+k))
        num=ZERO; w=Fr(1)
        for k in ks: num+=N1(xi(n)+k)*(L//Dn(xi(n)+k))*q_(w); assert L%Dn(xi(n)+k)==ZERO; w*=Fr(2*k+1,2*k+2)
        assert positive(num),n; m0=next(i for i in range(9) if L[i]!=0); assert m0==(1 if n in range(1,12,2) else 0) or n in (9,11)
        if n==1: print(f'F (i) n=1: the denominator contains the factor T exactly {m0} time(s)')
    print(f'F (i) n=0,...,12: numerator over the least common multiple positive on [0,oo)  [{time.time()-T0:.0f}s]',flush=True)
    assert all(positive(N1(xi(n))) for n in range(13,322)); print(f'F (ii) n=13,...,321: N_1(xi_n,T)>0 on [0,oo)  [{time.time()-T0:.0f}s]',flush=True)
    assert xi(321)==168; L=tower(-K,hi,lambda r:[(U+q_(Fr(168+r)),MONE)],TT,MONE,MZERO); p=real_sum(t,L,lambda c:Fr(1),TT,MZERO)
    chk=N1(Fr(171)); assert p.compose(MC.constant(3),TT,ctx=MC)==sum((TT**(i+1)*c for i,c in enumerate(chk.coeffs())),MZERO)
    f=(9*U+1440+TT)*(3*U*U+960*U+76800+10*TT); assert nonneg(f**40*p,1) and not nonneg(p,1); print(f'F (ii) xi=168+X: all coefficients of [...]^40 N_1 are >=0, constant term >0 (degree of N_1: {p.total_degree()-1})  [{time.time()-T0:.0f}s]',flush=True)
    neg={}
    for n in range(13):
        q=N1(xi(n)); pts=[Fr(i,4) for i in range(0,400)]; v=[(q(q_(x)),x) for x in pts]; m=min(v); neg[n]=(str(m[1]) if m[0]<0 else None)
        assert (m[0]<0)==(3<=n<=12) and (n>2 or positive(q))
    assert N1(xi(3))[0]<0; print('F remark: N_1(xi_n,T)<0 for some T>=0 exactly for n=3,...,12 among n<=12 (T with the smallest value on a grid):',neg,'; N_1(xi_3,0) =',N1(xi(3))[0]); print(f'  also n=322,...,1500 directly: {all(positive(N1(xi(n))) for n in range(322,1501,7))}  [{time.time()-T0:.0f}s]',flush=True)
# ---------------------------------------------------------------- Proposition 5.5
def partD():
    tex=open(os.path.join(HERE,'..','main.tex')).read(); i=tex.index('label{prop:dual}'); part=tex[i:i+4000]
    pr=[(int(a),int(b),int(c),int(w.replace('{-}','-'))) for a,b,c,w in re.findall(r'(\d+)\.(\d+)\.(\d+)\\colon((?:\{-\})?\d+)',part)]; assert sorted(pr)==sorted(tuple(t) for r in DATA['dual'] for t in r['terms'])
    for r in DATA['dual']:
        s,d,l0=r['s'],r['d'],r['l0']; de=d-s; K=(de-1)//2; assert (s,d,l0) in ((31,91,160),(61,97,280)) and sum(t[3] for t in r['terms'])==0
        def mono(a): 
            import itertools
            return [(-p[0],-p[1],-p[2],Fr(1)) for p in sorted(set(itertools.permutations(a)))]          # S_a = sum of P^aQ^bR^c over the distinct permutations; as a sum over ordered (a,b)
        T=[]
        for a1,a2,a3,w in r['terms']:
            assert K>=a1>=a2>=a3>=1 and a1+a2+a3==de; m=mono((a1,a2,a3)); v=poly_l(de,d,m,K,1)[0]; assert v>0; T+=[(a,b,c,x*w/Fr(int(v.p),int(v.q))) for a,b,c,x in m]
        for l in range(l0):
            p=poly_l(de,d,T,K,l)
            if l==1: p=divT(p)
            assert positive(p),(s,d,l)
        assert nonneg(poly_u(de,d,T,K,l0),0); print(f"D ({s},{d}): {len(r['terms'])} numbers, equal to the printed ones; strict dual certificate OK (l<{l0} one by one, l>={l0} by signs)  [{time.time()-T0:.0f}s]",flush=True)
if __name__=='__main__':
    A=sys.argv[1:] or ['K','F','D']
    if 'K' in A: partK()
    if 'F' in A: partF()
    if 'D' in A: partD()
    print('ALL CHECKS PASSED')
