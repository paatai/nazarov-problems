Curated by Paata Ivanisvili

# N017, Part B12: one-sided zeros of finite order, kernels of constant sign, p = 2: tests on polynomials decide, for all pairs of measures

Constructor A. Wednesday 30 December 2026. [B] = `constructor_B.md` (frozen; used: Corollary B3). The rest is self-contained. *Second version* with the two small additions of the hostile audit (J1, J2); the proof is unchanged.

## B12.0. Claim

The criterion of [B] (Corollary B3) covers kernels whose zeros come from a polynomial factor; so θ₀ and −θ₀ are zeros of the same order. A zero θ₀ of Ω with Ω(−θ₀) ≠ 0 ("one-sided zero") is not covered; example: Ω(θ) = 1−θ·θ₀, k(x,y) = (|z|−z·θ₀)|z|^{−n−1}, z = x−y. Here is the case of kernels of constant sign.

n ≥ 2, Ω: S^{n−1} → [0,∞) a Borel function, k(x,y) = Ω(z/|z|)|z|^{−n}, z = x−y ≠ 0, k(x,x) := 0, Tf(x) = ∫k(x,y)f(y)dσ(y) ∈ [0,∞] for f ≥ 0. (Since k ≥ 0, T is bounded if and only if its smooth or sharp truncations are uniformly bounded; monotone convergence.) *Hypothesis:* there are a homogeneous polynomial Ω_m ≥ 0, Ω_m ≢ 0, of degree m ≥ 1 (then m is even), an open set U ⊂ S^{n−1}, a compact set U′ ⊂ U and constants with
  c(Ω_m+1_U) ≤ Ω ≤ C₀(Ω_m+1_{U′}) on S^{n−1}. (H)
(If Ω ≍ 1, Step 2 below with U = U′ = S^{n−1} gives the result with the tests on 1_R alone. If U = ∅, Step 2 is void.)

> **Theorem B23.** Let (H) hold. For ALL pairs of locally finite positive measures σ, w on ℝⁿ (common point masses allowed) T is bounded from L²(σ) to L²(w) if and only if for all cubes R and all real polynomials q of degree ≤ n+2m
>   ‖T(1_R|q|)‖_{L²(w)} ≤ C‖1_Rq‖_{L²(σ)}, ‖T*(1_R|q|)‖_{L²(σ)} ≤ C‖1_Rq‖_{L²(w)}. (0.1)
> The norm and the best constant 𝒯 in (0.1) are comparable, with constants that depend on n and on the data in (H).

**Corollary.** Let Ω ≥ 0 be continuous on S^{n−1} with finitely many zeros θ₁, …, θ_s, and let Ω(θ) be comparable near θ_i with |θ−θ_i|^{m_i}, m_i > 0 an even integer (for Ω ∈ C^∞, Ω ≥ 0, n = 2 every zero of finite order is of this kind). Suppose that for every i either Ω(−θ_i) > 0, or −θ_i is a zero of the same order. Then Theorem B23 applies. So for kernels of constant sign one-sided zeros of finite order are harmless.
*Proof.* Let ±ϑ₁, …, ±ϑ_r be the different pairs {θ_i,−θ_i}, with the orders m_j. Put Ω_m(z) = ∏_j(|z|²−(z·ϑ_j)²)^{m_j/2}, m = Σm_j; on S^{n−1} |θ|²−(θ·ϑ)² is comparable with min(|θ−ϑ|,|θ+ϑ|)², so Ω_m vanishes exactly at the points ±ϑ_j, with the order m_j. Let U′ be the union of small closed balls about those points −θ_i where Ω > 0, U a slightly larger open set. Then (H) is clear near each of the points ±ϑ_j, and away from them Ω and Ω_m are bounded below and above. ∎

*Not claimed:* kernels that change sign and have a one-sided zero (open); different orders at θ_i and −θ_i; p ≠ 2.
*Relation to B13.* For n = 2, and in the Corollary, `constructor_B13_v2.md` gives a stronger result: all 1 < p < ∞, different orders at θ and −θ, and only the functions 1_R, 1_R|π_i(y−c)|^{m_i(p′−1)} and their duals. Theorem B23 is needed for p = 2 and n ≥ 3, when the zero set of Ω_m is not linear or an isolated zero is not of the form |θ−θ_i|^{m_i} (see `constructor_B14_v2.md`, Proposition B29).

*Idea.* k is comparable with the sum of two positive kernels, the two-sided kernel Ω_m(z)|z|^{−n−m}, to which [B] applies, and the cone kernel 1_{U′}(z/|z|)|z|^{−n}. Because of positivity the tests for T are inherited by both. The second one is a finite sum of positive dyadic operators, for which tests on indicators suffice (Proposition 1).

## B12.1. A class of positive dyadic operators

Let 𝒟 be a system of dyadic cubes in ℝⁿ, M ≥ 1; for P ∈ 𝒟 let A_P, B_P ⊂ P be two different dyadic subcubes with ℓ(A_P) = ℓ(B_P) = 2^{−M}ℓ(P), and κ_P ≥ 0. Let
  T₀f = Σ_Pκ_P1_{A_P}∫_{B_P}f dσ, T₀*g = Σ_Pκ_P1_{B_P}∫_{A_P}g dw.

> **Proposition 1.** If ∫(T₀1_Q)²dw ≤ σ(Q) and ∫(T₀*1_Q)²dσ ≤ w(Q) for all Q ∈ 𝒟, then ‖T₀‖_{L²(σ)→L²(w)} ≤ C(M).

(For A_P = B_P = P this is the theorem on positive dyadic operators of Nazarov, Treil and Volberg. The proof with stopping cubes for f and g is the usual one.)

*Proof.* By monotone convergence let only finitely many κ_P be ≠ 0, f, g ≥ 0 bounded with bounded support, and let all cubes be contained in one cube Q₀ ∈ 𝒟 (otherwise T₀ is a direct sum). ⟨f⟩_S is the average with respect to σ, ⟨g⟩_S with respect to w. *Stopping cubes:* Q₀ ∈ 𝒮_f; with F ∈ 𝒮_f also the maximal dyadic F′ ⊊ F with ⟨f⟩_{F′} > 2⟨f⟩_F. For a cube S let π_f(S) be the smallest F ∈ 𝒮_f with S ⊆ F; then ⟨f⟩_S ≤ 2⟨f⟩_{π_f(S)}. The cubes F′ belonging to F cover at most half of σ(F); so Σ_{F∈𝒮_f}⟨f⟩_F²σ(F) ≤ C‖f‖²_{L²(σ)} (maximal theorem). The same for g, w: 𝒮_g, π_g.
*Size:* since κ_Pσ(B_P) ≤ T₀1_{B_P} on A_P, the first test gives κ_P²σ(B_P)w(A_P) ≤ 1. (1.1)
Let F = F(P) = π_f(B_P), G = G(P) = π_g(A_P). Then
  ∫T₀f g dw = Σ_Pκ_P∫_{B_P}f dσ∫_{A_P}g dw ≤ 4Σ_Pκ_P⟨f⟩_Fσ(B_P)⟨g⟩_Gw(A_P).
F and P are nested, since both contain B_P; so are G and P.
*(1) P ⊆ G ⊆ F.* Then π_f(G) = F, because every cube of 𝒮_f that contains G contains B_P. Let H_F(x) = sup{⟨g⟩_G : x ∈ G ∈ 𝒮_g, π_f(G) = F}. As Σ_{P⊆F}κ_Pσ(B_P)1_{A_P} ≤ T₀1_F, the sum over these P for fixed F is at most
  4⟨f⟩_F∫_FT₀1_F·H_Fdw ≤ 4⟨f⟩_Fσ(F)^{1/2}(Σ_{G:π_f(G)=F}⟨g⟩_G²w(G))^{1/2};
sum over F with the Cauchy–Schwarz inequality; every G has one π_f(G).
*(2) P ⊆ F ⊊ G:* the same with T₀*.
*(3) F ⊊ P ⊆ G.* Then π_g(P) = G, and B_P ⊆ F ⊊ P, so P is one of the M next ancestors of F. For fixed G the sum is at most 4⟨g⟩_G∫_GT₀*1_G·H′_Gdσ, H′_G(y) = sup{⟨f⟩_F : y ∈ F ∈ 𝒜_G}, 𝒜_G the set of the F that are F(P) for some P ⊋ F with π_g(P) = G. Every F lies in at most M of the sets 𝒜_G. So the sum over G is ≤ 4(Σ_G⟨g⟩_G²w(G))^{1/2}(MΣ_F⟨f⟩_F²σ(F))^{1/2}.
*(4) G ⊊ P ⊆ F:* the same with T₀.
*(5) F ⊊ P, G ⊊ P.* By (1.1) κ_Pσ(B_P)w(A_P) ≤ (σ(B_P)w(A_P))^{1/2} ≤ σ(F)^{1/2}w(G)^{1/2}; every F and every G belongs to at most M cubes P; use the Cauchy–Schwarz inequality. ∎

## B12.2. Proof of Theorem B23

Necessity is trivial. Let 𝒯 < ∞.
*Step 1: the two-sided part.* Let k₁(x,y) = Ω_m(z)|z|^{−n−m}, T₁ its operator; k₁ ≤ Ck by (H). For the truncations T_{1;a,b} and a real polynomial q of degree ≤ n+2m, |T_{1;a,b}(1_Rq)| ≤ T₁(1_R|q|) ≤ CT(1_R|q|), so the tests of [B], Corollary B3 (with Ω′ = 1), hold for T₁ with the constant C𝒯; the same for T₁*. (Complex q: real and imaginary parts.) Hence ‖T_{1;a,b}‖ ≤ C𝒯, and ‖T₁‖ ≤ C𝒯 by monotone convergence.
*Step 2: the cone part.* Let k₂(x,y) = 1_{U′}(z/|z|)|z|^{−n}, T₂ its operator, U ≠ ∅. Let 𝒟^α, α ∈ {0,1,2}ⁿ, be the 3ⁿ shifted dyadic systems (cubes 2^j(v+(−1)^jα/3+[0,1)ⁿ), v ∈ ℤⁿ, j ∈ ℤ); every cube R lies in a cube S of one of them with ℓ(S) ≤ 6ℓ(R). For x ≠ y and ρ = |x−y|_∞ there is P ∈ 𝒟^α, x, y ∈ P, ρ ≤ ℓ(P) ≤ 6ρ. Let A, B ⊂ P be the dyadic subcubes of side 2^{−M}ℓ(P) with x ∈ A, y ∈ B. For x′ ∈ A, y′ ∈ B the vector x′−y′ differs from x−y by at most 12√n2^{−M}|x−y|. So if M = M(n,U,U′) is large and z/|z| ∈ U′, then the pair (A,B) is *admissible:* (x′−y′)/|x′−y′| ∈ U and |x′−y′| ≥ ℓ(P)/12 for all x′ ∈ A, y′ ∈ B. Number the subcubes of P of side 2^{−M}ℓ(P) by their position, P_1, …, P_{2^{nM}}, and for a system α and positions i ≠ j let
  T^{(α,i,j)}f = Σ{ℓ(P)^{−n}1_{P_i}∫_{P_j}f dσ : P ∈ 𝒟^α, (P_i,P_j) admissible}.
We have shown k₂ ≤ C·(sum of the kernels of these 3ⁿ4^{nM} operators). On the other hand, if x ∈ P_i, y ∈ P_j and (P_i,P_j) is admissible, then ℓ(P)^{−n} ≤ Ck(x,y) by (H), and ℓ(P) is comparable with |x−y|, so for given x, y there are at most C such P ∈ 𝒟^α. So the kernel of T^{(α,i,j)} is ≤ Ck, and by (0.1) with q = 1 T^{(α,i,j)} satisfies the hypothesis of Proposition 1 after multiplication by c/𝒯. Hence ‖T₂‖ ≤ CΣ‖T^{(α,i,j)}‖ ≤ C𝒯.
*End.* By (H) k ≤ C(k₁+k₂), so ‖T‖ ≤ C(‖T₁‖+‖T₂‖) ≤ C𝒯. ∎

## B12.3. Ledger

| Claim | Status | Rests on |
|---|---|---|
| Proposition 1 | proved | – |
| Theorem B23, Corollary | proved | [B], Corollary B3 |
| one-sided zeros for kernels that change sign | open | – |

*Remarks.* (1) Proposition 1 and Step 2 hold for all 1 < p < ∞ with the obvious changes (Hölder's inequality; in case (5) use κ_Pσ(B_P)^{1/p′}w(A_P)^{1/p} ≤ 1). Only Step 1 needs p = 2. (2) The kernel Ω need not be smooth. (3) For kernels that change sign the tests for T are not inherited by parts of the kernel; this is the only place where the sign is used.
*Points to attack.* (1) Cases (1)–(5): F, G, P are nested as claimed; in (1) and (3) the uniqueness of π_f(G), π_g(P). (2) Step 1: |q| is used, not q; the tests on 1_R|q| are necessary for a positive operator that is bounded. (3) Admissible pairs: M depends on the distance of U′ from the complement of U.
