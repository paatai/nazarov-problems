Curated by Paata Ivanisvili

# A bump condition for arbitrary measures (N019)

Problem N019 (source: Nazarov–Reznikov–Treil–Volberg, J. Anal. Math. 121 (2013), arXiv:1202.2406, §5.2: "how one can bump general measures?"). Written Monday 21 December 2026, 21:38–21:55 PT.

**Status: PROVED (complete written proof; hostile audit and blind reconstruction not yet done).**
What is proved: a bump functional Λ_Q(σ) defined for every locally finite measure σ (no density needed), such that sup_Q⟨μ⟩_Q⟨ν⟩_QΛ_Q(μ)Λ_Q(ν) < ∞ implies that T_μ: L²(μ) → L²(ν) is bounded, uniformly over smooth truncations, for every Calderón–Zygmund operator with a Dini kernel (Theorem 1); the condition is stronger than A_2, and for absolutely continuous measures it is implied by the Orlicz bump condition of the source (Theorem 2); for μ = δ_0 it is equivalent to boundedness when ν is regular, and the summability in its definition cannot be dropped (Theorem 3). This answers the precise restatement on the sheet.
What is not claimed: necessity in general; that Λ is the smallest or the only natural bump; a version with separate conditions; p ≠ 2; principal values.

**Credit.** The part of the bump that sees only the number σ(Q)/|Q| ("direct comparison bump") is due to R. Rahm and S. Spencer, Israel J. Math. 223 (2018), 197–204, Theorem 1.2; that such conditions make sense for general measures is stated by R. Rahm, Analysis Math. 49 (2023). The Orlicz part is the classical argument of C. Pérez with the complementary function. What is added here: the combination in one functional that covers all measures and contains the Orlicz condition; the passage from sparse forms to T_μ for singular measures; the sharpness statement. See Section 11.

---

## 1. Claims

> **Definitions.** Cubes are half-open, with sides parallel to the axes, side ℓ(Q). μ, ν, σ are positive locally finite Borel measures on R^n (singular parts and common atoms allowed). ⟨σ⟩_Q = σ(Q)/|Q|; σ = s dx+σ_sing is the Lebesgue decomposition; ⟨f⟩_Q = |Q|^{−1}∫_Qf dx for functions. A *Young function* is a convex A: [0,∞) → [0,∞), A(0) = 0, A ≢ 0 (no doubling); ‖f‖_{A,Q} = inf{λ > 0: ⟨A(|f|/λ)⟩_Q ≤ 1}; its complementary function is A*(s) = sup_{t≥0}(st−A(t)).
> (ψ,A) is *admissible* if ψ: (0,∞) → [1,∞) is nonincreasing on (0,1], nondecreasing on [1,∞), Σ_{k∈Z}1/ψ(2^k) < ∞, and A is a Young function with ∫_1^∞A(t)t^{−3}dt < ∞. For σ(Q) > 0 put
>  Λ_Q(σ) = min{ψ(⟨σ⟩_Q), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}} (second entry +∞ if s = 0 a.e. on Q), β_Q(σ) = ⟨σ⟩_QΛ_Q(σ); β_Q(σ) = 0 if σ(Q) = 0.
> For admissible pairs (ψ_1,A_1), (ψ_2,A_2): D(μ,ν) = sup_Qβ^{(1)}_Q(μ)β^{(2)}_Q(ν) over all cubes.
> *Calderón–Zygmund operator:* T linear, bounded on L²(dx), kernel K, |K(x,y)| ≤ C_K|x−y|^{−n}, |K(x,y)−K(x′,y)|+|K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} for |x−y| > 2|x−x′|, ω: [0,1] → [0,∞) increasing, subadditive, ω(0) = 0, ‖ω‖_Dini = ∫_0^1ω(t)dt/t < ∞; Tf(x) = ∫K(x,y)f(y)dy for x ∉ supp f. C_T = ‖T‖_{L²→L²}+C_K+‖ω‖_Dini+ω(1).
> Fix χ ∈ C^∞(R), 0 ≤ χ ≤ 1, χ = 0 on (−∞,1], χ = 1 on [2,∞); K_δ(x,y) = K(x,y)χ(|x−y|/δ), K_δ(x,x) = 0, T_{μ,δ}f(x) = ∫K_δ(x,y)f(y)dμ(y) for bounded Borel f with compact support. "T_μ is bounded L²(μ) → L²(ν)" means: sup_{δ>0}‖T_{μ,δ}‖ < ∞.
>
> **Theorem 1.** If D(μ,ν) < ∞, then ‖T_{μ,δ}f‖_{L²(ν)} ≤ C D(μ,ν)^{1/2}‖f‖_{L²(μ)} for every Calderón–Zygmund operator T, all δ > 0 and all bounded Borel f with compact support; C = C(n,C_T,χ,ψ_1,A_1,ψ_2,A_2), in particular C does not depend on δ, μ, ν.
>
> **Theorem 2.** (i) Λ_Q(σ) ≥ c(A) > 0 always; so sup_Qμ(Q)ν(Q)|Q|^{−2} ≤ C(A_1,A_2)D(μ,ν). (ii) If ∫^∞dt/Φ(t) < ∞, Φ a Young function, and A is the complementary function of t ↦ Φ(t²), then (ψ,A) is admissible for every ψ as above, and β_Q(σ) ≤ 4‖s‖_{Φ,Q} for σ = s dx. (iii) If μ = w dx, ν = v dx, ∫^∞dt/Φ_i < ∞ and A_i is the complementary function of Φ_i(t²), then D(μ,ν) ≤ 16 sup_Q‖w‖_{Φ_1,Q}‖v‖_{Φ_2,Q}. (iv) There are purely singular μ, ν with infinitely many atoms, D(μ,ν) < ∞ and Σ_{x≠y}μ({x})ν({y})|x−y|^{−2n} = ∞.
>
> **Theorem 3.** Let μ = δ_0, ν = v dx, v ≥ 0 locally integrable, not a.e. 0, ⟨v⟩_Q ≤ C_v⟨v^{1/2}⟩_Q² for all cubes Q ∋ 0 (e.g. v ∈ A_∞); a_k = 4^{−kn}ν([−2^k,2^k)^n), k ∈ Z. (i) Equivalent: (α) T_μ is bounded L²(μ) → L²(ν) for every Calderón–Zygmund operator; (β) for the n Riesz transforms; (γ) ∫|x|^{−2n}dν < ∞. (ii) D(μ,ν) < ∞ for some admissible pairs implies (γ). If a_j ≤ C_0a_k for 0 ≤ k ≤ j and for j ≤ k ≤ 0, then (γ) implies D(μ,ν) < ∞ for some admissible pairs. (iii) For ψ_1(t) = 1+|log t| (Σ1/ψ_1(2^k) = ∞), every Young function A_1, every admissible (ψ_2,A_2), μ = δ_0 and dν = |x|^n(1+|log|x||)^{−1}dx: D(μ,ν) < ∞, but ∫|x|^{−2n}dν = ∞, so T_μ is unbounded for at least one Riesz transform.

## 2. Claim ledger

| Claim | Tag | Where |
|---|---|---|
| Theorem 1 | [proved], using Lerner's sparse domination theorem (refereed) as the only black box | §§3–5 |
| Theorem 2 | [proved] | §6 |
| Theorem 3 | [proved] (part (iii) and "(α)⇔(β)⇔(γ)" do not use Theorem 1) | §7 |
| Remark 6.1 (form with ‖s‖_{Φ,Q} itself) | [proved] | §6 |
| Size of the constants in examples | [numerical] | §9 |

---

## 3. Preliminaries

### 3.1 Young functions
**(H)** If A is a Young function, A* its complementary function and A* is finite, then ⟨fg⟩_Q ≤ 2‖f‖_{A,Q}‖g‖_{A*,Q}. (If one norm is 0, fg = 0 a.e. on Q; if both are in (0,∞), integrate st ≤ A(t)+A*(s) with t = |f|/‖f‖, s = |g|/‖g‖, using ⟨A(|f|/‖f‖)⟩_Q ≤ 1, which holds by monotone convergence.)

**Lemma 3.1.** Let Φ be a Young function with ∫_{t_0}^∞dt/Φ(t) < ∞, Φ(t_0) > 0, and let A be the complementary function of Φ^♯(t) = Φ(t²). Then A is a (finite) Young function and ∫_1^∞A(s)s^{−3}ds < ∞.
*Proof.* Φ^♯ is convex (Φ is convex and nondecreasing, t² is convex), Φ^♯(0) = 0. The function Φ(t²)/t = t·Φ(t²)/t² is nondecreasing and tends to ∞. For s > 0 let t(s) = sup{t ≥ 0: Φ(t²) ≤ st} < ∞. For t > t(s), st−Φ(t²) < 0, so A(s) ≤ s t(s) < ∞. A is a supremum of affine functions, A(0) = 0, and A(s) ≥ s−Φ(1) > 0 for large s; so A is a Young function. If 0 < τ < t(s), there is t > τ with Φ(t²) ≤ st, so s ≥ Φ(t²)/t ≥ Φ(τ²)/τ. By Tonelli, with τ_0 = t_0^{1/2},
 ∫_1^∞A(s)s^{−3}ds ≤ ∫_1^∞t(s)s^{−2}ds ≤ ∫_0^∞∫_{s≥max(1,Φ(τ²)/τ)}s^{−2}ds dτ ≤ τ_0+∫_{τ_0}^∞τΦ(τ²)^{−1}dτ = τ_0+½∫_{t_0}^∞dw/Φ(w) < ∞. ∎

**Lemma 3.2.** Let A be a Young function with I = ∫_1^∞A(t)t^{−3}dt < ∞. (a) A(t) ≤ A(1)+(8/3)I t² for all t ≥ 0, and ‖g‖_{A,Q} ≤ M_A⟨g²⟩_Q^{1/2}, M_A = max(1,A(1)+(8/3)I). (b) ⟨g⟩_Q ≤ N_A‖g‖_{A,Q} for g ≥ 0, N_A = sup{t: A(t) ≤ 1} < ∞. (c) Let 𝔇 be a dyadic lattice (3.2), R ∈ 𝔇, h ≥ 0 on R, M_{A,R}h(x) = sup{‖h‖_{A,Q}: x ∈ Q ∈ 𝔇, Q ⊂ R}. Then ∫_R(M_{A,R}h)² ≤ C(A)∫_Rh².
*Proof.* (a) A is nondecreasing, so for t ≥ 1, I ≥ A(t)∫_t^{2t}τ^{−3}dτ = (3/8)A(t)t^{−2}. If g_2 = ⟨g²⟩_Q^{1/2} ∈ (0,∞), then ⟨A(g/g_2)⟩_Q ≤ M_A, and A(x/M_A) ≤ A(x)/M_A by convexity and A(0) = 0; so ⟨A(g/(M_Ag_2))⟩_Q ≤ 1. (g_2 ∈ {0,∞}: trivial.) (b) Let λ > ‖g‖_{A,Q}. By Jensen A(⟨g⟩_Q/λ) ≤ ⟨A(g/λ)⟩_Q ≤ 1. (c) Choose c ∈ (0,1] with A(c) ≤ ½. For λ > 0, {M_{A,R}h > λ} is the disjoint union of the maximal Q_j ∈ 𝔇, Q_j ⊂ R, with ‖h‖_{A,Q_j} > λ, and then |Q_j| < ∫_{Q_j}A(h/λ) ≤ ½|Q_j|+∫_{Q_j∩{h>cλ}}A(h/λ). So |{M_{A,R}h > λ}| ≤ 2∫_{R∩{h>cλ}}A(h/λ). Multiply by 2λ, integrate, substitute t = h(x)/λ: ∫_R(M_{A,R}h)² ≤ 4(∫_c^∞A(t)t^{−3}dt)∫_Rh². ∎

### 3.2 Dyadic lattices and sparse families
A dyadic lattice is 𝔇 = ∪_k𝔇_k, 𝔇_k a partition of R^n into half-open cubes of side 2^{−k}, each cube of 𝔇_k being a union of 2^n cubes of 𝔇_{k+1}. Since the cubes are half-open, every Borel measure is additive over these partitions, also if it charges faces. A family S of cubes is *η-sparse* if there are pairwise disjoint Lebesgue measurable E_Q ⊂ Q (Q ∈ S) with |E_Q| ≥ η|Q|. Then S is countable and for every cube (or set) P: Σ_{Q∈S,Q⊂P}|Q| ≤ η^{−1}|P|.

**(L)** *There are 2^n dyadic lattices 𝔇^t, t ∈ {0,1/3}^n, such that every cube Q is contained in some Q* ∈ ∪_t𝔇^t with ℓ(Q*) < 6ℓ(Q).* Proof: in R take 𝔇^0_k = {2^{−k}([0,1)+j)}, 𝔇^{1/3}_k = {2^{−k}([0,1)+j+(−1)^k/3)}, j ∈ Z. The second is a dyadic lattice, because 2^{−k+1}(j+(−1)^{k−1}/3) = 2^{−k}((2j−(−1)^k)+(−1)^k/3). If 3h ≤ 2^{−k} < 6h, endpoints of generation k of the two lattices have distance ≥ 2^{−k}/3 ≥ h, so an open interval of length h contains endpoints of at most one kind, and a half-open interval of length h lies in one interval of generation k of the other lattice. In R^n choose the lattice in each coordinate; k depends only on h = ℓ(Q). ∎

### 3.3 Carleson embedding for a measure
**(C)** *Let 𝔇 be a dyadic lattice, a_Q ≥ 0 (Q ∈ 𝔇), a_Q = 0 if σ(Q) = 0, and Σ_{Q∈𝔇,Q⊂R}a_Q ≤ Bσ(R) for all R ∈ 𝔇. Then Σ_Qa_Q(σ(Q)^{−1}∫_Qf dσ)² ≤ 4B‖f‖²_{L²(σ)} for f ≥ 0.* Proof: by monotone convergence we may assume that only finitely many a_Q are ≠ 0 (the hypothesis is inherited). For λ > 0 the cubes with a_Q > 0 and average > λ lie in the disjoint maximal ones, so the sum of their a_Q is ≤ Bσ{M_σf > λ}, M_σf the maximal function over these finitely many dyadic cubes with respect to σ. Integrate against 2λdλ and use ‖M_σf‖_{L²(σ)} ≤ 2‖f‖_{L²(σ)} (Doob). ∎

---

## 4. The bump and sparse forms

**Lemma 4.1.** Let (ψ,A) be admissible. Then Λ_Q(σ) ≥ M_A^{−2} whenever σ(Q) > 0.
*Proof.* ψ ≥ 1 ≥ M_A^{−2}. If s is not a.e. 0 on Q, Lemma 3.2(a) gives ‖s^{1/2}‖²_{A,Q} ≤ M_A²⟨s⟩_Q ≤ M_A²⟨σ⟩_Q. ∎

**Lemma 4.2 (Carleson property).** Let (ψ,A) be admissible, 𝔇 a dyadic lattice and S ⊂ 𝔇 η-sparse. For every σ and every R ∈ 𝔇: Σ{σ(Q)/Λ_Q(σ): Q ∈ S, Q ⊂ R, σ(Q) > 0} ≤ C η^{−1}σ(R), C = C(ψ,A).
*Proof.* 1/Λ_Q ≤ 1/ψ(⟨σ⟩_Q)+‖s^{1/2}‖²_{A,Q}/⟨σ⟩_Q.
*First term.* For k ∈ Z let F_k = {Q ∈ S: Q ⊂ R, 2^k < ⟨σ⟩_Q ≤ 2^{k+1}}, and let Q_j be the maximal cubes of F_k (disjoint, contained in R). Then
 Σ_{Q∈F_k}σ(Q) ≤ 2^{k+1}Σ_jΣ_{Q∈S,Q⊂Q_j}|Q| ≤ 2^{k+1}η^{−1}Σ_j|Q_j| ≤ 2^{k+1}η^{−1}Σ_j2^{−k}σ(Q_j) ≤ 2η^{−1}σ(R).
For Q ∈ F_k: if k ≥ 0, ψ(⟨σ⟩_Q) ≥ ψ(2^k) (ψ is nondecreasing on [1,∞)); if k ≤ −1, ⟨σ⟩_Q ≤ 2^{k+1} ≤ 1 and ψ(⟨σ⟩_Q) ≥ ψ(2^{k+1}) (ψ is nonincreasing on (0,1]). So Σσ(Q)/ψ(⟨σ⟩_Q) ≤ 2η^{−1}σ(R)(Σ_{k≥0}1/ψ(2^k)+Σ_{k≤−1}1/ψ(2^{k+1})) ≤ 4η^{−1}(Σ_{k∈Z}1/ψ(2^k))σ(R).
*Second term.* σ(Q)‖s^{1/2}‖²_{A,Q}/⟨σ⟩_Q = |Q|‖s^{1/2}‖²_{A,Q} ≤ η^{−1}∫_{E_Q}(M_{A,R}(s^{1/2}1_R))²dx. The E_Q are disjoint; by Lemma 3.2(c) the sum is ≤ η^{−1}C(A)∫_Rs dx ≤ η^{−1}C(A)σ(R). ∎

**Proposition 4.3 (sparse forms).** Let 𝔇 be a dyadic lattice, S ⊂ 𝔇 η-sparse and D = D(μ,ν) < ∞. For Borel f, g ≥ 0
 Σ_{Q∈S}|Q|^{−1}∫_Qf dμ∫_Qg dν ≤ C η^{−1}D^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}, C = C(ψ_1,A_1,ψ_2,A_2).
*Proof.* Only cubes with μ(Q)ν(Q) > 0 contribute. Let E^μ_Qf = μ(Q)^{−1}∫_Qf dμ, E^ν_Qg likewise. Since ⟨μ⟩_Q⟨ν⟩_Q ≤ D/(Λ^{(1)}_Q(μ)Λ^{(2)}_Q(ν)),
 μ(Q)ν(Q)/|Q| = (μ(Q)ν(Q))^{1/2}(⟨μ⟩_Q⟨ν⟩_Q)^{1/2} ≤ D^{1/2}(μ(Q)/Λ^{(1)}_Q(μ))^{1/2}(ν(Q)/Λ^{(2)}_Q(ν))^{1/2}.
So the sum is ≤ D^{1/2}(Σ(E^μ_Qf)²μ(Q)/Λ^{(1)}_Q(μ))^{1/2}(Σ(E^ν_Qg)²ν(Q)/Λ^{(2)}_Q(ν))^{1/2}, and (C) applies to both sums by Lemma 4.2. ∎

**Lemma 4.4 (one scale).** Let [μ,ν] = sup_Qμ(Q)ν(Q)|Q|^{−2}. For ρ > 0 and Borel f, g ≥ 0: ρ^{−n}∬_{|x−y|≤ρ}f(y)g(x)dμ(y)dν(x) ≤ C(n)[μ,ν]^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}.
*Proof.* Let I run through a partition of R^n into half-open cubes of side ρ, 3I the concentric half-open cube of side 3ρ. x ∈ I and |x−y| ≤ ρ imply y ∈ 3I. So the left side is ≤ ρ^{−n}Σ_I∫_{3I}f dμ∫_Ig dν ≤ ρ^{−n}Σ_I(μ(3I)ν(3I))^{1/2}‖f1_{3I}‖_{L²(μ)}‖g1_I‖_{L²(ν)} ≤ 3^n[μ,ν]^{1/2}Σ_I‖f1_{3I}‖‖g1_I‖ ≤ 3^n·3^{n/2}[μ,ν]^{1/2}‖f‖‖g‖. ∎

---

## 5. Proof of Theorem 1

T and K are as in Section 1. ω(0+) = 0 (otherwise ∫_0^1ω(t)dt/t = ∞), so K is continuous off the diagonal, and K_δ is continuous on R^n×R^n, |K_δ| ≤ C_Kδ^{−n}. For bounded F with compact support put T_δF(x) = ∫K_δ(x,y)F(y)dy.

**Lemma 5.1 (the truncated operators are Calderón–Zygmund, uniformly in δ).** T_δ extends to a Calderón–Zygmund operator with kernel K_δ, ‖T_δ‖_{L²→L²} ≤ C(n,χ)‖T‖_{L²→L²}, |K_δ(x,y)| ≤ C_K|x−y|^{−n}, and with the modulus ω_1(t) = ω(t)+2^{n+3}‖χ′‖_∞C_Kt.
*Proof.* *Kernel bounds.* The size bound holds because 0 ≤ χ ≤ 1. Let |x−y| > 2|x−x′|, ρ = |x−y|, ρ′ = |x′−y|, so ρ/2 < ρ′ < 3ρ/2. Then |K_δ(x,y)−K_δ(x′,y)| ≤ |K(x,y)−K(x′,y)|+|K(x′,y)||χ(ρ/δ)−χ(ρ′/δ)|. The last difference vanishes unless min(ρ,ρ′) < 2δ, and then ρ < 4δ; so it is ≤ ‖χ′‖_∞|ρ−ρ′|/δ ≤ 4‖χ′‖_∞|x−x′|/ρ. Since |K(x′,y)| ≤ 2^nC_Kρ^{−n}, the second summand is ≤ 2^{n+2}‖χ′‖_∞C_K(|x−x′|/ρ)ρ^{−n}. The same holds for K_δ(y,x)−K_δ(y,x′); add. ω_1 is increasing, subadditive, ω_1(0) = 0, ‖ω_1‖_Dini = ‖ω‖_Dini+2^{n+3}‖χ′‖_∞C_K.
*L² bound.* Extend T complex-linearly (the norm does not change). Let h(z) = 1−χ(|z|) ∈ C_c^∞(R^n), ĥ(ξ) = ∫h(z)e^{−iz·ξ}dz, H = (2π)^{−n}∫|ĥ(ξ)|dξ < ∞. With e_ξ(x) = e^{−iξ·x/δ} and ⟨F,G⟩ = ∫FḠdx define U_δ by ⟨U_δF,G⟩ = (2π)^{−n}∫ĥ(ξ)⟨T(e_ξF),e_ξG⟩dξ for F, G ∈ L². The integrand is continuous in ξ and bounded by |ĥ(ξ)|‖T‖‖F‖‖G‖, so ‖U_δ‖ ≤ H‖T‖. We claim that for bounded F, G with compact support
 (5.1) ⟨TF,G⟩−⟨U_δF,G⟩ = ∬K_δ(x,y)F(y)Ḡ(x)dydx.
This gives ‖T_δF‖_{L²} ≤ (1+H)‖T‖‖F‖_{L²}. For F ∈ L² with compact support the formula T_δF(x) = ∫K_δ(x,y)F(y)dy follows by approximation with bounded functions supported in a fixed ball, since K_δ is bounded.
To prove (5.1) let 0 < ε < δ/(2√n), partition R^n into half-open cubes I of side ε, F = ΣF1_I =: ΣF_I, G = ΣG_{I′} (finite sums). Call (I,I′) near if the closures intersect, and far otherwise. *Far pairs* have distance ≥ ε. There the kernel formula for T gives ⟨T(e_ξF_I),e_ξG_{I′}⟩ = ∬K(x,y)e^{iξ·(x−y)/δ}F_I(y)Ḡ_{I′}(x)dydx; K is bounded on Ī′×Ī, so by Fubini and h(z) = (2π)^{−n}∫ĥ(ξ)e^{iξ·z}dξ, ⟨U_δF_I,G_{I′}⟩ = ∬K(x,y)h((x−y)/δ)F_IḠ_{I′}. Hence ⟨TF_I,G_{I′}⟩−⟨U_δF_I,G_{I′}⟩ = ∬K(1−h((x−y)/δ))F_IḠ_{I′} = ∬K_δF_IḠ_{I′}. *Near pairs:* |x−y| ≤ 2√nε < δ for x ∈ I′, y ∈ I, so K_δ = 0 there. On the other side, (2π)^{−n}∫ĥ = h(0) = 1 and, with c the centre of I and the unimodular number e_ξ(c), ⟨T(e_ξF_I),e_ξG_{I′}⟩ = ⟨T(e_ξē_ξ(c)F_I),e_ξē_ξ(c)G_{I′}⟩. Since |e_ξ(x)ē_ξ(c)−1| ≤ m_ε(ξ) := min(2,2√n|ξ|ε/δ) for x ∈ I∪I′, |⟨TF_I,G_{I′}⟩−⟨U_δF_I,G_{I′}⟩| ≤ (2π)^{−n}∫|ĥ(ξ)|2m_ε(ξ)dξ ‖T‖‖F_I‖‖G_{I′}‖ =: κ(ε)‖T‖‖F_I‖‖G_{I′}‖, and κ(ε) → 0 as ε → 0 by dominated convergence. Summing over all pairs (each I has 3^n near partners), the two sides of (5.1) differ by at most 3^nκ(ε)‖T‖‖F‖‖G‖. Let ε → 0. ∎

**Discretization.** Fix δ > 0 and put r = δ/(4√n). Let 𝒢 be a partition of R^n into half-open cubes of side r; I_x is the cube of 𝒢 containing x. For a finite signed Borel measure τ with bounded support let Pτ = Σ_{I∈𝒢}τ(I)|I|^{−1}1_I, a bounded function with compact support. For bounded real Borel f, g with compact support let F = P(f dμ), G = P(g dν). By Fubini (finite measures, bounded kernel)
 (5.2) ∫(T_δF)G dx = ∬K̃(x,y)f(y)g(x)dμ(y)dν(x), K̃(x,y) = |I_x|^{−1}|I_y|^{−1}∫_{I_x}∫_{I_y}K_δ(x′,y′)dy′dx′.

**Lemma 5.2 (the error is positive and of A_2 type).** |∬(K_δ−K̃)(x,y)f(y)g(x)dμ(y)dν(x)| ≤ C(n)(C_K+‖ω_1‖_Dini)[μ,ν]^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}.
*Proof.* Let ρ = |x−y|, x′ ∈ I_x, y′ ∈ I_y; so |x−x′|, |y−y′| ≤ √nr = δ/4. If ρ ≤ 2δ, |K_δ−K̃| ≤ 2C_Kδ^{−n}. If ρ > 2δ, then |K_δ(x,y)−K_δ(x′,y)| ≤ ω_1(δ/(4ρ))ρ^{−n}; and |x′−y| ≥ ρ−δ/4 ≥ (7/8)ρ > 2|y−y′|, so |K_δ(x′,y)−K_δ(x′,y′)| ≤ ω_1((δ/4)/(7ρ/8))((8/7)/ρ)^n ≤ 2^nω_1(δ/ρ)ρ^{−n}. So |K_δ−K̃| ≤ 2^{n+1}ω_1(δ/ρ)ρ^{−n} for ρ > 2δ. Altogether
 |K_δ−K̃|(x,y) ≤ 2^{n+1}C_K(2δ)^{−n}1_{ρ≤2δ}+2^{2n+1}Σ_{k≥1}ω_1(2^{−k})(2^{k+1}δ)^{−n}1_{ρ≤2^{k+1}δ}.
Apply Lemma 4.4 to each term (with |f|, |g|), and Σ_{k≥1}ω_1(2^{−k}) ≤ (log 2)^{−1}Σ_{k≥1}∫_{2^{−k}}^{2^{−k+1}}ω_1(t)dt/t = (log 2)^{−1}‖ω_1‖_Dini. ∎

**Proposition 5.3.** |∫(T_δF)G dx| ≤ C(D^{1/2}+[μ,ν]^{1/2})‖f‖_{L²(μ)}‖g‖_{L²(ν)}, C = C(n,C_T,χ,ψ_1,A_1,ψ_2,A_2).
*Proof.* **Black box:** A. K. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349, Theorem 3.1 (read in arXiv:1512.07247v1): *for an ω-Calderón–Zygmund operator with ω satisfying the Dini condition and every compactly supported f ∈ L¹(R^n) there is a sparse family S with |Tf(x)| ≤ c_n(‖T‖_{L²→L²}+C_K+‖ω‖_Dini)Σ_{Q∈S}⟨|f|⟩_Q1_Q(x) for a.e. x*; sparse means η-sparse in the sense of 3.2, with η = η_n. Its hypotheses hold for T_δ by Lemma 5.1, with constants independent of δ, and F is bounded with compact support. So
 |∫(T_δF)G| ≤ CΣ_{Q∈S}|Q|⟨|F|⟩_Q⟨|G|⟩_Q.
*Small cubes*, ℓ(Q) < r. Q meets at least one I ∈ 𝒢; choose one, I = I(Q). Q meets only cubes I′ of 𝒢 which are equal or adjacent to I, so Q ⊂ 3I, and on Q |F| ≤ max|(f dμ)(I′)|r^{−n} ≤ r^{−n}∫_{3I}|f|dμ, |G| ≤ r^{−n}∫_{3I}|g|dν. Since Σ_{Q∈S,Q⊂3I}|Q| ≤ η^{−1}3^nr^n, the sum over the small cubes is at most
 3^nη^{−1}r^{−n}Σ_I∫_{3I}|f|dμ∫_{3I}|g|dν ≤ 3^nη^{−1}r^{−n}Σ_I(μ(3I)ν(3I))^{1/2}‖f1_{3I}‖‖g1_{3I}‖ ≤ C(n)[μ,ν]^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}.
*Large cubes*, ℓ(Q) ≥ r. If I ∈ 𝒢 meets Q, then I ⊂ 3Q. So ∫_Q|F|dx ≤ Σ_{I∩Q≠∅}|(f dμ)(I)| ≤ ∫_{3Q}|f|dμ, and ∫_Q|G|dx ≤ ∫_{3Q}|g|dν. By (L) choose Q* ∈ 𝔇^{t(Q)}, 3Q ⊂ Q*, ℓ(Q*) < 18ℓ(Q). For t ∈ {0,1/3}^n let S*_t be the set of the Q* with t(Q) = t. The cubes Q with the same Q* = P have disjoint sets E_Q ⊂ P of measure ≥ η18^{−n}|P|: there are at most 18^n/η of them, and choosing one of them for each P shows that S*_t is η18^{−n}-sparse. So the sum over the large cubes is at most
 Σ_{Q}|Q|^{−1}∫_{3Q}|f|dμ∫_{3Q}|g|dν ≤ 18^{2n}η^{−1}Σ_tΣ_{P∈S*_t}|P|^{−1}∫_P|f|dμ∫_P|g|dν ≤ C D^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}
by Proposition 4.3 for the 2^n lattices 𝔇^t. ∎

*Proof of Theorem 1.* By (5.2), Lemma 5.2, Proposition 5.3 and [μ,ν] ≤ M_{A_1}²M_{A_2}²D (Lemma 4.1), for bounded real Borel f, g with compact support
 |∫(T_{μ,δ}f)g dν| = |∬K_δfg dμdν| ≤ C D^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}, C independent of δ.
(If K is complex-valued, or f, g are, split into real and imaginary parts.) T_{μ,δ}f is bounded and continuous. Take g = 1_B\overline{T_{μ,δ}f} for a ball B: ∫_B|T_{μ,δ}f|²dν ≤ C²D‖f‖². Let B ↑ R^n. ∎

*Constants.* η = η_n comes from the black box; ψ_i, A_i and η determine the constants of Lemma 4.2 and Proposition 4.3; n and χ determine those of Lemma 5.1; then Lemma 5.2 and Proposition 5.3. The parameter ε is used only inside the proof of Lemma 5.1, for fixed δ, and tends to 0 there. Nothing is absorbed, and no a priori finiteness of ‖T_{μ,δ}‖ is used.

**Remark 5.4 (abstract form).** The proof uses only two properties of the functionals: Λ^{(i)} ≥ c > 0, and the Carleson property of Lemma 4.2 for sparse subfamilies of the 2^n lattices 𝔇^t. Every pair of functionals with these properties gives a theorem of the same form.

---

## 6. Proof of Theorem 2

(i) is Lemma 4.1; μ(Q)ν(Q)|Q|^{−2} = ⟨μ⟩_Q⟨ν⟩_Q ≤ M_{A_1}²M_{A_2}²β^{(1)}_Q(μ)β^{(2)}_Q(ν).

(ii) Admissibility is Lemma 3.1. Let σ = s dx, σ(Q) > 0. If ‖s‖_{Φ,Q} = ∞ there is nothing to prove. By (H) for Φ^♯ and its complementary function A, and ‖s^{1/2}‖_{Φ^♯,Q} = ‖s‖_{Φ,Q}^{1/2}, ⟨s⟩_Q = ⟨s^{1/2}s^{1/2}⟩_Q ≤ 2‖s‖_{Φ,Q}^{1/2}‖s^{1/2}‖_{A,Q}. So β_Q(σ) ≤ ⟨s⟩_Q²/‖s^{1/2}‖²_{A,Q} ≤ 4‖s‖_{Φ,Q}.

(iii) Multiply (ii) for μ and ν.

(iv) Let μ = Σ_{m∈Z^n}δ_m, ν = Σ_{m∈Z^n}δ_{m+e_1/2}. Let Q be a cube with μ(Q)ν(Q) > 0. The first coordinates of a point of Z^n and a point of Z^n+e_1/2 differ by at least ½, so ℓ = ℓ(Q) > ½. A half-open interval of length ℓ contains at most ℓ+1 ≤ 3ℓ and at least ⌊ℓ⌋ points of a translate of Z. So ⟨μ⟩_Q, ⟨ν⟩_Q ≤ 3^n; for ℓ ≥ 1 they are ≥ (⌊ℓ⌋/ℓ)^n ≥ 2^{−n}, and for ½ < ℓ < 1 they are ≥ 1/|Q| ≥ 1. On [2^{−n},3^n] the functions ψ_i are bounded, so D(μ,ν) ≤ 9^n·sup_{[2^{−n},3^n]}ψ_1·sup_{[2^{−n},3^n]}ψ_2 < ∞ for all admissible pairs. The double sum contains, for each m ∈ Z^n, the same positive number Σ_{m′}|m−m′−e_1/2|^{−2n}, so it is ∞. ∎
(So Theorem 1 contains the boundedness of discrete singular integrals on ℓ²(Z^n). An example with unbounded averages: μ = δ_0, ν = Σ_{k≥1}4^{−kn}k^{−4}δ_{2^{−k}e_1}, ψ_i(t) = (1+|log t|)^{3/2}: for Q ∋ 0 with 2^{−k} < ℓ(Q) ≤ 2^{−k+1}, k ≥ 1, let j ≥ k be the least index with 2^{−j}e_1 ∈ Q; then ν(Q) ≤ C4^{−jn}j^{−4}, |Q|^{−2} ≤ 4^{kn}, and |log⟨ν⟩_Q| ≤ Cj, so the product of the two β is ≤ C4^{(k−j)n}j^{−4}k^{3/2}j^{3/2} ≤ C. For ℓ(Q) > 1 and the least such j ≥ 1 it is ≤ C|Q|^{−2}(1+log|Q|)^{3/2}4^{−jn}j^{−4}(1+log|Q|+j)^{3/2} ≤ C. So D(μ,ν) < ∞, although ⟨μ⟩_Q is unbounded.)

**Remark 6.1 (a form in which the Orlicz norm itself appears).** For a Young function Φ with ∫^∞dt/Φ < ∞ put β^Φ_Q(σ) = min{⟨σ⟩_Qψ(⟨σ⟩_Q), (⟨σ⟩_Q/⟨s⟩_Q)²‖s‖_{Φ,Q}} (second entry ∞ if s = 0 a.e. on Q). With A as in (ii), β_Q(σ) ≤ 4β^Φ_Q(σ): by the inequality ⟨s⟩_Q² ≤ 4‖s‖_{Φ,Q}‖s^{1/2}‖²_{A,Q} the second entry of β_Q(σ), ⟨σ⟩_Q²/‖s^{1/2}‖²_{A,Q}, is ≤ 4(⟨σ⟩_Q/⟨s⟩_Q)²‖s‖_{Φ,Q}. So sup_Qβ^{Φ_1}_Q(μ)β^{Φ_2}_Q(ν) < ∞ is also sufficient for all Calderón–Zygmund operators. For absolutely continuous σ, β^Φ_Q(σ) = min{⟨σ⟩_Qψ(⟨σ⟩_Q), ‖s‖_{Φ,Q}} ≤ ‖s‖_{Φ,Q}: this is the Orlicz bump of the source, or something smaller.

---

## 7. Proof of Theorem 3

μ = δ_0; ν({0}) = 0. L²(μ) is one-dimensional, T_{μ,δ}f(x) = f(0)K(x,0)χ(|x|/δ) for x ≠ 0. Put Q_k = [−2^k,2^k)^n, so ν(Q_k) = 4^{kn}a_k and |Q_k| = 2^{(k+1)n}.

**(i)** (α) ⇒ (β): the Riesz transforms are Calderón–Zygmund operators. (β) ⇒ (γ): Σ_j|x_j|²|x|^{−2n−2} = |x|^{−2n}, so ∫|x|^{−2n}χ(|x|/δ)²dν ≤ C with C independent of δ; let δ → 0 (Fatou). (γ) ⇒ (α): |K(x,0)χ(|x|/δ)| ≤ C_K|x|^{−n}. ∎

**A fact.** (7.1) c(n)∫|x|^{−2n}dν ≤ Σ_{k∈Z}a_k ≤ C(n)∫|x|^{−2n}dν. Proof: Q_k∖{0} is the disjoint union of the sets R_j = Q_j∖Q_{j−1}, j ≤ k. So Σ_ka_k = Σ_jν(R_j)Σ_{k≥j}4^{−kn} ∈ [1,4/3]·Σ_j4^{−jn}ν(R_j), and 2^{j−1} ≤ |x| ≤ √n2^j on R_j.

**(ii), first part.** Let D = D(μ,ν) < ∞. If a_k > 0, then β^{(1)}_{Q_k}(δ_0) = |Q_k|^{−1}ψ_1(|Q_k|^{−1}) and, by Lemma 4.1, β^{(2)}_{Q_k}(ν) ≥ cν(Q_k)/|Q_k|. So D ≥ c4^{−(k+1)n}4^{kn}a_kψ_1(2^{−(k+1)n}), i.e. a_k ≤ C D/ψ_1(2^{−(k+1)n}). Since Σ_k1/ψ_1(2^{−(k+1)n}) ≤ Σ_{j∈Z}1/ψ_1(2^j) < ∞, Σa_k < ∞, and (7.1) gives (γ).

**(ii), second part.** Assume (γ) and the comparison a_j ≤ C_0a_k. By (7.1) Σa_k < ∞. Put a*_k = sup_{j≥k}a_j for k ≥ 1 and a*_k = sup_{j≤k}a_j for k ≤ 0. Then a*_k ≤ max(1,C_0)a_k, so Σa*_k < ∞. Let θ_k = min{1,a*_k+2^{−|k|}} ∈ (0,1]; Σθ_k < ∞, θ_k is nonincreasing for k ≥ 1 and nondecreasing for k ≤ 0. The intervals J_k = (2^{−kn},2^{−(k−1)n}], k ∈ Z, partition (0,∞); J_k ⊂ (0,1] for k ≥ 1 and J_k ⊂ (1,∞) for k ≤ 0. Define ψ_1 = 1/θ_k on J_k, except ψ_1(1) = min(1/θ_0,1/θ_1). Then ψ_1 ≥ 1. On (0,1], t increases when k decreases to 1, θ_k increases, so ψ_1 is nonincreasing; on (1,∞), t increases when k decreases from 0, θ_k decreases, so ψ_1 is nondecreasing; the value at 1 is compatible with both. Each J_k contains exactly n powers 2^j, so Σ_j1/ψ_1(2^j) ≤ nΣ_kθ_k+1 < ∞. Take A_1(t) = A_2(t) = t (∫_1^∞t·t^{−3}dt = 1) and ψ_2(t) = (1+|log t|)². These pairs are admissible.
Let Q be a cube with β^{(1)}_Q(δ_0)β^{(2)}_Q(ν) > 0. Then 0 ∈ Q; let 2^{k−1} ≤ ℓ(Q) < 2^k. Then Q ⊂ Q_k, |Q|^{−1} ∈ J_k, β^{(1)}_Q(δ_0) = |Q|^{−1}ψ_1(|Q|^{−1}) ≤ |Q|^{−1}/θ_k, and since ‖v^{1/2}‖_{A_2,Q} = ⟨v^{1/2}⟩_Q, β^{(2)}_Q(ν) ≤ ⟨v⟩_Q²/⟨v^{1/2}⟩_Q² ≤ C_v⟨ν⟩_Q. So the product is ≤ C_vν(Q_k)|Q|^{−2}/θ_k ≤ C_v4^{kn}a_k4^{−(k−1)n}/θ_k = 4^nC_va_k/θ_k. If θ_k = 1 this is ≤ 4^nC_vsup_ka_k; otherwise a_k/θ_k ≤ a_k/a*_k ≤ 1 (or a_k = 0). So D(μ,ν) < ∞. ∎

**(iii)** Let v(x) = φ(|x|), φ(r) = r^n/(1+|log r|). Since 1+|log ℓ| ≤ (1+|log r|)(1+|log(r/ℓ)|) and the same with r and ℓ exchanged,
 φ(r)/φ(ℓ) ≤ (r/ℓ)^n(1+|log(r/ℓ)|) and φ(ℓ)/φ(r) ≤ (ℓ/r)^n(1+|log(ℓ/r)|).
So there are constants depending only on n with φ(r) ≤ Cφ(ℓ) for 0 < r ≤ √nℓ, and φ(r) ≥ cφ(ℓ) for ℓ/4 ≤ r ≤ √nℓ. Let Q ∋ 0, ℓ = ℓ(Q). Then v ≤ Cφ(ℓ) on Q. The projection of Q on the first axis is an interval of length ℓ containing 0; the part of it at distance ≥ ℓ/4 from 0 has length ≥ ℓ/4 (one of the two sides of 0 has length ≥ ℓ/2). So v ≥ cφ(ℓ) on a subset of Q of measure ≥ |Q|/4, ⟨v^{1/2}⟩_Q ≥ ¼(cφ(ℓ))^{1/2} and ⟨v⟩_Q ≤ Cφ(ℓ) ≤ C′⟨v^{1/2}⟩_Q². (So v is admitted in Theorem 3.) By Lemma 3.2(b) ‖v^{1/2}‖_{A_2,Q} ≥ N_{A_2}^{−1}⟨v^{1/2}⟩_Q, hence β^{(2)}_Q(ν) ≤ ⟨v⟩_Q²/‖v^{1/2}‖²_{A_2,Q} ≤ C″⟨v⟩_Q ≤ C‴φ(ℓ), and β^{(1)}_Q(δ_0) = ℓ^{−n}(1+n|log ℓ|) for every A_1, because δ_0 has no absolutely continuous part. The product is ≤ C‴(1+n|log ℓ|)/(1+|log ℓ|) ≤ nC‴. So D(μ,ν) < ∞. Finally ∫|x|^{−2n}dν = ∫|x|^{−n}(1+|log|x||)^{−1}dx = |S^{n−1}|∫_0^∞dr/(r(1+|log r|)) = ∞, and (i) shows that one of the Riesz transforms is unbounded. ∎

---

## 8. Edge cases checked
- *Atoms, common atoms:* K_δ(x,x) = 0, and all estimates are for half-open cubes. If μ and ν have a common atom, then μ(Q)ν(Q)/|Q|² is unbounded and D = ∞.
- *σ(Q) = 0:* such cubes are excluded in Lemma 4.2 and contribute 0 in Proposition 4.3.
- *s = 0 a.e. on Q but σ(Q) > 0:* Λ_Q(σ) = ψ(⟨σ⟩_Q); the second term in the proof of Lemma 4.2 is 0 for these cubes.
- *Young functions that are not doubling:* Lemmas 3.1, 3.2 do not use doubling.
- *Infinite measures, f not compactly supported:* by density the bound extends T_{μ,δ} to L²(μ).
- *(L) and faces:* half-open cubes; no null-boundary assumption is needed.
- *The sheet's definition* ("uniform boundedness of smooth truncations"): truncation from above as well does not change anything: for R ≥ 2δ, K(x,y)χ(|x−y|/δ)(1−χ(|x−y|/R)) = K_δ−K_R.

## 9. Sanity checks (numerical, not used in the proof)
`code_A/check_measures.py` (one process, one minute), ψ(t) = (1+|log t|)^{1.3}, A(t) = t²/log(e+t)^{1.3}. (1) Dyadic model with 9 generations, 54 random pairs (singular cascades, densities, mixtures): norm of the sparse form divided by D^{1/2} at most 0.64; Carleson constants of σ(Q)/Λ_Q(σ) at most 2.2. (2) Hilbert transform between atomic measures with 8, 16, 32, 64 atoms each, D over all intervals, random search for large values of ‖H‖/D^{1/2}: 0.31, 0.18, 0.16, 0.14, no growth.
By hand: μ = δ_0, ν = δ_x: D^{1/2} = c|x|^{−n}·(bump factors) ≥ c|K(x,0)|, as Theorem 1 requires.

## 10. Match with the sheet
*Verbatim question:* "how one can bump general measures? The approach with Orlicz spaces, or any other function spaces works only for absolutely continuous measures." *Restatement:* find a bump-type condition on (μ,ν), defined for arbitrary measures (without densities) and strengthening the A_2 condition, that implies ‖T_μ‖_{L²(μ)→L²(ν)} < ∞ for every Calderón–Zygmund operator, and that reduces to an Orlicz bump condition of the type proved sufficient in the source when μ, ν are absolutely continuous.
- "defined for arbitrary measures": yes, by definition; for singular measures only σ(Q)/|Q| enters.
- "strengthening A_2": Theorem 2(i).
- "implies boundedness for every Calderón–Zygmund operator": Theorem 1.
- "reduces to an Orlicz bump condition": Theorem 2(iii) and Remark 6.1. For absolutely continuous measures the Orlicz condition of the source implies D < ∞, so Theorem 1 contains the theorem of the source for CZOs. "Reduces" is meant in this sense (implied by, with the Orlicz norm appearing in Remark 6.1); D < ∞ is in general weaker than the Orlicz condition.
*What stays open:* whether this is "the" right notion (the question fixes none); a bump that is invariant under (μ,ν) → (tμ,t^{−1}ν) and finite for interesting singular pairs; separated versions with the functional Λ; necessary and sufficient conditions, which are testing conditions (N017).

## 11. Literature, novelty and credit
Read: Rahm–Spencer (arXiv:1609.08214, Theorem 1.2): if α decreases on (0,1), increases on (1,∞) and Σ_rα(2^r)^{−1/p} < ∞, then sup_Q⟨w⟩_Q⟨σ⟩_Q^{p−1}α(⟨σ⟩_Q) < ∞ and the dual condition imply L^p(σ) → L^p(w) bounds for sparse operators. Lerner, Proc. AMS 150 (2022), 1197–1208 (arXiv:2008.05866), Theorem 4.1, Propositions 3.1–3.3: weaker summability. Rahm, Analysis Math. 49 (2023), 253–259 (arXiv:2101.02123): such results "apply to general measures, rather than to measures that are absolutely continuous and have a density". The source: Orlicz bumps, p = 2.
*Relation.* For p = 2 the two conditions of Rahm–Spencer, multiplied, give ⟨w⟩_Q⟨σ⟩_Q(α(⟨σ⟩_Q)α(⟨w⟩_Q))^{1/2} ≤ C, i.e. our condition with ψ = α^{1/2} (and Σ1/ψ(2^k) < ∞ is their hypothesis). So for sparse operators and purely singular measures the content of Theorem 1 is theirs. New as far as I can tell: (1) the functional Λ (minimum of the direct comparison bump and the inverse Orlicz bump) and Theorem 2; (2) the statement and proof for T_μ with singular μ, ν (Section 5): the published theorems are for sparse operators or for weights; sparse domination holds Lebesgue-a.e. and cannot be integrated against a singular ν; (3) Theorem 3.
Related: a MathOverflow post (496561, June 2025, not refereed) characterizes the boundedness of positive dyadic operators for arbitrary measures by a factorization of the coefficients into two Carleson sequences; Lemma 4.2 exhibits explicit Carleson sequences μ(Q)/Λ_Q(μ), ν(Q)/Λ_Q(ν).
Searches (21 December 2026): web "two-weight … general measures … bump … singular measures", "direct comparison bumps", "Wolff potential … two measures" (5 results each); arXiv abs:"two-weight" AND abs:bump AND abs:measures (2), abs:"general measures" AND abs:sparse (29). Verdict: Theorems 1–3 as stated: NEW AS FAR AS WE CAN TELL, by a combination of known tools.

## 12. Where an auditor should attack
1. Section 5: that the black box is applied only to functions (F, G are bounded functions, T_δ a Calderón–Zygmund operator on L²(dx) with constants uniform in δ), and that measures enter only through (5.2), Lemma 5.2 and the cubes 3Q.
2. Lemma 5.1, identity (5.1): that T−U_δ is exactly the integral operator T_δ (T itself may contain a multiplication operator; it cancels because h(0) = 1).
3. Small cubes in Proposition 5.3: Σ_{Q∈S,Q⊂3I}|Q| ≤ η^{−1}|3I|.
4. Lemma 4.2: the monotonicity of ψ at the borders of the ranges F_k (k = −1, 0).
5. Theorem 3(ii), second part: the construction of ψ_1, its monotonicity, and the indexing |Q|^{−1} ∈ J_k.
6. Lemma 3.1 without doubling.

## 13. Proposed sheet text (LaTeX)

```latex
\textbf{Answer to the precise restatement.} For a locally finite measure $\sigma=s\,dx+\sigma_{\rm sing}$ put $\langle\sigma\rangle_Q=\sigma(Q)/|Q|$ and
\[
\Lambda_Q(\sigma)=\min\Bigl\{\psi(\langle\sigma\rangle_Q),\ \langle\sigma\rangle_Q/\|s^{1/2}\|^2_{L^A_Q}\Bigr\},
\]
where $\psi\ge1$ is nonincreasing on $(0,1]$, nondecreasing on $[1,\infty)$, $\sum_{k\in\mathbb Z}1/\psi(2^k)<\infty$, and $A$ is a Young function with
$\int_1^\infty A(t)t^{-3}dt<\infty$ (for singular $\sigma$ simply $\Lambda_Q(\sigma)=\psi(\langle\sigma\rangle_Q)$).
\emph{Theorem.} If $\sup_Q\langle\mu\rangle_Q\langle\nu\rangle_Q\Lambda_Q(\mu)\Lambda_Q(\nu)<\infty$, then the smooth truncations of $T_\mu$ are uniformly bounded
$L^2(\mu)\to L^2(\nu)$ for every Calder\'on--Zygmund operator $T$. The condition implies $A_2$; if $\mu=w\,dx$, $\nu=v\,dx$, $\int^\infty dt/\Phi_i<\infty$ and $A_i$ is
complementary to $t\mapsto\Phi_i(t^2)$, it follows from $\sup_Q\|w\|_{L^{\Phi_1}_Q}\|v\|_{L^{\Phi_2}_Q}<\infty$. For $\mu=\delta_0$ and regular $\nu$ it is
also necessary (for some $\psi$), and $\psi(t)=1+|\log t|$ is not enough.
\emph{Credit.} The bump $\psi(\langle\sigma\rangle_Q)$ is the ``direct comparison bump'' of Rahm and Spencer \cite{RS}, noted for general measures in \cite{Ra}.
\emph{Idea.} $\sum_{Q\in S,\,Q\subset R}\sigma(Q)/\Lambda_Q(\sigma)\le C\sigma(R)$ for sparse $S$; so sparse forms are bounded by the Carleson embedding theorem. $T_\mu$ is
compared, at the scale $\delta$ of the truncation, with $T_\delta$ acting on averages of $\mu$ and $\nu$ over cubes of side $c\delta$; the error is a sum of one-scale averages controlled by $A_2$.
```
Bibliography: [RS] R. Rahm, S. Spencer, Israel J. Math. 223 (2018), 197–204, DOI 10.1007/s11856-017-1613-9, arXiv:1609.08214; [Ra] R. Rahm, Analysis Math. 49 (2023), DOI 10.1007/s10476-023-0204-8, arXiv:2101.02123.

## 14. Errata after the audit (21–22 December 2026; credits, wording and the list of open points; no proof is changed)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found Theorems 1–3 correct as stated. The following texts replace or complete the places named in them.

**F1 (paragraph "Credit", Section 11: credit for the second entry of Λ).** Replace "The Orlicz part is the classical argument of C. Pérez with the complementary function" by: "The Orlicz part, that is, the functional ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}, the joint bump theorem for densities with it, and its comparison with the Orlicz norm (Theorem 2(ii), (iii)), is due to K. Li, *Two weight inequalities for bilinear forms*, Collect. Math. 68 (2017), 129–144, arXiv:1511.07250, Theorem 5.5 and Remark 5.7; the maximal theorem for M_A is due to C. Pérez. A. K. Lerner (Proc. AMS 150 (2022), arXiv:2008.05866) treats both functionals as examples of one packing property: Proposition 3.1, (3.1) there is Lemma 4.2 here, Proposition 3.3 is the first entry, Section 5.1 the second one." In Section 11 the list "New as far as I can tell" now reads: "(1) the minimum of the two functionals, which covers measures with both parts (one line, because 1/min(a,b) ≤ 1/a+1/b); (2) the statement for T_μ with arbitrary measures; (3) Theorem 3, which is elementary." Remark 5.4 is Lerner's Proposition 3.1 in joint form.

**F2 (Lemma 5.1).** The average over the modulations e^{iξ·(x−y)/δ} is the argument of C. Liaw and S. Treil, *Regularizations of general singular integral operators*, Rev. Mat. Iberoam. 29 (2013), 53–74, arXiv:1010.6184 (Lemma 2.1, Corollary 2.11, Proposition 2.12), a paper which the source cites in the subsection of the question. With their theorem Section 5 can be replaced by a few lines (Proposition (A1) of the audit).

**F3 (header, Theorem 3).** "for μ = δ_0 it is equivalent to boundedness when ν is regular" means: for μ = δ_0 and *absolutely continuous* ν with the hypotheses of Theorem 3(ii), all T_μ are bounded if and only if D(μ,ν) < ∞ for some admissible pairs, *which depend on ν*. For singular ν this is false: if ν = Σ_{k≥1}4^{−kn}k^{−2}δ_{2^{−k}e_1}, all T_μ are bounded, but D(μ,ν) = ∞ for all admissible pairs (Proposition (A2) of the audit).

**F4 (Section 10, "What stays open").** Delete "a bump that is invariant under (μ,ν) → (tμ,t^{−1}ν) and finite for interesting singular pairs; separated versions with the functional Λ". The first exists trivially (Λ_Q = ψ_0(ℓ(Q)), Σ1/ψ_0(2^k) < ∞). Separated versions with the first entry follow from the theorems of Rahm–Spencer and Lerner for sparse operators by the transference of Section 5, for arbitrary measures; for singular pairs they are better than Theorem 1: sup_Q⟨μ⟩_Q⟨ν⟩_Q(1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|)^{1+ε} < ∞ for one ε > 0 is sufficient for all T_μ and arbitrary measures, and ε = 0 is not (Proposition (A3) of the audit; second proof in `blind_reconstruction_A2.md`).

**F5 (Section 10).** For absolutely continuous measures D(μ,ν) < ∞ *is implied by* the Orlicz condition of the source; "reduces to" is to be read in this sense only.

**F6 (Section 11).** Rahm's theorems (Analysis Math. 49 (2023)) are for fractional sparse operators from L^p to L^q with p < q.

**F7 (Section 9).** The numbers belong to one run (seed 11); with seed 5 the program gives 0.92 instead of 0.64, 2.54 instead of 2.2, and 0.47, 0.22, 0.19, 0.16 in part (2), where D is taken over the intervals with end points at atoms. In the code, "Prop. 4.4" is Proposition 4.3.

**F8 (Lemma 5.2, title).** The error is not positive; it is dominated by one-scale averages.

**F9 (Section 13).** The proposed text is replaced by the text on the sheet N019. One pair (ψ,A) for both measures is no loss of generality: ψ = min(ψ_1,ψ_2) and A = A_1+A_2 are admissible and do not increase D.
