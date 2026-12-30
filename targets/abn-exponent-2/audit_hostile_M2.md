Curated by Paata Ivanisvili

# N131, Theorem M2 (two intervals of equal length against an arbitrary set): hostile audit

**Verdict: VALID. No gap and no false step.** The proof is complete as written; I ask only for the short additions I1–I6. Target: `targets/abn-exponent-2/A/section_M2.md`, md5 00b30f2933945e3f46ddb73dc8a9a5e8 (unchanged during the audit). Audit: 29 December 2026, 20:46–21:17 PT. I read the constructor's log, but no other report on M2.

| Step | Verdict | Remark |
|---|---|---|
| Lemma 1 (Boole map m for Σ) | correct | signs at r_j and l_{j+1}, number of zeros, sign of the residues, m′ ≥ 1, \|Im m\| ≥ \|Im ξ\| recomputed; I4 |
| Lemma 2 (prolate function ψ) | correct | commuting kernel, λ = βν²/c ∈ (0,1), M ∈ (0,c²), ψ′ < 0 on (0,c), ψ(±c) ≠ 0 recomputed |
| (3.1), (3.2), Lemma 3 (b ≠ 0, Re b_t) | correct | Plemelj sign for the lower half-plane checked; numerical error 1e−15 |
| Lemma 4 (Φ analytic, Φ − 1_I = −Dθ) | correct | the growth of b^♯ is exactly compensated by b_t |
| Prop. 5 off I | correct | even D > 0, since e(cy′) is not constant on I |
| Prop. 5 on I (Steps 1 and 2) | correct | (3.4)–(3.7), both Wronskians, W < 0, Cauchy–Schwarz recomputed; numerical error of (3.4) 2e−15 |
| Prop. 6, identity (4.1) | correct | two half-sentences are missing: I1, I2; the numerical test converges to equality |
| Section 5 (all Σ of finite measure) | correct | covers unbounded Σ and infinitely many components; I3 |
| "Exponent π with the sharp constant" | correct | in the sense of I5 |
| New? | yes for x_1 < x_2 | the case x_1 = x_2 (S an interval) is known; the proof is new also there: I6 |

There is no "packing" of the pieces of Σ and no separate certificate in this text: the map m treats all pieces of Σ at once, and the certificate is the inequality D ≥ 0 (Proposition 5).

## 1. Issues, all minor, with exact additions

**I1 (Section 4, first sentence).** The bound for log⁺|m∓β|^{-1} needs a reason, since m′ ≥ 1 is a statement on ℝ only. Add: "Indeed m−β = 2βB/(A−B) and m+β = 2βA/(A−B); their only zeros in ℂ are the simple zeros r_j and l_j, and they tend to ∞ at ∞ and at the poles μ_k. So |m(ξ)∓β| ≥ κ′ min(1, min_p|ξ−p|) for all ξ ∈ ℂ, with some κ′ > 0."

**I2 (Section 4, before (4.2)).** Add: "On ℝ, |D(m)| + |Φ(m)| ≤ K(1+Σ_p log⁺|ξ−p|^{-1}), and f_1^, f_2^ ∈ L² ∩ L^∞; so all integrals below converge absolutely."

**I3 (Section 5).** Add: (a) "S_1 ∩ S_2 has measure zero, so ‖f‖² = ‖f_1‖² + ‖f_2‖²"; (b) for the choice of Σ_n: "take finite unions U_n of bounded intervals with |U_nΔΣ| → 0, and remove from U_n, or add to it, a set of measure ||U_n|−|Σ|| that is a finite union of intervals"; (c) "C(S,Σ) = 1/(1−‖P_ΣP_S‖) increases with the norm".

**I4 (Lemma 1).** Add: "For N = 1 there are no poles and m(ξ) = ξ + d."

**I5 (meaning of "sharp").** The comparison interval has length 2c, not |S|; for S_i smaller than the intervals of length c the bound is not sharp in |S|. For S = two full intervals the constant is the best one that holds for all distances; it is attained only at distance 0 (Section 3 below). For intervals that are far apart the sheet has a smaller exponent, about πb|Σ| = (π/2)|S||Σ| (b = length of one interval).

**I6 (credit).** Add after the theorem: "For x_1 = x_2 the set S lies in one interval of length 2c, and the statement is Theorem 1.1 of Abreu and Speckbacher (arXiv:2607.19192); the proof given here is different. For x_1 < x_2 the statement is new as far as we know."

## 2. Limit and end point cases

- *Touching intervals, x_1 = x_2:* allowed; only x_2 − x_1 ≥ 0 is used (H = e(−(x_2−x_1)ξ)·(bounded H¹ function)). For x_1 > x_2 this step fails, as it should.
- *Distance → 0 or → ∞:* D and θ depend only on c and β, so nothing degenerates; no constant depends on the distance.
- *Σ unbounded or with infinitely many components:* covered by the Hilbert–Schmidt approximation in Section 5, or directly by Section 3 below.
- *S_1 or S_2 empty or not an interval:* covered; |J| stays 2c.
- *Points m = ±β and poles of m:* D has logarithmic singularities at ±β; near a pole θ(m) oscillates, but all functions stay bounded. A finite set, harmless for H¹.
- *Equality of measures:* |{|m| ≤ β}| = |Σ| = 2β holds by construction (leading coefficient of A−B).

## 3. Supplement (my own, not needed for M2; nobody else has checked it)

**(a) (4.1) holds directly for every measurable Σ, 0 < |Σ| = 2β < ∞.** For Im ξ < 0 put h(ξ) = ∫_Σdt/(ξ−t), m = β coth(h/2). (For finite unions e^h = A/B, so this is the map of Lemma 1.) Here Im h = |Im ξ|∫_Σdt/|ξ−t|² ∈ (0,π), so Im m < 0. The boundary values of Im h are π1_Σ a.e.; so m is real a.e. on ℝ, |m| < β a.e. on Σ, |m| > β a.e. off Σ. As h(−iη) ~ 2β/(−iη), m(−iη)/(−iη) → 1 for η → ∞. Hence m(ξ) = ξ + d − ∫(1/(ξ−t) + t/(1+t²))dρ(t) with a singular measure ρ ≥ 0, and |Im m| ≥ |Im ξ|. For w in the upper half-plane Im 1/(m−w) is positive, bounded, and has total boundary mass π; so ∫_ℝ(1/π)Im w/|m(x)−w|²dx = 1 for all w, that is, m preserves Lebesgue measure on ℝ (Boole; Letac 1977).
In Prop. 6 replace m by m − iε in b_t/b and in Φ. For ε > 0 e(cξ)(b_t/b)(m−iε) and Φ(m−iε) are bounded and analytic in ℂ_−; multiplied by a function H ∈ H¹ they stay in H¹, so their integrals vanish. For ε → 0 the integrands are dominated by K(1 + log⁺|m−β|^{-1} + log⁺|m+β|^{-1})|H|, which is integrable, because H is bounded and ∫_ℝlog⁺|m(x)∓β|^{-1}dx = ∫_ℝlog⁺|y∓β|^{-1}dy = 2. This gives (4.2), (4.3), (4.1) without approximation of Σ.

**(b) Equality.** *‖P_ΣP_S‖ = ‖P_IP_J‖ (|I| = |Σ|, |J| = 2c) holds only if S and Σ are intervals up to null sets, |S| = 2c.* So M2 is strict for two intervals of equal length at a positive distance.
*Proof.* P_ΣP_S is compact, so there is an extremal f = f_1+f_2 ≠ 0. D > 0 a.e. and (4.1) give f_1^ = θ(m)f_2^ a.e. on ℝ. So |f_1^| = |f_2^|, and R = f_1^/f_2^ is meromorphic in ℂ with |R| = 1 on ℝ. The functions f_1^·b(m) and f_2^·b^♯(m) are of bounded type in ℂ_− (|b^♯(m)| ≤ Ke^{2πc|Im m|}, and |Im m| is harmonic) and have the same boundary values; so R = b^♯(m)/b(m) in ℂ_−. If ρ ≠ 0, there is x_0 ∈ ℝ with |Im m(x_0−iη)| → ∞ (η → 0), since ρ is singular. But |b^♯(z)/b(z)| ~ (ψ(c)/ψ(0))e^{2πc|Im z|} → ∞ for Im z → −∞, against |R(x_0)| = 1. So ρ = 0, m = ξ + d, and Σ is an interval.
Now f_1^(ξ)b(ξ+d) = f_2^(ξ)b^♯(ξ+d); these are the transforms of f_1∗g_+ and f_2∗g_−, where the convex hulls of supp g_± are [0,c] and [−c,0]. Let [a_i,b_i] be the convex hull of supp f_i. By Titchmarsh's theorem a_2 = a_1+c, b_2 = b_1+c. With b_1 ≤ x_1, a_2 ≥ x_2 we get c′ := b_1−a_1 = b_2−a_2 ≤ c−(x_2−x_1). Let λ_0(t) = ‖P_IP_J‖² for |I||J| = t; it is strictly increasing. If c′ < c, M2 with c′ in place of c gives λ‖f‖² ≤ λ_0(2c′|Σ|)‖f‖² < λ‖f‖², a contradiction. So x_1 = x_2, and f is the top eigenfunction of the interval [x_1−c,x_1+c]; it has no zeros inside, so S is this interval. ∎
(For S an interval the assertion on Σ is stated in arXiv:2610.01299, (3), where the proof is only indicated.)

## 4. Numerical tests (own programs, floating point; evidence, not proof)

c = 0.5, T = |J||I| = |Σ|, λ_0(T) = ‖P_IP_J‖², λ = ‖P_ΣP_S‖².
**Norms.** For each T and each gap x_2−x_1: 30 random Σ (2–8 intervals), 6 of them improved by replacing Σ by superlevel sets of |f^|². Largest λ − λ_0:

| T | λ_0 | gap 0 | 0.02 | 0.1 | 0.3 | 0.7 | 1.5 | 4 |
|---|---|---|---|---|---|---|---|---|
| 0.3 | 0.292763 | 0 | −4.4e−4 | −2.3e−3 | −8.2e−3 | −2.4e−2 | −2.8e−2 | −3.0e−2 |
| 0.8 | 0.679734 | 0 | −6.5e−3 | −3.4e−2 | −1.1e−1 | −1.0e−1 | −1.2e−1 | −1.2e−1 |
| 1.5 | 0.930417 | 0 | −2.3e−2 | −1.2e−1 | −1.0e−1 | −1.2e−1 | −1.3e−1 | −1.3e−1 |
| 2.5 | 0.995302 | 0 | −4.0e−2 | −3.3e−2 | −5.0e−2 | −5.2e−2 | −5.6e−2 | −5.8e−2 |

420 further pairs (gaps 0 to 3; Σ = interval with narrow holes, one block plus far small pieces, random; also S_i with holes): no violation, largest value −1.2e−4. For Σ an interval and small gap g: λ_0 − λ ≈ 0.092g, 1.17g, 2.31g for T = 0.5, 1.5, 3, in agreement with Section 3(b).
**Identity (4.1)**, random complex f_1, f_2; integral over |m| < Y extrapolated from Y and 2Y; error divided by ‖f‖², for Y = 20 → 40: (T,gap,N) = (0.5,0,1): 2.8e−4 → 2.9e−5; (0.8,0,3): 6.4e−4 → 9.0e−5; (1.5,0.3,2): 7.9e−4 → 1.1e−4; (1.5,2,3): 1.3e−3 → 1.8e−4; (2.5,0.7,4): 5.1e−4 → 7.3e−5; (1.2,0.4,5): 1.6e−3 → 2.1e−4; (0.5,5,5): 4.0e−4 → 6.2e−5; (0.3,1,6): 2.7e−4 → 4.8e−5. (4.2) and (4.3) were also tested separately; for f_i vanishing at the end points the errors are 1e−6. (My first program showed an offset 3.6e−4 in one case; the cause was my quadrature: panels too wide for the peaks of D.)
**Proposition 5:** min_I D = 1−λ, attained at y = 0; min of λT/((1−λ)S) on I: 3.57, 1.80, 1.53 and min D off I: 0.0054, 0.152, 0.580 for |I||J| = 0.3, 1, 2.

## 5. Is it new?

- S an interval (x_1 = x_2): known, Abreu–Speckbacher, arXiv:2607.19192, Theorem 1.1 (July 2026, preprint; proof on the circle by variation of the end points and a limit; no Boole map). M2 gives a second, short and self-contained proof.
- S = two intervals at a positive distance, Σ arbitrary: I found no such statement. Full text searched by keywords: 2607.19192, 2610.01299, 2307.04558, 2607.20965 (one set is always an interval), 2502.13786; only abstract or introduction read: 2603.07407, 2306.12430, 2610.32082, 2611.08401, 2612.33822 (eigenvalue counts); Nicola–Tilli and its successors treat sets in phase space, not products. Donoho–Stark 1989, Theorem 10, is a limit statement for distance → ∞. A search cannot exclude an overlooked paper.
- What M2 does not give: κ* itself. The bounds π ≤ κ* ≤ 8 log 2 for two general sets are unchanged.

## 6. A free consequence, and what is not proved

*Two intervals of lengths a ≤ b:* M2 with c = b gives C(S,Σ) ≤ C(J,I) with |J| = 2b, so the exponent is at most (2b/(a+b))π; this is smaller than 8 log 2 if a/b > 2π/(8 log 2) − 1 = 0.1331. The bound with |J| = a+b is **not proved**; in 160 numerical tests (optimised Σ) it was not violated (largest λ − λ_0 = −8.9e−6).

## 7. Proposed changes of the sheet (`problems/N131-…/problem.tex`, HEAD 801b507b2), after M2 is accepted

1. New theorem in *Our progress*: "\textbf{Theorem (two intervals of equal length).} Let one of the sets $E,\Sigma$ be a union of two intervals of equal length, at any distance, and let the other one be any measurable set of finite positive measure. Let $I,J$ be intervals with $\mu(I)=\mu(E)$, $\mu(J)=\mu(\Sigma)$. Then $\|P_\Sigma P_E\|\le\|P_JP_I\|$, hence $C(E,\Sigma)\le C(I,J)$. So for these pairs two intervals are the worst case, and the exponent is $\pi$."
2. Line 28 (summary of the progress), add: "If one of the two sets is a union of two intervals of equal length, at any distance, then $C(E,\Sigma)\le C(I,J)$ for intervals $I,J$ with the same measures; so the exponent is $\pi$ for these pairs."
3. Line 57, last sentence, replace by: "When neither set is an interval, we know no inequality in the literature which says that intervals maximize $\|P_\Sigma P_E\|$ among sets of given measures; for a union of two intervals of equal length it is proved in \emph{Our progress} below."
4. Line 97, replace "The question is open already for sets $\Sigma$ that consist of two intervals whose distance is comparable to their lengths, with an arbitrary set $E$;" by: "The answer is yes if one of the two sets is a union of two intervals of equal length. The question is open already for sets $\Sigma$ that consist of two intervals of different lengths $a<b$, or of three intervals, whose distances are comparable to their lengths, with an arbitrary set $E$ (for two intervals of lengths $a<b$ the theorem gives the exponent $2\pi b/(a+b)$);"
5. Line 97, the parenthesis on numerical evidence stays correct. It concerns the smaller exponent $\pi b|E|$ for separated intervals of length $b$, which M2 does not give; I would say so there.

The status of the problem does not change: partial; κ* is open.

## Appendix. Test programs

`norms.py` (norms), `pieces.py` (identity; needs the class `P` and the function `gl` of `identity.py`, given after it).

```python
# ---- norms.py
# Curated by Paata Ivanisvili
# audit of Theorem M2 (N131): ||P_Sigma P_S||^2 for S = two intervals of length c with gap g against intervals of the same measures.
# top eigenvalue on L^2(S) of the kernel int_Sigma e((s-t)xi)dxi, Gauss-Legendre nodes; Sigma random, or improved by superlevel sets of |f^|^2
import numpy as np, sys
def nodes(ivs,L):
    X=[];W=[]
    for a,b in ivs:
        n=int(np.ceil(np.pi*(b-a)*L/1.0))+24; x,w=np.polynomial.legendre.leggauss(min(n,600)); X.append((a+b)/2+(b-a)/2*x);W.append((b-a)/2*w)
    return np.concatenate(X),np.concatenate(W)
def top(S,Sig):
    L=max(abs(Sig[0][0]),abs(Sig[-1][1])); x,w=nodes(S,L); d=x[:,None]-x[None,:]; K=np.zeros(d.shape,complex)
    for l,r in Sig: K+=(r-l)*np.sinc((r-l)*d)*np.exp(1j*np.pi*(l+r)*d)
    q=np.sqrt(w); M=q[:,None]*K*q[None,:]; M=(M+M.conj().T)/2; ev,V=np.linalg.eigh(M); return ev[-1],x,w,V[:,-1]/q
def lam0(T): return top([(0,1)],[(-T/2,T/2)])[0]
def level(x,w,f,meas,L,n=40001):
    xi=np.linspace(-L,L,n); F=np.zeros(n)
    for i in range(0,n,4000): F[i:i+4000]=abs(np.exp(-2j*np.pi*np.outer(xi[i:i+4000],x)) @ (w*f))**2
    h=xi[1]-xi[0]; th=np.sort(F)[::-1][int(round(meas/h))-1]; up=F>=th; ivs=[];i=0
    while i<n:
        if up[i]:
            j=i
            while j+1<n and up[j+1]: j+=1
            ivs.append([xi[i]-h/2,xi[j]+h/2]); i=j+1
        else: i+=1
    m=sum(b-a for a,b in ivs); s=(meas-m)/len(ivs)/2; return [(a-s,b+s) for a,b in ivs]
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); worst={}
    for T in (0.3,0.8,1.5,2.5):
        l0=lam0(T); best=(-9,)
        for g in (0,0.02,0.1,0.3,0.7,1.5,4.0):
            c=0.5; S=[(-g/2-c,-g/2),(g/2,g/2+c)]; bg=-9
            for trial in range(30):
                k=rng.integers(2,9); ln=rng.dirichlet(np.ones(k)*rng.choice([.3,1,5]))*T; gp=rng.exponential(rng.choice([.05,.3,1.0])*max(T,.5),k-1); p=0; Sig=[]
                for i in range(k): Sig.append((p,p+ln[i])); p+=ln[i]+(gp[i] if i<k-1 else 0)
                mid=(Sig[0][0]+Sig[-1][1])/2; Sig=[(a-mid,b-mid) for a,b in Sig]; e=top(S,Sig)[0]; bg=max(bg,e)
                if trial<6:
                    for it in range(6):
                        ev,x,w,f=top(S,Sig); Sig=level(x,w,f,T,max(8,3*T+6)); 
                        if len(Sig)>60: break
                    bg=max(bg,top(S,Sig)[0])
            best=max(best,(bg-l0,g)); print(f"T={T} gap={g:4}: max lambda = {bg:.10f}  lambda_0 = {l0:.10f}  difference {bg-l0:+.2e}",flush=True)
```

```python
# ---- pieces.py
# Curated by Paata Ivanisvili
# pieces (Plancherel), (4.2), (4.3) of the identity in the variable y=m(xi); panels refined by a factor; same configuration as conv5.py (seed 11)
import numpy as np, identity as I
from numpy.polynomial.legendre import legval,leggauss
gl=I.gl; c=I.c
def panels(be,Y,h):
    e=[0]+[be*(1-2.0**-k) for k in range(1,34)]+[be]+[be*(1+2.0**-k) for k in range(33,0,-1)]+list(np.arange(2*be,Y,h))+[Y]; e=np.array(sorted(set(e))); E=[]
    for a,b in zip(e[:-1],e[1:]): n=max(1,int(np.ceil((b-a)/h))); E+=list(a+(b-a)*np.arange(n)/n)
    E=np.array(E+[Y]); x,w=leggauss(8); d=np.diff(E); m=(E[1:]+E[:-1])/2; X=(m[:,None]+d[:,None]/2*x).ravel(); W=(d[:,None]/2*w).ravel(); return np.concatenate([-X[::-1],X]),np.concatenate([W[::-1],W])
def run(T,gap,seed,Y,h,k,N=5):
    rng=np.random.default_rng(seed); be=T/(4*c); ln=rng.dirichlet(np.ones(N))*2*be; gp=rng.exponential(0.6,N); q=-1.0; Sig=[]
    for i in range(N): Sig.append((q,q+ln[i])); q+=ln[i]+gp[i]+0.05
    p=I.P(T); l=np.array([a for a,_ in Sig]); r=np.array([b for _,b in Sig]); A=np.poly(l);B=np.poly(r); x1,x2=-gap/2,gap/2; nq=int(80+8*c*Y); t1,w1=gl(x1-c,x1,nq); t2,w2=gl(x2,x2+c,nq); u=lambda t,a:2*(t-a)/c-1
    co=rng.normal(size=(2,6))+1j*rng.normal(size=(2,6)); f1=legval(u(t1,x1-c),co[0])*(1-u(t1,x1-c)**2)**k; f2=legval(u(t2,x2),co[1])*(1-u(t2,x2)**2)**k; n1=(w1*abs(f1)**2).sum(); n2=(w2*abs(f2)**2).sum()
    F=lambda xi,t,w,f: np.concatenate([np.exp(-2j*np.pi*np.outer(z,t)) @ (w*f) for z in np.array_split(xi,40)]); s1=s2=s12=0
    for a,b in Sig: x,w=gl(a,b,80); a1,a2=F(x,t1,w1,f1),F(x,t2,w2,f2); s1+=(w*abs(a1)**2).sum(); s2+=(w*abs(a2)**2).sum(); s12+=(w*a2*np.conj(a1)).sum()
    y,wy=panels(be,Y,h); D,th,_,_=p.D(y); pol=be*(A+B)[None,:]-y[:,None]*np.concatenate([[0],(A-B)[1:]])[None,:]; pol=pol/pol[:,:1]; C=np.zeros((len(y),N,N)); C[:,np.arange(1,N),np.arange(N-1)]=1; C[:,0,:]=-pol[:,1:]; xi=np.sort(np.real(np.linalg.eigvals(C)),axis=1); v=np.zeros(4,complex)
    for j in range(N):
        z=xi[:,j]; ms=(np.prod(z[:,None]-r,axis=1)/np.prod(z[:,None]-l,axis=1)); R=ms; S=np.sum(1/(z[:,None]-l)-1/(z[:,None]-r),axis=1); mp=-2*be*(-R*S)*1.0/(1-R)**2*(-1)   # m=be(1+R)/(1-R), R=B/A, R'=-R*S
        mp=2*be*(-R*S)/(1-R)**2; h1,h2=F(z,t1,w1,f1),F(z,t2,w2,f2); W=wy/mp; v+=np.array([(W*(abs(h1)**2+abs(h2)**2)).sum(),(W*D*abs(h1)**2).sum(),(W*D*abs(h2)**2).sum(),(W*D*th*h2*np.conj(h1)).sum()])
    return v,np.array([n1+n2,p.lam*n1-s1,p.lam*n2-s2,s12])
if __name__=="__main__":
    for h in (0.06,0.02):
        for Y in (20.0,40.0):
            a,z=run(0.5,5.0,11,Y,h,2); b,_=run(0.5,5.0,11,2*Y,h,2); e=2*b-a-z; print(f"h={h} Y={Y:.0f}/{2*Y:.0f}: errors Plancherel {abs(e[0]):.1e}, (4.2) {e[1].real:+.1e} {e[2].real:+.1e}, (4.3) {abs(e[3]):.1e}; right sides {z[0].real:.4f} {z[1].real:.4f} {z[2].real:.4f} {abs(z[3]):.5f}",flush=True)
```

```python
# ---- identity.py (first 24 lines)
# Curated by Paata Ivanisvili
# audit of Theorem M2 (N131): numerical test of Lemma 3(ii), (3.4), Proposition 5 and of the identity (4.1)
import numpy as np, sys
c=0.5
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x,(b-a)/2*w
class P:
    def __init__(s,T):
        s.T=T; s.be=T/(4*c); s.t,s.wt=gl(-c,c,80); d=s.t[:,None]-s.t[None,:]; K=2*s.be*np.sinc(2*s.be*d); q=np.sqrt(s.wt)
        ev,V=np.linalg.eigh(q[:,None]*K*q[None,:]); s.lam=ev[-1]; s.psi=V[:,-1]/q; s.psi*=np.sign(s.psi.sum())
        s.y,s.wy=gl(-s.be,s.be,80); s.Psi=s.Ps(s.y)
    def Ps(s,y): return np.real(np.exp(-2j*np.pi*np.outer(y,s.t)) @ (s.wt*s.psi))
    def ps(s,t): return np.real(np.exp(2j*np.pi*np.outer(t,s.y)) @ (s.wy*s.Psi))/s.lam
    def b(s,y):
        n=int(40+4*c*np.max(np.abs(y))); t,w=gl(0,c,n); p=s.ps(t); return np.exp(-2j*np.pi*np.outer(y,t)) @ (w*p)
    def binf(s,y):
        out=np.zeros(len(y),complex); In=np.abs(y)<s.be
        yo=y[~In]; out[~In]=(s.wy*s.Psi)[None,:].dot((1/(yo[:,None]-s.y[None,:])).T)[0] if len(yo) else 0
        yi=y[In]
        if len(yi):
            Pi=s.Ps(yi); D=yi[:,None]-s.y[None,:]; R=(s.Psi[None,:]-Pi[:,None])/np.where(abs(D)<1e-12,1,D); out[In]=R @ s.wy+Pi*np.log((s.be+yi)/(s.be-yi))+1j*np.pi*Pi
        return out/(2j*np.pi*s.lam)
    def D(s,y):
        b=s.b(y); bt=s.binf(y)-b; I=(np.abs(y)<s.be)*1.0; return s.lam-I+2*s.lam*np.real(bt/b), np.conj(b)/b, b, bt
```
