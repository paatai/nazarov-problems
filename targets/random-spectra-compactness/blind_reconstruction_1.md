Curated by Paata Ivanisvili

# Blind reconstruction: polynomials with random sparse spectrum (claims B1-B5)

Level: 1 (only the statements file was read; no key lemmas were requested). Status: COMPLETE.

| claim | verdict | level | where |
|---|---|---|---|
| B1 (main claim) | PROVED | 1 | Section 7 (uses Lemma 1, B3, B5) |
| B2 | PROVED | 1 | Section 8 |
| B3 | PROVED | 1 | Section 6 (uses Lemma 1 and Lemma 3) |
| B4 | PROVED | 1 | Section 4 (uses Lemma 1 and Lemma 3) |
| B5 | PROVED for all laws with (R), q=2+(1-p)/16 | 1 | Section 5 |

The proof is self-contained: standard inequalities only (Bessel, Hausdorff-Young, Hoeffding, Paley-Zygmund). The randomness enters only
through (R), in Lemma 3 and Lemma 4.

**Main idea.**
1. *B1 from B3 (deterministic, every finite A in Z).* Let theta_A(M,eps) be the largest measure of a set on which an M-dimensional space of
polynomials with spectrum in A is eps-small. If (U,Z) is almost extremal, then small translations t move Z only a little (Z and Z-t both lie in a set
where U is small at a slightly larger scale, and by a pigeonhole choice of scales this set is not much larger than Z). If tau_t U differs from U, then
on Z cap (Z-t) a space of dimension M+1 is small, so theta(M,.) <= theta(M+1,.)+eta. If tau_t U is almost U for all small t, then, as the circle is
connected, for all t; then U almost contains a character, which is not small anywhere. So smallness in dimension 1 is reduced to dimension M_0.
Applied to spectra with at most k elements this gives a Turan type lemma for free.
2. *Core lemma.* If a function phi is described by s integers ("codes") chosen before the random set, then after removal of C(p)s elements the form
int phi f g^- on L^2_A is block diagonal with blocks of size <= 1/(1-p) up to n^{-c}. (Large blocks and large bilinear forms with small
coefficients would need subsets of A which are too rare; extremal pairs (I,J), subsampling of J, union bound.)
3. *B3.* For an M-dimensional space, psi=(1/M)sum|f_j|^2 is recovered, up to a small error, from a random part of the spectrum of density M^{-1/4}
(pointwise variance of order M^{-1/2}). So a set Z where the space is small has few codes compared with M, and the core lemma gives a
contradiction, if the coefficient sizes |u_a|^2 are comparable up to M^{1/20}. In general one cuts at the median size; cross terms of well separated levels are of
relative size M^{-1/2}; either the contradiction occurs or the measure of Z increases by a fixed amount when one passes to the upper level.
4. *B5.* Level sets of f are recovered from a sparse subsample of the spectrum; exceptional Fourier coefficients are few; telescoping over coefficient levels.

## 1. Notation and two facts on (R)

δ := 1−p ∈ (0,1), k₀ := ⌊1/δ⌋ ≥ 1, so (k₀+1)δ > 1. A = A_n. e(t)=e^{2πit}. For f ∈ L²_A: f = Σ_{a∈A} f̂(a)e_a, ‖·‖ = ‖·‖_2.
For A' ⊂ A, f_{A'} := Σ_{a∈A'} f̂(a)e_a. "n large" = n ≥ n₀(p and the parameters named). C, c denote positive constants depending
only on p unless said otherwise. All probabilities of failure below are bounded by explicit quantities that use only (R).

**(1.1)** For every family 𝒮 of finite subsets of [n]: P(∃S∈𝒮: S ⊂ A) ≤ Σ_{S∈𝒮} n^{−δ#S} (union bound and (R)).

**(1.2)** For Ω ⊂ [n], k ≥ 1: P(#(A∩Ω) ≥ k) ≤ binom(#Ω,k)n^{−δk} ≤ (e#Ω/(k n^δ))^k.

No other property of the distribution of A_n is used in the whole proof.

## 2. A deterministic lemma: raising the dimension

For a finite A ⊂ ℤ, M ∈ ℕ, ϵ > 0 let θ_A(M,ϵ) be the supremum of μ(Z) over all measurable Z ⊂ 𝕋 for which there is a linear
subspace U ⊂ L²_A, dim U = M, with ∫_Z|f|²dμ ≤ ϵ‖f‖² for all f∈U (sup ∅ = 0). θ_A(M,ϵ) is non-decreasing in ϵ.

**Lemma 1.** For all M∈ℕ, η∈(0,1), ϵ∈(0,1) there is ϵ₁ = ϵ₁(M,η,ϵ) ∈ (0,ϵ] such that for EVERY finite A ⊂ ℤ
  θ_A(M,ϵ₁) ≤ θ_A(M+1,ϵ) + η.

*Proof.* (0) Constants. For σ∈(0,1) put ρ = √σ/2, N₀ = ⌊(1+8/ρ)^{2M²}⌋, κ = κ(σ) = 4^{−N₀}min(ρ/4, η/64),
h(σ) = min(σ/6, κ(σ)²ϵ/10, η/16). Let J = ⌈4/η⌉, σ₀ = ϵ, σ_{j+1} = h(σ_j), ϵ₁ = σ_J. These numbers depend only on M,η,ϵ.

(1) Fix A, write θ=θ_A. Since θ(M,·)∈[0,1] is monotone, there is j<J with θ(M,σ_j) − θ(M,σ_{j+1}) ≤ 1/J ≤ η/4. Put σ=σ_j,
τ=σ_{j+1}=h(σ), Θ=θ(M,τ) ≥ θ(M,ϵ₁). If Θ ≤ η we are done. Let Θ > η and let (U,Z) be admissible for θ(M,τ), μ(Z) ≥ Θ−η/8.

(2) Translations. τ_tf(x) = f(x+t); τ_t is unitary on L²_A, τ_te_a = e(at)e_a. Let P be the orthogonal projection of L²_A onto U and
 D(t) = ‖(τ_t−1)P‖,  d(t) = ‖(1−P)τ_tP‖ = sup{dist(τ_tf,U): f∈U, ‖f‖=1} ≤ D(t).
Both are continuous on 𝕋 and vanish at 0. Moreover d(t+s) ≤ d(t)+d(s) (write τ_{t+s}P = τ_sPτ_tP + τ_s(1−P)τ_tP) and d(−t)=d(t).
The last fact: with P_t := τ_tPτ_{−t} (projection onto τ_tU) d(t)=‖(1−P)P_t‖ and d(−t)=‖(1−P_t)P‖, and for orthogonal projections
P,Q of the same finite rank ‖(1−Q)P‖ = ‖(1−P)Q‖ = ‖P−Q‖. [If s=‖(1−Q)P‖<1 then ‖Qf‖²≥(1−s²)‖f‖² on ran P, so Q: ran P→ran Q
is bijective, its adjoint P: ran Q→ran P has the same lower bound, i.e. ‖(1−P)Q‖≤s; by symmetry the two norms are equal (also if one
of them is 1). And ‖(P−Q)f‖² = ‖(1−Q)Pf‖²+‖Q(1−P)f‖² ≤ s²‖f‖².] Hence also ‖P−P_t‖ = d(t).

(3) Case 1: there is t with D(t) ≤ ρ and d(t) ≥ κ. The set Z−t satisfies ∫_{Z−t}|τ_tf|² = ∫_Z|f|² ≤ τ for f∈U, ‖f‖=1. So
∫_{Z−t}|f|² ≤ 2τ+2D(t)² ≤ 2τ+σ/2 and ∫_{Z∪(Z−t)}|f|² ≤ 3τ+σ/2 ≤ σ. Hence μ(Z∪(Z−t)) ≤ θ(M,σ) ≤ Θ+η/4 and
 μ(Z∩(Z−t)) = 2μ(Z) − μ(Z∪(Z−t)) ≥ 2Θ−η/4−Θ−η/4 = Θ−η/2.
Choose f₀∈U, ‖f₀‖=1, dist(τ_tf₀,U)=d(t)≥κ. U'=U+ℂτ_tf₀ has dimension M+1. If g=f+cτ_tf₀∈U', ‖g‖=1, f∈U, then 1 ≥ dist(g,U)=|c|d(t),
so |c| ≤ 1/κ, ‖f‖ ≤ 1+1/κ ≤ 2/κ, and ∫_{Z∩(Z−t)}|g|² ≤ 2(4/κ²)τ+2τ/κ² = 10τ/κ² ≤ ϵ. So Θ−η/2 ≤ θ(M+1,ϵ), and the lemma holds.

(4) Case 2: d(t) < κ for every t with D(t) ≤ ρ. We show that this is impossible. Let V_t = Pτ_t|_U, a contraction of U, so that
‖(τ_t−V_t)f‖ ≤ d(t)‖f‖ on U. A set of contractions of ℂ^M with pairwise distances > ρ/4 has at most N₀ elements (volume argument in real
dimension 2M²). Put u_i=4^iκ, 0≤i≤N₀; u_{N₀} ≤ min(ρ/4,η/64). Let r_i be the maximal number of points t^{(1)},t^{(2)},…∈{t: d(t)≤u_i}
with ‖V_{t^{(k)}}−V_{t^{(l)}}‖>ρ/4 for k≠l. Then 1≤r₀≤r₁≤…≤r_{N₀}≤N₀, so r_i=r_{i+1} for some i<N₀. Take a maximal family (t^{(k)}) for
u_i; it is maximal for u_{i+1}, too. So if d(t)≤u_{i+1}, there is k with ‖V_t−V_{t^{(k)}}‖≤ρ/4, and s=t−t^{(k)} satisfies
 D(s) = ‖(τ_t−τ_{t^{(k)}})P‖ ≤ ρ/4+d(t)+d(t^{(k)}) ≤ ρ/4+2u_{N₀} < ρ,
hence d(s)<κ and d(t) ≤ d(s)+d(t^{(k)}) ≤ κ+u_i ≤ 2u_i. So the continuous function d on the connected space 𝕋 has no value in
(2u_i,4u_i], and d(0)=0. Therefore d(t) ≤ 2u_i ≤ κ₁ := η/64 for all t∈𝕋.

(5) So ‖P−τ_tPτ_{−t}‖ ≤ κ₁ for all t. In the basis (e_a) the matrix of τ_tPτ_{−t} is (P_{ab}e((a−b)t)); integrating over t∈𝕋 gives
‖P−Δ‖ ≤ κ₁ with Δ=diag(P_{aa}). As ‖P‖=1, some a∈A has ‖Pe_a‖²=P_{aa} ≥ 1−κ₁. For f=Pe_a/‖Pe_a‖∈U: ⟨f,e_a⟩=‖Pe_a‖≥1−κ₁,
‖f−e_a‖² ≤ 2κ₁. As |e_a|=1, μ(Z)^{1/2} = ‖1_Ze_a‖ ≤ ‖1_Zf‖+‖f−e_a‖ ≤ τ^{1/2}+(2κ₁)^{1/2} ≤ (η/16)^{1/2}+(η/32)^{1/2} < η^{1/2}/2.
But μ(Z) ≥ Θ−η/8 > 7η/8. Contradiction. ∎

**Corollary 2 (Turán type lemma).** For k∈ℕ, m∈(0,1] there is c_T(m,k)∈(0,1) such that ∫_Z|g|² ≥ c_T(m,k)‖g‖² for all measurable Z,
μ(Z)≥m, and all g=Σ_{r∈κ}c_re_r with κ⊂ℤ, #κ≤k. For measurable φ:𝕋→[0,1] with ∫φ≥m: ∫φ|g|² ≥ (m/2)c_T(m/2,k)‖g‖².
*Proof.* θ_κ(k+1,1/2)=0, since there is no U. Apply Lemma 1 with η=m/(2k) successively for M=k,k−1,…,1: there is ϵ*=ϵ*(m,k)>0 with
θ_κ(1,ϵ*) ≤ kη = m/2 for all κ with #κ≤k. If ∫_Z|g|² ≤ ϵ*‖g‖² and g≠0, then U=ℂg shows μ(Z)≤m/2<m. So c_T=ϵ* works. For φ use
Z={φ≥m/2}; m≤∫φ≤μ(Z)+m/2. ∎ (A quantitative form with c_T(m,k)=(cm)^{2k−1} is Nazarov's Turán lemma, St. Petersburg Math. J. 5 (1994),
663–717, Theorem 1.5; the qualitative form above is enough for us and makes the proof self-contained.)

## 3. The core lemma

**Lemma 3.** There are C₁=C₁(p) ≥ 1 and c₁=c₁(p)∈(0,1) with the following property. For every n and s∈ℕ let 𝔽_{n,s} be a
deterministic family of at most n^s finite tuples φ=(φ₁,…,φ_K), K ≤ n^{c₁}, of measurable functions φ_j: 𝕋→{|z|≤1}. For n ≥ n₀(p), with
probability ≥ 1−1/n: for all s∈ℕ and φ∈𝔽_{n,s} there are a set Bad⊂A with #Bad ≤ C₁s and a partition of A∖Bad into sets
("blocks") κ with #κ ≤ k₀ such that for all j ≤ K and all f,g∈L²_{A∖Bad}
 (3.1)  |∫φ_j f ḡ dμ − Σ_κ ∫φ_j f_κ ḡ_κ dμ| ≤ n^{−c₁}‖f‖‖g‖.

*Proof.* Constants: δ₁ := (δ−1/(k₀+1))/4 > 0, b := min(δ₁/6, δ/24), c₂ := b/4, c₁ := b/16. "n large" depends on p only. Fix s and φ.
Let D = {d∈ℤ: 0<|d|<n, |φ̂_j(d)| ≥ n^{−b} or |φ̂_j(−d)| ≥ n^{−b} for some j} = −D. As Σ_d|φ̂_j(d)|² ≤ 1, #D ≤ 2Kn^{2b} ≤ n^{3b}.

**(a) Large components.** Let Γ be the graph on ℤ with edges {a,b}, a−b∈D; its degrees are ≤ n^{3b}. Let Bad₁ be the union of the connected
components of the induced graph Γ[A] with more than k₀ vertices. Claim: P(#Bad₁ ≥ X) ≤ 2n^{−2δ₁X} for X∈ℕ.
If #Bad₁=Y≥1, then Bad₁ is a disjoint union of L ≤ Y/(k₀+1) Γ-connected sets with y₁,…,y_L ≥ k₀+1 elements. A Γ-connected set of y elements
containing a given vertex is described by a walk of length 2(y−1) around a spanning tree: at most n^{6by} possibilities. With at most
2^Y choices of (y_i) and n^L choices of the starting vertices there are at most 2^Y n^{Y/(k₀+1)+6bY} candidates for Bad₁, and by (1.1)
P(#Bad₁=Y) ≤ 2^Y n^{Y(1/(k₀+1)+6b−δ)} ≤ (2n^{−3δ₁})^Y ≤ n^{−2δ₁Y}. Sum over Y≥X. In particular P(#Bad₁ > (2/δ₁)s) ≤ 2n^{−4s}.

**(b) Small coefficients.** For j≤K let T^{(j)}_{ab} = φ̂_j(b−a) if b−a∉D∪{0}, and =0 if b−a∈D∪{0} (a,b∈[n]). 𝒯 is the set of these
matrices and their transposes. For T∈𝒯: |T_{ab}| < n^{−b}; and ‖T‖_{ℓ²→ℓ²} ≤ 1+Σ_{d∈D∪{0}}|φ̂_j(d)| ≤ 1+(n^{3b}+1)^{1/2} ≤ n^{2b}, since
Σ_{a,b}x_aȳ_bφ̂_j(b−a) = ∫φ_j(Σx_ae_a)(Σy_be_b)¯ is bounded by ‖x‖‖y‖. 𝔻 = closed unit disc. For disjoint nonempty I,J⊂[n] let
 ρ_T(I,J) = (#I#J)^{−1/2} max{|Σ_{a∈I,b∈J}α_aβ_bT_{ab}|: α∈𝔻^I, β∈𝔻^J}.
Claim: with probability ≥ 1−n^{−4s} there is Bad₂⊂A, #Bad₂ ≤ C₃s (C₃=C₃(p)), such that
 (3.2) ρ_T(I,J) < n^{−c₂} for all T∈𝒯 and all disjoint nonempty I,J⊂A∖Bad₂.
*Greedy procedure.* A^{(0)}=A. If (3.2) fails for A^{(l−1)} in place of A∖Bad₂, choose (T_l,I_l,J_l) with maximal value ρ_l=ρ_{T_l}(I_l,J_l) among
all T∈𝒯 and all disjoint nonempty I,J⊂A^{(l−1)}; so ρ_l ≥ n^{−c₂}. As 𝒯 is closed under transposition we may assume i_l:=#I_l ≥ j_l:=#J_l. Put
A^{(l)}=A^{(l−1)}∖(I_l∪J_l). Otherwise stop. Bad₂ := ∪_l(I_l∪J_l), #Bad₂ ≤ 2Σi_l, and (3.2) holds.

*One step.* We drop l. Let α,β be maximizing, r(a)=Σ_{b∈J}β_bT_{ab}. Then Σ_{a∈I}|r(a)| = ρ(ij)^{1/2}, and by maximality
Σ_{a∈I'}|r(a)| ≤ ρ(#I'·j)^{1/2} for I'⊂I. For I¹={a∈I: |r(a)| ≥ ½ρ(j/i)^{1/2}} we get ½ρ(ij)^{1/2} ≤ Σ_{I¹}|r| ≤ ρ(#I¹j)^{1/2}, so
#I¹ ≥ i/4. Since |r(a)| ≤ jn^{−b}, also ρ(ij)^{1/2} ≤ ijn^{−b}, so i ≥ (ij)^{1/2} ≥ n^{b−c₂} = n^{3b/4}.

*Subsampling J.* Put c₄=δ/10⁴, ϑ=c₄/2, c₃=ϑ/16. Claim: there are J¹⊂J with #J¹ ≤ c₄i and β'∈𝔻^{J¹} such that r'(a)=Σ_{b∈J¹}β'_bT_{ab}
satisfies |r'(a)| ≥ c₃ρ(j/i)^{1/2} for at least i/256 elements a∈I. If j≤c₄i take J¹=J, β'=β. Let j>c₄i (≥c₄n^{3b/4}). Let ξ_b (b∈J) be
independent, P(ξ_b=1)=ϑ, P(ξ_b=0)=1−ϑ, J¹={b: ξ_b=1}; by Chebyshev P(#J¹>2ϑj) ≤ 1/(ϑj) ≤ 1/100, and 2ϑj=c₄j≤c₄i. Let v(a)=Σ_{b∈J}|T_{ab}|².
 (i) Suppose N₁ ≥ i/8 elements a∈I¹ have v(a) ≤ (ϑ/32)|r(a)|². Take β'=β. Then E r'(a)=ϑr(a), E|r'(a)−ϑr(a)|² ≤ ϑv(a) ≤ (ϑ²/32)|r(a)|², so
|r'(a)|<½ϑ|r(a)| has probability ≤ 1/8; by Markov's inequality with probability ≥ 3/4 at least N₁/2 ≥ i/16 of these a satisfy
|r'(a)| ≥ ½ϑ|r(a)| ≥ ¼ϑρ(j/i)^{1/2}. As 3/4−1/100>0, the claim holds.
 (ii) Otherwise N₂ ≥ i/8 elements a∈I¹ have v(a) > (ϑ/32)|r(a)|² ≥ (ϑ/128)ρ²j/i ≥ (ϑc₄/128)n^{−b/2}. Take β'_b=ε_b independent random signs,
independent of ξ. For X=r'(a)=Σ_bξ_bε_bT_{ab}: E|X|²=ϑv(a), E|X|⁴ ≤ 3(ϑv(a))²+ϑΣ_b|T_{ab}|⁴ ≤ 3(ϑv(a))²+ϑn^{−2b}v(a) ≤ 4(ϑv(a))² for n large.
Paley–Zygmund: P(|X|² ≥ ½ϑv(a)) ≥ ¼(E|X|²)²/E|X|⁴ ≥ 1/16. So the number of a with |r'(a)|² ≥ ½ϑv(a) (≥ (ϑ²/64)|r(a)|²) has mean ≥ N₂/16, hence
is ≥ N₂/32 ≥ i/256 with probability ≥ 1/32 > 1/100; there |r'(a)| ≥ (ϑ/8)|r(a)| ≥ (ϑ/16)ρ(j/i)^{1/2}. The claim holds again.

*A small set.* Round β' to β''∈𝔾^{J¹}, where 𝔾=𝔻∩n^{−3}ℤ[i], #𝔾≤n⁷, |β'_b−β''_b|≤2n^{−3}. This changes r'(a) by ≤2n^{−2} ≤ ½c₃ρ(j/i)^{1/2} (as
ρ(j/i)^{1/2} ≥ n^{−c₂−1/2}). Choose h∈ℤ with 2^{−h} ≤ ½c₃ρ(j/i)^{1/2} < 2^{1−h} (at most n possible values h, since n^{−2} ≤ ½c₃ρ(j/i)^{1/2} ≤ n^{2b}).
The set Ω={a∈[n]∖J¹: |Σ_{b∈J¹}β''_bT_{ab}| ≥ 2^{−h}} is determined by φ,T,J¹,β'',h; it contains at least i/256 elements of I; and by Bessel
 #Ω ≤ 4^h‖T‖²#J¹ ≤ 16c₃^{−2}(i/(ρ²j))n^{4b}j ≤ 16c₃^{−2}n^{4b+2c₂}i ≤ n^{5b}i.
Let I²⊂I∩Ω with exactly k=⌈i/256⌉ elements.

*Union bound.* If the procedure makes L steps, A contains the disjoint union S of the sets J¹_l∪I²_l, l=1..L. For given i₁,…,i_L we count the
possible configurations: for each l at most n³ choices of (T_l,#J¹_l,h_l) (as 2K≤n), n^{#J¹_l} of J¹_l, n^{7#J¹_l} of β''_l, and at most
(e#Ω_l/k_l)^{k_l} ≤ (256e n^{5b})^{k_l} ≤ n^{6bk_l} of I²_l. By (1.1), n^{−δ#S} ≤ Πn^{−δk_l}, 6b≤δ/4, k_l≥i_l/256, #J¹_l≤c₄i_l, the probability that such
a configuration lies in A is at most Π_l n^{3+8c₄i_l−(3δ/4)i_l/256} ≤ Π_l n^{3−δi_l/500} ≤ Π_l n^{−δi_l/1000} (n large, as i_l≥n^{3b/4}). Therefore
 P(Σ_li_l ≥ X) ≤ Σ_{L≥1}Σ_{i₁,…,i_L≥n^{3b/4}, Σi_l≥X} Πn^{−δi_l/1000} ≤ n^{−δX/2000}Σ_{L≥1}(Σ_{i≥n^{3b/4}}n^{−δi/2000})^L ≤ n^{−δX/2000}.
With X=8000s/δ: with probability ≥1−n^{−4s} we have #Bad₂ ≤ 2Σi_l ≤ C₃s, C₃=16000/δ. This proves the claim in (b).

**(c) Operator norm.** Let A'=A∖(Bad₁∪Bad₂), T∈𝒯, x,y∈ℓ²(A'), ‖x‖=‖y‖=1. Then |Σ_{a,b∈A'}x_ay_bT_{ab}| ≤ n^{−c₂/2} for n large. Indeed, for a random
partition A'=A'₁∪A'₂ (independent fair coins) the sum equals 4E Σ_{a∈A'₁,b∈A'₂}x_ay_bT_{ab}, because T_{aa}=0. Fix the partition and let
I_i={a∈A'₁: 2^{−i−1}<|x_a|≤2^{−i}}, J_i={b∈A'₂: 2^{−i−1}<|y_b|≤2^{−i}}, 0≤i<q:=⌈3log₂n⌉. The remaining a (|x_a|≤n^{−3}) and b contribute ≤2n²n^{−3}. By (3.2)
the rest is ≤ Σ_{i,i'}2^{−i−i'}n^{−c₂}(#I_i#J_{i'})^{1/2} ≤ n^{−c₂}q(Σ_i4^{−i}#I_i)^{1/2}(Σ_{i'}4^{−i'}#J_{i'})^{1/2} ≤ 4qn^{−c₂}. Sum: ≤ 4(4qn^{−c₂}+2n^{−1}) ≤ n^{−c₂/2}.

**(d) Conclusion.** Bad:=Bad₁∪Bad₂. The blocks are the nonempty sets κ=(component of Γ[A] with ≤k₀ vertices)∖Bad. For f,g∈L²_{A'}:
∫φ_jfḡ = Σ_{a,b∈A'}f̂(a)ĝ(b)¯φ̂_j(b−a). If a,b are in different blocks, then b−a∉D∪{0} and φ̂_j(b−a)=T^{(j)}_{ab}. So the difference in (3.1)
is Σ_{a,b∈A'}f̂(a)ĝ(b)¯T^{(j)}_{ab} − Σ_κΣ_{a,b∈κ}f̂(a)ĝ(b)¯T^{(j)}_{ab}, at most (n^{−c₂/2}+k₀n^{−b})‖f‖‖g‖ ≤ n^{−c₁}‖f‖‖g‖ (inside a block: at most k₀ elements,
entries <n^{−b}). Finally sum the failure probabilities: Σ_{s≥1}n^s·3n^{−4s} ≤ 1/n; C₁:=2/δ₁+C₃. ∎

## 4. Proof of B4

Put c_* := (m/2)c_T(m/2,k₀) (Corollary 2), C := 32C₁/c_*, c := c_*/10. Apply Lemma 3 with 𝔽_{n,s}=Φ_{n,s}, K=1. With probability ≥ 1−1/n
(n ≥ n₀(p)) (3.1) holds for all s, φ∈Φ_{n,s}. Let f∈L²_A, max_a|f̂(a)|² ≤ ‖f‖²/(Cs), and f=f_g+f_b, f_b=f_{Bad}. Then
‖f_b‖² ≤ C₁s‖f‖²/(Cs) = (c_*/32)‖f‖², so ‖f_g‖² ≥ ½‖f‖². By (3.1) (f=g=f_g) and Corollary 2 applied to each block
 ∫φ|f_g|² ≥ Σ_κ∫φ|f_κ|² − n^{−c₁}‖f_g‖² ≥ (c_*−n^{−c₁})‖f_g‖² ≥ ½c_*‖f_g‖² ≥ ¼c_*‖f‖² for n ≥ n₀(p,m).
Hence (∫φ|f|²)^{1/2} ≥ (∫φ|f_g|²)^{1/2} − ‖f_b‖ ≥ (½−32^{−1/2})c_*^{1/2}‖f‖ ≥ (c_*/10)^{1/2}‖f‖. ∎ **B4 is PROVED.**

## 5. Proof of B5

**Lemma 4.** C₄ := 13/δ. For n,s∈ℕ let 𝒢_{n,s} be a deterministic family of at most n^s functions in L¹(𝕋). For n≥n₀(p), with probability
≥1−1/n: for all s and g∈𝒢_{n,s} there is E(g)⊂A, #E(g) ≤ C₄s, such that A∖E(g) can be numbered b₁,b₂,… with
 |ĝ(−b_l)| ≤ (2n^{−δ/2}/l)^{1/r'}‖g‖_r for all l and all r∈(1,2], 1/r+1/r'=1.
*Proof.* Fix g and number [n] once for all such that |ĝ(−b)| decreases. Let Ω_k consist of the first min(n,⌊kn^{δ/2}⌋) elements. By (1.2)
P(#(A∩Ω_k)≥k) ≤ (en^{−δ/2})^k ≤ n^{−δk/3}. So with probability ≥1−2n^{−4s} we have #(A∩Ω_k)<k for all k ≥ k*:=⌈12s/δ⌉. Then the k-th element a_k of
A in this order (k≥k*, if it exists) is not in Ω_k, so at least ⌊kn^{δ/2}⌋ elements b∈[n] have |ĝ(−b)|≥|ĝ(−a_k)|, and by the Hausdorff–Young
inequality ⌊kn^{δ/2}⌋|ĝ(−a_k)|^{r'} ≤ ‖g‖_r^{r'}. Let E(g)={a_k: k<k*}, b_l=a_{k*−1+l}. Sum over s and g: Σn^s2n^{−4s}≤1/n. ∎

Below Ψ(z)=z̄|z|^{q−2}, 2<q≤3. For z,w∈ℂ: |Ψ(z)−Ψ(w)| ≤ 2|z−w|max(|z|,|w|)^{q−2}. A function Σ_{b∈J'}β_be_b, β_b∈𝔻, is *rounded* by moving the
coefficients to 𝔾=𝔻∩n^{−3}ℤ[i] (change ≤2n^{−2} in sup norm). For J'≠∅ the functions Ψ(Σ_{b∈J'}β_be_b/ϑ), J'⊂[n], β∈𝔾^{J'}, #J'=s', ϑ∈{1,ϑ₀(p)}, are at
most 2n^{8s'}≤n^{9s'} functions; we use Lemma 4 for this family with s=9s' (q∈{q₁,q₂} below; again a factor 2). The event of Lemma 4 is fixed from now on.

**Step 1 (one level).** q=q₁:=2+δ/4. Let K₁=max{‖f‖_q/‖f‖}: f=Σ_{b∈J}β_be_b, ∅≠J⊂A, ½≤|β_b|≤1 (max over a compact set). Claim: K₁≤C₅(p).
Let f be extremal, j=#J, so j/4≤‖f‖²≤j and ‖f‖_q^q ≥ K₁^q(j/4)^{q/2} ≥ K₁^qj^{q/2}/8. Let ϑ=ϑ₀:=2^{−20}/C₄. If ϑj<4, then ‖f‖_q≤j≤(4/ϑ)^{1/2}j^{1/2} and
K₁≤4ϑ^{−1/2}. Let ϑj≥4. Let ξ_b be independent, P(ξ_b=1)=ϑ=1−P(ξ_b=0), J'={b∈J: ξ_b=1}, f̃=ϑ^{−1}f_{J'}. Then Δ=f̃−f=Σ_b(ξ_b/ϑ−1)β_be_b is for fixed x
a sum of independent centered variables; Hoeffding's inequality for Re and Im: P(|Δ(x)|≥u) ≤ 4exp(−u²ϑ²/j), so E∫|Δ|^q ≤ 8(j/ϑ²)^{q/2}. By
Markov and Chebyshev we can fix ξ with ‖Δ‖_q ≤ 6ϑ^{−1}j^{1/2} and #J'≤2ϑj. Let h be the rounded f̃ (rounding of the coefficients β_b), so
‖h−f‖_q ≤ 7ϑ^{−1}j^{1/2}=:Hj^{1/2}, ‖h‖_q,‖f̃‖_q ≤ (K₁+H)j^{1/2}. With g=Ψ(h), ‖g‖_{q'}=‖h‖_q^{q−1}:
 ‖f‖_q^q=∫fΨ(f) ≤ |∫fg| + 2∫|f||f−h|(|f|^{q−2}+|f−h|^{q−2}) ≤ |∫fg| + 2(K₁^{q−1}H+K₁H^{q−1})j^{q/2} ≤ |∫fg| + 4H²K₁^{q−1}j^{q/2}.
Split f=f_{J'}+f_{J₁}+f_{J₂}, J₁=(J∖J')∩E(g), J₂=(J∖J')∖E(g). (If J'=∅, g=0.) Here #J₁ ≤ 9C₄·2ϑj.
 |∫f_{J'}g| ≤ ϑ‖f̃‖_q‖h‖_q^{q−1} ≤ ϑ(K₁+H)^qj^{q/2};  |∫f_{J₁}g| ≤ K₁(18C₄ϑj)^{1/2}(K₁+H)^{q−1}j^{(q−1)/2} (f_{J₁} is a one-level function);
 |∫f_{J₂}g| ≤ Σ_{l≤j}(2n^{−δ/2}/l)^{1/q}‖g‖_{q'} ≤ 4n^{−δ/(2q)}j^{1−1/q}(K₁+H)^{q−1}j^{(q−1)/2} ≤ 4n^{(q−2−δ)/(2q)}(K₁+H)^{q−1}j^{q/2}.
If K₁≥H, then (K₁+H)^q≤8K₁^q, (K₁+H)^{q−1}≤4K₁^{q−1}, and altogether K₁^q/8 ≤ (8ϑ+4(18C₄ϑ)^{1/2})K₁^q+(16+4H²)K₁^{q−1} ≤ K₁^q/16+(16+4H²)K₁^{q−1},
so K₁ ≤ 16(16+4H²). In all cases K₁≤C₅(p). Since ‖·‖_t ≤ ‖·‖_{q₁} for t≤q₁, we get: if f∈L²_A and λ≤|f̂(b)|≤λR on the
spectrum of f (λ>0,R≥1), then, splitting into ≤log₂R+2 dyadic levels and using the Cauchy–Schwarz inequality,
 (5.1) ‖f‖_t ≤ C₅(log₂R+2)^{1/2}‖f‖ for 2≤t≤q₁.

**Step 2 (all coefficients).** Now q=q₂:=2+δ/16; then 4/(4−q) ≤ 2+δ/8 ≤ q₁. Let K=max{‖f‖_q/‖f‖: 0≠f∈L²_A} ≥ 1. Since
‖f‖_q^q ≤ ‖f‖_∞^{q−2}‖f‖² ≤ (#A)^{(q−2)/2}‖f‖^q, K is finite. Let f be extremal, ‖f‖=1, c_b=f̂(b). Let Lv=32, R₀=2^{12}C₄ (≥2) and
V_u={b∈A: |c_b|>1/n, R₀^{−u−1}<|c_b|²≤R₀^{−u}}, u=0,1,2,…. There is u₀∈{0,…,Lv−1} such that the levels V_u, u≡u₀ (mod Lv), have together energy
Σ|c_b|² ≤ 1/32. We delete them and the b with |c_b|≤1/n (energy ≤ 1/n). The rest consists of the blocks W_i=∪{V_u: u₀+(i−1)Lv<u<u₀+iLv},
i=0,1,…,i_max, i_max ≤ 2log n+2. Properties: (α) on W_i the ratio of two values |c_b| is ≤R₀^{Lv/2}; (β) |c_{b'}|² ≤ R₀^{−(i'−i)}|c_b|² for
b∈W_i, b'∈W_{i'}, i<i'. Let e_i=Σ_{W_i}|c_b|². By (β): max_{W_{i'}}|c|²·#W_i ≤ R₀^{−(i'−i)}e_i for i<i'.
We define successively for i=0,1,…: S_{i−1}=Σ_{i'<i}f_{W'_{i'}} (S_{−1}=0), S''_{i−1} its rounded version, g_i=Ψ(S''_{i−1}), and
W'_i=W_i∖E(g_i) (W'_i=W_i if S_{i−1}=0). The spectrum of S''_{i−1} has at most Σ_{i'<i}#W_{i'} elements, so #E(g_i) ≤ 9C₄Σ_{i'<i}#W_{i'} and the deleted energy is
 Σ_iΣ_{b∈W_i∩E(g_i)}|c_b|² ≤ 9C₄Σ_iΣ_{i'<i}#W_{i'}max_{W_i}|c|² ≤ 9C₄Σ_{i'}e_{i'}Σ_{r≥1}R₀^{−r} ≤ 18C₄/R₀ ≤ 1/200.
Let f'_i=f_{W'_i}, f'=Σf'_i. Then ‖f−f'‖² ≤ 1/32+1/n+1/200 ≤ 1/25, so ‖f'‖_q ≥ K−K/5 = 4K/5.
Elementary inequality (2<q≤3, z,w∈ℂ, absolute constant C₆): |z+w|^q ≤ |z|^q+q Re(wΨ(z))+C₆(|z|^{q−2}|w|²+|w|^q) [Taylor's formula if |w|≤|z|/2, trivial
otherwise]. With z=S_{i−1}, w=f'_i and summation over i:
 (4K/5)^q ≤ ‖f'‖_q^q ≤ Σ_iq|∫f'_iΨ(S_{i−1})| + C₆Σ_i(∫|S_{i−1}|^{q−2}|f'_i|²+∫|f'_i|^q).
By Hölder (exponents 2/(q−2), 2/(4−q)), ‖S_{i−1}‖≤1, (α) and (5.1): ∫|S_{i−1}|^{q−2}|f'_i|² ≤ ‖f'_i‖²_{4/(4−q)} ≤ C₇‖f'_i‖², ∫|f'_i|^q ≤ C₇‖f'_i‖^q ≤ C₇‖f'_i‖², C₇=C₇(p);
the second sum is ≤2C₆C₇. In the first sum we replace Ψ(S_{i−1}) by g_i; |Ψ(S_{i−1})−g_i| ≤ 4n^{−2}(n+1) changes each term by ≤8/n. As W'_i∩E(g_i)=∅,
|c_b| ≤ R₀^{Lv/2}(e_i/#W_i)^{1/2} on W_i, and ‖g_i‖_{q'}=‖S''_{i−1}‖_q^{q−1} ≤ (2K)^{q−1}, Lemma 4 gives with N=#W_i≤n
 |∫f'_ig_i| ≤ R₀^{Lv/2}(e_i/N)^{1/2}Σ_{l≤N}(2n^{−δ/2}/l)^{1/q}(2K)^{q−1} ≤ C₈N^{1/2−1/q}n^{−δ/(2q)}K^{q−1} ≤ C₈n^{(q−2−δ)/(2q)}K^{q−1} ≤ C₈n^{−δ/5}K^{q−1}.
There are ≤2log n+3 terms. So (4K/5)^q ≤ 2C₆C₇+1+n^{−δ/6}K^{q−1} for n large, and because K≥1, (4/5)^q≥1/2, this gives K^q ≤ 4(2C₆C₇+1), n ≥ n₀(p).
So with probability ≥1−1/n (event of Lemma 4): ‖f‖_q ≤ B‖f‖ for all f∈L²_A with q=2+δ/16 and B=B(p). ∎ **B5 is PROVED** (for all laws with (R)).
(For uniformly distributed sets Bourgain, Acta Math. 162 (1989), 227–245, has q=2/p.)

## 6. Proof of B3

Fix p,m,q,B; β:=1−2/q∈(0,1); c₀:=c_T(m/2,k₀) (Corollary 2). (Λ) denotes the hypothesis ‖f‖_q≤B‖f‖ on L²_A.
Vector notation. V=(u_a)_{a∈A}, u_a∈ℂ^D, ⟨y,w⟩=Σy_iw̄_i, F_S=Σ_{a∈S}u_ae_a (S⊂A), F=F_A, ‖F_S‖²=∫|F_S|²dμ=Σ_{a∈S}|u_a|². We call V a *frame* if
Σ_au_au_a^* ≤ I_D. Then |u_a|≤1, and for v∈ℂ^D: Σ_a|⟨v,u_a⟩|² ≤ |v|²; the Gram matrix G=(⟨u_a,u_b⟩) satisfies 0≤G≤I. Subfamilies and multiples
tV, 0≤t≤1, of frames are frames. If f₁,…,f_M is an orthonormal basis of U⊂L²_A, then u_a=(f̂₁(a),…,f̂_M(a)) is a frame with D=M,
F=(f₁,…,f_M), Σ|u_a|²=M. Under (Λ), for G₀=Σ_{a∈A}v_ae_a, v_a∈ℂ^D: ‖|G₀|²‖_{q/2} ≤ Σ_i‖g_i‖_q² ≤ B²‖G₀‖², so
 (6.1) ∫_Z|G₀|²dμ ≤ B²μ(Z)^β‖G₀‖² for measurable Z.
*Nets.* For η∈(0,1), R>0, S⊂[n], S≠∅, the ball {(v_a)∈(ℂ^D)^S: Σ|v_a|²≤R²} has an ηR-net (contained in it) with ≤(1+2/η)^{2D#S} ≤ n^{#S} elements, n≥n₀(D,η).
We fix such nets; they do not depend on A.

**Lemma 5 (lower bound).** Let Z' be a set from a deterministic family with ≤n^s members for the parameter s, let the event of Lemma 3 hold for φ=1_{Z'},
μ(Z')≥m/2, S⊂A and Σ_{a∈S∩Bad}|u_a|² ≤ (c₀/64)‖F_S‖². Then ∫_{Z'}|F_S|² ≥ (c₀/4)‖F_S‖² (n≥n₀(p,m)).
*Proof.* (3.1) for the coordinates of F_{S∖Bad} and Corollary 2 on the blocks: ∫_{Z'}|F_{S∖Bad}|² ≥ (c₀−n^{−c₁})‖F_{S∖Bad}‖² ≥ ½c₀(63/64)‖F_S‖².
So (∫_{Z'}|F_S|²)^{1/2} ≥ ((63/128)^{1/2}−1/8)c₀^{1/2}‖F_S‖ ≥ ½c₀^{1/2}‖F_S‖. ∎

**Lemma 6 (cross terms).** For ϵ₃∈(0,1), d₁>0 there is M₁=M₁(ϵ₃,d₁,p,q,B) such that for real M≥M₁, D∈ℕ, n≥n₀(ϵ₃,d₁,p,q,B,M,D), with probability ≥1−1/n:
if (Λ) holds, V is a frame in ℂ^D, Σ|u_a|²≤M, and H,L⊂A are disjoint with min_{a∈H}|u_a|² ≥ M^{d₁}max_{a∈L}|u_a|², then ∫|⟨F_H,F_L⟩|dμ ≤ ϵ₃M.
*Proof.* Let H,L≠∅, λ=min_H|u_a|²>0 (else F_L=0), so #H≤M/λ. Y=F_H/√M has ‖Y‖≤1. Let Y'=Σ_{a∈H}v'_ae_a, (v'_a) in the net with R=1, η=ϵ₃/8,
‖Y−Y'‖≤η, ‖Y'‖≤1. Let K₃≥1 with B(1/K₃)^β ≤ ϵ₃/8, and E={|Y'|≤K₃}. The D² functions φ_{ik}=1_EY'_iY'_k¯/K₃² are bounded by 1 and form a
tuple with "s=2#H" (n^{#H} sets H, n^{#H} net points); K=D²≤n^{c₁}. Take Bad from Lemma 3, #Bad≤2C₁#H, L_b=L∩Bad, L_g=L∖Bad. Then
 ‖F_{L_b}‖² ≤ 2C₁#H·λM^{−d₁} ≤ 2C₁M^{1−d₁}, and
 M^{-1}∫|⟨F_H,F_L⟩| = ∫|⟨Y,F_L⟩|/√M ≤ ‖Y−Y'‖ + ‖F_{L_b}‖/√M + (∫_{E^c}|Y'|²)^{1/2} + (∫_E|⟨Y',F_{L_g}⟩|²/M)^{1/2}.
The first term is ≤ϵ₃/8, the second ≤(2C₁M^{−d₁})^{1/2}, the third by (6.1) and μ(E^c)≤K₃^{−2} at most BK₃^{−β}≤ϵ₃/8. Fourth term: with
F_{L_g}=(f_i), |⟨Y',F_{L_g}⟩|²1_E=K₃²Σ_{i,k}φ_{ik}f_kf̄_i, and by (3.1) (error ≤ n^{−c₁}K₃²Σ_{i,k}‖f_i‖‖f_k‖/M ≤ n^{−c₁}K₃²D)
 ∫_E|⟨Y',F_{L_g}⟩|²/M ≤ M^{-1}Σ_κ∫_E|⟨Y',F_κ⟩|² + n^{−c₁}K₃²D ≤ (k₀/M)Σ_{a∈L_g}∫|⟨Y'(x),u_a⟩|²dx + n^{−c₁}K₃²D
 = (k₀/M)Σ_{a∈L_g}Σ_{b∈H}|⟨v'_b,u_a⟩|² + n^{−c₁}K₃²D ≤ (k₀/M)Σ_b|v'_b|²+n^{−c₁}K₃²D ≤ 2k₀/M for n large.
(We used |⟨Y',F_κ⟩|² ≤ k₀Σ_{a∈κ}|⟨Y',u_a⟩|².) For M≥M₁ the second and the fourth term are ≤ϵ₃/8 each. ∎

**Proposition 7 (measure increment).** Put c_* := ½(c₀/(32B²))^{1/β}. For M'≥1, ϵ'∈(0,1) there are M≥M', ϵ∈(0,ϵ') depending only on p,m,q,B,M',ϵ'
such that for every D∈ℕ, n≥n₀(p,m,q,B,M',ϵ',D), with probability ≥1−3/n: if (Λ) holds, V is a frame in ℂ^D, T:=Σ|u_a|²≥M, μ(Z)≥m and
∫_Z|F|²≤ϵT, then there are a subset H⊂A, a set Z' and t∈(0,1] such that V'=(tu_a)_{a∈H} satisfies T':=Σ_{V'}|tu_a|²≥M', ∫_{Z'}|tF_H|²≤ϵ'T' and
μ(Z')≥μ(Z)+c_*.

*Proof.* **Constants (in this order).** ϵ₅:=min{(ϵ'/16)², (c_*/4)², (m/8)², c₀/32}; ζ:=min{(ϵ₅/6)², 1/4}; ϵ₈:=c₀/16; ζ₁:=(ζmϵ₈/72)²;
ϵ₃:=min{ϵ₅/6, ζmϵ₈/144}; ϵ:=min{ϵ₅/3, ζmϵ₈/24, ϵ'/2}; d:=1/100; L₀:=⌈1/ζ₁⌉; then M so large that M≥4M', M≥M₁(ϵ₃,d/L₀,p,q,B) (Lemma 6),
8C₁M^{−4d}≤c₀/64, 6C₁M^{6d−1/4}≤c₀/64, ζM^{3/4}≥100, ζM≥1 and 11ζ^{−1/2}M^{−1/4}≤mϵ₈/8; then n large (also depending on D). Replacing u_a by (M/T)^{1/2}u_a we may assume T=M. The events: Lemma 6 (with d₁=d/L₀), and Lemma 3 for two families of sets Z' described below.
Let λ_* be the largest λ with Σ_{|u_a|²≥λ}|u_a|² ≥ M/2; so Σ_{|u_a|²>λ_*}|u_a|² < M/2. Let Mid={a: λ_*M^{−2d}≤|u_a|²≤λ_*M^{2d}}.

**Case 1: ‖F_Mid‖² ≤ ζM.** Let H={|u_a|²>λ_*M^{2d}}, L={|u_a|²<λ_*M^{−2d}}. Then ‖F_H‖² ≥ M/2−ζM ≥ M/4, ‖F_L‖² ≥ M−M/2−ζM ≥ M/4. As
∫| |F|²−|F_H+F_L|² | ≤ ‖F_Mid‖(‖F‖+‖F_H+F_L‖) ≤ 2ζ^{1/2}M, Lemma 6 gives
 ∫_Z(|F_H|²+|F_L|²) ≤ (ϵ+2ϵ₃+2ζ^{1/2})M ≤ ϵ₅M.
Let Y'=Σ_{a∈H}v'_ae_a be the net function (R=1, η=ϵ₅^{1/2}) with ‖F_H/√M−Y'‖ ≤ ϵ₅^{1/2}, and Z'={|Y'|²≤ϵ₅^{1/2}}: a family of ≤n^{2#H} sets for given #H. Then
μ(Z∖Z') ≤ ϵ₅^{−1/2}∫_Z|Y'|² ≤ ϵ₅^{−1/2}(2ϵ₅+2ϵ₅)=4ϵ₅^{1/2} ≤ min(c_*,m/2), and ∫_{Z'}|F_H|² ≤ (2ϵ₅^{1/2}+2ϵ₅)M ≤ 4ϵ₅^{1/2}M ≤ 16ϵ₅^{1/2}‖F_H‖² ≤ ϵ'‖F_H‖².
Lemma 3 (s=2#H): #Bad ≤ 2C₁#H ≤ 2C₁M/(λ_*M^{2d}), so Σ_{L∩Bad}|u_a|² ≤ 2C₁M^{1−4d} ≤ 8C₁M^{−4d}‖F_L‖² ≤ (c₀/64)‖F_L‖². As μ(Z')≥m/2, Lemma 5 gives
∫_{Z'}|F_L|² ≥ (c₀/4)‖F_L‖² ≥ (c₀/16)M. But ∫_{Z}|F_L|² ≤ ϵ₅M ≤ (c₀/32)M. So by (6.1) (c₀/32)M ≤ ∫_{Z'∖Z}|F_L|² ≤ B²μ(Z'∖Z)^βM, i.e.
μ(Z'∖Z) ≥ 2c_*, and μ(Z') ≥ μ(Z)−4ϵ₅^{1/2}+2c_* ≥ μ(Z)+c_*. With M≥4M' (T'=‖F_H‖²≥M/4≥M') this is the assertion.

**Case 2: ‖F_Mid‖² > ζM.** We derive a contradiction. Divide (λ_*M^{2d},λ_*M^{3d}] and [λ_*M^{−3d},λ_*M^{−2d}) into L₀ intervals each, with ratio of end points
M^{d/L₀}. One interval I⁺ of the first and one interval I⁻ of the second group satisfy Σ_{|u_a|²∈I^±}|u_a|² ≤ M/L₀ ≤ ζ₁M. Let H, N, L be the sets of a with |u_a|²
above I⁺, between I⁻ and I⁺, below I⁻. Then ‖F_{A∖(H∪N∪L)}‖² ≤ 2ζ₁M, T_N:=‖F_N‖² ≥ ‖F_Mid‖² ≥ ζM, and by Lemma 6 for the pairs (H,N),(H,L),(N,L)
 ∫_Z|F_N|² ≤ ∫_Z(|F_H|²+|F_N|²+|F_L|²) ≤ (ϵ+6ϵ₃+2(2ζ₁)^{1/2})M ≤ (ζmϵ₈/8)M ≤ (mϵ₈/8)T_N.
Put ψ=|F_N|²/T_N; so ∫_Zψ ≤ mϵ₈/8. All a∈N have λ⁻≤|u_a|²≤λ⁺, λ^±=λ_*M^{±3d}, hence T_N ≤ #N ≤ T_N/λ⁻.

*Sampling.* Let θ=M^{−1/4}, (ξ_a)_{a∈N} independent, P(ξ_a=1)=θ=1−P(ξ_a=0), S={a∈N: ξ_a=1}, G_{ab}=⟨u_a,u_b⟩ (a,b∈N), and
 ψ̃(x) = 1+(θ²T_N)^{−1}Σ_{a≠b∈N}ξ_aξ_bG_{ab}e_{a−b}(x) = 1+(θ²T_N)^{−1}(|F_S(x)|²−Σ_{a∈S}|u_a|²).
Since Σ_{a∈N}|u_a|²=T_N, Eψ̃(x)=ψ(x). Fix x, h_{ab}=G_{ab}e_{a−b}(x)/(θ²T_N) for a≠b, h_{aa}=0; h is Hermitian. With ξ_a=θ+η_a, Eη_a=0, Eη_a²≤θ:
 ψ̃−ψ = 2θΣ_aη_aRe(Σ_bh_{ab}) + Σ_{a≠b}η_aη_bh_{ab}; the two sums are uncorrelated, so Var ψ̃(x) ≤ 4θ³Σ_a|Σ_bh_{ab}|²+2θ²Σ_{a,b}|h_{ab}|².
From 0≤G≤I: Σ|G_{ab}|²=tr G² ≤ tr G=T_N, and with E(x)=(e_a(x)¯)_a: Σ_a|Σ_bG_{ab}e_b(x)¯|² = |GE(x)|² ≤ ⟨GE(x),E(x)⟩ = |F_N(x)|²=T_Nψ(x). So
 Σ_a|Σ_bh_{ab}|² ≤ 2(θ⁴T_N²)^{−1}(T_Nψ(x)+ΣG_{aa}²) ≤ 2(ψ(x)+1)/(θ⁴T_N), and Var ψ̃(x) ≤ 8(ψ(x)+1)/(θT_N)+2/(θ²T_N),
hence E‖ψ̃−ψ‖₂² ≤ 18/(θ²T_N). Because #N≥T_N≥ζM and θ#N≥ζM^{3/4} is large, we can fix ξ such that S≠∅, #S≤2θ#N, Σ_{a∈S}|u_a|² ≤ 4θT_N,
‖ψ̃−ψ‖₂² ≤ 100/(θ²T_N) ≤ 100ζ^{−1}M^{−1/2} (failure probabilities ≤1/100+1/100+1/4+18/100<1).
*Coding.* Let (u'_a)_{a∈S} be the net point (R²=4θM, relative precision η, so error² ≤ η²4θM ≤ (η²/ζ)·4θT_N) and F'_S=Σ_Su'_ae_a,
ψ̃'=1+(θ²T_N)^{−1}(|F'_S|²−Σ_S|u'_a|²). Then ‖ψ̃'−ψ̃‖₁ ≤ 2(θ²T_N)^{−1}‖F_S−F'_S‖(‖F_S‖+‖F'_S‖) ≤ 2(θ²T_N)^{−1}(η/ζ^{1/2})(1+ζ^{−1/2})4θT_N ≤ 16η/(ζθ) ≤ M^{−1/4} if
η:=ζM^{−1/2}/16. So ‖ψ̃'−ψ‖₁ ≤ ϵ₁₀ := 11ζ^{−1/2}M^{−1/4} ≤ mϵ₈/8 ≤ ϵ₈. Let ς=ζθ²Mϵ₈/2 and let
Z'={x: |F'_S(x)|² ≤ t'}, where t'∈ςℤ and t−ς≤t'≤t:=Σ_S|u'_a|²+θ²T_N(ϵ₈−1). Then {ψ̃'≤ϵ₈/2}⊂Z'⊂{ψ̃'≤ϵ₈} (as ς≤θ²T_Nϵ₈/2). For #S=s' the sets Z' belong to a
deterministic family of ≤n^{s'}·n^{s'}·n≤n^{3s'} sets (|t'|≤8M, spacing ς, n large). We use Lemma 3 for it with s=3s'.
*Contradiction.* μ(Z∖Z') ≤ (2/ϵ₈)∫_Z|ψ̃'| ≤ (2/ϵ₈)(mϵ₈/8+ϵ₁₀) ≤ m/2, so μ(Z')≥m/2. The exceptional set has #Bad≤3C₁#S≤6C₁θ#N≤6C₁θT_N/λ⁻, so
Σ_{a∈N∩Bad}|u_a|² ≤ 6C₁θT_Nλ⁺/λ⁻ = 6C₁M^{−1/4+6d}T_N ≤ (c₀/64)T_N for M large (6d<1/4). By Lemma 5: ∫_{Z'}ψ ≥ c₀/4. On the other hand
∫_{Z'}ψ ≤ ∫_{Z'}ψ̃'+ϵ₁₀ ≤ ϵ₈+ϵ₁₀ ≤ 2ϵ₈ = c₀/8. Contradiction. So Case 2 does not occur. ∎

**End of the proof of B3.** c_* depends only on p,m,q,B. Let r=⌈1/c_*⌉, (M_r,ϵ_r)=(1,1/2) and let (M_{i−1},ϵ_{i−1}) be the pair (M,ϵ) of Proposition 7 for
(M',ϵ')=(M_i,ϵ_i), i=r,…,1; we may take M₀∈ℕ. Claim: M:=M₀, ϵ:=ϵ₀ satisfy B3. Take D=M₀; for n≥n₀(p,m,q,B) with probability ≥1−3r/n all r implications
hold. If (Λ) holds and there is a pair (Z,U) as in B3 with dim U=M₀, then an orthonormal basis of U gives a frame V⁰ in ℂ^{M₀} with T=M₀ and
∫_Z|F|²=Σ_i∫_Z|f_i|²≤ϵ₀M₀. Applying Proposition 7 r times we get sets with μ(Z_r)≥μ(Z)+rc_*>1 (each μ(Z_i)≥m, each new family is a frame in
ℂ^{M₀}). Contradiction. ∎ **B3 is PROVED.**

## 7. Proof of B1

**Step A (fixed measure).** For every m∈(0,1] there are ϵ(m)=ϵ(p,m)∈(0,1) and π_m(n)→0 (depending only on n,p,m) such that with probability ≥1−π_m(n):
 (7.1) ∫_E|P|²dμ ≥ ϵ(m)‖P‖² for all P∈L²_A and all measurable E with μ(E)≥m.
*Proof.* Take q>2, B from B5 (they depend only on p) and then M,ϵ from B3 for (p,m/2,q,B). With probability ≥1−O_{p,m}(1/n) (n≥n₀(p,m)) both events hold:
‖f‖_q≤B‖f‖ on L²_A, and there is no (Z,U) with μ(Z)≥m/2, dim U=M, ∫_Z|f|²≤ϵ‖f‖² on U. In the notation of Section 2 the second fact says
θ_A(M,ϵ) ≤ m/2. Now apply Lemma 1 (deterministic!) with η=m/(4M) successively in dimensions M−1,M−2,…,1: ϵ^{(M)}=min(ϵ,1/2),
ϵ^{(k)}=ϵ₁(k,η,ϵ^{(k+1)}). These numbers depend only on p,m, and
 θ_A(1,ϵ^{(1)}) ≤ θ_A(2,ϵ^{(2)})+η ≤ … ≤ θ_A(M,ϵ^{(M)})+(M−1)η ≤ m/2+m/4 < m.
If P∈L²_A, P≠0, ∫_E|P|²<ϵ^{(1)}‖P‖², then U=ℂP shows μ(E)≤θ_A(1,ϵ^{(1)})<m. So (7.1) holds with ϵ(m)=ϵ^{(1)}. ∎

**Step B (one function F for all measures).** For n∈ℕ, m∈(0,1] let G_n(m)=inf{∫_E|P|²/‖P‖²: 0≠P∈L²_{[n]}, μ(E)≥m}. By Corollary 2 (k=n)
G_n(m)≥c_T(m,n)>0. Let m_i=2^{−i}. Choose N₁<N₂<… (depending only on p) with π_{m_i}(n)≤k^{−2} for all i≤k, n≥N_k. Let k(n)=max{k: N_k≤n} (0 if
n<N₁); k(n)→∞. With probability ≥1−1/k(n) (7.1) holds for m=m_1,…,m_{k(n)} simultaneously. For μ∈(0,1] let i=i(μ)≥1 be the index with
m_i≤μ<m_{i−1} (i=1 for 1/2≤μ≤1) and
 F(μ) := min{ϵ(m_i), G_n(m_i): n<N_i} > 0 (finitely many numbers; F≤1).
F depends only on p. On the good event let P∈L²_{A_n}, μ(E)=μ>0, i=i(μ). If i≤k(n), then ∫_E|P|²≥ϵ(m_i)‖P‖²≥F(μ)‖P‖² by (7.1). If i>k(n), then n<N_i
and ∫_E|P|²≥G_n(m_i)‖P‖²≥F(μ)‖P‖². So the inequality of B1 holds for all P and all E simultaneously, with probability ≥1−1/k(n)→1. ∎ **B1 is PROVED.**

## 8. Proof of B2

Let N=⌊n^p⌋ and A_n uniform among the N-subsets of [n]. For #S=s≤N: P(S⊂A_n)=Π_{i<s}(N−i)/(n−i) ≤ (N/n)^s ≤ n^{−(1−p)s}, and P=0 for s>N; so (R)
holds. By B1 there is n₁=n₁(p) such that for n≥n₁ the inequality of B1 holds with probability ≥0.99. For n<n₁ it holds surely with G_n(μ(E)) in place of
F(μ(E)). Put F_p(v)=min{F(v/2π), G_n(v/2π): n<n₁}>0, 0<v≤2π. With t=2πx, P(2πx)=Σc_ae_a(x), μ({x: 2πx∈E})=|E|/2π, both integrals are multiplied by 2π. ∎
**B2 is PROVED.**

## 9. Order of the constants and list of the union bounds

*Order.* p → δ,k₀,δ₁,b,c₁,C₁,C₄ (Lemmas 3, 4) → q,B (B5). Then m → c₀=c_T(m/4,k₀) [B3 is used with m/2] → c_* → r=⌈1/c_*⌉ → (M_r,ϵ_r),…,(M₀,ϵ₀),
where in each step ϵ₅,ζ,ϵ₈,ζ₁,ϵ₃,ϵ,L₀,M are chosen in this order → D=M₀ → n₀. Then M₀,ϵ₀ → η=m/(4M₀) → ϵ^{(M₀)},…,ϵ^{(1)}=ϵ(m) → N_k → F.

*Union bounds* (number of candidates × probability by (R)):
- Lemma 3(a): Y elements in large components: 2^Y n^{Y/(k₀+1)+6bY} × n^{−δY} ≤ n^{−2δ₁Y}; Y>(2/δ₁)s beats the n^s functions.
- Lemma 3(b): step l: n³·n^{8#J¹_l}·n^{6bk_l} × n^{−δk_l}, k_l≥i_l/256, #J¹_l≤δi_l/10⁴: ≤ n^{−δi_l/1000}; Σi_l≥8000s/δ beats the n^s functions.
- Lemma 4: (en^{−δ/2})^k for k≥12s/δ against n^s functions; in B5: s=9s', s' = number of spectral elements used in the function g.
- Lemma 6 and Case 1 of Prop. 7: n^{#H} sets × n^{#H} net points (s=2#H); Case 2: n^{#S} sets × n^{#S} net points × n thresholds (s=3#S). The nets have
  cardinality (1+2/η)^{2D#S} with D,η independent of n; this is why coefficients cost nothing for n large.

*Remarks.* (1) B4 itself is not needed for B1; Lemma 3 (from which B4 follows in a few lines) is needed. (2) For B1 one can replace B5 by any q>2 with a bound
independent of n. (3) No quantitative form of F is claimed: Lemma 1 loses (iterated) exponentials. (4) The connectedness of 𝕋 is essential in Lemma 1.

## 10. Log (Pacific time, 29 December 2026)
17:14 start, statements read. 17:15–18:33 search for the proof (first versions with small shifts and Lévy type 0–1 arguments were circular in the measure of the
intersection; the extremal argument of Lemma 1 and the sampling of ψ removed this). 18:35–18:55 proofs written section by section. 18:55–19:00 second reading of
all sections, numerical sanity check of the variance bound in Section 6 and of the gap identity in Lemma 1 (both fine). No file of the project
about this problem was opened; no literature was downloaded. Not checked: nothing in the logical chain is left open; the text was read by its author only.
