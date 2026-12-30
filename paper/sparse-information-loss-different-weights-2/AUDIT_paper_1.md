Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (no fatal and no major issue; paper: 1 minor, 1 cosmetic; sheet: 1 cosmetic; all with exact text). All theorems, corollaries and lemmas are correct as printed. The proofs of Theorems 1(a), 3(a), 3(c) and the smaller powers of the logarithm, which only the integrator had read, were derived again completely: VALID.
Paper: `paper/sparse-information-loss-different-weights-2/main.tex`, md5 15a739288a4e776ce3d2450f600cd154, version 0.1, 15 pages. Sheet: `problems/N028-*/problem.tex`, md5 64e7b3faef28b0fd3215bbbac30d60ba (changes of 30 December 2026).
Paper audit 1 of N028 (different weights, II), 30 December 2026, begun 11:04 PT; finished 11:22 PT. The report of the other auditor was not opened.

# "Multilinear sparse operators and multilinear Riesz transforms with different weights, II: all components": paper audit 1

## Statements

| Statement | Verdict | Remark |
|---|---|---|
| Section 2: quotations from Part I | VALID | every item compared with the source |
| Lemma 3.1 (classes V_z) | VALID | derived; random test |
| Lemma 3.2 (square function of a part of a spread family) | VALID | derived; random test |
| Lemma 3.3 (thin parts, T < 1/2) | VALID | derived; random test of part (a) |
| Lemma 3.4, Proposition 3.5, **Theorem 1(a)** (first power of the logarithm) | VALID | derived |
| Proposition 4.1 (examples) | VALID | derived, all parts (a)-(g), (i), (iii) |
| **Theorem 1(b)** (log^(-3/2)), **Theorem 3(b)** | VALID | derived |
| Lemma 5.1 (pruning) | VALID | derived |
| Lemma 5.2 (core of a family) | VALID | derived; random test of (5.2) |
| Proposition 5.3, Lemmas 5.4, 5.5, **Theorem 3(a)** (second power of the logarithm) | VALID | derived; exponents in exact arithmetic |
| **Theorem 3(c)** (n = 1, m = 2) | VALID | relative to [I, Section 6.4] (computer-assisted there); issue 1 |
| **Corollary 2** | VALID | derived; 60 000 exponent vectors |
| **Corollary 4**, example table | VALID | derived; recomputed; issue 1 |
| Introduction, abstract, credits | VALID | issue 2 |
| Section 7 (not treated) | VALID | |
| Sheet: Theorem 13(d), (e), "Not decided", open list, ideas, checks, label paragraph | VALID | S1 (page 1) |
| Sheet: Theorem 11(d), flat weights | VALID | agrees with the source; source read, see the log |

## Issues

### Paper (line numbers of main.tex)

**1 (minor). Theorem 3(c), line 132; Corollary 4(c), line 141; Remark 5.6, line 627.** The statement for n = 1, m = 2, p_min > 2 rests on three inequalities that were verified by a computation ([I, Lemma 6.3, Appendix A]). A reader learns this only in Remark 5.6, and there the last sentence is not exact, because Corollary 4(c) for n = 1 depends on the computation, too. Line 132, read
```latex
\item[(c)] \textup{(Computer-assisted, see Remark~\ref{r:comp}.)} Let $n=1$, $m=2$ and $\pmin>2$. Then
```
Line 141, last sentence, read
```latex
If $n=1$, then $\beta_2=1+\frac1{1+\pmin}$ \textup{(computer-assisted)}.
```
Line 627, read
```latex
So Theorem~\ref{t:norm}(c) and the value of $\beta_2$ for $n=1$ in Corollary~\ref{c:norm}(c) are computer-assisted. All other results of the present paper do not depend on a computation.
```

**2 (cosmetic). Line 119.** [I, Theorem 3] is only the upper bound; that the exponent is exact is [I, Corollary 4(b)]. Read `\I{Theorem~3 and Corollary~4(b)}` for `\I{Theorem~3}` in "the exact exponent".

### Sheet (problem.tex, md5 64e7b3faef28b0fd3215bbbac30d60ba)

**S1 (cosmetic). Page 1, sentence after the table.** For p_min > 2, m = 2, n = 1 the exact exponent is in Theorem 13(c); the new text names only (d). Read
```latex
For $p_{\min}>2$ see Theorem~\ref{t:diff}(c), (d); the exponent is known there for $m=2$, $n=1$ and for all $m\ge5$.
```

### Optional improvements

**O1.** Section 1.3, after Corollary 4: for p < 2 different weights can lose more than equal weights also in the power of the norm. Example p_1 = ... = p_m = p' = m+1, m = 5: here min kappa_k = 8 and beta_2 = 9/8, while for one weight and n = 1 the power is 1 + max(1/(m-1+p'), 1/(2m)) = 1 + 1/10 (paper multilinear-llogl, Theorem on one weight and p < 2; sheet, Theorem 11(d)). One sentence would complete the comparison with one weight.
**O2.** Section 7, item 1: for "can be replaced by 2/max_{i<=m} p_i" say in a few words why: for I = {M} [I, (6.14)] gives the exponent 2m-1+2/p_M, which is larger than 2m-2+2/max_{i<=m} p_i.
**O3.** Section 2.4, (beta): recall that |H_R| >= c|R|; this is where the first part of (2.9) comes from.

## Sections (log)

### 11:11 PT. First complete reading (every step derived by hand; Part I = `paper/sparse-information-loss-different-weights`, opened)

* **Section 2** compared with Part I, item by item: (2.2), (2.3) = [I, (2.3), (2.5)]; (2.4) from [I, Lemma 2.4]; split cubes and the reduction [I, Lemma 5.1], eta from [I, (5.1)]; Lemma 2.1 from [I, Lemma 2.1] with u_R = b_R sigma_k 1_U, v_R = b_R' sigma_k' 1_U' (the sign may depend on R); (2.5) = [I, Lemma 2.2(iii)]; (2.6) = [I, (3.2)]; (2.7) = [I, (2.9)]; (2.8) = [I, Lemma 3.4]; the three cases, (2.9)-(2.11) = [I, Section 5.3]. All statements agree; the number of integers g in [I, case (gamma)] is at most B, so the union is k-spread with the constant B. All theorem, lemma and equation numbers of Part I are right (checked in the PDF).
* **Lemma 3.1:** correct. F in V_z, F strictly inside F_0, both in F_l: the chains of stopping cubes coincide until F_0, so F lies in a child of F_0. u + (1-u)/sqrt2 <= (2+sqrt2)/4 for u <= 1/2.
* **Lemma 3.2:** correct (pi_i(R) strictly inside R_0; n_z <= 1 + number of F; exponents in the Hoelder and Schur steps recomputed).
* **Lemma 3.3:** correct. U_j decreasing, D sigma_l(U_D) <= t^(-1) sigma_l(R), E'_R disjoint for equal pi_l and d congruent mod D; sum over r with exponents p_k (k in I) and 1/T; (CB)^(sum over I without i) <= CB; D <= 3/t.
* **Lemma 3.4, Proposition 3.5, Theorem 1(a):** correct. e(I) >= eps_s for |I| >= 2 (also s = 1), e(I) >= 2m-2+2/p_i for |I| = 1.
* **Proposition 4.1:** all parts (a)-(g), (i), (iii) derived again: exponents b, b', e_l, (4.1)-(4.6); smallest node; annuli in (b); additional factor lambda^c' in (c) from the unused half of the exponent n(e_l+beta_l); parity of the number of factors Delta_l in (d); max(0, T-1/2) and chi; T_0 - beta_(l_0) = T-1 in (e); one step of k(nu) in L-1 nodes in (f); chi <= J^T in (g). Correct.
* **Deduction of Theorems 1(b), 3(b):** correct (T + (k-T)/eps_k < 3/2).
* **Lemma 5.1, Lemma 5.2, Proposition 5.3, Lemmas 5.4, 5.5, Theorem 3(a):** correct. (G+1) Xi_G <= Y Xi(R_0); sum over g >= 4G equals G/8 <= 3Y/8; left side a Sigma^T; Carleson embedding with constant CB; crossing point a^(1/e) = (BN)^(1/(e+2T-1)).
* **Theorem 3(c):** correct relative to [I, Section 6.4, (a)-(c)]; e' + 2T - 1 = 4.
* **Corollaries 2 and 4, table:** all equivalences for m = 2, 3, 4, m >= 5 and all entries of the table recomputed by hand: correct.

### 11:18 PT. Programs and quotations

* Exponents in exact arithmetic (own program): 60 000 random exponent vectors, m = 2,...,8, all index sets: e(I) >= fe, kappa(I) >= fn, (1.4), the equivalences of Corollary 2 for m = 2, 3, 4 and m >= 5, Corollary 4, the consistency of (i)-(iii) in Proposition 4.1 with [I, Lemma 2.4], (2.11) and Theorems 1(a), 3(a): no violation. The table in Section 1.3 is reproduced exactly.
* Combinatorial steps on 500 random dyadic trees (depth 10): decay in Lemma 3.1 (largest factor 0.37, bound 0.854), Lemma 3.2 (largest quotient of the two sides 1.15 for exponents 3, 4, 8), pi_i(R) strictly inside R_0, disjoint sets E'_R of at least half measure in Lemma 3.3(a), decay (5.2): no violation.
* Quoted results opened in the repository: Part I (all quoted items), [MSR, Theorem 2] (p >= 2: power 1 + 1/(m+1), both directions: correct).

### 11:19 PT. Sources and sheet, first pass

* arXiv:1508.05639 (Lerner, Nazarov) opened: question in Section 14, Theorems 13.2 and 17.1, Lemma 6.6 (a Lambda-Carleson family is a union of t families with the constant 1 + (Lambda-1)/t): used correctly. arXiv:1910.07245, Lemma 2.4 (new credit on the sheet): correct. The question is not quoted verbatim in this paper (it is in Part I); this is enough for a second part.
* Sheet: the diff of commit 5076e0d02 was read line by line. Theorem 13(d), (e) agree with Theorems 1, 3 and Corollaries 2, 4 of the paper, with the right powers of the logarithm and with "computer-assisted" in (e). The equivalences for m = 3, 4, 2 are correct. "Not decided", the open list and the paragraph on the label agree with the theorems. Theorem 11(d), flat weights: agrees with Theorem 8 of `constructor_A5.md` (same exponents, definition of flat, eta_0(n,m)).

### 11:22 PT. Flat weights (sheet, Theorem 11(d)), last checks

* The statement is in no paper, so I read its source (`constructor_A5.md`, and in `constructor_A4.md` the parts that are used: Lemmas 1, 3, Section 3, Proposition 7, Sections 6, 7). The identities (2.2)-(2.5) were confirmed with an own symbolic program (random polynomials U, a general polynomial Phi, n = 2, 3), and Lemma 1(c) at 200 000 random points for n = 1,...,4 and m = 2,...,6. Proposition 4 (absorption outside of B, bound P^q/t on B), Lemma 5 (cancellation, order of the choices L, delta_1, eta_0) and Theorem 8 were followed step by step: no gap found. The sheet states exactly Theorem 8(b).
* PDF of the paper: 15 pages, no undefined references, author field and acknowledgments correct, no e-mail address. PDF of the sheet: 27 pages, no undefined references.
* The replacement texts 1 and 2 were put into a copy of main.tex and compiled: 15 pages, no undefined references, no overfull boxes.
* Not opened: Burkholder, Grafakos-Torres, Lerner et al. 2009 (classical facts, used as in Part I). The other auditor's report was not opened.

## Appendix: the programs (the task names no folder, so they are printed here)

Python 3 with numpy and sympy. `exact.py`: exponents in exact arithmetic (about 4 minutes). `dyadic.py 500`: combinatorial steps on random dyadic trees (about 2 minutes). `flat_check.py`: algebra of the flat-weight statement (15 seconds).

### exact.py
```python
# Curated by Paata Ivanisvili
# Paper audit 1 of N028 (different weights, II): exponents in exact arithmetic.
from fractions import Fraction as F
from itertools import combinations
import random
random.seed(28)
def rnd(m,mode):
    M=m+1
    while True:
        if mode==0: a=[random.randint(1,60) for _ in range(M)]
        elif mode==1: a=[random.randint(20,24) for _ in range(M)]
        else: a=[random.choice([1,2,3,40,60,90]) for _ in range(M)]
        s=sum(a); x=[F(v,s) for v in a]           # x_l = 1/p_l
        return x
half=F(1,2); cnt=0; stats={2:[0,0],3:[0,0],4:[0,0]}
for it in range(60000):
    m=random.randint(2,8); x=sorted(rnd(m,it%3),reverse=True); M=m+1        # x[0]=1/q_1 largest
    S=[sum(x[:k]) for k in range(M+1)]
    eps=[None]+[m+1-k+(k-S[k])/min(S[k],half) for k in range(1,m+1)]; kap=[None]+[m-k+k*max(F(2),1/S[k]) for k in range(1,m+1)]
    for k in range(1,m+1):
        if S[k]<=half: assert eps[k]==kap[k]==m-k+k/S[k]
        if S[k]>=half: assert eps[k]==m+1+k-2*S[k] and kap[k]==m+k
        assert S[k]>=F(k,m+1)
    fe=min(eps[1:m]+[2*m-2+2*x[-1]]); fn=min(kap[1:m]+[2*m-1]); lo=min(eps[1:])
    for s in range(1,m+1):
        for C in combinations(range(M),s):
            T=sum(x[l] for l in C); th=min(T,half); nI=M-s
            e=nI+(s-T)/th if nI>=2 else (m-T)/th
            assert e>=fe
            kI=e if T<=half else e+2*T-1
            assert kI>=(kap[s] if nI>=2 else 2*m-1) and kI>=fn
            if nI>=2: assert e>=eps[s]
    q1=1/x[0]; ql=1/x[-1]; eq=(lo==fe)
    if m>=5: assert eq
    if m==4: assert eq==(q1<=3+2/ql or S[2]>=1/(2+1/ql))
    if m==3: assert eq==(q1<=2+2/ql)
    if m==2: assert not eq
    if m in stats: stats[m][eq]+=1
    if q1<=2: assert min(eps[1:])==eps[1]==m+2-2/q1 and fn==m+1==kap[1]
    if m>=3: assert fn==min(kap[1:m])==min(kap[1:])
    if m==2 and q1>2: assert fn==3 and min(kap[1:])==1+q1<=4
    if m==3: assert fn==(2+max(F(2),q1) if q1<=3 else 5)
    # necessary conditions for the examples: K <= C N^((m+1)/m), K <= C N, and Theorem 3(a) applied to (ii),(iii)
    for k in range(1,m+1):
        T=S[k]; th=min(T,half); eK=k-T+th*(M-k); eN=k+th*(m-k); eA=k+th*(M-k)
        assert eK<=eN*F(m+1,m) and eK<=eN and eA==eN*(1+1/kap[k]) and eA-eN==eK/eps[k]
        assert eA<=eN*(1+1/fn) and eA-eN<=eK/fe
    cnt+=1
print("exponents: %d random exponent vectors, m = 2..8, all index sets: OK"%cnt)
print("(different, equal) bounds in Corollary 2:",stats)
for m in (3,4,5,6,7):
    S=[F(k,m+1) for k in range(m+1)]; p=F(m+1,m)
    eps=[m+1-k+(k-S[k])/min(S[k],half) for k in range(1,m+1)]; kap=[m-k+k*max(F(2),1/S[k]) for k in range(1,m+1)]
    fe=min(eps[:m-1]+[2*m-2+F(2,m+1)])
    print("m=%d: min eps %s at %s, gamma_2 in [%s, %s]; min kappa %s at %s, beta_2 = %s"%(m,min(eps),[k+1 for k in range(m) if eps[k]==min(eps)],1/(p*min(eps)),1/(p*fe),min(kap),[k+1 for k in range(m) if kap[k]==min(kap)],1+1/min(kap[:m-1])))
```

### dyadic.py
```python
# Curated by Paata Ivanisvili
# Paper audit 1 of N028 (different weights, II): the combinatorial steps of Lemmas 3.1, 3.2, 3.3(a), 5.1 and of (5.2) on random dyadic trees.
import numpy as np, math, sys
rng=np.random.default_rng(5)
D=10; NL=2**D
def cascade(sp):
    x=np.zeros(NL)
    for k in range(D): x+=np.repeat(rng.normal(size=2**(k+1))*sp,NL//2**(k+1))
    return np.exp(x)
class Tree:
    def __init__(s,sig,g,keep):
        s.sig=sig; s.g=g; s.L=[sig.reshape(2**k,-1).sum(1) for k in range(D+1)]; s.LG=[(sig*g).reshape(2**k,-1).sum(1) for k in range(D+1)]
        s.S=[(k,j) for k in range(D+1) for j in range(2**k) if k==0 or rng.random()<keep]; s.set=set(s.S)
        s.av={R:s.gm(R)/s.m(R) for R in s.S}
        s.F={}; s.pi={}
        for R in s.S:             # increasing depth: parents first
            k,j=R; F=None
            for i in range(k-1,-1,-1):
                if (i,j>>(k-i)) in s.F: F=(i,j>>(k-i)); break
            # R is a stopping cube iff it is a maximal violating cube below F (no violating cube between, because F is the smallest stopping cube)
            if F is None or s.av[R]>2*s.av[F] or s.av[R]<.5*s.av[F]: s.F[R]=F; s.pi[R]=R
            else: s.pi[R]=F
    def rg(s,R): k,j=R; w=NL>>k; return j*w,(j+1)*w
    def m(s,R): return s.L[R[0]][R[1]]
    def gm(s,R): return s.LG[R[0]][R[1]]
def inside(R,Q): return R[0]>=Q[0] and (R[1]>>(R[0]-Q[0]))==Q[1]
th0=(2+math.sqrt(2))/4; w31=0; w32=0; w33=0; w33n=0; wdec=0; wpr=0
for it in range(int(sys.argv[1])):
    sig=cascade(rng.choice([.1,.5,1,1.5])); g=cascade(rng.choice([.3,.8,1.5]))*(rng.random(NL)<rng.choice([1,.5,.2]))+1e-9
    T=Tree(sig,g,rng.choice([1,.6,.3])); 
    # Lemma 3.1
    cls={}
    for F in T.F: cls.setdefault(math.floor(2*math.log2(T.av[F])),[]).append(F)
    for z,L in cls.items():
        n=np.zeros(NL,int)
        for F in L: a,b=T.rg(F); n[a:b]+=1
        p=[(sig*(n>j)).sum() for j in range(n.max())]
        for j in range(1,len(p)): assert p[j]<=th0**j*p[0]*(1+1e-9); w31=max(w31,(p[j]/p[0])**(1/j))
    # an i-spread family: for every F an antichain of {R: pi(R)=F}
    fam=[]; byF={}
    for R in T.S: byF.setdefault(T.pi[R],[]).append(R)
    for F,L in byF.items():
        L=list(L); rng.shuffle(L); ch=[]
        for R in L:
            if not any(inside(R,Q) or inside(Q,R) for Q in ch): ch.append(R)
        fam+=ch if rng.random()<.8 else ([F] if True else [])
    sp=set(fam)
    for q in (3.,4.,8.):
        for frac in (1,.3):
            X=[R for R in fam if rng.random()<frac]
            if not X: continue
            sq=np.zeros(NL)
            for R in X: a,b=T.rg(R); sq[a:b]+=T.av[T.pi[R]]**2
            l=(sig*sq**(q/2)).sum()**(1/q); r=sum(T.av[T.pi[R]]**q*T.m(R) for R in X)**(1/q); w32=max(w32,l/r)
    # pi_i(R) strictly inside R_0 for R strictly inside R_0 in the same class
    for R0 in fam[:60]:
        for R in fam:
            if R!=R0 and inside(R,R0): assert T.pi[R]!=R0 and inside(T.pi[R],R0) and T.pi[R]!=T.pi[R0]
    # Lemma 3.3 (a): a sigma-Carleson family with constant 1/t: disjoint H_R with sigma(H_R) >= t sigma(R)
    t=float(rng.choice([.5,.2,.1,.05])); free=np.ones(NL,bool); Rt=[]
    for R in sorted(T.S,key=lambda R:-R[0]):
        a,b=T.rg(R); need=t*T.m(R); got=0; idx=[]
        for i in rng.permutation(np.arange(a,b)[free[a:b]]):
            if got>=need: break
            idx.append(i); got+=sig[i]
        if got>=need: free[idx]=False; Rt.append(R)
    DD=math.ceil(2/t); s=set(Rt); d={}
    for R in Rt: d[R]=sum(1 for i in range(R[0]) if (i,R[1]>>(R[0]-i)) in s and T.pi[(i,R[1]>>(R[0]-i))]==T.pi[R])
    by={}
    for R in Rt: by.setdefault((T.pi[R],d[R]%DD),[]).append(R)
    for (F,r),L in by.items():
        used=np.zeros(NL,int)
        for R in L:
            a,b=T.rg(R); E=np.zeros(NL,bool); E[a:b]=True
            for Q in Rt:
                if T.pi[Q]==F and d[Q]==d[R]+DD and inside(Q,R): x,y=T.rg(Q); E[x:y]=False
            assert (sig*E).sum()>=.5*T.m(R)*(1-1e-9); used+=E
        assert used.max()<=1
    # (5.2): decay for Xi = sigma (one function), Y = Carleson constant of a random family
    X=[R for R in T.S if rng.random()<.5]
    if X:
        Y=max(sum(T.m(Q) for Q in X if inside(Q,R))/T.m(R) for R in X[:200]+X[-50:]); 
        if len(X)<=250:
            G=math.ceil(2*Y); R0=X[0]; gen={}
            for Q in X:
                if inside(Q,R0): k=sum(1 for P in X if P!=Q and inside(Q,P) and inside(P,R0)); gen[k]=gen.get(k,0)+T.m(Q)
            for k,v in gen.items(): assert v<=2.0**(-(k//G))*T.m(R0)*(1+1e-9)
print("Lemma 3.1: largest decay factor found %.4f (bound %.4f)"%(w31,th0))
print("Lemma 3.2: largest quotient of the two sides for q = 3, 4, 8: %.3f"%w32)
print("Lemma 3.3(a): sets E'_R disjoint, measure >= 1/2; pi_i(R) strictly inside R_0; (5.2): no violation in %s random trees"%sys.argv[1]+"")
```

### flat_check.py
```python
# Curated by Paata Ivanisvili
# Paper audit 1 of N028: independent check of the algebra behind the flat-weight statement on the sheet (constructor_A5.md, (2.2)-(2.5), Lemma 1(c)).
import sympy as sp, random, numpy as np
random.seed(3); rng=np.random.default_rng(3)
def test(n):
    X=sp.symbols('x1:%d'%(n+1)); t,e=sp.symbols('t e'); allv=list(X)+[t]
    mons=[sp.prod([v**random.randint(0,2) for v in allv]) for _ in range(7)]
    U=sum(random.randint(-3,3)*mo for mo in mons)+t*X[0]*X[1]+t**2*X[0]+X[0]**2*X[1]
    P=-sp.diff(U,t); V=[-sp.diff(U,x) for x in X]; Q=sp.diff(U,t,2)+sum(sp.diff(U,x,2) for x in X)
    D=[[sp.diff(V[i],X[j]) for j in range(n)] for i in range(n)]; gP=[sp.diff(P,x) for x in X]; dv=sum(D[i][i] for i in range(n)); Pt=sp.diff(P,t)
    a=sp.symbols('a0:%d'%(n+1)); Phi=a[0]**3+2*a[0]*a[1]**2+a[0]**2*a[1]*a[2]+a[1]**3-a[2]**2*a[0]+(a[0]*a[n])**2
    sub=dict(zip(a,[P]+V)); d1=[sp.diff(Phi,v) for v in a]; ev=lambda f: f.subs(sub,simultaneous=True)
    PP=ev(sp.diff(Phi,a[0],2)); PV=[ev(sp.diff(Phi,a[0],a[i+1])) for i in range(n)]; VV=[[ev(sp.diff(Phi,a[i+1],a[j+1])) for j in range(n)] for i in range(n)]
    p1=ev(d1[0]); v1=[ev(d1[i+1]) for i in range(n)]; s=t-e; R=range(n)
    Q0=PP*(sum(g*g for g in gP)-Pt*dv)+sum(VV[i][j]*(gP[i]*gP[j]-Pt*D[i][j]) for i in R for j in R)+sum(PV[i]*(sum(D[i][k]*gP[k] for k in R)-dv*gP[i]) for i in R)
    X0=sum(v1[i]*gP[i] for i in R)-p1*dv; XX=[Pt*v1[i]-p1*gP[i] for i in R]
    r1=sp.expand(p1*Q+s*Q0-(-sp.diff(ev(Phi),t)+sp.diff(s*X0,t)-sum(sp.diff(s*XX[i],X[i]) for i in R)))
    D2=[[sum(D[i][k]*D[k][j] for k in R) for j in R] for i in R]; nD=sum(D[i][j]**2 for i in R for j in R)
    N=[[dv*D[i][j]-D2[i][j] for j in R] for i in R]; L=[sum(D[i][k]*gP[k] for k in R)-dv*gP[i] for i in R]
    Qp=PP*(sum(g*g for g in gP)+nD)+sum(VV[i][j]*(gP[i]*gP[j]+D2[i][j]) for i in R for j in R)
    NN=sum((PP*int(i==j)+VV[i][j])*N[i][j] for i in R for j in R)+sum(PV[i]*L[i] for i in R)
    r2=sp.expand(Q0-(Qp+Q*(PP*dv+sum(VV[i][j]*D[i][j] for i in R for j in R))+NN))
    r3=[sp.expand(sp.diff(N[i][j],t)-sum(sp.diff(gP[k]*D[i][j]-D[i][k]*gP[j],X[k]) for k in R)-sp.diff(dv*gP[j]-sum(gP[k]*D[k][j] for k in R),X[i])) for i in R for j in R]
    r4=[sp.expand(sp.diff(L[i],t)-sum(sp.diff(-gP[k]*gP[i]+D[i][k]*Pt,X[k]) for k in R)-sp.diff(sum(g*g for g in gP)-dv*Pt,X[i])) for i in R]
    return r1==0,r2==0,all(r==0 for r in r3),all(r==0 for r in r4)
for n in (2,3): print("n=%d: (2.2), (2.3), (2.4), (2.5):"%n,test(n))
worst=9
for it in range(200000):
    n=rng.integers(1,5); q=1/rng.integers(2,7); th=rng.random()*np.pi/2; P=np.cos(th); r=np.sin(th)
    if P<1e-6 or r<1e-6: continue
    # F with |F|=1: Phi = |F|^q + Re(P+i r)^q
    z=complex(P,r)
    f1=q*(2-(2-q)*P*P); A=q*q; B1=f1; B2=q*(np.sin((1-q)*th)/np.sin(th)-(1-q)*np.cos((2-q)*th)); B=B1+B2
    # B from second derivatives: Phi_PP + Phi_r/r, numerically
    F=lambda P,r:(P*P+r*r)**(q/2)+(complex(P,r)**q).real
    if it<200:
        h=1e-4; pp=(F(P+h,r)-2*F(P,r)+F(P-h,r))/h**2; rr=(F(P,r+h)-2*F(P,r)+F(P,r-h))/h**2; fr=(F(P,r+h)-F(P,r-h))/(2*h)
        if P>.05 and r>.05: assert abs(pp+rr-A)<1e-3 and abs(pp+fr/r-B)<1e-3
    assert B2>=-1e-12 and B>=q*q-1e-12
    worst=min(worst,B/(q*q))
print("Lemma 1(c): A = q^2, B >= q^2 on |F| = 1; smallest B/q^2 = %.4f"%worst)
```
