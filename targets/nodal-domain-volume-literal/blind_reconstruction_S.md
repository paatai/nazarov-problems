Curated by Paata Ivanisvili

# N093, printed question: blind reconstruction (Theorems 1, 2, 3 of the statements file)

Level 1. Input: `blind_inputs/n093_blind_statements.md` (md5 3aec7144861b5455d84d0fad67dd7608). Started: see `n093_blind_started.txt`.

## Status table

| Claim | Verdict |
|---|---|
| Theorem 1 | PROVED as formulated (level 1), Sections 1–3 |
| Theorem 2 | PROVED as formulated (level 1; Alexander's theorem used as allowed), Sections 4–6 |
| Theorem 3 | PROVED as formulated (level 1; quoted percolation theorem used as allowed), Section 7 |
| Does it answer the printed sentence? | Yes, negatively, in the generality in which it is printed; details and limits in Section 8 |

## Plan (level 1; complete proofs follow)

- Theorem 1: F(x₁,x') = Σ_j c_j[ξ_j(x₁)cos(2πλ_j·x') + η_j(x₁)sin(2πλ_j·x')], ξ_j, η_j i.i.d. processes on ℝ with covariance exp(−s²). ρ sits on
 countably many lines ℝ×{±λ_j}, no atoms. (A): F(0,x') has constant sign if |c₀ξ₀(0)| beats the rest. (B): with probability p_j > 0,
 depending only on the amplitudes c and not on the frequencies, the block of frequency 1/L_j dominates and makes a cell of volume ≍ L_j^{m−1}.
 First choose the amplitudes, then the L_j, so slowly that ω ≤ p_j beyond the previous volume.
- Theorem 2: F = Σ_i a_iF_i(x/L_i), F_i i.i.d. smooth isotropic fields with finite range of dependence and covariance ≥ 0. Boundedness: Alexander's
 theorem, ergodicity and the symmetry F → −F. Tail: on the event that the slow part exceeds a large K the fast part percolates above −K; two-scale Peierls
 argument, uniform as the last scale tends to infinity.
- Theorem 3: translation invariance and countability; infinite volume from sup|∇F| = O(√log).

## 0. Conventions and one auxiliary process

{F(0)=0} has probability 0. x ∈ G₀ iff there is a polygon from 0 to x on which F ≠ 0; since {F≠0} is open, polygons with rational vertices
suffice, so 1_{x∈G₀} is jointly measurable and vol(G₀) is a random variable.

**Lemma 0.** Let ξ(s) := e^{−s²} Σ_{n≥0} ζ_n (√2 s)^n/√(n!), ζ_n i.i.d. N(0,1). A.s. ξ is an entire function of s ∈ ℂ, E ξ(s)ξ(t) = e^{−(s−t)²} for real s,t,
M(r) := E sup_{|s|≤r}|ξ(s)| < ∞ for every r (s complex). Its spectral measure is ρ₁ = √π e^{−π²τ²}dτ. For every u ∈ C[−1,1] and δ > 0,
P{sup_{[−1,1]}|ξ−u| < δ} > 0. (0.1)
*Proof.* E|ζ_n| ≤ 1 gives M(r) ≤ e^{r²}Σ(√2r)^n/√(n!) < ∞, hence convergence. Covariance: e^{−s²−t²}Σ(2st)^n/n! = e^{−(s−t)²}. The Fourier transform of ρ₁
is a Gaussian integral. (0.1): by Weierstrass there is p(s) = Σ_{n≤N}b_n(√2s)^n/√(n!) with |e^{−s²}p−u| < δ/3 on [−1,1]; enlarging N (b_n = 0 for the new n) we
have |Σ_{n>N}…| < δ/3 on [−1,1] with probability ≥ ½; independently |ζ_n−b_n| < δ' for all n ≤ N with positive probability. ∎

## 1. Theorem 1: construction

d := m−1 ≥ 1, x = (s,y) ∈ ℝ×ℝ^d. For λ ∈ ℝ^d put Ξ^λ(s,y) := ξ(s)cos(2πλ·y) + η(s)sin(2πλ·y), ξ, η independent copies of the process of Lemma 0. Ξ^λ has covariance
e^{−s²}cos(2πλ·y) and spectral measure ρ₁⊗½(δ_λ+δ_{−λ}). Let γ := (ε/(2m+2))², {κ_i}_{i≥1} an enumeration of ℚ^d, α_i := γ2^{−i}e^{−|κ_i|²}, β_j := γ2^{−j}. For numbers
L_j ≥ 1 (chosen in Section 3) let, with all terms independent,
 F := ξ₀(s) + Σ_{i≥1} α_i Ξ_i^{κ_i} + Σ_{j≥1} β_j Σ_{i=1}^d Ξ_{j,i}^{e_i/L_j}. (1.1)

**Lemma 1.** For every choice of L_j ≥ 1, F is a centred stationary Gaussian function whose paths extend to entire functions on ℂ^m; |k(x)| ≤ k(0)e^{−x₁²};
(ρ1)–(ρ4) hold and spt ρ = ℝ^m.
*Proof.* For complex |s| ≤ r, |y| ≤ r: |Ξ^λ| ≤ (|ξ(s)|+|η(s)|)e^{2π|λ|r}. So the expected sum of the suprema of all terms of (1.1) over this set is at most
2M(r)[1+γΣ_i2^{−i}e^{−|κ_i|²+2π|κ_i|r}+γd e^{2πr}] < ∞: a.s. locally uniform convergence on ℂ^m. The covariance is
 k(s,y) = e^{−s²}[1+Σ_iα_i²cos(2πκ_i·y)+Σ_jβ_j²Σ_i cos(2πy_i/L_j)], so |k| ≤ e^{−s²}k(0).
ρ = ρ₁⊗σ with σ = δ₀+Σ_i½α_i²(δ_{κ_i}+δ_{−κ_i})+Σ_{j,i}½β_j²(δ_{e_i/L_j}+δ_{−e_i/L_j}), a finite measure with ∫|λ'|⁴dσ < ∞. (ρ1): |λ|⁴ ≤ 2τ⁴+2|λ'|⁴. (ρ2): ρ₁ has no atoms, so
ρ({(τ,λ')}) = ρ₁({τ})σ({λ'}) = 0. ρ₁ has a positive density and ℚ^d is dense, so spt ρ = ℝ^m and (ρ3) holds. (ρ4): μ := ½Σ_{i≤m}(δ_{e_i}+δ_{−e_i})−(m−1)δ₀ is Hermitian with
finite support, its Fourier transform is Σ_{i≤m}cos(2πx_i)−(m−1); D := (−½,½)^m. At 0 it is 1; on ∂D some |x_i| = ½, so it is ≤ (m−1)−1−(m−1) = −1. ∎

## 2. Theorem 1 (A) (for every choice of the L_j ≥ 1)

Let A(s) := Σ_iα_i(|ξ_i(s)|+|η_i(s)|) + Σ_{j,i}β_j(|ξ_{j,i}(s)|+|η_{j,i}(s)|). By (1.1), |F(s,y)−ξ₀(s)| ≤ A(s) for ALL y ∈ ℝ^d. E A(0) ≤ 2γ(1+d) = 2mγ, so
P{A(0) > √γ} ≤ 2m√γ, and P{|ξ₀(0)| ≤ 2√γ} ≤ 2√γ. Hence with probability ≥ 1−(2m+2)√γ = 1−ε
 |F(0,y)| ≥ √γ for all y ∈ ℝ^d. (2.1)
Let B := sup_{|s|≤1, y∈ℝ^d}|∂_sF(s,y)|. By Cauchy's estimate sup_{|s|≤1}|ξ'(s)| ≤ sup_{|s|≤2}|ξ(s)|, so E B ≤ 2M(2)(1+γ+γd) < ∞ and B < ∞ a.s. On the event (2.1), F has no zero
in the slab {|s| < min(1, √γ/(B+1))}×ℝ^d. The slab is connected, contains 0 and has infinite volume, so vol(G₀) = ∞. This proves (A). ∎

## 3. Theorem 1 (B)

Φ(s,u) := Σ_{i=1}^d cos(2πu_i) − (d−1) − (d+2)s². Then Φ(0,0) = 1; if |s| = 1, then Φ ≤ d−(d−1)−(d+2) ≤ −1; if u ∈ ∂[−½,½]^d, then Φ ≤ (d−1)−1−(d−1) = −1. Fix
b = b(d) ∈ (0,½) with Φ ≥ ½ for |s| ≤ b, max|u_i| ≤ b.
For j ≥ 1 let 𝓔_j be the event that for all s ∈ [−1,1] and 1 ≤ i ≤ d
 |ξ₀(s)+β_j(d−1+(d+2)s²)| ≤ β_j/16, |ξ_{j,i}(s)−1| ≤ 1/(16d), |η_{j,i}(s)| ≤ 1/(16d), A_j(s) ≤ β_j/16,
where A_j is the sum A without the terms with β_j.
*(i) p_j := P(𝓔_j) > 0 depends only on the amplitudes (i.e. on m, γ, j and the fixed enumeration κ_i), not on the numbers L_1, L_2, ….* Only the processes in the variable s enter, so the L's do not occur. The conditions are
independent. The conditions on ξ₀, ξ_{j,i}, η_{j,i} have positive probability by (0.1). For A_j: choose N such that the part A_j^{>N} of A_j with indices i > N, j' > N has
E sup_{[−1,1]}A_j^{>N} ≤ β_j/64; then P{sup A_j^{>N} ≤ β_j/32} ≥ ½, and the remaining finitely many terms are ≤ β_j/32 in total with positive probability by (0.1) with u = 0.
*(ii) On 𝓔_j:* for all |s| ≤ 1 and all y ∈ ℝ^d, |F(s,y)−β_jΦ(s,y/L_j)| ≤ 4·β_j/16 = β_j/4. So F ≥ β_j/4 > 0 on {|s| ≤ b, max|y_i| ≤ bL_j} and F ≤ −¾β_j < 0 on the boundary of
[−1,1]×[−½L_j,½L_j]^d. Therefore
 (2b)^m L_j^d ≤ vol(G₀) ≤ 2L_j^d < ∞ on 𝓔_j. (3.1)
*(iii) Choice of the L_j.* All p_j are known before any L_j is chosen. Let T_1 < T_2 < … , T_j ≥ j, be such that ω(t) ≤ p_{j+1} for all t ≥ T_j (possible since ω → 0, p_{j+1} > 0). Choose
L_j ≥ 1 with (2b)^mL_j^d > T_j. If t ≥ T_1, then T_j ≤ t < T_{j+1} for some j ≥ 1, and by (3.1)
 P{t < vol(G₀) < ∞} ≥ P{T_{j+1} < vol(G₀) < ∞} ≥ p_{j+1} ≥ ω(t).
This proves (B) for all t ≥ T_1. With Lemma 1 all assertions of Theorem 1 hold, for every m ≥ 2. ∎

*Remarks.* (a) ω may be an arbitrary function with ω(t) → 0; no monotonicity or measurability is used. (b) For m = 2 there is no conflict with Alexander's theorem: in the direction
x₂ the covariance does not tend to 0. (c) F is ergodic (no atoms), and still both {vol(G₀)=∞} and {vol(G₀)<∞} have positive probability.

## 4. Theorem 2: the field, and boundedness of the nodal domains

Let φ ∈ C_c^∞(ℝ²) be radial, φ ≥ 0, spt φ ⊂ B(0,½), ∫φ² = 1, and κ := φ∗φ. κ is radial, C^∞, κ ≥ 0, κ(0) = 1, κ(x) = 0 for |x| ≥ 1, and its Fourier transform is
φ̂² ≥ 0. Let H be a centred stationary Gaussian field with covariance κ and C^∞ paths, H_0, H_1, … independent copies, a_i := 2^{−i}, ℓ_0 := 1,
 F(x) := Σ_{i≥0} a_iH_i(x/ℓ_i), with integers ℓ_i ≥ 1, ℓ_{i−1} | ℓ_i, ℓ_i ↑ ∞ to be chosen in Section 6.
*Finite range:* families of sets with pairwise distances ≥ ℓ carry mutually independent restrictions of H(·/ℓ) (Gaussian, zero covariances). (4.1)

**Lemma 3.** For every such choice of ℓ_i: F has C^∞ paths and isotropic law, k ∈ C^∞, k ≥ 0, k(x) → 0, ρ is absolutely continuous, spt ρ = ℝ², (ρ1)–(ρ4) hold.
*Proof.* For compact K and a multi-index β, E sup_K|∂^β(a_iH_i(·/ℓ_i))| ≤ a_iE sup_{conv(K∪{0})}|∂^βH| is summable. k(x) = Σa_i²κ(x/ℓ_i) is radial, ≥ 0, C^∞ for the same reason.
If |x| ≥ ℓ_n, then k(x) ≤ Σ_{i>n}a_i² → 0. ρ has the density Σa_i²ℓ_i²φ̂(ℓ_iλ)²; φ̂ is real-analytic, ≢ 0, so the density is > 0 a.e. and spt ρ = ℝ². ∫|λ|⁴dρ = Σa_i²ℓ_i^{−4}∫|λ|⁴φ̂² < ∞.
(ρ4) as in Lemma 1. ∎

**Lemma 4.** Almost surely all components of ℝ²∖Z(F) are bounded; in particular vol(G₀) < ∞ a.s.
*Proof.* By Alexander's theorem and Lemma 3 a.s. all components of Z(F) are bounded. Let 𝒰_± be the event that {±F > 0} has an unbounded component. These events are translation invariant and ρ has
no atoms, so F is ergodic (Fomin–Grenander–Maruyama, Appendix B of the source) and P(𝒰_±) ∈ {0,1}. −F has the law of F, so P(𝒰_+) = P(𝒰_−). Suppose both are 1. Then a.s. there are unbounded
components G_+ of {F>0} and G_− of {F<0}. In the sphere S² = ℝ²∪{∞} let Ĝ be the closure of G_+, a continuum, ∞ ∈ Ĝ. G_− is connected and disjoint from Ĝ (F ≥ 0 on the plane part of Ĝ); let V ⊃ G_− be
its component of S²∖Ĝ. The boundary ∂V of a complementary component of a continuum in S² is connected (Newman, *Topology of plane sets of points*, Ch. V). ∂V ⊂ ∂G_+∪{∞} ⊂ Z(F)∪{∞}, and
∞ ∈ ∂V because V ⊃ G_− is unbounded. ∂V ≠ {∞}, otherwise V would be open and closed in ℝ², V = ℝ². By the boundary bumping theorem every component of ∂V∖{∞} has ∞ in its closure. So Z(F) contains an unbounded
connected set, a contradiction. Hence P(𝒰_+) = P(𝒰_−) = 0. ∎

## 5. The two-scale percolation lemma

C₀(U) denotes the component of 0 in an open set U ⊂ ℝ² (C₀(U) = ∅ if 0 ∉ U). |·|_∞ is the max-norm; "diam" refers to it.

**Lemma 5.** Let N be a continuous stationary Gaussian field on ℝ² with finite range s ∈ ℕ (as in (4.1)), H as in Section 4, independent of N, a > 0. There are K ≥ 1 and n₀, depending only on a
and the law of N, such that for ALL integers n ≥ n₀ the field X_n(x) := N(x)+aH(x/(ns)) satisfies P{vol C₀({X_n>−K}) = ∞} ≥ 4/5.

*Squares.* Small squares q = s(k+[0,1]²), big squares Q = ns(k+[0,1]²), k ∈ ℤ²; big squares are unions of small ones. Index distance = |k−k'|_∞; two squares touch iff it is ≤ 1. q is *bad* if min_qN ≤ −K/2;
Q is *H-bad* if min_Q aH(·/(ns)) ≤ −K/2. π₁(K) := P(q bad) and π₂(K) := P(Q H-bad) = P{min_{[0,1]²}aH ≤ −K/2} do not depend on n and tend to 0 as K → ∞.

**(5.1) Chain bound.** Consider one grid, a translation invariant random set of marked squares such that marks of squares with pairwise index distances ≥ D are independent, P(marked) = π. The expected number of chains of M
distinct marked squares (consecutive ones touch) starting at a given square is ≤ 8^{M−1}π^{M/(2D−1)²}, since among M distinct squares one finds greedily ≥ M/(2D−1)² with pairwise index distances ≥ D.
**(5.2) Surrounding sets.** Let 𝒜* be the event that there is a compact connected S covered by finitely many marked squares, each meeting S, such that 0 ∈ S or 0 lies in a bounded component of ℝ²∖S. Then, with
t := π^{1/(2D−1)²} < 1/8, P(𝒜*) ≤ 4t/(1−8t). *Proof.* S is connected, so the covering marked squares form a connected graph (relation: touching). S meets both half-axes {(u,0): u ≥ 0}, {(u,0): u ≤ 0}. A covering
square at a point of the first one has index (k,ι), k ≥ −1, ι ∈ {0,−1}; a covering square at a point of the second one has first index ≤ 0. So a chain of max(k,0)+1 distinct marked squares starts at (k,ι). By (5.1) the
probability is ≤ 2[π+Σ_{k≥0}8^kt^{k+1}] ≤ 4Σ_{k≥0}8^kt^{k+1}. ∎
Let π* := 48^{−49}. If D ≤ 4 and π ≤ π*, then t ≤ 1/48 and P(𝒜*) ≤ 1/10. (5.3)

**Very bad big squares.** Q is *very bad* if (a) Q or a big square touching Q is H-bad, or (b) there is a chain of M := ⌈n/4⌉ distinct bad small squares starting at a small square that meets Q.
Such a chain stays within distance Ms ≤ ns of Q (n ≥ 2). So "Q very bad" depends only on N and H(·/(ns)) in the ns-neighbourhood of Q; for index distances ≥ 4 these neighbourhoods have distances ≥ ns, so the very bad squares satisfy
the assumption of (5.1) with D = 4. The bad small squares satisfy it with D = 2. By (5.1) and π* ≤ 16^{−9}, if π₁(K) ≤ π*:
 P(Q very bad) ≤ 9π₂(K) + (n+2)²8^Mπ₁(K)^{M/9} ≤ 9π₂(K) + (n+2)²2^{−n/4}. (5.4)
*Choice:* K ≥ 1 with π₁(K) ≤ π*, 9π₂(K) ≤ π*/2; then n₀ ≥ 2 with (n+2)²2^{−n/4} ≤ π*/2 for n ≥ n₀. Then P(Q very bad) ≤ π* for all n ≥ n₀.

*Proof of Lemma 5.* Fix n ≥ n₀. Let 𝒮 be the union of all bad small squares and all H-bad big squares (a locally finite union of small squares, closed). If X_n(x) ≤ −K, then N(x) ≤ −K/2 or aH(x/(ns)) ≤ −K/2, so
{X_n ≤ −K} ⊂ 𝒮. Let 𝒜 be the event that 0 ∈ 𝒮 or that the component V₀ of ℝ²∖𝒮 containing 0 is bounded.
*Off 𝒜* the set V₀ is open, connected, unbounded, X_n > −K on V₀. V₀ meets infinitely many small squares; if V₀ meets q, it meets int q, so int q ∩ 𝒮 = ∅ (𝒮 is a union of small squares) and int q ⊂ V₀. Hence vol V₀ = ∞ and
C₀({X_n>−K}) ⊃ V₀ has infinite volume. It remains to show P(𝒜) ≤ 1/5.
*On 𝒜* there is a compact connected S₀ ⊂ 𝒮 such that 0 ∈ S₀ or 0 is in a bounded component of ℝ²∖S₀: if 0 ∈ 𝒮, take S₀ = {0}; otherwise let V' be the unbounded component of ℝ²∖closure(V₀) and S₀ := ∂V'. S₀ is connected
(boundary of a complementary component of a continuum), S₀ ⊂ ∂V₀ ⊂ 𝒮, V' is the unbounded component of ℝ²∖S₀ and 0 ∈ V₀ is not in V'. Let S be the component of 𝒮 containing S₀.
Case I: S contains no H-bad big square and diam S₀ < ns. Then S₀ is covered by bad small squares meeting S₀, i.e. the event 𝒜* of (5.2) holds for the bad small squares (D = 2). Probability ≤ 1/10 by (5.3).
Case II: the rest. Then there is a compact connected S' with S₀ ⊂ S' ⊂ 𝒮, diam S' ≥ ns: S' = S₀ if diam S₀ ≥ ns; otherwise S contains an H-bad big square Q' and S' := S₀ ∪ (finitely many squares of 𝒮 which connect S₀ with Q') ∪ Q'.
Again 0 ∈ S' or 0 is in a bounded component of ℝ²∖S'. Claim: every big square Q that meets S' is very bad. Let x ∈ Q∩S' and B̄ := {y: |y−x|_∞ ≤ ns/4}. If an H-bad big square meets B̄, it is Q or touches Q, so (a) holds. If not, then
𝒮∩B̄ is covered by bad small squares. Since diam S' ≥ ns, S' ⊄ B̄, so by the boundary bumping theorem the component C of S'∩B̄ containing x contains a point y with |y−x|_∞ = ns/4. C is connected and covered by finitely many bad small squares meeting C;
so there is a chain of distinct bad small squares from one containing x to one containing y. It has at least n/4, hence at least M squares, and its first M squares give (b). This proves the claim.
So in Case II the event 𝒜* of (5.2) holds for the very bad big squares (D = 4, π ≤ π*). Probability ≤ 1/10 by (5.3). Together P(𝒜) ≤ 1/5. ∎

*Remark.* The point of Lemma 5 is that K does not depend on n. (K depends on N, and this is harmless in Section 6.)

## 6. Theorem 2: choice of the scales and the tail

For j ≥ 1: N_j := Σ_{i<j}a_iH_i(x/ℓ_i), S_j := Σ_{i≥j}a_iH_i(x/ℓ_i), so F = N_j+S_j, N_j and S_j independent; b_j² := Var S_j(0) = Σ_{i≥j}a_i² > 0 does not depend on the scales. N_j has finite range ℓ_{j−1}.
Γ := E sup_{|x|≤1}|∇H(x)| < ∞. For j ≥ 2, Lemma 5 with N = N_{j−1}, s = ℓ_{j−2}, a = a_{j−1} gives K_j ≥ 1 and n_j, **depending only on ℓ_0,…,ℓ_{j−2}**, such that
 P{vol C₀({N_j>−K_j}) = ∞} ≥ 4/5 for every ℓ_{j−1} = nℓ_{j−2}, n ≥ n_j. (6.1)
Put π_j := ½P{b_jZ ≥ K_j+1} (Z standard normal) and p_j := ½π_j > 0. So p_j is known as soon as ℓ_0,…,ℓ_{j−2} are known, *before ℓ_{j−1} is chosen*.

*Recursion.* ℓ_0 = 1. Let j ≥ 1 and let ℓ_0,…,ℓ_{j−1} be chosen (for j ≥ 2 with ℓ_{j−1} ≥ n_jℓ_{j−2}). Then K_{j+1}, n_{j+1}, p_{j+1} are determined.
(1) Choose T_j ≥ j, T_j > T_{j−1} (T_0 := 0) with ω(t) ≤ p_{j+1} for all t ≥ T_j.
(2) If j ≥ 2: C₀({N_j>−K_j}∩B(0,R)) increases to C₀({N_j>−K_j}) as R ↑ ∞; by (6.1) choose R_j ≥ 1 with P{vol C₀({N_j>−K_j}∩B(0,R_j)) > T_j} ≥ ½. For j = 1 put R_1 := 1.
(3) Choose ℓ_j, a multiple of ℓ_{j−1}, with ℓ_j ≥ n_{j+1}ℓ_{j−1}, ℓ_j > ℓ_{j−1}, ℓ_j ≥ R_j, and, if j ≥ 2, ℓ_j ≥ 2ΓR_j/π_j.

**Lemma 6.** P{vol(G₀) > T_j} ≥ p_j for all j ≥ 2.
*Proof.* For i ≥ j: ℓ_i ≥ ℓ_j ≥ R_j, so sup_{|x|≤R_j}|a_iH_i(x/ℓ_i)−a_iH_i(0)| ≤ a_i(R_j/ℓ_i)sup_{|y|≤1}|∇H_i(y)|. Hence E sup_{|x|≤R_j}|S_j(x)−S_j(0)| ≤ Σ_{i≥j}a_iR_jΓ/ℓ_j ≤ 2ΓR_j/ℓ_j ≤ π_j, and by Markov
 P{S_j ≥ K_j on B(0,R_j)} ≥ P{S_j(0) ≥ K_j+1} − P{sup_{|x|≤R_j}|S_j(x)−S_j(0)| > 1} ≥ 2π_j−π_j = π_j.
This event is independent of the event in (2), which has probability ≥ ½. On the intersection F = N_j+S_j > 0 on the connected set C₀({N_j>−K_j}∩B(0,R_j)), which contains 0 and has volume > T_j. So vol(G₀) > T_j with probability ≥ ½π_j. ∎

*End of the proof of Theorem 2.* Let t ≥ T_1. Then T_j ≤ t < T_{j+1} for some j ≥ 1 and P{vol(G₀) > t} ≥ P{vol(G₀) > T_{j+1}} ≥ p_{j+1} ≥ ω(t) by Lemma 6 and (1). Together with Lemmas 3 and 4 this is Theorem 2. ∎

*Remark (why no sharp threshold theorem is needed).* On the scale ℓ_j the slow part has a small amplitude b_j, but we may ask it to exceed the large number K_j: this costs only the factor p_j, which does not depend on ℓ_{j−1}, ℓ_j, ….
Far above the critical level a Peierls argument suffices.

## 7. Theorem 3

m ≥ 3, k(x) = e^{−|x|²/2}. Let ℓ > 0 be as in the theorem of Duminil-Copin, Rivera, Rodriguez and Vanneuville: a.s. {F ≥ ℓ} has an unbounded component.

**Lemma 7.** Almost surely every component G of {F>0} that contains an unbounded connected subset 𝒞 of {F ≥ ℓ} has infinite volume.
*Proof.* Let D_n := sup_{|x|≤n}|∇F(x)|. F is smooth and stationary, so P{sup_{B(x,1)}|∇F| > u} ≤ Ce^{−cu²} (Fernique) with constants independent of x, and P{D_n > A√(log n)} ≤ C'n^me^{−cA²log n} is summable for large A. So a.s.
D_n ≤ A√(log n) for all n ≥ n₀(F). Fix p ∈ 𝒞. For every integer n > |p| the connected unbounded set 𝒞 meets {|x| = n}, say in x_n. Let r_n := min{½, ℓ/(2D_{n+1}+1)}. On the open ball B(x_n,r_n) we have
F ≥ ℓ−r_nD_{n+1} ≥ ℓ/2 > 0, so B(x_n,r_n) ⊂ G. These balls are pairwise disjoint (|x_n| = n, r_n ≤ ½). Hence vol(G) ≥ c_mΣ_n r_n^m ≥ cΣ_{n≥n₁}(log n)^{−m/2} = ∞. ∎

*Proof of Theorem 3.* An unbounded component of {F ≥ ℓ} lies in a component of {F>0}. By Lemma 7 a.s. {F>0} has a component of infinite volume. It is open, so it contains a point of ℚ^m:
 1 ≤ Σ_{x∈ℚ^m}P{F(x) > 0 and the component of x in {F>0} has infinite volume}.
By stationarity all terms are equal to P{F(0) > 0, vol(G₀) = ∞}. So this number is positive. ∎
(By F → −F even P{vol(G₀)=∞} = 2P{F(0)>0, vol(G₀)=∞}. The proof works for every stationary C¹ field with sup over unit balls of |∇F| having Gaussian tails, as soon as {F ≥ ℓ} percolates for some ℓ > 0.)

## 8. Answers to the questions

**Are the statements correct as formulated?** Yes, all three (Sections 1–7). Theorem 1 uses no quoted theorem. Theorem 2 uses Alexander's theorem only for "vol(G₀) < ∞ a.s." (Lemma 4), not for the tail. Theorem 3 uses only the
quoted percolation theorem.

**Do they answer the quoted sentence as it is printed?** I read the TeX source of arXiv:1507.02017: the sentence stands in Section 1.1.3, which discusses the constant ν of Theorem 1, so F is an arbitrary field with (ρ1)–(ρ3), and (ρ4) for
"P{vol(G₀)<∞} > 0"; no dimension and no further hypothesis is named. In this generality the sentence contains two questions.
1. *"we still do not even know how to prove that this probability is 1".* Answer: it cannot be proved, because it is false in general. For every m ≥ 2 and ε > 0 there is a field with (ρ1)–(ρ4), spt ρ = ℝ^m and analytic paths for which
 P{vol(G₀)<∞} ≤ ε (Theorem 1(A)). For m ≥ 3 it is false even for k = e^{−|x|²/2} (Theorem 3). For m = 2 it is true for some classes, e.g. k ≥ 0, k → 0 (Lemma 4; this is Alexander's theorem plus ergodicity and symmetry).
2. *"any efficient tail estimate for its distribution".* Answer: under the hypotheses of the source no tail estimate valid for all fields exists, neither for vol(G₀) on {vol(G₀)<∞} (Theorem 1(B)), nor in the class of planar isotropic fields with k ≥ 0,
 k → 0 and absolutely continuous ρ, where vol(G₀) < ∞ a.s. (Theorem 2). A tail bound must depend on quantitative information about k.
So the printed sentence is answered, negatively, in the generality in which it is printed.

**What the three theorems do not answer** (to be said openly): (i) which natural planar fields outside the class k ≥ 0, k → 0 have P{vol(G₀)<∞} = 1; the planar random wave (ρ = length measure on the unit circle, k = J₀ changes sign) is not
covered; (ii) an actual tail bound for a given field, e.g. for k = e^{−|x|²/2}, m = 2; (iii) m ≥ 3 for fields other than those of the quoted percolation theorem, e.g. ρ = surface measure of a sphere. If one reads the sentence as a question about
such particular fields, it stays open here. (For m = 1 the probability is 1: by the ergodic theorem T^{-1}∫₀^T F → 0 and T^{-1}∫₀^T|F| → E|F(0)| > 0, so F changes sign at arbitrarily large ±t.)
A possible objection to Theorem 1 is that its ρ is singular (it sits on countably many lines) and k does not decay in x'. The hypotheses (ρ1)–(ρ4) allow this. With an
absolutely continuous ρ the first question is refuted here only for m ≥ 3 (Theorem 3). For m = 2 and absolutely continuous ρ the theorems refute only a general tail estimate (Theorem 2); whether P{vol(G₀)<∞} = 1 for every planar field with
k → 0 and k of variable sign is not touched by them.

## 9. Self-audit

| Step | What could fail | Checked |
|---|---|---|
| Thm 1 (A) | uniformity in y ∈ ℝ^{m−1} | (1.1) is a sum of terms bounded in y by amplitudes that depend on s only |
| Thm 1 (B) | circular choice of L_j | p_j depends only on amplitudes; it is fixed before every L_j |
| Thm 1, ρ | atoms, support | product ρ₁⊗σ with ρ₁ absolutely continuous; frequencies of σ dense |
| L4 | ergodicity, topology | no atoms; boundary of a complementary component of a continuum is connected; boundary bumping |
| L5 | K must not depend on n | π₁, π₂ do not depend on n; only n₀ is chosen after K |
| L5 | long chains of small bad squares along big ones | absorbed in "very bad" (b), probability ≤ (n+2)²2^{−n/4} |
| L5 | set S₀ inside one H-bad big square | Case II, S' := S₀ ∪ chain ∪ Q' |
| §6 | circular choice of ℓ_j | p_{j+1} depends on ℓ_0,…,ℓ_{j−1}; T_j is chosen after p_{j+1}, then R_j, then ℓ_j |
| §6 | later scales ℓ_i, i > j | they enter Lemma 6 only through ℓ_i ≥ ℓ_j |
| L7 | unbounded but finite volume | disjoint balls of radius ≥ c(log n)^{−1/2} around points of 𝒞 at distance n from 0, n → ∞ |

## 10. Record

Level 1. Project files read: OWN_VM_RULES.md, CHECK_BRIEF.md, blind_inputs/n093_blind_statements.md; nothing in targets/nodal-domain-volume-literal and no other file n093_*. Sources read: TeX of arXiv:1507.02017 (Section 1.1), TeX of
arXiv:2108.08008 (Duminil-Copin–Rivera–Rodriguez–Vanneuville; Theorem 1.1 is ℓ_c(d) > 0 for d ≥ 3, normalization e^{−|x|²/2}, and by ergodicity it gives the quoted form). Alexander's paper was not accessible to me; I used the statement as
quoted in the statements file (it agrees with the way arXiv:2108.08008 quotes it). No numerical experiment, no novelty search.
Started Tue Dec 29 08:39:23 PM PST 2026; finished Tue Dec 29 08:50:26 PM PST 2026.
