Curated by Paata Ivanisvili

# AD-regular reflectionless measures for the n-Riesz transform in codimension at least two (N051, N052(b)): partial results

Constructor A. Started Tuesday 22 December 2026, 00:07 PT. This version: VERSION_TIME.

**Status: PARTIAL.** The question (is every n-AD-regular reflectionless measure in R^d, 2<=n<=d-2, a multiple of H^n on an n-plane?) is **not** settled here. Proved for all 2<=n<=d-1: a convexity property of the potential with a sharp case of equality, a quasi-minimality property of the support modulo 2, a flatness criterion of Alt–Caffarelli–Friedman type, and for d=n+2 a half-space theorem.
Proved for *good pairs* (n,d) (min(n,d-n)<=3, or d<=11, see 1.2): **μ is flat as soon as the boundary modulo 2 of its support has locally finite mass** — for instance if the support is a Lipschitz graph, a bi-Lipschitz image of R^n or a properly embedded Lipschitz submanifold, or if the set S of its singular points is empty or satisfies H^{n-1}(S∩B)<∞ for all balls B. So a non-flat example must have a non-empty singular set with H^{n-1}(S∩B)=∞ for every ball B centred on S.
Also for good pairs: flatness if the potential has an affine minorant on the support that touches it (in particular if the potential is constant on the support, for all cones, and for measures with nearly equal regularity constants c_0, C_0), and connectedness properties of the support.
What is missing for the full answer is stated as one precise lemma in Section 10. *Not claimed:* flatness in general; existence of non-flat examples; anything about measures that are not AD-regular.

The results for good pairs use the positivity of a quadratic form proved in `targets/riesz-square-function/constructor_A.md` (audited in this project, not refereed). The codimension one case n=d-1 (Theorem 1 of `targets/constant-potential-flat`, also audited here and not refereed) is used in the equality case of Theorem 1 and in Theorems 3 and 4. Uniform rectifiability (N046) is not used.

---

# 1. Claims

**1.1. Definitions.** Let 1<=n<d be integers and K(x)=x|x|^{-n-1} on R^d\{0}. A Borel measure μ on R^d is *n-AD-regular* with constants 0<c_0<=C_0 if c_0r^n<=μ(B(x,r))<=C_0r^n for all x in Σ:=supp μ and all r>0. It is *reflectionless* if ⟨R(fμ),1⟩=0 for all Lipschitz f with compact support and ∫f dμ=0, where
⟨R(fμ),1⟩=(1/2)∬_{E×E}K(x-y)(f(y)-f(x))dμ(x)dμ(y)+∫_{E^c}∫K(x-y)f(y)dμ(y)dμ(x) for one (every) ball E whose interior contains supp f. 𝓡(d,n,c_0,C_0) is the set of all such measures. μ is *flat* if μ=cH^n restricted to an affine n-plane, c>0.
μ_{x,r}(A)=r^{-n}μ(x+rA). *Blow-downs* of μ are the weak limits of μ_{x,r_j}, x in Σ, r_j->∞.
E(x,r)^2=inf_P r^{-n-2}∫_{B(x,r)}dist(y,P)^2dμ(y) over affine n-planes P. x in Σ is *regular* if E(x,r)->0 as r->0; Reg is the set of regular points and S=Σ\Reg the *singular set*. (By an ε-regularity lemma S is closed, Reg is an n-dimensional C^1 submanifold, and E(x,r)>=ε_2 for all r>0 if x in S.)

*The potential.* For μ in 𝓡(d,n,c_0,C_0), n>=2, there is a Lipschitz function u on R^d, unique up to a constant, with second derivatives

(1.1) D^2u(X)=∫|X-y|^{-n-1}(I-(n+1)(X-y)⊗(X-y)/|X-y|^2)dμ(y) for X not in Σ,

and with ∇u "=0 on Σ" in the weak sense (3.2)–(3.3); formally u(x)=-(n-1)^{-1}∫|x-y|^{1-n}dμ(y), ∇u=Rμ. For μ=κH^n on a plane P, u=bκ dist(.,P)+const.

**1.2. Good pairs.** With Ψ=Γ'/Γ, (n,d) is *good* if Ψ(n/2)+Ψ((d-n)/2)<=Ψ(3/2)+Ψ((d+1)/2). All pairs with min(n,d-n)<=3 and all pairs with d<=11 are good.

**Theorem 1 (all 2<=n<=d-1).** Let μ in 𝓡(d,n,c_0,C_0). The restriction of u to every affine (n+1)-plane is subharmonic. For X not in Σ and every linear subspace E of dimension n+1

(1.2) tr_E D^2u(X)=(n+1)∫|(X-y)_{E^⊥}|^2|X-y|^{-n-3}dμ(y)>=0.

If the left side is 0 for one X and one E, then μ is flat.

**Theorem 2 (quasi-minimality modulo 2; all 2<=n<=d-1).** There is C=C(d,n,c_0,C_0) such that for μ in 𝓡(d,n,c_0,C_0), every bounded Borel set A ⊂ Reg and every rectifiable n-chain Y modulo 2 with compact support and ∂Y=∂[A]: H^n(A)<=C M(Y). Consequently Σ has no non-empty compact relatively open subset that consists of regular points, and a part A of Reg that is relatively open in Σ and relatively closed in a ball B(y,r), y in A, has H^n(A)>=C^{-1}r^n.

**Theorem 3 (criterion; all 2<=n<=d-1).** Let μ in 𝓡, F an affine (n+1)-plane, q an affine function on R^d, v=u+q. Suppose that there are a connected component O of {X in F: v(X)>0} and a Lipschitz function h>=0 on F, subharmonic, not identically 0, with h=0 on O. Then μ is flat. In particular μ is flat (i) if {X in F: v(X)>0} is not connected, (ii) if v is bounded above on a half-space of F.

**Theorem 4 (codimension two).** Let d=n+2, n>=2, μ in 𝓡(d,n,c_0,C_0). (i) If an open ball B does not meet Σ, the points of Σ∩∂B are regular. (ii) If Σ is contained in a half-space, or if y.e<=ω(|y|)|y| on Σ for a unit vector e and a function ω with ω(t)->0 as t->∞, then μ is flat. For any d the same holds if all measures in 𝓡(d-1,n,c_0,C_0) are flat.

**Theorem 5 (good pairs).** Let (n,d) be good, n>=2, μ in 𝓡(d,n,c_0,C_0). If there are x in Σ and ℓ in R^d with u(y)>=u(x)+ℓ.(y-x) for all y in Σ, then μ is flat. In particular μ is flat
(i) if u is constant on Σ; (ii) if μ is n-homogeneous about a point of Σ (a cone); (iii) if C_0<=(1+ε)c_0, where ε=ε(n,d)>0.

**Theorem 6 (good pairs; boundary modulo 2).** Let (n,d) be good, n>=2, μ in 𝓡(d,n,c_0,C_0). Then μ(S)=0 and S is porous in Σ; let ∂[Σ] be the boundary of the n-chain modulo 2 defined by Σ, a flat (n-1)-chain supported in S.
(a) If x in S and r>0, then ∂[Σ] has infinite mass in B(x,r), and H^{n-1}(S∩B(x,r))=∞.
(b) If ∂[Σ] has finite mass in every ball, then μ is flat. In particular μ is flat if S=∅; if H^{n-1}(S∩B)<∞ for every ball B; if Σ=f(R^n) with a bi-Lipschitz map f: R^n->R^d (for example a Lipschitz graph, with any constant); or if Σ is a properly embedded n-dimensional Lipschitz submanifold of R^d.
(c) Consequently, if μ is not flat, then S != ∅ and H^{n-1}(S∩B(x,r))=∞ for all x in S, r>0.

**Theorem 7 (good pairs; connectedness and descent).** Let (n,d) be good, n>=2, μ in 𝓡(d,n,c_0,C_0).
(a) Every connected component of Σ is unbounded, and so is every component of {x in Σ: u(x)<=c}, c in R.
(b) There are K,c>0, depending on d,n,c_0,C_0, such that for x in S and r>0 there is y in S with r<=|y-x|<=Kr and u(y)<=u(x)-c|y-x|. Every component of S is unbounded, and H^1(S∩B(x,r))>=cr for x in S, r>0.



---

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Existence and properties of u (Section 3) | [proved] | [BR] (audited file of this project) |
| Theorem 1, formula and subharmonicity | [proved] | nothing |
| Theorem 1, equality case | [proved, given codimension one] | [CF] |
| Theorem 2 | [proved] | standard facts on chains modulo 2 (5.1) |
| Theorem 3 | [proved, given codimension one] | Alt–Caffarelli–Friedman formula with its equality case, [CF], [BR, Theorem 2] |
| Theorem 4 | [proved, given codimension one] | [CF], [BR, Theorem 2] |
| Theorem 5 | [conditional on the positivity theorem of [RSF] for good pairs] | [RSF, Theorem 2', (5.5), Lemma 6.1], [BR, Theorem 2] |
| Theorem 6 | [conditional on the same] | Theorems 2, 5; Fleming's rectifiability theorem |
| Theorem 7 | [conditional on the same] | Theorems 2, 5 |
| Flatness of all measures in 𝓡(d,n,c_0,C_0), 2<=n<=d-2 | [open] | Section 10 |
| Search for reflectionless unions of T^2-orbits in R^4, n=2 | [numerical], negative, no claim | `code_A/` |
| Other approaches | [failed], see 10.3 | |

---
