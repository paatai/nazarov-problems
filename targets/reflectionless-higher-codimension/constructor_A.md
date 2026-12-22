Curated by Paata Ivanisvili

# AD-regular reflectionless measures for the n-Riesz transform in codimension at least two (N051, N052(b)): partial results

Constructor A. Started Tuesday 22 December 2026, 00:07 PT. This version: 03:19 PT, 22 December 2026.

**Status: PARTIAL.** The question (is every n-AD-regular reflectionless measure in R^d, 2<=n<=d-2, a multiple of H^n on an n-plane?) is **not** settled here. Proved for all 2<=n<=d-1: a convexity property of the potential with a sharp case of equality, a quasi-minimality property of the support modulo 2, a flatness criterion of Alt–Caffarelli–Friedman type, and for d=n+2 a half-space theorem.
Proved for *good pairs* (n,d) (min(n,d-n)<=3, or d<=11, see 1.2): **μ is flat as soon as the boundary modulo 2 of its support has locally finite mass** — for instance if the support is a Lipschitz graph, a bi-Lipschitz image of R^n or a properly embedded Lipschitz submanifold, or if the set S of its singular points is empty or satisfies H^{n-1}(S∩B)<∞ for all balls B. So a non-flat example must have a non-empty singular set with H^{n-1}(S∩B)=∞ for every ball B centred on S.
Also for good pairs: flatness if the potential has an affine minorant on the support that touches it (in particular if the potential is constant on the support, for all cones, and for measures with nearly equal regularity constants c_0, C_0), and connectedness properties of the support.
What is missing for the full answer is stated as one precise lemma in Section 10. *Not claimed:* flatness in general; existence of non-flat examples; anything about measures that are not AD-regular.

The results for good pairs use the positivity of a quadratic form proved in `targets/riesz-square-function/constructor_A.md` (hostile audit and blind reconstruction in this project: valid; not refereed). The codimension one case n=d-1 (Theorem 1 of `targets/constant-potential-flat`, same status) is used in the equality case of Theorem 1 and in Theorems 3 and 4. Uniform rectifiability (N046) is not used.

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
(b) If ∂[Σ] has finite mass in every ball, then μ is flat. In particular μ is flat if S=∅; if H^{n-1}(S∩B)<∞ for every ball B; if Σ=f(R^n) with a bi-Lipschitz map f: R^n->R^d (for example a Lipschitz graph, with any constant); or if Σ is a properly embedded n-dimensional Lipschitz submanifold without boundary (every point of the closed set Σ has a relatively open neighbourhood in Σ that is bi-Lipschitz homeomorphic to an open subset of R^n).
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

# 3. The potential, compactness and regular points (all 2<=n<=d-1)

**3.1. Notation and imported facts.** K(x)=x|x|^{-n-1}, Φ(x)=-|x|^{1-n}/(n-1), so ∇Φ=K. m=d-n. C, c>0 depend only on d,n,c_0,C_0. For μ in 𝓡=𝓡(d,n,c_0,C_0), x in Σ=supp μ and r>0 let μ_{x,r}(A)=r^{-n}μ(x+rA); this is again in 𝓡, and 0 in supp μ_{x,r}. Weak limits of μ_{x,r_j} are called *blow-ups* at x if r_j->0 and *blow-downs* if r_j->∞.
E(x,r)=inf_P(r^{-n-2}∫_{B(x,r)}dist(y,P)^2dμ(y))^{1/2}, P running through the affine n-planes. From [BR] (file `targets/constant-potential-flat/blind_reconstruction_A.md`, Sections 1 and 2; valid for all 1<=n<d) I use:

- (3.1) ∫_{B(x,r)}|x-y|^{1-n}dμ<=Cr, ∫_{|x-y|>=r}|x-y|^{-n-1}dμ<=C/r for all x in R^d.
- [BR 1.1] *Compactness*: if μ_j in 𝓡, 0 in Σ_j, a subsequence converges weakly to some μ in 𝓡 with 0 in Σ; limits of points of Σ_j lie in Σ, and every point of Σ is such a limit.
- [BR 1.2] |∫_{r<=|y-x|<R}K(x-y)dμ(y)|<=C_1 for x in Σ, 0<r<R.
- [BR 1.3] If z in Σ, |e|=1 and (y-z).e<=|y-z|^2/(2ρ_0) for all y in Σ∩B(z,ρ_0), then ∫_{B(z,ρ_0)}|(y-z).e||y-z|^{-n-1}dμ(y)<=C_2 (independent of ρ_0).
- [BR 1.6] If Σ lies in an n-plane, μ is flat.
- [BR (2.1),(2.2)] E(x,r)<=(R/r)^{(n+2)/2}E(z,R) if B(x,r) ⊂ B(z,R); and if μ_j->μ, x_j->x, r<r': limsup E_{μ_j}(x_j,r)<=(r'/r)^{(n+2)/2}E_μ(x,r'), E_μ(x,r)<=(r'/r)^{(n+2)/2}liminf E_{μ_j}(x_j,r').
- [BR, Theorem 2] There is ε>0 such that liminf_{R->∞}E(x_0,R)<ε for one x_0 in Σ implies that μ is flat. *In particular a measure with one flat blow-down is flat.*
- [CF] Codimension one: every measure in 𝓡(n+1,n,c_0,C_0) is flat (Theorem 1 of `targets/constant-potential-flat`; two proofs there).

Consequence of [CF]: *if Σ lies in an affine (n+1)-plane, then μ is flat*, because the definition of "reflectionless" involves only the restriction of K to that plane.

**3.2. The normalized potential.** Let ζ in C_c^∞([0,2)), ζ=1 on [0,1], 0<=ζ<=1, and c(y)=(1-ζ(|y|))K(-y). For Lipschitz φ with compact support and a bounded Borel set E that contains a neighbourhood of supp φ put

Λ(φ)=(1/2)∬_{E×E}K(x-y)(φ(x)-φ(y))dμ(x)dμ(y)+∫φ(x)∫_{E^c}[K(x-y)-c(y)]dμ(y)dμ(x)-∫φdμ∫_E c dμ.

This does not depend on E, and μ is reflectionless if and only if there is A in R^d with

(3.2) Λ(φ)=A∫φdμ for all such φ

(proof as in [BR 3.1]: for ∫f dμ=0 one has ⟨R(fμ),1⟩=-Λ(f)). Put U_0(x)=∫[Φ(x-y)-Φ(-y)(1-ζ(|y|))-x.c(y)]dμ(y) and

(3.3) u(x)=U_0(x)-A.x.

The integral converges absolutely and locally uniformly by (3.1), because the integrand is O(|x|^2|y|^{-n-1}) for |y|>=2|x|+2. Off Σ, ∇u(x)=∫[K(x-y)-c(y)]dμ(y)-A. We call u, and also u+const, *the potential* of μ.

**3.3. Lemma.** (a) |∇u|<=L=L(d,n,c_0,C_0) off Σ, and u is Lipschitz with constant L. (b) The potential of μ_{x,r} is z->(u(x+rz)-u(x))/r. (c) If μ=κH^n on an n-plane P, then u=bκ dist(.,P)+const, b=∫_{R^n}(1+|y|^2)^{-(n+1)/2}dy; κ, and so m=bκ, lies in a compact interval [m_1,m_2] ⊂ (0,∞) depending on d,n,c_0,C_0. (d) If μ_j->μ in 𝓡, 0 in Σ_j, and u_j(0)=0=u(0), then u_j->u locally uniformly on R^d and all derivatives of u_j converge to those of u locally uniformly off Σ.
*Proof.* (a) As in [BR 3.3]: let x not in Σ, δ=dist(x,Σ)=|x-z|, z in Σ, φ(y)=φ_0(|y-z|/δ) a standard cut-off (1 for |y-z|<=δ, 0 for |y-z|>=2δ), E=B(z,4δ), M=∫φdμ>=c_0δ^n. Subtract Λ(φ)/M=A from ∫[K(x-y)-c(y)]dμ(y):
∇u(x)=∫_E K(x-y)dμ(y)-(2M)^{-1}∬_{E×E}K(ξ-y)(φ(ξ)-φ(y))dμdμ+M^{-1}∫φ(ξ)∫_{E^c}[K(x-y)-K(ξ-y)]dμ(y)dμ(ξ).
By |x-y|>=δ on Σ and (3.1) each term is <=C. Since Σ has Lebesgue measure 0 and u is continuous with distributional gradient equal to this bounded function (|K| is locally integrable), u is Lipschitz.
(b) Both sides have the same gradient off supp μ_{x,r} up to a constant vector, and (3.2) for μ and for μ_{x,r} determines this vector (take one φ with ∫φ != 0). (c) Direct computation: ∫_PK(z-y)dy=b z_N/|z_N|, z_N the normal component; Λ(φ)=A∫φ holds with the A that belongs to this symmetric field, because K is odd. The bounds for κ follow from c_0<=κω_n<=C_0.
(d) As in [BR 1.1], Λ_j(φ)->Λ(φ) for fixed φ, so A_j->A by (3.2) (choose φ with ∫φdμ>0). The derivatives of order k>=1 of u_j converge locally uniformly off Σ, since the kernels are continuous there and the tails are uniformly small by (3.1). The u_j are equi-Lipschitz with u_j(0)=0, and |Σ|=0; so u_j->u locally uniformly. ∎

**3.4. Lemma (regular points).** There are ε_2,δ_0 in (0,1/4], depending only on d,n,c_0,C_0, such that for μ in 𝓡, x in Σ, r>0 with E(x,r)<=ε_2:
(i) Σ∩B(x,δ_0r) is the part in B(x,δ_0r) of a C^{1} graph {p+g(p)}, g from an n-plane P to P^⊥, |Dg|<=1/9, defined over a disc of radius 2δ_0r; H^n restricted to it is comparable to μ;
(ii) u=u(x) on Σ∩B(x,δ_0r);
(iii) (m_1/2)dist(X,Σ)<=u(X)-u(x)<=L dist(X,Σ) for X in B(x,δ_0r);
(iv) E(y,s)->0 as s->0, for y in Σ∩B(x,δ_0r); the blow-ups at y are the measures κH^n on the tangent plane T_y, κ possibly depending on the sequence.
*Proof.* This is [BR, Lemma 4.1, (a)–(f)] with the following changes: the hyperplane e^⊥ is replaced by an n-dimensional subspace T and |z.e| by |z_{T^⊥}|; in (a) use Lemma 3.3(c),(d) for the limits. Part (d) of that proof gives the graph (the projection of Σ to P covers the disc, and two points of Σ are never separated mainly in the direction P^⊥); part (e) (a chain of points with steps s_N and error κ(s_N)s_N, κ(s)->0) gives (ii);
part (f) gives (iii): if y is a nearest point of Σ to X and s=|X-y|, then |(X-y)_{T^⊥}|>=(1-κ)s for the plane T=T(y,s), since otherwise there would be a point of Σ nearer to X; so u(X)-u(y)>=m_1(1-κ)s-κs>=m_1s/2. The upper bound is Lemma 3.3(a). (iv) and the C^1 property follow from E(y,s)<=C(s/r)^{1/2} ([BR, Corollary 2.4 and (4.3)]) and [BR 1.5, 1.6]. ∎

**Definition.** Reg=Reg(μ) is the set of x in Σ with E(x,r)<=ε_2 for some r>0, S=S(μ)=Σ\Reg. S is closed, Reg is an n-dimensional C^1 submanifold of R^d\S, and u is locally constant on Reg. By 3.4(iv), x in S if and only if limsup_{s->0}E(x,s)>0, and then E(x,s)>ε_2 for **all** s>0.

**3.5. Lemma.** (a) If μ_j->μ in 𝓡, x_j in S(μ_j), x_j->x, then x in S(μ). (b) If μ is not flat, then 0 in S(μ_∞) for every blow-down μ_∞ of μ.
*Proof.* (a) E_{μ_j}(x_j,s)>ε_2 for all s; by (2.2) of [BR] E_μ(x,2s)>=cε_2 for all s>0, so x is not regular by 3.4(iv). (b) By [BR, Theorem 2] E(x,R)>=ε/2 for all large R; so E_{μ_∞}(0,s)>=cε for all s>0 by (2.2). ∎

# 4. Theorem 1: the potential is (n+1)-plurisubharmonic

**4.1. Proof of Theorem 1.** DK(w)=|w|^{-n-1}(I-(n+1)w⊗w/|w|^2) for w != 0. For a linear subspace E of dimension n+1, with w_{E^⊥} the component of w orthogonal to E,

(4.1) tr_E DK(w)=|w|^{-n-1}((n+1)-(n+1)|w_E|^2/|w|^2)=(n+1)|w_{E^⊥}|^2|w|^{-n-3}>=0.

For X not in Σ we may differentiate (3.3) twice under the integral: D^2u(X)=∫DK(X-y)dμ(y), which gives formula (1.2). It vanishes if and only if y-X in E for μ-a.e. y, that is Σ ⊂ X+E. Then μ is flat by [CF].
*Restriction to a plane.* Let F=X_0+E. For y not in F the function Φ(.-y) is smooth on F with Laplacian (4.1); for y in F it is the fundamental solution of the Laplacian of F≅R^{n+1}: Δ_FΦ(.-y)=w_{n+1}δ_y, w_{n+1}=|S^n|. The function u|_F is continuous, and the truncated integrals (over |y|<N, with the affine terms) converge locally uniformly on F. So in the sense of distributions on F

(4.2) Δ_F(u|_F)=w_{n+1}μ|_F+(n+1)(∫_{R^d\F}|(X-y)_{E^⊥}|^2|X-y|^{-n-3}dμ(y))dX>=0.

In particular the right side is a locally finite measure, and u|_F is subharmonic. ∎

**4.2.** Let φ_ε(x)=ε^{-d}φ_1(x/ε) be a radial mollifier, φ_1>=0 in C_c^∞(B(0,1)), ∫φ_1=1, and u_ε=u*φ_ε. Then u_ε is smooth, |∇u_ε|<=L and tr_E D^2u_ε>=0 everywhere, for every E (averages of translates of u). Moreover:

**4.3. Lemma.** There are c_1 in (0,1/4), c_2>0, depending only on d,n,c_0,C_0,φ_1, such that for every x in Reg: (a) ∇u_ε(x)->0 as ε->0; (b) for all ε<=ε(x), all X with |X-x|<=c_1ε and all (n+1)-dimensional subspaces E: tr_E D^2u_ε(X)>=c_2/ε.
*Proof.* Let v_ε(ξ)=(u(x+εξ)-u(x))/ε. By 3.4(iv) and Lemma 3.3(c),(d), every sequence ε_j->0 has a subsequence along which v_ε->m|ξ_{T^⊥}| locally uniformly, T=T_x, m in [m_1,m_2]. We have ∇u_ε(x)=∇(v_ε*φ_1)(0)->m∇(|._{T^⊥}|*φ_1)(0)=0 by symmetry.
Next D^2u_ε(x+εξ)=ε^{-1}D^2(v_ε*φ_1)(ξ). By symmetry D^2(|._{T^⊥}|*φ_1)(0)=a·π_{T^⊥} with a=m_d^{-1}∫|ξ_{T^⊥}|Δφ_1dξ, m_d=d-n, and a>0 because Δ|ξ_{T^⊥}| is a non-zero positive distribution. Also tr_E π_{T^⊥}=(n+1)-tr(π_Eπ_T)>=1. Since D^2 and D^3 of v*φ_1 on B(0,1) are controlled by the oscillation of v on B(0,2), (b) follows with c_2=m_1a/2 and c_1 small. ∎

# 5. Theorem 2: quasi-minimality modulo 2

**5.1. Chains.** I use rectifiable chains modulo 2 (Fleming; Federer 4.2.26): a rectifiable k-chain is a countably k-rectifiable Borel set of finite H^k measure, up to null sets; sum = symmetric difference; mass M(.)=H^k; ∂ is defined in the space of flat chains. A bounded Borel set A ⊂ Reg defines the n-chain [A]. Facts:
(F1) every rectifiable n-cycle Z with compact support is the boundary of a rectifiable (n+1)-chain M of least mass, with compact support.
(F2) *First variation.* If M is mass minimizing with ∂M=Z, then |∫div_{T_yM}X(y)d||M||(y)|<=∫|X|d||Z|| for every C^1 vector field X with compact support. [Let φ_t be the flow of X. (φ_t)_#M differs from a competitor for the boundary Z only by the trace of Z under the flow, which has mass <=|t|∫|X|d||Z||+o(t). So M(M)<=M((φ_t)_#M)+|t|∫|X|d||Z||+o(t) for t of both signs.]
(F3) *Slices.* For a rectifiable chain M with ∂M=Z rectifiable and x in R^d, for a.e. s>0: ∂(M⌞B(x,s))=Z⌞B(x,s)+⟨M,s⟩ with a rectifiable slice ⟨M,s⟩ carried by ∂B(x,s), and ∫_0^r M(⟨M,s⟩)ds<=||M||(B(x,r)).
(F4) *Isoperimetric inequality.* A rectifiable (n-1)-cycle T with compact support bounds a rectifiable n-chain Y with M(Y)<=C(n,d)M(T)^{n/(n-1)} (n>=2).
(F5) *Constancy.* Two rectifiable n-chains with compact support in an n-plane and with the same boundary coincide.

**5.2. Proof of Theorem 2.** Let A ⊂ Reg be a bounded Borel set, Y a rectifiable n-chain with compact support, ∂Y=∂[A]. Let Y* be a Borel set that carries Y, and Z=[A]+Y, a cycle, ||Z||<=H^n⌞A+||Y||. Let M be as in (F1).

*Step 1.* Take X=χ∇u_ε in (F2), χ a cut-off that is 1 near supp M: ∫tr_{T_yM}D^2u_ε(y)d||M||(y)<=∫_A|∇u_ε|dH^n+L·M(Y). By 4.3(a) and dominated convergence the first term on the right tends to 0 as ε->0.

*Step 2. For H^n-a.e. x in A\Y*: liminf_{ρ->0}ρ^{-n-1}||M||(B(x,ρ))>=c_3(n)>0.* Let P be the sheet of Reg near x, a C^1 manifold. For H^n-a.e. x in A\Y* the n-density at x of Y* and of P\A is 0. For a.e. small s let W_s=⟨M,s⟩+Y⌞B(x,s)+[(P\A)∩B(x,s)]. By (F3) and Z⌞B(x,s)=[A∩B(x,s)]+Y⌞B(x,s) we get ∂W_s=∂[P∩B(x,s)].
Let π be the orthogonal projection to T_xP. By (F5) π_#W_s=π_#[P∩B(x,s)], whose mass is >=(1/2)ω_ns^n for small s. So M(⟨M,s⟩)>=(1/2)ω_ns^n-o(s^n). Integrate over s in (0,ρ) and use (F3).

*Step 3.* Let η>0. By Egorov's theorem there are ρ_0>0 and a compact set A' ⊂ A\Y* with H^n(A')>=H^n(A\Y*)-η such that for x in A' and ρ<=ρ_0: ||M||(B(x,ρ))>=(c_3/2)ρ^{n+1}, and 4.3(b) holds for ε<=ρ_0. For ε<=ρ_0 take a maximal 2c_1ε-separated subset {x_i} of A'. As H^n(A'∩B(x_i,2c_1ε))<=Cμ(B(x_i,2c_1ε))<=Cε^n, it has at least cε^{-n}H^n(A') points. The balls B(x_i,c_1ε) are disjoint and tr D^2u_ε>=0 everywhere. So
∫tr_{T_yM}D^2u_εd||M||>=Σ_i(c_2/ε)(c_3/2)(c_1ε)^{n+1}>=cH^n(A').
With Step 1, ε->0 and then η->0: H^n(A\Y*)<=C M(Y). Since H^n(A∩Y*)<=M(Y), the proof is complete. ∎

**5.3. Corollary.** (a) Σ has no non-empty compact subset A ⊂ Reg that is relatively open in Σ. (b) Let G ⊂ R^d be open and let A ⊂ Reg∩G be relatively open in Σ and relatively closed in G. If y in A and B(y,r) ⊂ G, then H^n(A∩B(y,r))>=cr^n.
*Proof.* (a) A is a compact C^1 manifold without boundary, so ∂[A]=0; take Y=0: H^n(A)=0, a contradiction. (b) Let a(s)=H^n(A∩B(y,s))>0 for 0<s<r. For a.e. s, ∂[A∩B(y,s)] is the slice of [A] by ∂B(y,s), of mass <=a'(s). By (F4) and Theorem 2, a(s)<=C a'(s)^{n/(n-1)}, so (a^{1/n})'>=c a.e.; a is non-decreasing, so a(r)>=cr^n. ∎

# 6. Theorem 3 (criterion of Alt–Caffarelli–Friedman type) and Theorem 4 (codimension two)

**6.1. The monotonicity formula.** Let N>=3 and let w_1,w_2>=0 be Lipschitz and subharmonic on R^N, w_1w_2=0, w_1(p)=w_2(p)=0. Then
J(p,r)=r^{-4}Π_{i=1,2}∫_{B(p,r)}|∇w_i|^2|y-p|^{2-N}dy is finite and non-decreasing in r>0 (Alt–Caffarelli–Friedman [ACF84]; I use the formulation of [Pet11, Theorem 2.1]).
*Case of equality.* If J(p,.) is constant and positive on (0,∞), there are a unit vector e and a_1,a_2>0 with w_1=a_1((y-p).e)^+, w_2=a_2((y-p).e)^-. *Proof.* By [CKS00], in the form [Pet11, Theorem 2.3], for every r the sets {w_i>0}∩∂B(p,r) are complementary half-spheres up to null sets. Let p=0, I_i(r)=∫_{B_r}|∇w_i|^2|y|^{2-N}dy, a^2=∫_{∂B_r}(∂_νw_i)^2, b^2=r^{-2}∫_{∂B_r}w_i^2.
The first Dirichlet eigenvalue of a half-sphere of S^{N-1} is N-1, so rI_i'(r)>=r^{3-N}(a^2+(N-1)b^2). Integrating |∇w_i|^2<=Δ(w_i^2)/2 against |y|^{2-N} gives 2I_i(r)<=r^{3-N}(2ab+(N-2)b^2)<=r^{3-N}(a^2+(N-1)b^2). So rI_i'>=2I_i for i=1,2, and (log J)'=0 forces equality for a.e. r: ∂_νw_i=w_i/r on ∂B_r, and w_i restricted to ∂B_r is a first eigenfunction of its half-sphere. So w_i is homogeneous of degree 1, its half-sphere does not depend on r, and w_i=a_i(y.e_i)^+ with e_2=-e_1. ∎

**6.2. Proof of Theorem 3.** Let F be the (n+1)-plane of the theorem, F≅R^N, N=n+1>=3, v=u+q with an affine function q, O a component of {X in F: v(X)>0}, and h as in the theorem. Put w_1=v 1_O. It is continuous on F (v=0 on the boundary of O in F), non-negative and Lipschitz. It is subharmonic, because v is subharmonic on O by Theorem 1 and w_1>=0 vanishes off O. Let w_2=h. The sets O and {h>0} are open, non-empty and disjoint, and F is connected.
So there is p in F outside of both, w_1(p)=w_2(p)=0. J(p,r) is non-decreasing, positive for large r (w_1 and w_2 are not constant), and bounded because w_1,w_2 are Lipschitz. Let J_∞=lim_{r->∞}J(p,r) in (0,∞).

*Blow-down.* Let z in Σ, R_j->∞ with μ_{z,R_j}->μ_∞, and let u_∞ be the potential of μ_∞ with u_∞(0)=0, q_0 the linear part of q. By Lemma 3.3 v_j(Y)=v(z+R_jY)/R_j -> v_∞:=u_∞+q_0 locally uniformly on R^d. Write (F-z)/R_j=e_j+E, E the linear space parallel to F, e_j->0. The functions w_{i,j}(Y)=w_i(z+R_j(e_j+Y))/R_j, Y in E, are equi-Lipschitz, and w_{i,j}(p_j)=0 for p_j=(p-z)/R_j-e_j->0.
Pass to a subsequence: w_{i,j}->w_{i,∞} locally uniformly on E. The limits are Lipschitz, >=0, subharmonic, and w_{1,∞}w_{2,∞}=0.
*The gradients converge in L^2_loc(E):* for χ in C_c^∞(E), ∫χ|∇w|^2=∫((1/2)w^2Δχ)-∫χwd(Δw) for w=w_{i,j}; the measures Δw_{i,j}>=0 converge weakly to Δw_{i,∞} and w_{i,j} converges uniformly on supp χ; so ∫χ|∇w_{i,j}|^2->∫χ|∇w_{i,∞}|^2, and together with the weak convergence this is strong convergence. Since |∇w_{i,j}| is bounded, the part near p_j of the integrals in J is uniformly small. Hence the functional J of (w_{1,∞},w_{2,∞}) at 0 is lim_jJ(p,R_jr)=J_∞ for every r>0.
By the case of equality w_{1,∞}=a_1(Y.e)^+ with a_1>0, |e|=1, e in E.

*Conclusion.* Let H={Y in E: Y.e>0}. If Y in H, then w_{1,j}(Y)>0 for large j, so w_{1,j}(Y)=v_j(e_j+Y)->v_∞(Y). So v_∞=a_1Y.e on H, and Δ_Eu_∞=0 on H. By (4.2) for μ_∞ and the plane E, for H^{n+1}-a.e. X in H ∫_{R^d\E}|(X-y)_{E^⊥}|^2|X-y|^{-n-3}dμ_∞(y)=0. So supp μ_∞ ⊂ E, and μ_∞ is flat by [CF]. By [BR, Theorem 2] μ is flat.

*The special cases.* (i) If {v>0}∩F is not connected, let O be one component and h=v 1_{O'}, O' another one. (ii) Let v<=c on a half-space H_1={X in F: (X-X_1).ν>0}. The set {v>c}∩F is not empty: otherwise the blow-down above gives v_∞<=0 on E and v_∞(0)=0, so v_∞=0 on E by the maximum principle, and (4.2) gives μ_∞(E)=0 and supp μ_∞ ⊂ E, a contradiction. Let O be a component of {v-c>0}∩F; it does not meet H_1. Take h=((X-X_1).ν)^+. ∎

**6.3. Proof of Theorem 4.** Let d=n+2, or more generally suppose that all measures in 𝓡(d-1,n,c_0,C_0) are flat. For d=n+2 this is [CF].

*Claim.* Let ν in 𝓡, 0 in supp ν, |e|=1, and suppose (a) y.e<=|y|^2/(2ρ_0) on supp ν∩B(0,ρ_0) for some ρ_0>0, or (b) y.e<=0 on supp ν. Then in case (a) ν has a flat blow-up at 0, and in case (b) ν is flat.
*Proof.* By [BR 1.3] ∫_{B(0,ρ_0)}|y.e||y|^{-n-1}dν(y)<=C_2; in case (b) for every ρ_0, so the integral over R^d is finite. In case (a) let r_j->0, in case (b) r_j->∞, with ν_{0,r_j}->ν_∞. For every N, ∫_{1/N<|y|<N}|y.e||y|^{-n-1}dν_{0,r_j}=∫_{r_j/N<|y|<Nr_j}|y.e||y|^{-n-1}dν->0. So supp ν_∞ ⊂ e^⊥≅R^{d-1}, and ν_∞ in 𝓡(d-1,n,c_0,C_0) is flat. In case (b) ν is flat by [BR, Theorem 2]. ∎(Claim)

(i) If B(p,ρ) does not meet Σ and |z-p|=ρ, z in Σ, put e=(p-z)/ρ. For y in Σ: |y-p|>=ρ gives (y-z).e<=|y-z|^2/(2ρ). By case (a) for ν=μ_{z,1} there are flat blow-ups at z, so E(z,s_j)->0 for some s_j->0 and z in Reg.
(ii) Let y.e<=ω(|y|)|y| on Σ with ω(t)->0 as t->∞. Fix z in Σ and a blow-down μ_∞ of μ at z. Then y.e<=0 on supp μ_∞ and 0 in supp μ_∞. By case (b) μ_∞ is flat, hence μ is flat. ∎

# 7. Good pairs: the quadratic form at a point of the support

In Sections 7–9 (n,d) is a good pair, n>=2. [RSF] is the file `targets/riesz-square-function/constructor_A.md` (audited in this project; not refereed). This is the only place where "good" is used.

**7.1. The form.** For x in R^d and distinct y,z different from x let p=|y-x|, q=|z-x|,

e_x(y,z)=p^{-n-1}[|y-z|^{1-n}-q^{1-n}]+(n-1)K(y-x).K(y-z), B_x(y,z)=e_x(y,z)+e_x(z,y).

(This is the kernel B_x of [RSF, Theorem 2] with s=n; e_x is the kernel A of [RSF, 4.4].) By [RSF, 4.4 and (5.2)]

(7.1) |e_x(y,z)|<=C(pq)^{-n}min(p/q,q/p) if |log(p/q)|>=1; |e_x(y,z)|<=Cp^{-n}|y-z|^{-n} if |log(p/q)|<=1; |B_x(y,z)|<=Cp^{-n-1}|y-z|^{1-n} if |log(p/q)|<=1.

For a finite measure ν with growth ν(B(y,r))<=Λr^n and x at positive distance from supp ν put Q_x(ν)=∬B_x(y,z)dν(y)dν(z) (absolutely convergent). *Imported:* since (n,d) is good, by [RSF, Theorem 2', (5.4), (5.5)]

(7.2) Q_x(ν)>=0, and ∫_0^∞|V^ψ_rν(x)|^2dr/r<=C(ψ)Q_x(ν) for every admissible ψ, V^ψ_rν(x)=r^{-n}∫ψ((y-x)/r)dν(y).

"Admissible" means ψ(w)=φ(|w|)Y(w/|w|), φ in C_c^∞(0,∞), Y a spherical harmonic of degree l, and for l != 1 ∫_0^∞φ(t)t^{n-1}dt=0 (for l=0 and equality in (G) also ∫φt^{n-1}log t dt=0). Also imported is [RSF, Lemma 6.1] with its first step:

(7.3) if V^ψ_rν(x)=0 for all admissible ψ and all r>0, then ν is n-homogeneous about x: ν(x+λA)=λ^nν(x+A) for λ>0, A ⊂ R^d\{0} Borel, and ∫φ(|y-x|)(y-x)dν(y)=0 for φ in C_c^∞(0,∞); if this holds for every x in supp ν != ∅ and ν in 𝓡, then ν is flat.

**7.2. Lemma (exact identity).** Let μ in 𝓡, x in Σ, f: R^d->[0,1] Lipschitz with compact support in R^d\{x}. Then

(7.4) Q_x(fμ)=-2(n-1)∫f(y)^2|y-x|^{-n-1}(u(y)-u(x))dμ(y)+I_x(f), I_x(f)=2∬f(y)(f(z)-f(y))e_x(y,z)dμ(z)dμ(y),

the last integral being absolutely convergent.
*Proof.* Absolute convergence: near the diagonal |f(z)-f(y)|<=C|y-z| and (7.1), (3.1); for z far away or near x use the first bound in (7.1). Since B_x is absolutely integrable, Q_x(fμ)=lim_{η->0}2∬_{|y-z|>η}f(y)f(z)e_x(y,z)dμdμ. Write f(z)=f(y)+(f(z)-f(y)). So Q_x(fμ)=2J+I_x(f), J=lim_{η->0}∬_{|y-z|>η}f(y)^2e_x(y,z)dμ(z)dμ(y).
Let V(y)=f(y)^2K(y-x), a Lipschitz field with compact support, and E a large ball. By antisymmetry ∬_{E×E,|y-z|>η}V(y).K(y-z)dμdμ=(1/2)∬_{E×E,|y-z|>η}(V(y)-V(z)).K(y-z)dμdμ, which converges as η->0. By (3.2) for the components of V its limit is
∫V(y).{A+∫_Ec dμ-∫_{E^c}[K(y-z)-c(z)]dμ(z)}dμ(y). Insert this into J. With V(y)=f^2p^{-n-1}(y-x) and K(y-x).K(y-z)=p^{-n-1}(y-x).K(y-z) the terms with K(y-z), z in E^c, cancel, and
J=∫f(y)^2p^{-n-1}{∫[|y-z|^{1-n}-|x-z|^{1-n}+(n-1)(y-x).c(z)]dμ(z)+(n-1)A.(y-x)}dμ(y).
By (3.3) and Φ=-|.|^{1-n}/(n-1) the bracket is -(n-1)(u(y)-u(x)). ∎

**7.3. Cut-offs.** For a<b, T>=1 let F=F_{a,b,T}: R->[0,1] be 1 on [a,b], 0 outside [a-T,b+T], linear in between, and f(y)=F(log|y-x|). Then

(7.5) |I_x(f)|<=C, C independent of a,b,T.

*Proof.* If |log(p/q)|<=1, |f(z)-f(y)|<=C G(log p)|y-z|/p with G(t)=sup_{|t'-t|<=1}|F'(t')|; so this part is <=C∫G(log p)p^{-n-1}∫_{|z-y|<=Cp}|y-z|^{1-n}dμ(z)dμ(y)<=C∫G(log p)p^{-n}dμ(y)<=C. If |log(p/q)|>=1, use (7.1), |F(t+τ)-F(t)|<=min(1,|τ|/T), and the fact that this difference vanishes unless one of the two ramps meets the interval between t and t+τ, that is, except for a set of t of measure <=2(T+|τ|). As μ({e^t<=|y-x|<e^{t+1}})<=Ce^{nt}, this part is <=C∫_{|τ|>=1/2}e^{-|τ|}((|τ|+1)/T)(T+|τ|+1)dτ<=C, because T>=1. ∎

If ψ is supported in {α<=|w|<=β}, then V^ψ_r(fμ)(x)=V^ψ_rμ(x) for e^a/α<=r<=e^b/β. So by (7.2)

(7.6) ∫_{e^a/α}^{e^b/β}|V^ψ_rμ(x)|^2dr/r<=C(ψ)Q_x(F_{a,b,T}(log|.-x|)μ).

**7.4. Lemma (affine minorant).** Let x in Σ, ℓ in R^d, and u(y)>=u(x)+ℓ.(y-x) for all y in Σ. Then Q_x(fμ)<=C(1+|ℓ|) for all cut-offs of 7.3.
*Proof.* By (7.4), (7.5): Q_x(fμ)<=2(n-1)ℓ.∫f^2K(x-y)dμ(y)+C, and by [BR 1.2] and Fubini (F^2 is a superposition of indicator functions with total variation 2) the integral is bounded by 2C_1. ∎

**7.5. Lemma (conical limits).** If x in Σ and sup_{a<b}Q_x(F_{a,b,1}(log|.-x|)μ)<∞, then every blow-up and every blow-down of μ at x is n-homogeneous about 0 and satisfies ∫φ(|y|)y dμ_∞=0 for φ in C_c^∞(0,∞).
*Proof.* By (7.6) ∫_0^∞|V^ψ_rμ(x)|^2dr/r<∞ for every admissible ψ. For μ_{x,r_j}->μ_∞, V^ψ_rμ_{x,r_j}(0)=V^ψ_{rr_j}μ(x)->V^ψ_rμ_∞(0) for every r>0, and ∫_{1/N}^N|V^ψ_rμ_{x,r_j}(0)|^2dr/r->0. So V^ψ_rμ_∞(0)=0 for all r (continuity in r). Use (7.3). ∎

**7.6. Lemma (porosity).** For every η>0 there is λ=λ(η,d,n,c_0,C_0)>0 such that for μ in 𝓡, x in Σ, r>0 there are z in Σ∩B(x,r/2) and s in [λr,r/4] with E(z,s)<=η. Hence S(μ) is porous in Σ, μ(S)=0, H^n(S)=0 and Reg is dense in Σ.
*Proof.* Let x=0, r=1 and χ(x)=(1-|x|)^+. Let f_x=F_{a,0,1}(log|.-x|), a<0. Integrate (7.4) against χ(x)dμ(x). The function f_x(y)^2|y-x|^{-n-1} is symmetric in x,y, so the first term equals (n-1)∬(χ(y)-χ(x))f_x(y)^2|y-x|^{-n-1}(u(y)-u(x))dμdμ, which is <=C∬_{|x|<=4,|y-x|<=e}|y-x|^{1-n}dμdμ<=C. With (7.5): ∫χQ_x(f_xμ)dμ<=C, uniformly in a. By (7.6), for every admissible ψ

(7.7) ∫_{B(0,1/2)}∫_0^{c(ψ)}|V^ψ_rμ(x)|^2(dr/r)dμ(x)<=C(ψ).

Suppose that the lemma fails for some η. Then there are μ_j in 𝓡, 0 in Σ_j, λ_j->0 with E_j(z,s)>η for z in Σ_j∩B(0,1/2), λ_j<=s<=1/4. Let ψ_1,ψ_2,... be the countable family of [RSF, 6.2]. By (7.7) and the pigeonhole principle there are N_j->∞ and r_j with λ_j<=r_j/N_j, N_jr_j->0, such that Σ_{i<=N_j}∫_{B(0,1/2)}∫_{r_j/N_j}^{N_jr_j}|V^{ψ_i}_rμ_j|^2(dr/r)dμ_j<=1/N_j^{n+1} (choose N_j growing slowly: the number of disjoint windows [r/N_j,N_jr] in [λ_j,1] tends to ∞).
By a covering argument there is z_j in Σ_j∩B(0,1/4) such that the same integral over B(z_j,N_jr_j) is <=C N_j^{-n-1}(N_jr_j)^n=CN_j^{-1}r_j^n. Rescale: ν_j=(μ_j)_{z_j,r_j}->ν along a subsequence. For fixed i and R, ∫_{B(0,R)}∫_{1/R}^R|V^{ψ_i}_rν_j|^2(dr/r)dν_j->0, and V^{ψ_i}_rν_j->V^{ψ_i}_rν locally uniformly in (r,y).
So V^{ψ_i}_rν(y)=0 for all y in supp ν, r>0 and i, hence for all admissible ψ, and ν is flat by (7.3). But E_{ν_j}(0,1)=E_j(z_j,r_j)>η, which contradicts (2.2) of [BR].
The consequences: apply the first part with η=ε_2 and Lemma 3.4: each ball B(x,r), x in Σ, contains a ball B(z,δ_0s) with z in Σ, s>=λr that does not meet S. Lebesgue's density theorem for the doubling measure μ gives μ(S)=0. ∎

# 8. Theorem 5 (affine minorant)

**8.1. Lemma (cones).** Let μ in 𝓡 be n-homogeneous about 0 in Σ, with ∫φ(|y|)y dμ=0 for φ in C_c^∞(0,∞), and u its potential with u(0)=0. Then u(λx)=λu(x) for λ>0, and u=0 on Σ.
*Proof.* μ_{0,λ}=μ, so Lemma 3.3(b) gives u(λx)/λ=u(x). Let y in Reg, y != 0. For λ near 1, λy in Σ is close to y, so u(λy)=u(y) by 3.4(ii). Hence u(y)=0. Reg is dense in Σ (Lemma 7.6) and u is continuous. ∎

**8.2. The remainder at conical ends.** For μ in 𝓡, x in Σ and y in Σ\{x} let h_x(y)=∫log(|z-x|/|y-x|)e_x(y,z)dμ(z). By (7.1), (3.1) and |log(q/p)|<=C|y-z|/p for |log(p/q)|<=1 the integral converges absolutely, |h_x(y)|<=C|y-x|^{-n}, and h_x is continuous on Σ\{x}. Put

η_x(t)=∫_{e^t<=|y-x|<e^{t+1}}h_x(y)dμ(y), |η_x(t)|<=C.

*Lemma.* (a) If μ is as in 8.1, then ∫_{1<=|y|<e}h_0(y)dμ(y)=0. (b) Let x in Σ. If all blow-ups and blow-downs of μ at x are as in 8.1, then η_x(t)->0 as t->±∞, and there are cut-offs F_j=F_{a_j,b_j,T_j} with a_j->-∞, b_j->∞, T_j->∞ and I_x(F_j(log|.-x|))->0.
*Proof.* (a) In polar coordinates dμ=r^{n-1}dr dσ(ω), σ a finite measure on S^{d-1} without atoms (n>=2), ∫ω dσ=0. By homogeneity h_0(λy)=λ^{-n}h_0(y), so the integral is ∫h_0(ω)dσ(ω). Fix ω in supp σ. For ω' != ω let g(q)=|ω-qω'|^{1-n}. By Euler's relation (n-1)ω.(ω-qω')|ω-qω'|^{-n-1}=(n-1)g+q g'(q), so
q^{n-1}e_0(ω,qω')=nq^{n-1}g+q^ng'-1=(d/dq)(q^ng-q). Integrate by parts:
∫_0^R log q (d/dq)(q^ng-q)dq=log R·(R^ng(R)-R)-∫_0^R(q^{n-1}g-1)dq, and R^ng(R)-R=(n-1)ω.ω'+O(1/R).
Integrate over ω' with respect to σ (all integrals converge absolutely; ∫ω'dσ=0) and let R->∞:
h_0(ω)=-lim_{R->∞}∫_{|z|<R}(|ω-z|^{1-n}-|z|^{1-n})dμ(z).
By (3.3), and since ∫_{|z|<R}c dμ=0 by the centering, the limit is -(n-1)(u(ω)+A.ω), u(0)=0. As u=0 on Σ, h_0(ω)=(n-1)A.ω for ω in supp σ, and ∫h_0dσ=(n-1)A.∫ωdσ=0.
(b) If t_j->±∞, pass to a subsequence with μ_{x,e^{t_j}}->μ_∞. The kernel log(q/p)e_x(y,z) is continuous off the diagonal, its integrals over |y-z|<θ and over q<θ, q>1/θ are small uniformly for small θ, and {|y|=1},{|y|=e} are μ_∞-null; so η_x(t_j)->∫_{1<=|y|<e}h_0dμ_∞=0 by (a). This proves η_x(t)->0.
On the ramp [b,b+T] of F=F_{a,b,T}, F(log q)-F(log p)=-(log(q/p))/T as long as both arguments are in [b,b+T]. The pairs for which this is violated contribute <=(C/T)∫e^{-|τ|}(1+|τ|)^2dτ<=C/T to I_x(f) (near the diagonal use the factor |y-z|/p). So
I_x(f)=-(2/T)∫_{b<=log p<=b+T}F(log p)h_xdμ+(2/T)∫_{a-T<=log p<=a}F(log p)h_xdμ+O(1/T),
and, F being Lipschitz with constant 1/T, |I_x(f)|<=C(sup_{t>=b}|η_x(t)|+sup_{t<=a}|η_x(t)|)+C/T. Choose T_j->∞, then b_j->∞ and a_j->-∞. ∎

**8.3. Proposition (constant potential).** If (n,d) is good, μ in 𝓡 and u is constant on Σ, then μ is flat.
*Proof.* Let x in Σ. By (7.4) and (7.5) Q_x(fμ)=I_x(f)<=C for all cut-offs. By Lemma 7.5 the blow-ups and blow-downs at x are homogeneous and centred, and their potentials are constant on their supports; so 8.2(b) applies and Q_x(F_j(log|.-x|)μ)=I_x(F_j(log|.-x|))->0 with F_j=1 on [a_j,b_j]↑R. By (7.6) V^ψ_rμ(x)=0 for all r>0 and all admissible ψ. Since x in Σ was arbitrary, μ is flat by (7.3). ∎

**8.4. Proof of Theorem 5.** Let u(y)>=u(x)+ℓ.(y-x) on Σ. By Lemmas 7.4, 7.5 every blow-down μ_∞ of μ at x is homogeneous about 0 and centred. By Lemma 8.1 its potential vanishes on its support, so it is flat by 8.3. By [BR, Theorem 2] μ is flat.
(i) is 8.3. (ii) A measure μ in 𝓡 that is n-homogeneous about a point 0 in Σ is centred: by [BR 1.2] |∫_{1<=|y|<R}K(-y)dμ|=log R |∫ωdσ|<=C_1. So 8.1 and 8.3 apply.
(iii) Suppose there are non-flat μ_j in 𝓡(d,n,c_j,C_j) with C_j/c_j->1. The notion "reflectionless" is invariant under multiplication by constants, so we may take c_j=1, C_j<=2. By [BR, Theorem 2] and scaling we may assume 0 in Σ_j, E_j(0,1)>=ε/2, ε=ε(d,n,1,2). A subsequence converges to μ in 𝓡(d,n,1,2) with μ(B(x,r))=r^n for all x in Σ, r>0 (weak convergence and the bounds for μ_j), and μ is not flat by (2.2) of [BR].
*Claim: u is affine on Σ.* Let 0,x in Σ. For R>2|x| the measures of B(0,R) and B(x,R) agree and their symmetric difference is contained in {R-|x|<=|z|<=R+|x|}, of measure <=CR^{n-1}|x|; on it Φ(x-z)=Φ(Re_1)+O(|x|R^{-n}). So ∫_{B(0,R)}Φ(x-z)dμ(z)=∫_{B(x,R)}Φ(x-z)dμ(z)+O(|x|^2/R)=∫_{B(0,R)}Φ(-z)dμ(z)+O(|x|^2/R), because the integral of a radial function over B(x,R) depends only on the function r->μ(B(x,r)). Insert this into (3.3):
u(x)-u(0)=-x.(∫_{B(0,R)}c dμ+A)+O(|x|^2/R). Letting R->∞ (for R in a sequence along which the bounded vectors ∫_{B(0,R)}c dμ converge, see [BR 1.2]) we get u(x)-u(0)=x.ℓ with ℓ independent of x. This proves the claim. By Theorem 5 μ is flat, a contradiction. ∎

# 9. Theorems 6 and 7 (singular set, boundary modulo 2, connectedness)

**9.1. Proposition (descent).** Let (n,d) be good. For every M>=0 there are K>=2, c>0, depending on d,n,c_0,C_0,M, such that for μ in 𝓡, x in S(μ), ℓ in R^d with |ℓ|<=M and r>0 there is y in Σ with r<=|y-x|<=Kr and u(y)-u(x)-ℓ.(y-x)<=-c|y-x|.
*Proof.* Otherwise, after translation and scaling, there are μ_j in 𝓡, 0 in S(μ_j), ℓ_j->ℓ with u_j(0)=0 and u_j(y)>=ℓ_j.y-|y|/j for y in Σ_j, 1<=|y|<=j. Let μ_j->μ along a subsequence. Then 0 in S(μ) by 3.5(a), so μ is not flat, and u(y)>=ℓ.y for y in Σ, |y|>1. A blow-down μ_∞ of μ at 0 satisfies u_∞(y)>=ℓ.y on Σ_∞ and u_∞(0)=0. By Theorem 5 it is flat, so μ is flat, a contradiction. ∎

Two consequences (take ℓ=0 and small r):

(9.1) *a point of Σ at which u|_Σ has a local minimum is regular;*
(9.2) *if x in S, there are y_j in Σ, y_j->x, such that the numbers u(y_j)<u(x) are pairwise distinct.*

**9.2. Lemma.** u|_S has no local minimum.
*Proof.* Suppose x in S and u>=u(x) on S∩B(x,2r). Take y_j from (9.2) with |y_j-x|<r and A_j={z in Σ∩B(x,2r): u(z)=u(y_j)}. A_j does not meet S; so A_j ⊂ Reg is relatively open in Σ (3.4(ii)) and closed in B(x,2r). By 5.3(b), H^n(A_j)>=cr^n. The A_j are disjoint subsets of Σ∩B(x,2r), a set of finite H^n measure, a contradiction. ∎

**9.3. The boundary modulo 2.** By 7.6 H^n(S)=0; so for every ball B the set Σ∩B is, up to a null set, a bounded subset of Reg and defines a rectifiable n-chain modulo 2. Its boundary ∂[Σ] is a well defined flat (n-1)-chain on every ball, supported in S. For a ball B let ||∂[Σ]||(B) in [0,∞] be its mass in B.

*Lemma.* (a) If H^{n-1}(S∩B(x,r))<∞, then ||∂[Σ]||(B(x,r'))<∞ for r'<r. (b) Suppose ||∂[Σ]||(B)<∞, B a ball. For a.e. c in R the set Σ^{<c}={y in Σ: u(y)<c} satisfies ∂[Σ^{<c}]=(∂[Σ])⌞{u<c} in B. (c) If μ_j->μ in 𝓡, then [Σ_j]->[Σ] and ∂[Σ_j]->∂[Σ] in the flat topology on compact sets.
*Proof.* (a) All restrictions and slices are taken in the open set B(x,r)\S, in which [Σ] has locally finite mass and no boundary. Let θ>0. Cover S∩B̄(x,r') by finitely many balls B(y_i,r_i), y_i in S, r_i<=θ, B(y_i,2r_i) ⊂ B(x,r), Σr_i^{n-1}<=C(H^{n-1}(S∩B(x,r))+1). By (F3) and H^n(Σ∩B(y_i,2r_i))<=Cr_i^n choose r_i' in (r_i,2r_i) such that the slice of Σ by ∂B(y_i,r_i') has mass <=Cr_i^{n-1}. Let W=∪B(y_i,r_i'). In B(x,r') the chain [Σ\W] has boundary only on ∂W, of mass <=CΣr_i^{n-1}, because Σ\W stays away from S. As θ->0, M([Σ∩W])<=CΣr_i^n->0, so ∂[Σ\W]->∂[Σ] as flat chains in B(x,r'). The mass is lower semicontinuous.
(b) For a.e. c, ∂([Σ]⌞{u<c})=(∂[Σ])⌞{u<c}+⟨[Σ],u,c⟩, and the slices satisfy ∫M(⟨[Σ],u,c⟩)dc<=∫|∇^Σu|dH^n=0, because u is locally constant on Reg.
(c) Near a point z of Reg(μ), (2.2) of [BR] and Lemma 3.4 show that for large j Σ_j is, in a fixed ball B(z,s), a C^1 graph over a part of T_z with small Lipschitz constant, and these graphs converge uniformly to the graph Σ; so [Σ_j]->[Σ] near z. The masses of [Σ_j] and [Σ] in the θ-neighbourhood of S(μ) in a fixed ball are arbitrarily small for small θ and large j, because μ(S(μ))=0 and μ_j->μ weakly. ∂ is continuous in the flat topology. ∎

**9.4. Lemma.** If ∂[Σ]=0 in a ball B, then S∩B=∅.
*Proof.* Let x in S∩B, B(x,r) ⊂ B. By (9.2) there are infinitely many disjoint open intervals J_i, whose end points are generic in the sense of 9.3(b), and points y_i in Σ∩B(x,r/2) with u(y_i) in J_i. Let A_i={y in Σ∩B(x,r): u(y) in J_i}. By 9.3(b) ∂[A_i]=0 in B(x,r). Let a_i(s)=H^n(A_i∩B(y_i,s)), 0<s<r/2; it is positive, since a neighbourhood of y_i in Σ is contained in A_i. For a.e. s ∂[A_i∩B(y_i,s)] is a slice of mass <=a_i'(s).
By Theorem 2 (applied to A_i∩B(y_i,s)∩Reg) and (F4), a_i(s)<=Ca_i'(s)^{n/(n-1)}, hence a_i(r/2)>=cr^n, as in 5.3. The A_i are disjoint, a contradiction. ∎

**9.5. Lemma.** If ||∂[Σ]||(B)<∞ for a ball B, then S∩B=∅.
*Proof.* By 9.4 we may suppose that T:=∂[Σ]⌞B != 0. A flat chain modulo 2 of finite mass is rectifiable ([Fle66, Theorem 10.1]). So there are a point y in S∩B (||T||-a.e. point has the property) and an (n-1)-dimensional subspace V such that (T-y)/ρ->[V] as flat chains on compact sets, as ρ->0. Let μ_∞ be a blow-up of μ at y, Σ_∞ its support, u_∞ its potential. By 9.3(c) ∂[Σ_∞]=[V]. So V ⊂ S(μ_∞), since ∂[Σ_∞]=0 near regular points; and by 9.4 for μ_∞, S(μ_∞) has no point outside of V. Hence S(μ_∞)=V.
By 9.3(b) for μ_∞, for a.e. c, ∂([V]⌞{u_∞<c})=∂∂[Σ_∞^{<c}]=0, and by the constancy theorem in V the set V∩{u_∞<c} is null or of full measure in V. As u_∞ is continuous, it is constant on V=S(μ_∞). This contradicts Lemma 9.2 for μ_∞. ∎

**9.6. Proof of Theorem 6.** (a) Let x in S, r>0. By 9.5 ||∂[Σ]||(B(x,r))=∞, and then H^{n-1}(S∩B(x,r))=∞ by 9.3(a) (with r/2 in place of r'). (b) If ||∂[Σ]||(B)<∞ for all balls, then S=∅ by 9.5. *If S=∅, then μ is flat:* now ∂[Σ]=0. Let μ_∞ be a blow-down of μ. By 9.3(c) ∂[Σ_∞]=0, and by 9.4 S(μ_∞)=∅. By 3.5(b) μ is flat. (c) If μ is not flat, then S != ∅ by (b), and (a) applies.
*The examples in (b).* If Σ=f(R^n) with f bi-Lipschitz (or f locally Lipschitz, injective and proper), then [Σ]=f_#[R^n], so ∂[Σ]=f_#∂[R^n]=0. The same holds locally if Σ is a closed set that is locally the image of an open subset of R^n under a bi-Lipschitz map (a properly embedded Lipschitz submanifold). ∎

*Remark 9.7 (other coefficients).* Let G be a finite abelian group with the norm |g|=1 for g != 0. The proofs of Theorem 2 and of 9.3–9.6 work with chains with coefficients in G (Fleming; White) if one replaces [Σ] by g[Σ] with a function g: Reg->G\{0} that is locally constant with respect to local orientations of Reg; for limits one uses that G is finite. So μ is flat if Σ carries such a G-cycle. For example, a set in which exactly three sheets meet along each edge of locally finite measure is covered with G=Z/3 whenever the sheets can be oriented consistently. (I use this remark nowhere.)

**9.8. Proof of Theorem 7(a) (components of Σ).** It is enough to prove: *for c in R∪{+∞} the closed set Σ_c={x in Σ: u(x)<=c} has no non-empty compact relatively open subset.* [If a component of Σ_c were contained in an open ball B, then in the compact space Σ_c∩B̄ the component of one of its points x would be the intersection of the relatively clopen sets that contain x; so one of these sets would not meet ∂B, and it would be a compact relatively open subset of Σ_c.]
Let K be such a subset, m=min_Ku, K_0={x in K: u(x)=m}. If m<c, a neighbourhood of K_0 in Σ is contained in K, so every x in K_0 is a local minimum of u|_Σ. If m=c, then K_0=K, and every y in Σ near a point x of K satisfies u(y)>c or y in K; again x is a local minimum of u|_Σ. By (9.1) K_0 ⊂ Reg. Near a point of K_0, u=m on Σ, and these points of Σ belong to K_0. Hence K_0 is compact, relatively open in Σ and contained in Reg. This contradicts Corollary 5.3(a). ∎

**9.9. Lemma (S depends continuously on μ).** If μ_j->μ in 𝓡 and y in S(μ), then there are y_j in S(μ_j) with y_j->y.
*Proof.* Otherwise there are s>0 and infinitely many j with S(μ_j)∩B(y,4s)=∅. Choose y_j in Σ_j, y_j->y. For every value t the set {z in Σ_j∩B(y_j,2s): u_j(z)=t} is contained in Reg(μ_j), relatively open in Σ_j and closed in B(y_j,2s); if it meets B(y_j,s), its H^n measure is >=cs^n by 5.3(b). So u_j takes at most C values on Σ_j∩B(y_j,s). As u_j->u locally uniformly (after adding constants) and points of Σ are limits of points of Σ_j, u takes at most C values on Σ∩B(y,s/2). So u is constant on Σ near y, and y is regular by (9.1), a contradiction. ∎

**9.10. Proof of Theorem 7(b) (descent inside S).** *There are K,c>0, depending on d,n,c_0,C_0, such that for x in S, r>0 there is y in S with r<=|y-x|<=Kr and u(y)<=u(x)-c|y-x|.* Otherwise there are μ_j in 𝓡, 0 in S(μ_j), u_j(0)=0 and u_j(y)>=-|y|/j for y in S(μ_j), 1<=|y|<=j. A limit μ satisfies 0 in S(μ) (3.5(a)), so it is not flat, and u>=0 on S(μ)\B̄(0,1) by 9.9. A blow-down μ_∞ of μ at 0 satisfies 0 in S(μ_∞) by 3.5(b), and u_∞>=0=u_∞(0) on S(μ_∞) by 9.9. This contradicts Lemma 9.2.
*Components of S.* By 9.2 S has no non-empty compact relatively open subset; as in 9.8 all components of S are unbounded.
*[u(x)-cr,u(x)] ⊂ u(S∩B̄(x,r)) for x in S, r>0, with a smaller constant c; hence H^1(S∩B̄(x,r))>=cr/L.* Let 2c' be the constant c above, t in (u(x)-c'r/2,u(x)), and suppose that t is not a value of u on the compact set S_1=S∩B̄(x,r). Let y_0 minimize u(y)+c'|y-x| on the compact set {y in S_1: u(y)>=t}, which contains x. Then c'|y_0-x|<=u(x)-t<c'r/2 and u(y_0)>t. By the first part with a small radius there is y in S close to y_0, y != y_0, with u(y)<=u(y_0)-2c'|y-y_0|, y in S_1 and u(y)>t. But then u(y)+c'|y-x|<=u(y_0)+c'|y_0-x|-c'|y-y_0|, a contradiction. ∎

# 10. Bearing on the question, and what stays open

**10.1.** N051 asks whether every measure in 𝓡(d,n,c_0,C_0) is flat; N052(b) is the same question inside the classification problem. The case n=1 is known (Jaye–Nazarov), n=d-1 is Theorem 1 of `targets/constant-potential-flat`. For 2<=n<=d-2 this file reduces the question, for good pairs, to the exclusion of large singular sets at infinity:

**Missing lemma.** *There is no μ in 𝓡(d,n,c_0,C_0), 2<=n<=d-2, with 0 in S(μ) and H^{n-1}(S(μ)∩B(x,r))=∞ for all x in S(μ), r>0.*

For good pairs the missing lemma is equivalent to a positive answer (Theorem 6(c); translate a point of S to 0). Any of the following would be enough (good pairs):
- (L1) a bound μ({x in B(0,1): dist(x,S)<δ})<=Cδ for all δ>0 and all μ in 𝓡 (this gives H^{n-1}(S∩B)<∞). The porosity (7.6) gives only the power δ^{c} with a small c>0;
- (L2) the boundary modulo 2 of Σ is always zero, or always of locally finite mass;
- (L3) at every point x of S some affine function supports u|_Σ from below at x along one sequence of scales tending to 0 or ∞ (Theorem 5 applied to a limit).

**10.2. Picture of a hypothetical counterexample.** By Theorems 6 and 7 it and its blow-downs are "foams": regular sheets of all sizes, on each of which u is constant, which are attached along (n-1)-dimensional edges to a closed set S of dimension in [n-1,n); every edge is an accumulation set of sheets with other values of u; the total mass of the edges is infinite near every point of S; and from every point of S one can descend inside S at a linear rate, at all scales. Seen from a point of S the measure is not close to a cone at any scale (Lemma 7.5 and Theorem 5).
In dimension n=1 such a set does not exist, because then H^1(S)=0 (S is null for μ), while the argument of 9.10 gives H^1(S∩B)>0.

**10.3. What was tried and why it fails.**
1. *A maximum principle for |∇u|^2.* For n=d-1 this function is subharmonic across Reg and gives the theorem. For m=d-n>=2, (1/2)Δ|∇u|^2=|D^2u|^2+(m-1)∇u.∇∫|X-y|^{-n-1}dμ has no sign; the corresponding quadratic form in μ, with centre X off Σ, is not positive on positive measures.
2. *Extremal densities.* P(x,r)=r∫(|x-y|^2+r^2)^{-(n+1)/2}dμ(y)=∂_ru(x,r) (u extended to R^{d+1}) satisfies Δ_TP+P_rr<=0 for every n-plane T ⊂ R^d, with equality only for flat μ supported in T. So P has no interior minimum on T×(0,∞). On Σ×(0,∞) there is the additional term H.∇P, H the mean curvature of the sheet, and its sign at an extremal point is not controlled.
The same happens for the maximum of (u(x,r)-u(x))/r. A proof by a quadratic certificate "positive semidefinite + pointwise non-negative kernel" is impossible for such one-sided extremal problems when n>=2, because any two points lie in an n-plane through the centre.
3. *Averages over Σ of the identity (7.4)* are circular: by antisymmetry the first term disappears, and one obtains only the Carleson condition behind Lemma 7.6.
4. *Exit times.* By Theorem 1 u(x)<=E u(X_τ) for (n+1)-dimensional controlled diffusions. This contradicts 9.1 if from every x in S the set {u<=u(x)-cr} is hit before leaving B(x,r) with probability >=1-o(1); the known geometry of S gives only a positive probability.
5. *Energy identity with two exponents* (`targets/reflectionless-square-function`): at density dimension n the main term diverges and the finite part has no sign.
6. *Counterexamples.* Products with R^{n-1} reduce to n=1 and are flat. Cones are flat (good pairs). For n=2, d=4 unions of orbits {|z_1|=a_i,|z_2|=b_i} of the torus, periodic under a dilation: the two scalar force components on each orbit were computed with elliptic integrals (`code_A/torus_forces.py`, `code_A/torus_search.py`); with 1 to 4 orbits per period and densities bounded below no equilibrium was found, the forces always point outward. [numerical, not a proof]

# 11. Literature

Searched 03:12–03:13 PT on 22 December 2026 (six queries), after Sections 3–9 were written. No result from a public copy of this repository appeared.

- *The question.* Jaye–Nazarov, arXiv:1309.6661, Question 1.2(2); Tolsa, arXiv:2607.16457 (ICM 2026 survey), Question 4.10: for 2<=n<=d-1 the answer is not known even for AD-regular measures (read in the text). n=1: Jaye–Nazarov, Lecture Notes in Math. 2116 (2014) 199–229. Their definition requires in addition that the Riesz transform is bounded on L^2(μ); here this is not assumed, so the class is not smaller.
- *Nearest results.* Chen–Liu–Liu, arXiv:2609.32179 (September 2026; read: abstract, introduction, statements of Theorems 1.1–1.4). Theorem 1.1: a reflectionless measure with finite orthogonal energy relative to an n-plane P lies in a translate of P. Theorem 1.2: flatness for Lipschitz graphs of φ with finite homogeneous H^{1/2} seminorm and density in a_∞+L^2. Theorem 1.3: flatness if the measure is flat outside a ball.
  Theorem 6(b) contains the graph case for AD-regular measures and good pairs without any assumption on φ or on the density at infinity (Theorem 1.2 there has no restriction to good pairs). For n=d-1 the graph case is contained in `targets/constant-potential-flat`.
- *N046.* The preprint DOI 10.83295/x64v-efgw (October 2026) proves uniform rectifiability for all 2<=n<=d-2. Together with the L^2 boundedness it would give Lemma 7.6 for all pairs; it is not used here.
- *Plurisubharmonicity.* The notion (n+1)-plurisubharmonic (sum of the n+1 smallest eigenvalues of the Hessian >=0), its characterization by restriction to planes and minimal submanifolds, and the fact that the kernels -|x|^{2-p} are p-plurisubharmonic are due to Harvey and Lawson, arXiv:1111.3895 (Indiana Univ. Math. J. 62 (2013) 149–169), Proposition 2.3 and Theorem 2.12. So the first part of Theorem 1 is a direct observation; its use for reflectionless measures was not found.
- *Monotonicity formula.* Alt–Caffarelli–Friedman, Trans. Amer. Math. Soc. 282 (1984) 431–461; case of equality: Caffarelli–Karp–Shahgholian, Ann. of Math. 151 (2000) 269–292, quoted from Petrosyan's lecture notes [Pet11], Theorems 2.1 and 2.3 (read; the originals were not read). The linear form in the case of equality is derived in 6.1.
- *Chains.* Fleming, Trans. Amer. Math. Soc. 121 (1966) 160–186, Theorem 10.1 (read): over a finite group every flat chain of finite mass is rectifiable. White, Ann. of Math. 150 (1999) 165–184.
- *Quasi-minimal sets*: David–Semmes, Mem. Amer. Math. Soc. 687 (2000). Theorem 2 is a homological version relative to the boundary; I did not find it for supports of reflectionless measures.

*Reference keys.* [BR] `targets/constant-potential-flat/blind_reconstruction_A.md`, md5 71f21cd24cbeeb1fb0df4247ee0e3d44. [CF] `targets/constant-potential-flat/constructor_A.md`, md5 1a49dee919d4feaf073ec4914068af4d (Theorem 1; second proof in [BR], Section 5). [RSF] `targets/riesz-square-function/constructor_A.md`, md5 6593ef59e9e1102d79dca4d929e73e71.
[ACF84] H. W. Alt, L. A. Caffarelli, A. Friedman, Trans. Amer. Math. Soc. 282 (1984) 431–461. [CKS00] L. A. Caffarelli, L. Karp, H. Shahgholian, Ann. of Math. (2) 151 (2000) 269–292. [Pet11] A. Petrosyan, Monotonicity formulas and obstacle type problems, lecture notes, Berkeley, January 2011. [Fle66] W. H. Fleming, Trans. Amer. Math. Soc. 121 (1966) 160–186. [Federer] H. Federer, Geometric Measure Theory, Springer 1969, 4.2.26 (chains modulo ν).

**Verdict.** Theorems 2–7: NEW AS FAR AS WE CAN TELL (short search). Theorem 1: the inequality is immediate from Harvey–Lawson; the equality statement is new only through the codimension one theorem.

# 12. Steps an auditor should attack first

1. Lemma 7.2 (exact identity (7.4)): the principal value argument and the cancellation of the tail terms with (3.2).
2. Lemma 8.2(a): the computation ∫h_0dσ=0 for cones with vanishing potential, including the integration by parts and the use of ∫ω dσ=0. This is what makes the constant potential case work.
3. Theorem 2, Steps 1–3: the first variation bound (F2) for minimizers modulo 2, ∇u_ε->0 on Reg, and the lower density bound of M at points of A\Y*.
4. Lemma 9.5: the blow-up at a rectifiability point of ∂[Σ], the identity S(μ_∞)=V, and 9.3(c).
5. The import (7.2) from [RSF]: Q_x(ν)>=0 for finite measures supported away from x, and the comparison with square functions.
6. Theorem 3: strong convergence of gradients and the case of equality.

# 13. Proposed sheet text (LaTeX), for N051 and N052(b)

```latex
\paragraph{Our progress, codimension at least two (22 December 2026; internal, not refereed).}
Let $2\le n\le d-2$ and let $\mu$ be an $n$-AD-regular reflectionless measure for the $n$-Riesz transform in $\mathbb R^d$, $\Sigma=\operatorname{supp}\mu$, and let $S\subset\Sigma$ be the closed set of points at which $\Sigma$ is not close to an $n$-plane at any small scale.
Call $(n,d)$ \emph{good} if $\min(n,d-n)\le 3$ or $d\le 11$.

\begin{theorem} Let $(n,d)$ be good.
(a) If the boundary modulo $2$ of $\Sigma$ has finite mass in every ball, then $\mu=c\mathcal H^n|_L$ for an affine $n$-plane $L$ and $c>0$. In particular this holds if $\Sigma$ is a Lipschitz graph, a bi-Lipschitz image of $\mathbb R^n$ or a properly embedded Lipschitz submanifold, if $S=\emptyset$, or if $\mathcal H^{n-1}(S\cap B)<\infty$ for every ball $B$.
(b) If $\mu$ is not flat, then $S\ne\emptyset$ and $\mathcal H^{n-1}(S\cap B(x,r))=\infty$ for all $x\in S$, $r>0$.
(c) $\mu$ is flat if its potential is constant on $\Sigma$, if $\mu$ is a cone, or if $\mu(B(x,r))$ is comparable to $r^n$ with constants whose ratio is close to $1$.
\end{theorem}

\begin{theorem} For all $2\le n\le d-1$: the normalized potential $u=-\frac1{n-1}\int|x-y|^{1-n}d\mu(y)$ is subharmonic on every affine $(n+1)$-plane; if $A\subset\Sigma\setminus S$ is bounded and $Y$ is an $n$-chain modulo $2$ with $\partial Y=\partial[A]$, then $\mathcal H^n(A)\le C\,\mathbf M(Y)$; and $\mu$ is flat if, for some affine function $q$ and some affine $(n+1)$-plane $F$, the set $\{u+q>0\}\cap F$ is not connected. If $d=n+2$ and $\Sigma$ lies in a half-space, then $\mu$ is flat.
\end{theorem}

\emph{Idea.} The potential $u$ is locally constant on the regular part of $\Sigma$ and increases at a linear rate away from it. Filling a piece of $\Sigma$ by an area minimizing $(n+1)$-chain and using that $u$ is subharmonic on it shows that $\Sigma$ is quasi-minimal relative to its own boundary modulo $2$; so sheets without boundary have large mass and $u$ takes only finitely many values on them.
On the other hand a quadratic form that is positive for good pairs shows that $u|_\Sigma$ has no local minimum at a singular point. Both facts together exclude singular points at which the boundary has finite mass.

\emph{Still open:} measures whose singular set has infinite $(n-1)$-dimensional measure in every ball centred on it; and pairs that are not good.

% bibliography entries
\bibitem{Fle66} W.~H.~Fleming, Flat chains over a finite coefficient group, Trans. Amer. Math. Soc. 121 (1966), 160--186.
\bibitem{HL13} F.~R.~Harvey and H.~B.~Lawson, Jr., $p$-convexity, $p$-plurisubharmonicity and the Levi problem, Indiana Univ. Math. J. 62 (2013), 149--169; arXiv:1111.3895.
\bibitem{ACF84} H.~W.~Alt, L.~A.~Caffarelli and A.~Friedman, Variational problems with two phases and their free boundaries, Trans. Amer. Math. Soc. 282 (1984), 431--461.
\bibitem{CLL26} L.~Chen, H.~Liu and H.~Liu, Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs, arXiv:2609.32179.
```

## Errata after the audit (22 December 2026)

Added after the hostile audit (`audit_hostile_A.md`: Theorems 1–5 and 7 VALID, Theorem 6 VALID WITH FIXES, no gap) and the blind reconstruction (`blind_reconstruction_A.md`, level 1: all claims VALID). The text above is not changed; its md5 was 155356b7b1629b2feb2654d17df8f5ab. No proof changes. Where these lines differ from the text above, they replace it.

1. **(F1) Overlap with `targets/constant-potential-flat/constructor_A2.md`** (Theorems A–D there, verified). Contained in that file: Theorem 5 in the stronger form "u is bounded below on Σ by an affine function" (no touching point is needed); the case C_0<=(1+ε)c_0 with ε=ε(n,d), for all pairs; the cases S=∅ and H^{n-1}(S∩B)<∞ of Theorem 6(b); the statement on compact pieces after Theorem 2 (there with H^{n-1}(Z∩S)=0 instead of Z∩S=∅); (9.1); and the inequality in Theorem 1. New in the present file: Theorem 2 as a quantitative inequality, Theorem 3, Theorem 4(i), Theorem 6(a),(c) at every point of S, Theorem 6(b) for boundaries that are only assumed to have locally finite mass, Theorem 7. (Corrected, see `audit_hostile_A2.md`, Section 10: Theorem D(e) of that file says that μ is flat if ∂[Σ]=0. This covers Lipschitz graphs, bi-Lipschitz images of R^n and Lipschitz submanifolds, which are not mentioned there.)
2. **(F2) Definition in 9.3.** For a flat chain T and an open ball B, ||T||(B) is the infimum of liminf_j M(T_j⌞B) over all sequences of chains T_j of finite mass that converge to T in the flat norm on the compact subsets of B. With this definition the mass is lower semicontinuous (used in 9.3(a)). If ||T||(B)<∞, then T⌞B' is a flat chain of finite mass for almost every smaller concentric ball B', and Fleming's theorem applies to it (used in 9.5).
3. **(F3) Theorem 1, credit.** That -|x-p|^{1-n} is subharmonic on (n+1)-dimensional minimal submanifolds is classical: E. F. Beckenbach and T. Radó, Trans. Amer. Math. Soc. 35 (1933), 648–661 (surfaces in R^3); J. Choe, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 17 (1990), 583–593, Lemma 2. For functions whose Hessian has a nonnegative trace on all p-planes: F. R. Harvey and H. B. Lawson, Indiana Univ. Math. J. 62 (2013), 149–169.
4. **(F4) Theorem 4(ii).** The case "Σ lies in a half-space" follows from item (4) of the sheet N052 (the closed convex hull of Σ is an affine subspace) together with the case n=d-1. New are the asymptotic version and part (i).
5. **(F5) μ(S)=0 and porosity (Theorem 6, Lemma 7.6), credit.** Both follow from uniform rectifiability, which is known for these measures (Theorem 5(a) of [RSF] for good pairs; the solution of problem N046 for all pairs). The direct proof in 7.6 stays.
6. **(F6) Section 10.3, item 6.** The unions of torus orbits {|z_1|=a_i, |z_2|=b_i} are excluded by Corollary 5.3(a), for all pairs: every orbit is a compact relatively open subset of Σ that consists of regular points. No computation is needed.
7. **(F7) References.** For 3.1 and 3.4 see also `paper/flat-reflectionless-measures` (Lemmas 2.1–2.3, 2.5, Corollary 3.5, Lemma 5.1). For 5.1: Fleming 1966, (7.5), (7.6), (10.1); B. White, *The deformation theorem for flat chains*, Acta Math. 183 (1999), 255–271, Theorem 3.1.
8. **(F8) Section 13 (sheet text)** is superseded by the text on the sheets N051 (Theorem 4 there) and N052 (Theorem 4 there). In particular: Y is a *rectifiable* n-chain *with compact support*; the integral for u diverges, and u is the Lipschitz function whose gradient off Σ is the Riesz transform of μ, renormalized at infinity so that it vanishes on Σ in the weak sense.
9. **From the blind reconstruction (`blind_reconstruction_A.md`; no correction, simpler proofs).** (a) μ(S)=0, the porosity of S and the density of Reg hold for all pairs 2<=n<=d-1, by an elementary argument (7.4 there): touching balls and descent of the dimension of the smallest subspace that contains the support, as in Nazarov–Tolsa–Volberg, Acta Math. 213 (2014), 237–321 (Section 10 of arXiv:1212.5229). (b) Theorem 6(b) follows from one lemma (7.1 there): if ∂[Σ]=0 or ∂[Σ]=[V] with an (n-1)-plane V, then u takes only finitely many values on Σ, so μ is flat by Theorem 5. The sheet N051 follows this proof. (c) In Theorem 7(b) one has H^1(S∩B(x,r))>=r, because the component of S that contains x is unbounded.
