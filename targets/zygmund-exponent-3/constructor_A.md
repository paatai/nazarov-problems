Curated by Paata Ivanisvili

# Constructor A — zygmund-exponent-3 (N133): the exponent β* and the thin-gap obstruction

Problem N133 (F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, §3.4, remark after Corollary 3.7). Started Tuesday 22 December 2026, 04:25 PT. Times and md5 of the final version: `MAIN_READY.txt`.

**Status: OBSTRUCTION, with a complete reduction (PARTIAL).** β* is not determined.

- **Proved.**
  - (1) *Growth lemma* (Lemma 1). A finite union of arcs without thin gaps can be enlarged by a fixed proportion of its measure at the cost exp(C R/|G|). This is a set-by-set form of the doubling lemma (ML1) of the earlier pass (paper `zygmund-exponent`, Problem 8.2) for all such sets.
  - (2) *Reduction* (Theorem 2). β* equals the optimal exponent in a *thin-gap lemma* (THL): fill the thin gaps of a finite union of arcs, at a cost that depends on the measure of the union. A gap is thin if it is short compared with its two neighbouring components. So the exponent is decided by thin gaps alone; all other multi-scale structure costs at most the exponent 1. The multi-scale dust problem of the earlier pass (paper `zygmund-exponent`, Problem 8.4), which was known to be necessary for β* < 2, concerns thin gaps of this kind; THL is necessary *and* sufficient.
  - (3) *Dense form* (Proposition 4). In THL one may assume that the filled gaps have total measure at most ε|F|, for any fixed ε > 0. So the whole question lives on arc-sets with a small proportion of thin holes.
- **Known instances of THL** (Corollary 3): exponent 2 (Nazarov's theorem without loss, sheet N133); exponent 1 with a factor log 2K for K components; exponent 1 up to a logarithm for periodic Swiss cheese with at most n ≍ R/|F| levels.
- **Not claimed:** β* < 2, β* = 1, β* > 1; THL with any exponent below 2.
- **Evidence for β* = 1** (heuristic, Section 5): every mechanism we know for making a function with spectrum of bounded R small on a large set gives measure ≲ C(R)/t at level e^{-t}. Numerics on small B₂ sets (Section 6) are consistent with this and cannot decide β*. Our expectation is β* = 1.

## 1. Claims

> **Notation.** 𝕋 = ℝ/ℤ, |·| is Lebesgue measure, e(x) = e^{2πix}. For Λ ⊂ ℤ, R(Λ) = sup_{r≠0} #{(λ,λ′) ∈ Λ² : λ − λ′ = r}; we assume 1 ≤ R(Λ) ≤ R. L²_Λ = {f ∈ L²(𝕋) : f̂(m) = 0 for m ∉ Λ}. For measurable E with |E| > 0, C(E,Λ) is the best constant in ‖f‖₂² ≤ C(E,Λ)∫_E|f|² (f ∈ L²_Λ). β* is the infimum of the β > 0 such that for every R there is B(R,β) with C(E,Λ) ≤ exp(B(R,β)|E|^{-β}) for all Λ with R(Λ) ≤ R and all measurable E with |E| > 0.
>
> **Arc-sets.** An *arc* is a closed arc of 𝕋 of positive length less than 1. An *arc-set* is a non-empty finite union of arcs, or 𝕋. If F ≠ 𝕋 is an arc-set, its *components* are its maximal arcs c (length ℓ_c), and its *gaps* are the components of 𝕋 ∖ F (open arcs). Every gap g lies between two components, its *neighbours* c and c′ (if F has one component, c = c′).
>
> **Thin gaps, closure.** Let 0 < θ ≤ 1/16. A gap g of F with neighbours c, c′ is *θ-thin* if |g| ≤ θ(ℓ_c + ℓ_{c′}) (for one component: |g| ≤ 2θℓ_c). F is *θ-thick* if F ≠ 𝕋 and F has no θ-thin gap. The map M_θ adds to F the closures of all its θ-thin gaps. Every application of M_θ that changes F lowers the number of components or produces 𝕋. So the sequence F, M_θF, M_θ²F, … becomes constant after at most #components steps. Its final value is the *θ-closure* cl_θ(F): either 𝕋 or a θ-thick arc-set containing F. We put cl_θ(𝕋) = 𝕋.
>
> **Lemma 1 (growth of thick arc-sets).** There is an absolute constant C₁ with the following property. Let 0 < θ ≤ 1/16, R ≥ 1, let Λ ⊂ ℤ with R(Λ) ≤ R, and let G be a θ-thick arc-set. There is an arc-set G₁ ⊃ G, depending only on G and θ, with |G₁| ≥ (1 + θ/16)|G| and
> ∫_{G₁}|f|² ≤ exp(C₁R/|G|) ∫_G|f|²  for all f ∈ L²_Λ.
>
> **Theorem 2 (reduction to thin gaps).** Let 0 < θ ≤ 1/16 and β ≥ 1. The following are equivalent.
> (i) For every R ≥ 1 there is B_R < ∞ with log C(E,Λ) ≤ B_R|E|^{-β} for all Λ with R(Λ) ≤ R and all measurable E ⊂ 𝕋 with |E| > 0.
> (ii) (THL_β) For every R ≥ 1 there is A_R < ∞ with
>  ∫_{cl_θ(F)}|f|² ≤ exp(A_R|F|^{-β}) ∫_F|f|²
> for all Λ with R(Λ) ≤ R, all f ∈ L²_Λ and all arc-sets F.
> Quantitatively: (i) implies (ii) with A_R = B_R; (ii) implies (i) with B_R = (C₂/θ)(A_R + R), C₂ absolute. The same holds for the uniform forms B(R/|E|)^β and A(R/|F|)^β. Consequently, for every fixed θ ∈ (0, 1/16],
>  β* = inf{β ≥ 1 : THL_β holds}.
> (Here β* ≥ 1 is the known lower bound from arcs; (i) for some β implies (i) for every larger β.)
>
> **Corollary 3 (known instances of THL).** THL_2 holds. For arc-sets F with at most K components, ∫_{cl_θ(F)}|f|² ≤ exp(C(R/|F|) log 2K)∫_F|f|². For the periodic Swiss-cheese sets F of `targets/zygmund-exponent/constructor_B.md`, Theorem B9 (under its hypotheses, with at most n = [8R/|F|] levels), ∫_{cl_θ(F)}|f|² ≤ exp(C(R/|F|) log(CR/|F|))∫_F|f|². In particular β* = 1 would follow from THL_1, and β* < 2 from THL_β for one β < 2.
>
> **Proposition 4 (dense form).** Let 0 < ε ≤ 1, 0 < θ ≤ min(1/16, ε/8) and β ≥ 1. THL_β holds if and only if the following holds.
> (THL^ε_β) For every R ≥ 1 there is A′_R < ∞ with ∫_H|f|² ≤ exp(A′_R|F|^{-β})∫_F|f|² for all Λ with R(Λ) ≤ R, all f ∈ L²_Λ and all arc-sets F ⊂ H ⊂ cl_θ(F) with |H ∖ F| ≤ ε|F|.
> Quantitatively, THL_β implies THL^ε_β with A′_R = A_R, and THL^ε_β implies THL_β with A_R = (3/ε)A′_R. So β* = inf{β ≥ 1 : THL^ε_β holds} for every such ε and θ.

## 2. Claim ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| 1 | Lemma 1 (growth of θ-thick arc-sets, gain θ/16, cost exp(C₁R/\|G\|)) | [proved] | §4.2 |
| 2 | Theorem 2, (i) ⇒ (ii) | [proved] (trivial) | §4.3 |
| 3 | Theorem 2, (ii) ⇒ (i), and β* = inf{β : THL_β} | [proved] | §4.3 |
| 4 | Corollary 3 | [proved] from the theorems on the sheet | §4.4 |
| 4a | Proposition 4 (THL ⟺ THL with filled part of relative measure ≤ ε); cl_θ is a monotone closure operator | [proved] | §4.1(c)–(d), §4.5 |
| 5 | The mechanisms (C1)–(C7) give measure ≲ C(R)/t at level e^{-t} | [heuristic] | §5 |
| 6 | For Mian–Chowla prefixes, no set with several components that was found (14 to 30 random starts, measures 0.1 and 0.05) beats the descent started at the arc; for other B₂ sets, at measures above their natural scale, unions of many arcs can beat the arc | [numerical] | §6 |
| 7 | THL with an exponent below 2 | [open] | §7 |
| 8 | THL for an arc with thin holes at L ≫ n levels, already for periodic positions | [open] | §7 |

## 3. Facts used (with their source and hypotheses)

All three are from the proof printed on sheet N133 (`problems/N133-…/problem.tex`, section "Our progress", theorem "The power 2 without loss"); that proof passed a hostile audit and a second check (`targets/hadamard-log-power/audit_hostile_A.md`, Section 7; `targets/hadamard-log-power/second_check_proposition_B.md`). Write v_s = f(· + s).

**(F1) Few bad directions (Step 4 there).** If E′ ⊂ 𝕋 is measurable, |E′| > 0, and R(Λ) ≤ R, there is a subspace V ⊂ L²_Λ with dim V ≤ 4R/|E′| and ∫_{E′}|g|² ≥ ½|E′|‖g‖² for all g ∈ L²_Λ orthogonal to V.
(Proof there: the off-diagonal part of (\hat{1_{E′}}(λ − λ′)) has squared Hilbert–Schmidt norm ≤ R|E′|, so it has at most 4R/|E′| eigenvalues below −|E′|/2.)

**(F2) Local estimate (Step 1 there).** Let f ∈ L²(𝕋), f ≠ 0, be defined and finite at every point, let F ⊂ 𝕋 be measurable, n ≥ 1, κ ≥ 0, 0 < δ ≤ 1. Suppose that for all s₀,…,s_n ∈ [0,4δ] there is a unit vector a ∈ ℂ^{n+1} with ‖Σ_k a_k v_{s_k}‖ ≤ κ. Let J₁,…,J_M be arcs of length at most δ with |J_i ∩ F| ≥ ½|J_i|, almost no point lying in more than two of them. Then ∫_{∪J_i}|f|² ≤ C₀ⁿ(∫_F|f|² + κ²), C₀ absolute.

**(F3) Bathtub reduction (proof of (b) and the remark "The factor log(2K)" there).** If f is a trigonometric polynomial in L²_Λ, |f|² is not constant, and E is measurable with |E| = μ ∈ (0,1), then F = {|f|² ≤ s} with |F| = μ exists, ∫_F|f|² ≤ ∫_E|f|², and F is an arc-set up to finitely many points. Trigonometric polynomials are dense in L²_Λ, so C(E,Λ) is the supremum of ‖f‖²/∫_E|f|² over them.

We also use the conclusion of the theorem on the sheet, log C(E,Λ) ≤ C R²/|E|², and the bound for unions of K arcs, log C(E,Λ) ≤ C(R/|E|) log 2K (only for Corollary 3).

## 4. Proofs

### 4.1 Two facts about arc-sets

(a) *A θ-thick arc-set G satisfies |G| ≤ 1/(1+2θ).* Each component is a neighbour of exactly two gaps (counted with multiplicity), so Σ_g (ℓ_{c(g)} + ℓ_{c′(g)}) = 2|G|. As no gap is thin, 1 − |G| = Σ_g|g| > θ·2|G|.

(b) *The θ-closure is well defined.* If F has a θ-thin gap g between distinct components c, c′, then F ∪ ḡ merges c and c′; filling several thin gaps at once merges along chains. If F has one component and its gap is thin, M_θF = 𝕋. If M_θF ≠ F, M_θF has fewer components than F, or equals 𝕋. So M_θ^k F is constant for k ≥ #components(F). An arc-set with all gaps thick is a fixed point. Hence cl_θ(F) is 𝕋 or θ-thick, and F ⊂ cl_θ(F).

(c) *Monotonicity: if F ⊂ F′ are arc-sets, then cl_θ(F) ⊂ cl_θ(F′).* It suffices to show:

(4.0) *Let G′ be θ-thick, H ⊂ G′ an arc-set, and g a θ-thin gap of H. Then g ⊂ G′.*

Let c and c′ be the neighbours of g in H, c′ to the right of g (c = c′ if H has one component), and let c̃ ⊃ c, c̃′ ⊃ c′ be the components of G′ containing them. Suppose g ⊄ G′. Then c̃ ends inside g (or at the right end of c), and the gap g̃ of G′ that starts there ends at a component of G′ that is not beyond c′; so g̃ ⊂ g, and c̃ is a neighbour of g̃. In the same way there is a gap g̃′ ⊂ g of G′ that ends at the left end of c̃′.
If g̃ = g̃′, its neighbours are c̃ and c̃′, and |g̃| ≤ |g| ≤ θ(ℓ_c + ℓ_{c′}) ≤ θ(ℓ_{c̃} + ℓ_{c̃′}), so g̃ is a θ-thin gap of G′: a contradiction.
If g̃ ≠ g̃′, they are disjoint subsets of g, so |g̃| + |g̃′| ≤ θ(ℓ_c + ℓ_{c′}), and |g̃| ≤ θℓ_c ≤ θℓ_{c̃} or |g̃′| ≤ θℓ_{c′} ≤ θℓ_{c̃′}. In both cases one of them is θ-thin for G′: a contradiction. (For one component the same argument applies with c = c′.) This proves (4.0).
Now let F ⊂ F′ and G′ = cl_θ(F′). If G′ = 𝕋, there is nothing to prove. Otherwise G′ is θ-thick and F ⊂ F′ ⊂ G′. By (4.0), M_θF ⊂ G′, and inductively M_θ^kF ⊂ G′ for all k.

(d) *Filling one gap at a time.* Let F be an arc-set. Start with H = F, and as long as the current set H has a θ-thin gap, fill one of them (any one). By (c) and idempotence every set H obtained in this way satisfies F ⊂ H ⊂ cl_θ(F): if H ⊂ cl_θ(F) and g is θ-thin for H, then H ∪ ḡ ⊂ cl_θ(H) ⊂ cl_θ(cl_θ(F)) = cl_θ(F). The process stops, since every filling lowers the number of components or gives 𝕋. When it stops, H is θ-thick or 𝕋, so H = cl_θ(H) ⊃ cl_θ(F). So it ends exactly at cl_θ(F), whatever the order. In particular a set H with F ⊂ H ⊂ cl_θ(F), H ≠ cl_θ(F), always has a θ-thin gap, and cl_θ(H) = cl_θ(F).

### 4.2 Proof of Lemma 1

Let G be θ-thick with components c = [a_c, b_c], ℓ_c = b_c − a_c, and let I(f) = ∫_G|f|².

*The median scale.* For δ > 0 put φ(δ) = Σ_{c: ℓ_c ≥ 8δ} ℓ_c. This function is non-increasing and left-continuous, it takes finitely many values, φ(δ) = |G| for small δ, and φ(δ) = 0 for δ > max ℓ_c/8. Let δ* be the largest δ with φ(δ) ≥ |G|/2 (it exists and equals ℓ_{c₀}/8 for some c₀). Then
(4.1) Σ_{ℓ_c ≥ 8δ*} ℓ_c ≥ |G|/2 and Σ_{ℓ_c ≤ 8δ*} ℓ_c ≥ |G|/2.
The second inequality holds because φ(δ) < |G|/2 for δ slightly larger than δ*, and then {c : ℓ_c ≥ 8δ} = {c : ℓ_c > 8δ*}. Also δ* ≤ 1/8.

*Relations between shifts.* Let n = ⌊16R/|G|⌋; then n ≥ 16. Let s₀,…,s_n ∈ [0,4δ*] and E′ = ∩_k(G − s_k). If ℓ_c ≥ 8δ* and x ∈ [a_c, b_c − 4δ*], then x + s_k ∈ c for all k. So E′ contains these arcs, and by (4.1)
|E′| ≥ Σ_{ℓ_c ≥ 8δ*}(ℓ_c − 4δ*) ≥ ½ Σ_{ℓ_c ≥ 8δ*} ℓ_c ≥ |G|/4.
Let V be the space of (F1) for E′; dim V ≤ 4R/|E′| ≤ 16R/|G|, so dim V ≤ n. The map a ↦ (⟨Σ_k a_k v_{s_k}, w⟩)_w, w in an orthonormal basis of V, has a non-trivial kernel in ℂ^{n+1}. Take a unit vector a in it and g = Σ_k a_k v_{s_k}; g ∈ L²_Λ (translation invariance) and g ⊥ V. Since E′ + s_k ⊂ G,
‖g‖² ≤ (2/|E′|)∫_{E′}|g|² ≤ (2/|E′|)(n+1)Σ_k∫_{E′}|f(x+s_k)|²dx ≤ 2(n+1)²I/|E′| ≤ 8(n+1)²I/|G| =: κ².
As n + 1 > 16R/|G| ≥ 16/|G|, κ² ≤ (n+1)³I/2.

*The arcs.* For each component c let h_c = (θ/2)·min(ℓ_c, δ*), J_c⁻ = [a_c − h_c, a_c + h_c], J_c⁺ = [b_c − h_c, b_c + h_c]. Then:
- |J_c^±| = 2h_c ≤ θδ* ≤ δ*.
- h_c ≤ ℓ_c/32, so [a_c, a_c + h_c] ⊂ c and [b_c − h_c, b_c] ⊂ c, whence |J_c^± ∩ G| ≥ ½|J_c^±|.
- J_c⁻ ∩ J_c⁺ = ∅, because ℓ_c > 2h_c.
- If g is the gap between c and the next component c′ (c′ = c if there is one component), then J_c⁺ and J_{c′}⁻ meet only if |g| ≤ h_c + h_{c′} ≤ (θ/2)(ℓ_c + ℓ_{c′}). This is impossible, since g is not θ-thin.
- Let g be a gap next to c with other neighbour c′. Then h_c ≤ (θ/2)ℓ_c < |g|/2, so J_c^± reaches less than half way into g. Hence J_c^± lies in c together with parts of the two gaps next to c, and arcs of two different components can meet only in a common gap, which the previous point excludes.
So the 2·#components arcs J_c^± are pairwise disjoint.

*Applying (F2).* First let f be a trigonometric polynomial in L²_Λ, f ≠ 0. (Then I(f) > 0, since a trigonometric polynomial that vanishes on a set of positive measure is 0.) By (F2) with F = G, δ = δ* and this n and κ,
∫_{∪_c(J_c⁻ ∪ J_c⁺)}|f|² ≤ C₀ⁿ(I + κ²) ≤ C₀ⁿ(1 + (n+1)³)I.
Let G₁ = G ∪ ∪_c(J_c⁻ ∪ J_c⁺), an arc-set depending only on G and θ. Then ∫_{G₁}|f|² ≤ (1 + C₀ⁿ(1 + (n+1)³))I ≤ exp(C₁R/|G|)I, because n ≤ 16R/|G| and n ≥ 16. For general f ∈ L²_Λ approximate by trigonometric polynomials in L²_Λ; both sides are continuous in L².

*The gain.* The arcs J_c^± are disjoint and each meets 𝕋 ∖ G exactly in a half-open arc of length h_c, so |G₁ ∖ G| = Σ_c 2h_c = θΣ_c min(ℓ_c, δ*). By (4.1), Σ_c min(ℓ_c,δ*) ≥ Σ_{ℓ_c ≤ 8δ*} ℓ_c/8 ≥ |G|/16. Hence |G₁| ≥ (1 + θ/16)|G|. ∎

### 4.3 Proof of Theorem 2

*(i) ⇒ (ii).* ∫_{cl_θ(F)}|f|² ≤ ‖f‖² ≤ C(F,Λ)∫_F|f|² ≤ exp(B_R|F|^{-β})∫_F|f|².

*(ii) ⇒ (i).* Fix R, Λ and E with |E| = μ ∈ (0,1) (for |E| = 1 there is nothing to prove).

*Step 1: reduction to arc-sets.* By (F3) it suffices to show ‖f‖² ≤ exp(B_Rμ^{-β})∫_F|f|² for trigonometric polynomials f ∈ L²_Λ and arc-sets F with |F| = μ; adding or removing finitely many points changes neither side. (If |f|² is constant, ‖f‖² = μ^{-1}∫_E|f|² and log(1/μ) ≤ μ^{-β} ≤ B_Rμ^{-β}, since B_R ≥ 1.)

*Step 2: the scheme.* Put F₀ = F. For i = 0,1,2,…: let G_i = cl_θ(F_i). If G_i = 𝕋, stop. Otherwise G_i is θ-thick (§4.1(b)), and we let F_{i+1} = (G_i)₁ be the set of Lemma 1. Then
|F_{i+1}| ≥ (1 + θ/16)|G_i| ≥ (1 + θ/16)|F_i|, so |F_i| ≥ q^iμ and |G_i| ≥ q^iμ with q = 1 + θ/16.
By §4.1(a) a θ-thick set has measure at most 1/(1+2θ) < 1, so the scheme stops at some index m with q^mμ ≤ 1.

*Step 3: the chain.* By (ii) and Lemma 1, for every f ∈ L²_Λ,
‖f‖² = ∫_{G_m}|f|² ≤ e^{A_R|F_m|^{-β}}∫_{F_m}|f|² ≤ e^{A_R|F_m|^{-β} + C₁R/|G_{m−1}|}∫_{G_{m−1}}|f|² ≤ … ≤ exp(Σ_{i=0}^m A_R|F_i|^{-β} + Σ_{i=0}^{m−1}C₁R|G_i|^{-1})∫_F|f|².
Since β ≥ 1 and |G_i| ≤ 1, R|G_i|^{-1} ≤ R|G_i|^{-β}. So the exponent is at most
(A_R + C₁R)μ^{-β}Σ_{i≥0}q^{-iβ} ≤ (A_R + C₁R)μ^{-β}Σ_{i≥0}q^{-i} = (A_R + C₁R)μ^{-β}·(16+θ)/θ ≤ (C₂/θ)(A_R + R)μ^{-β}, C₂ = 17·max(1, C₁).
This is (i) with B_R = (C₂/θ)(A_R + R); note B_R ≥ 1, as used in Step 1. (A_R ≥ 0, since THL applied to a θ-thick F, for which cl_θ(F) = F, gives A_R ≥ 0.)

The uniform forms are proved in the same way: replace A_R|F|^{-β} by A(R/|F|)^β and use R/|G_i| ≤ (R/|G_i|)^β (R ≥ 1).

*The formula for β*.* By definition, β* is the infimum of the β for which (i) holds. By the equivalence it is the infimum of the β for which THL_β holds. ∎

### 4.4 Proof of Corollary 3

By the theorem on sheet N133, log C(E,Λ) ≤ CR²|E|^{-2}, so (i) and hence (ii) hold with β = 2. In all cases ∫_{cl_θ(F)}|f|² ≤ ‖f‖² ≤ C(F,Λ)∫_F|f|². For F with at most K components use log C(F,Λ) ≤ C(R/|F|)log 2K (same sheet); for periodic Swiss cheese use Theorem B9 of `targets/zygmund-exponent/constructor_B.md` (recorded in `paper/zygmund-exponent`, Corollary 5.9). ∎

### 4.5 Proof of Proposition 4

*THL_β ⇒ THL^ε_β.* H ⊂ cl_θ(F), so ∫_H|f|² ≤ ∫_{cl_θ(F)}|f|² ≤ exp(A_R|F|^{-β})∫_F|f|².

*THL^ε_β ⇒ THL_β.* Let F be an arc-set and K = cl_θ(F); we may assume F ≠ K. Put H₀ = F. Given H_j with F ⊂ H_j ⊂ K, H_j ≠ K, fill θ-thin gaps of the current set one at a time, starting from H_j (possible by §4.1(d)), and stop as soon as the measure is at least (1 + ε/2)|H_j| or the set is K. Call the result H_{j+1}.
- *One filling adds little.* If g is θ-thin for the current set H, then |g| ≤ θ(ℓ_c + ℓ_{c′}) ≤ 2θ|H| ≤ (ε/4)|H|.
- *Each stage is admissible for THL^ε.* Before the last filling of a stage the measure is less than (1 + ε/2)|H_j|, so |H_{j+1} ∖ H_j| ≤ (ε/2)|H_j| + (ε/4)(1 + ε/2)|H_j| ≤ ε|H_j|. By §4.1(d), H_j ⊂ H_{j+1} ⊂ cl_θ(H_j) = K.
So THL^ε_β gives ∫_{H_{j+1}}|f|² ≤ exp(A′_R|H_j|^{-β})∫_{H_j}|f|². All stages except possibly the last one multiply the measure by at least 1 + ε/2. So there are finitely many stages, the last one ends at K, and |H_j| ≥ (1 + ε/2)^j|F| for every stage j. Therefore
∫_K|f|² ≤ exp(A′_R|F|^{-β}Σ_{j≥0}(1 + ε/2)^{-jβ})∫_F|f|² ≤ exp((3/ε)A′_R|F|^{-β})∫_F|f|²,
because Σ_j(1 + ε/2)^{-j} = 1 + 2/ε ≤ 3/ε. With Theorem 2 this gives the formula for β*. ∎

### 4.6 Remarks on the statements

1. *What is new in Lemma 1.* The proof of the bound for unions of K arcs on the sheet grows every component by the same amount ℓ_min/16 per step, which is slow when the lengths are spread over many scales; this is one source of log K. Lemma 1 works at the *median* component length and lets every component grow by an amount proportional to min(ℓ_c, δ*). This gives a fixed proportion of the measure per step, as long as no gap is thin.
2. *Why thin gaps are the only obstruction.* In the scheme of Theorem 2, thin gaps are the only reason why a step could fail to gain a fixed proportion: without them the extensions of neighbouring components do not collide. Theorem 2 makes this precise: filling all thin gaps at once (THL) is equivalent to the bound for all measurable sets.
3. *The factor log 2K.* In the uniform form with β = 1, Theorem 2 says: C(F,Λ) ≤ exp(C R/|F|) for all finite unions of arcs F (with any number of components) if and only if THL holds with exponent 1. So the question on sheet N133 whether the factor log 2K is needed is equivalent to THL_1. (If the bound holds for all unions of arcs, then ∫_{cl_θ(F)}|f|² ≤ ‖f‖² ≤ exp(C R/|F|)∫_F|f|²; the converse is Theorem 2.)
4. *The dense form.* By Proposition 4 the obstruction already lives in the regime |H ∖ F| ≤ ε|F| with a small fixed ε. The union bound (all n+1 shifts keep half of F) needs a proportion of holes ≤ 1/(Cn), n ≍ R/|F|. So the open range for the proportion of thin holes is between 1/(Cn) and a small constant.
5. *THL is global.* The cost in THL is measured by |F|, not by the measures of the components of cl_θ(F). Applying a one-arc version of THL to each component separately would cost exp(A|F ∩ J|^{-β}) for each component J. That is too much when there are many small components, so we do not know whether the one-arc case suffices.
6. *Lemma 1 is (ML1) for thick sets.* With D(G) = sup_f ‖f‖²/∫_G|f|², Lemma 1 gives D(G) ≤ exp(C₁R/|G|)·D(G₁) with |G₁| ≥ (1 + θ/16)|G|, for every θ-thick arc-set G. This is the doubling lemma (ML1) of the earlier pass (paper `zygmund-exponent`, Problem 8.2), without the logarithm, restricted to thick arc-sets.

## 5. Which side is more likely? (heuristic)

By the bathtub principle, β* = inf β with μ{|f| < e^{-t}} ≤ B(R,β)t^{-1/β} for all f with ‖f‖₂ = 1, spec f ⊂ Λ, R(Λ) ≤ R. We tried to produce large sublevel sets and always obtained measure ≲ C(R)/t.

- (C1) *One deep zero* (Mandelbrojt; Erdős–Turán blocks): k ≍ t frequencies in [0, k²], level e^{-ck} on an arc of length ≍ 1/k. Measure ≍ 1/t; this is the extremal arc.
- (C2) *Several zeros.* A block of k frequencies allows k − 1 vanishing conditions. A zero of order ν gives level e^{-t} on a length ≍ (ν/k²)e^{-t/ν}. The function ν ↦ νe^{-t/ν} is convex on (0,∞), so for a given total order it is best to put all of it at one point.
- (C3) *Several blocks at one scale.* Smallness e^{-t} on an arc of length ≍ 1/t uses ≍ t frequencies in a window of length ≍ t². Since |Λ ∩ I| ≤ 1 + √(2R|I|), one window holds only O(√R) such blocks. Blocks at different scales give arcs of different lengths, and the longest one dominates.
- (C4) *Small corrections by two-sided blocks* (the mechanism of the negative answer to Havin's question, sheet N128). A correction that creates a deep zero at a new point must be centred at the frequencies it corrects (otherwise the Lagrange factors grow like (distance/spacing)^{order}). So all corrections at one scale compete for one window, as in (C3).
- (C5) *Sums over super-lacunary scales* f = Σ_j f_j(M_j x). Such sums keep R bounded; products do not. The values at different scales are nearly independent, so μ{|Σ_j f_j| < ε} ≲ min_j sup_w μ{|f_j − w| < ε}. Contact of high order between terms of very different scales is impossible, because their derivatives live at different scales.
- (C6) *Approximate periodicity* (Λ in a Bohr set of width ε). Repeating the small set along the period shrinks the arc by the factor ε. Exact periodicity is a dilation and gives nothing new.
- (C7) *Taylor regime* (many frequencies below 1/s for a set made of K grains of size s, as in the Hadamard example). K grains need K·J conditions, J ≈ t/log(1/(Ws)), from at most √(2RW) frequencies in [0,W]. Optimizing over W and s gives measure ≲ √R/t.

For exact n-term exponential sums thin gaps should be cheap. For polynomials of degree n, the Bernstein–Walsh inequality bounds |p| in a gap by e^{n g} times its maximum on the good set, where g is the Green function; for one centred gap of relative half-width ε, g ≈ ε at its centre, and heuristically thin holes of relative sizes ρ_j at many levels cost only e^{O(nΣ_jρ_j)}. The losses in the known proofs come from approximation errors (§7). **Our expectation: β* = 1.**

## 6. Numerics (evidence only)

Scripts in `code_A/` (double precision, grid of 2^14 or 2^15 points, one process with `nice -n 10`). For a fixed B₂-set Λ and a measure μ, we minimize λ_min(T_E) over sets E of measure μ by alternating between the lowest eigenvector f of T_E = (\hat{1_E}(λ−λ′)) and the sublevel set of |f|² of measure μ (bathtub). Each alternation does not increase λ_min. Starts: an arc, random unions of 2 to 11 arcs, thick Cantor sets with random hole positions, random sets. We report μ·(−log λ_min).

- *Mian–Chowla prefixes* (the greedy B₂ sequence, 20, 24 and 28 elements). At μ = 0.1 and 0.05 the descent started at the arc gave 1.553 and 1.440 (for 24 elements at μ = 0.05 it stayed at one arc). Every set with several components that was found from 14 to 30 random starts gave less: 1.202 and 1.188 for 20 elements, 1.410 and 1.322 for 28 elements, 1.163 for 24 elements at μ = 0.05. (`arcs_vs_others.txt`, `run_0.05.txt`.)
- *Erdős–Turán blocks* S_p. Near their natural scale (S₂₃ at μ = 0.016, S₃₁ at μ = 0.012) no set with several components beat the arc. At μ = 0.05, above the natural scale of S₂₃, unions of 10 to 32 short arcs gave up to 0.566 against 0.170 for the arc (`run_0.05.txt`, `structure_et.txt`). The same happened for a random greedy B₂ set of 20 elements: 0.924 against 0.779 at μ = 0.1 and 0.600 against 0.550 at μ = 0.05. This is a finite-size effect: a block of p frequencies can only make arcs of length ≍ 1/p small, so a longer arc is wasted. For the same μ the Mian–Chowla arc gives a much larger value (1.440).
- *Thick Cantor sets* (3 or 5 levels, relative hole sizes 0.1 and 0.2, random positions) did not beat the arc of the same measure for the Mian–Chowla set (1.11, 0.93, 0.59 against 1.44).
- *Precision.* Rows with λ_min below about 10^{-15} are meaningless in double precision and were discarded (all rows with μ ≤ 0.008 for S_p and μ = 0.03 for the Mian–Chowla sets).

These computations concern spectra of span ≤ 2000, where the known bound (R/μ)log 2N already allows a factor ≈ 8 over the arc. They cannot detect a power growth in 1/μ and do not decide β*.

## 7. Why THL is hard; the smallest missing lemma

*What the known tools give for THL.* Let F be an arc minus thin holes at L levels, of relative sizes ρ_j (Σρ_j ≲ 1), and n ≍ R/|F|.
- Level by level (one application of (F2) per level, with the relation taken from the set filled so far) costs e^{Cn} per level, so e^{CnL}.
- The union bound fills a batch of levels with Σρ_j ≤ 1/(Cn) in one step, so e^{Cn·min(L, Cn)}. This is the power 2 when L ≳ n.
- For periodic positions (holes at the same place in every cell), lattice shifts make all finer levels invisible, so one relation from F itself serves every level. The jump lemma then costs poly(n) per level (`targets/zygmund-exponent/constructor_B.md`, Theorem B9): e^{O(n log n) + L log(n²)}. This is the power 1 up to a logarithm only for L ≲ n. For L ≫ n (for example n² levels with ρ_j = n^{-2}) it gives n² log n again. **So THL is open even for periodic positions when L ≫ n.**
- For random positions, no shift t much larger than the finest scale keeps F (heuristically: the n+1 points x + kt meet the holes of each finer level independently). So relations at coarse scales are only available from the filled set, and the approximation constant e^{Cn} of (F2) (or of the jump lemma with step multiplication) multiplies from level to level.

*The "most shifts" device of the Hadamard proof.* In `paper/rademacher-fourier-exponent-two` (Lemma "relations") one only asks x + kt ∈ E for most k. After pigeonholing over the set J of good indices, the common set E′ has measure e^{-cn}|E|. For Hadamard gaps the number of bad directions is O(log(2/|E′|)) = O(n), and this is absorbed. Here it is 4R/|E′| = e^{cn}·4R/|E|. This is sharp for arcs: a Sidon block has ≍ 1/μ eigenvalues below even e^{-c/μ}·μ on an arc (`targets/zygmund-exponent/constructor_A.md`, Proposition 4.1). So this device fails as it stands. A possible way around: for sets E′ that are random thinnings of E at fine scales, the number of bad directions might be governed by the coarse structure of E′ rather than by |E′|. This would need a random-matrix bound for (\hat{1_{E′}}(λ−λ′)) that holds uniformly over all spectra with R(Λ) ≤ R. We did not attempt it.

*Smallest missing lemma.* **THL^ε_β for some β < 2 and some ε > 0** (Proposition 4): if F ⊂ H ⊂ cl_θ(F) are finite unions of arcs with |H ∖ F| ≤ ε|F|, then ∫_H|f|² ≤ exp(A_R|F|^{-β})∫_F|f|². Its simplest open instances, up to splitting into stages as in §4.5:
- (a) F = I ∖ H, I an arc, H thin holes at L ≫ n levels, relative size 1/L per level, *periodic* positions;
- (b) the same with independent uniformly random positions (paper `zygmund-exponent`, Problem 8.4, where L ≍ n and relative size 1/(n+1)).

Evidence for THL_1: Bernstein–Walsh for exact exponential sums (§5), the periodic case with L ≤ n levels, and the absence of any counterexample mechanism. Evidence against: none found; the only losses we can identify are in the error terms of the approximation by exponential sums.

## 8. Literature and novelty

- Sheet N133, `paper/zygmund-exponent` (version 1.4), `targets/zygmund-exponent` (constructors A and B), `targets/zygmund-special-classes`, `targets/hadamard-log-power`, `paper/rademacher-fourier-exponent-two`, sheet N128 (negative answer to Havin's question), and the literature sweeps `catalog/recheck/sweep2_E1.md` (N133: no change) and `sweep3_F.md` (N133: no hit, searches up to 22 December 2026, 02:35 PT).
- Lemma 1 and Theorem 2: **new as far as we can tell**. They are short consequences of the audited Steps 1 and 4 on sheet N133 together with the median-scale growth. Credit: the scheme of enlarging the set step by step and the relations between shifts are Nazarov's (1993); the median choice of the scale is taken from the proof of Proposition "one step" in `paper/rademacher-fourier-exponent-two`, where it is applied to densities; here it is applied to component lengths.
- No paper improves β* ≤ 2 or the lower bound 1 (sheets and sweeps above).

## 9. What an auditor should attack

1. Lemma 1: the claim that the arcs J_c^± are pairwise disjoint, in particular for a set with one or two components and around the gap between the last and the first component on the circle; and the identity |G₁ ∖ G| = Σ_c 2h_c.
2. Lemma 1: the inequality |E′| ≥ |G|/4 for *every* tuple s₀,…,s_n ∈ [0,4δ*], and the use of (F1) with the set E′ that depends on the tuple (the hypothesis of (F2) is a statement for each tuple separately, so this is allowed).
3. The median scale (4.1): left-continuity of φ and the second inequality.
4. Theorem 2: termination of the scheme (§4.1(a)) and the geometric sum; the case where cl_θ(F₀) = 𝕋 at once.
5. §4.1(b)–(d): that M_θ terminates and that cl_θ(F) is θ-thick or 𝕋; the monotonicity statement (4.0), in particular the case of two different gaps g̃ ≠ g̃′ and of one component; the independence of the order.
6. Proposition 4: that one filling adds at most 2θ|H| (one component: |g| ≤ 2θℓ_c), and the count of stages.
7. The combinatorics can be tested by machine: `code_A/check_lemma1.py` (19 991 random θ-thick arc-sets: the arcs J_c^± never meet, the gain is at least 0.090·θ|G| against the claimed θ|G|/16, |E′| ≥ |G|/4 for random tuples) and `code_A/check_closure.py` (4000 random arc-sets and thin Cantor sets: filling thin gaps one at a time in random order always ends at cl_θ(F); every stage of §4.5 adds at most 0.62·ε|H_j|). All assertions hold.
8. The passage from trigonometric polynomials to all f ∈ L²_Λ in Lemma 1 and in (F3).

## 10. Proposed sheet text (LaTeX)

```latex
\subsection*{Reduction to thin gaps}
Let $0<\theta\le\frac1{16}$. A gap $g$ of a finite union of arcs $F\ne\mathbb T$ (a component of $\mathbb T\setminus F$) with neighbouring components $c,c'$ is \emph{$\theta$-thin} if $|g|\le\theta(|c|+|c'|)$. Filling all $\theta$-thin gaps, and repeating this until none is left, gives the \emph{$\theta$-closure} $\mathrm{cl}_\theta(F)$; it is $\mathbb T$ or a union of arcs without $\theta$-thin gaps.
\begin{theorem*}
(a) There is an absolute constant $C$ such that every finite union of arcs $G\ne\mathbb T$ without $\theta$-thin gaps is contained in a finite union of arcs $G_1$ with $|G_1|\ge(1+\frac\theta{16})|G|$ and $\int_{G_1}|f|^2\le e^{CR(\Lambda)/|G|}\int_G|f|^2$ for all $f\in L^2_\Lambda$.

(b) Let $\beta\ge1$. There are constants $B_R$ $(R\ge1)$ with $\log C(E,\Lambda)\le B_R\,\mu(E)^{-\beta}$ whenever $R(\Lambda)\le R$ and $\mu(E)>0$, if and only if there are constants $A_R$ with
\[
\int_{\mathrm{cl}_\theta(F)}|f|^2\le e^{A_R|F|^{-\beta}}\int_F|f|^2
\]
for all finite unions of arcs $F$, all $\Lambda$ with $R(\Lambda)\le R$ and all $f\in L^2_\Lambda$. So $\beta^*$ is the optimal exponent in this thin-gap inequality, for every fixed $\theta$.

(c) Let $0<\varepsilon\le1$ and $\theta\le\min(\frac1{16},\frac\varepsilon8)$. In (b) it suffices to consider the inequality $\int_H|f|^2\le e^{A_R|F|^{-\beta}}\int_F|f|^2$ for finite unions of arcs $F\subset H\subset\mathrm{cl}_\theta(F)$ with $|H\setminus F|\le\varepsilon|F|$.
\end{theorem*}
\emph{Proof in brief.} (a) Take the median component length $8\delta$ (half of $|G|$ lies in components of length $\ge8\delta$, half in components of length $\le8\delta$). All $n+1\asymp R/|G|$ shifts in $[0,4\delta]$ keep the long components up to their last $4\delta$, so they intersect in measure $\ge|G|/4$ and have a small combination; the local estimate of the proof of the power $2$ then extends every component $c$ by $\frac\theta2\min(|c|,\delta)$ on both sides, and thick gaps keep these extensions disjoint. (b) Alternate closure and (a); the measure grows geometrically, so the costs form a geometric series. The converse is trivial. (c) The closure is a monotone closure operator, so thin gaps can be filled one at a time in any order; each filling adds at most $2\theta$ times the measure of the current set, and one stops whenever the measure has grown by the factor $1+\frac\varepsilon2$.
\emph{Consequence.} The only obstruction to $\beta^*<2$ is the filling of thin gaps at many scales, with a small total measure; multi-scale dust is of this kind. In the same way, the factor $\log(2K)$ in \eqref{eq:arcs} can be dropped for all $K$ if and only if the thin-gap inequality holds with exponent $1$ in the uniform form $e^{AR(\Lambda)/|F|}$. The thin-gap inequality holds with exponent $2$, and with exponent $1$ and a factor $\log 2K$ for $K$ arcs. It is open with every exponent below $2$, already for an arc with periodic thin holes at $L\gg R/|F|$ levels.
```

## Errata after the audit (22 December 2026)

The text above is unchanged (md5 `f2ae08215dd116bb0e21ab52291aaee9`). Reports: `audit_hostile_A.md` (fixes F1–F6, corrections in its Section 11), `blind_reconstruction_A.md`. All proofs in Section 4 are correct. The changes concern what the statements mean.

- **E1 (Theorem 2, Proposition 4; F1).** Both are true, but they are not reductions. For every η > 0 there is an arc-set D with |D| ≤ η and cl_θ(D) = 𝕋: remove from the circle a gap of length 2θ/(1+2θ), then from every remaining arc its middle part of relative length θ/(1+θ), and repeat the last operation often enough. By monotonicity cl_θ(F ∪ D) = 𝕋 for every F, so THL_β for all arc-sets contains the inequality log C(E,Λ) ≤ A_R|E|^{−β} at once, with the same constant and without Lemma 1. In the same way THL^ε_β is the inequality for all pairs F ⊂ H with |H∖F| ≤ ε|F|, thin gaps or not. So the following sentences are withdrawn:
  - Status (2), "So the exponent is decided by thin gaps alone; all other multi-scale structure costs at most the exponent 1", and the words "complete reduction" in the status line; Status (3), "So the whole question lives on arc-sets with a small proportion of thin holes";
  - §4.6, items 2–4, as far as they say more than the formal equivalence ("Why thin gaps are the only obstruction", "the obstruction already lives in the regime |H ∖ F| ≤ ε|F|"); item 3 says only that the factor log 2K can be dropped if and only if it can be dropped;
  - §7, "Smallest missing lemma": THL^ε_β is not smaller than the original problem;
  - §8: novelty is claimed for Lemma 1 only.
- **E2 (periodic positions; F2).** Ledger row 8, the third bullet and instance (a) of §7, and the last sentence of §10 are withdrawn. For L levels of the periodic sets of the paper `zygmund-exponent` its Remark 5.10(1) gives log C(E,Λ) ≤ O((R/μ)log(2R/μ)) + L log(3n²), so an exponent below 2 is known for L ≤ n^{2−c}. For more levels see Proposition A in `audit_hostile_A.md`, Section 5, and `AUDIT.md` for the state of its verification.
- **E3 (Status (1), §4.6, item 6; F3).** Lemma 1 is the relative form of the doubling lemma (Remark 7.2 of the paper `zygmund-exponent`), without the logarithm, for arc-sets without θ-thin gaps. The doubling lemma itself is a statement about the supremum over all sets of given measure.
- **E4 (Corollary 3; F4).** The hypotheses of the periodic case are: an arc of M ≥ 8 cells of length d₁ (1/d₁ ∈ ℕ, Md₁ ≤ 1); at each of L ≤ n levels, n = ⌊8R/|F|⌋, the central part of relative length ρ is removed from every cell; the cells of consecutive levels have the ratio Q; ρ ≤ 1/(n+1), ρQ ∈ 4ℕ, (1−ρ)Q even, d₁ < |F|/2 (Definition 5.1, Theorem 5.8 and Corollary 5.9 of the paper). F is the closure of this set.
- **E5 (§4.6, item 1; F5).** Thickness is used only for the disjointness of the arcs J_c^±, that is, for the gain. The relations between shifts at the median scale hold for every arc-set.
- **E6 (§6; F6).** For the Erdős–Turán set S₂₃ at μ = 0.05 the three Cantor sets gave −log λ_min = 3.91, 4.14 and 4.22 against 3.39 for the arc (`code_A/run_0.05.txt`); they beat the arc. This is the finite-size effect described there in the second item.
- **E7 (Lemma 1).** The factor 1 + θ/16 can be replaced by 1 + θ/2: lengthen only the components c with ℓ_c ≤ 8δ*, by θℓ_c/2 at both ends (`blind_reconstruction_A.md`, Section 4). This version, with its proof, is on the sheet.
- **E8 (§10).** The proposed sheet text was not used; see the sheet N133, subsection "Unions of arcs without thin gaps".
