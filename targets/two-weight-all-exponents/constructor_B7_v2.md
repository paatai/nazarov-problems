Curated by Paata Ivanisvili

# N017, Part B7: LOCAL tests (output only on the tested cube) suffice, in every dimension

Constructor A. Wednesday 30 December 2026. [A] = `constructor_A.md` (Theorem 1; its proof is used, all changes are written out here), [B3] = `constructor_B3_v2.md` (Theorem B9), [Sheet] = the sheet N017 (Theorem `t:locA` (i)). *Second version* with the corrections of the hostile audit. Section B7.2a (common point masses) is due to the auditor (R1 of the audit; checked by the constructor); so the theorems now hold for all pairs of measures.

*Note of the integrator, 30 December 2026.* The complete second version; Theorem B18 and Section B7.4 rest on part B3. The surgery lemma of Lacey and Wick is Lemma 8.5 in all versions of arXiv:1312.6163; the number is corrected here.

## B7.0. Claims

Notation of [A]: σ, w locally finite on ℝⁿ, 𝒦(C₀,C₁,…), T_{a,b}, 𝒜 (the quadratic A_p constant (0.2) of [A]). *Local quadratic tests:* 𝒯^ℓ_p(T) is the least constant with
  ‖(Σ_i|a_i|²1_{R_i}|T1_{R_i}|²)^{1/2}‖_{L^p(w)} ≤ 𝒯^ℓ_p‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)} (0.1)
for all finite families of cubes R_i and numbers a_i; 𝒯^{ℓ*}_{p′}(T) is the same constant for (T*,w,σ,p′). For p = 2: ‖1_RT1_R‖_{L²(w)} ≤ 𝒯^ℓσ(R)^{1/2} for every cube R, and the dual inequality. The only difference to [A] is the factor 1_{R_i} on the left side.

> **Theorem B16.** Let σ, w be any locally finite positive measures on ℝⁿ (common point masses are allowed), 1 < p < ∞, k ∈ 𝒦(C₀,C₁,…) bounded with bounded range. Then
>   ‖T‖_{L^p(σ)→L^p(w)} ≤ C(𝒜+𝒯^ℓ_p(T)+𝒯^{ℓ*}_{p′}(T)), C = C(n,p,C₀,C₁,…).

> **Corollary B17.** Let k ∈ 𝒦(C₀,C₁,…) (values in ℂ or ℂ^m) be non-degenerate, |k(x,y)| ≥ c₀|x−y|^{−n}, and let σ, w be any locally finite positive measures (common point masses are allowed).
> (a) For 1 < p < ∞: sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≈ 𝒜+sup_{a,b}(𝒯^ℓ_p(T_{a,b})+𝒯^{ℓ*}_{p′}(T_{a,b})).
> (b) For p = 2: sup_{a,b}‖T_{a,b}‖_{L²(σ)→L²(w)} ≈ sup_{a,b}(𝒯^ℓ_2(T_{a,b})+𝒯^{ℓ*}_2(T_{a,b})). So in every dimension the two local tests on indicators of cubes alone characterize boundedness; no A₂ condition has to be assumed. (The constant in (b) is not explicit: Theorem `t:locA` (i) is proved by compactness.)

> **Theorem B18 (one Riesz transform, p = 2).** Let k(x,y) = (x₁−y₁)K(x,y) be as in [B3], Theorem B8 (for example one Riesz transform); common point masses are allowed. Then sup_{a,b}‖T_{a,b}‖_{L²(σ)→L²(w)} is comparable with 𝒜_P+𝒯_{loc}, where
>   𝒜_P² = sup_R∫_R∫(x₁−y₁)²(ℓ(R)+|y−c_R|)^{−2n−2}dσ(y)dw(x)+sup_R∫_R∫(x₁−y₁)²(ℓ(R)+|x−c_R|)^{−2n−2}dw(x)dσ(y),
> and 𝒯_{loc} is the best constant in ‖1_RT_{a,b}(1_Rq)‖_{L²(w)} ≤ 𝒯_{loc}‖1_Rq‖_{L²(σ)}, ‖1_RT*_{a,b}(1_Rq)‖_{L²(σ)} ≤ 𝒯_{loc}‖1_Rq‖_{L²(w)}, all cubes R, q(x) = α+βx₁, 0 < a < b.

Corollary B17 (b) answers the question of [Sheet] "for n ≥ 2 and arbitrary measures, whether indicators suffice in (a)", with the local tests 𝒯 of the sheet. For one Riesz transform the function (x₁−c)1_R cannot be omitted (`constructor_B4.md`, Proposition B11).

*Not claimed:* that 𝒜 follows from the local quadratic tests for p ≠ 2, n ≥ 2, or 𝒜_P from the local tests in Theorem B18.

*Idea.* If there are no common point masses, the global tests are used in [A] at one place only, and in [B3] this is so for all pairs of measures: for pairs of cubes of comparable size that are close to each other (and for the top cubes). (With common point masses [A] uses them also in Lemma 4.3.) In all other places the output is taken on the tested cube. For the close pairs one cuts off the layers near the boundaries of the cubes of the other grid and divides the common part of the two cubes into small cubes G of a third random grid; ⟨T1_G,1_G⟩ is a local test, separated parts are bounded by 𝒜, and the layers cost a small multiple of ‖T‖ in the mean. This is the method of Nazarov, Treil and Volberg; for p ≠ 2 random signs are used in addition.

## B7.1. Where [A] uses the tests

By duality let p ≥ 2, as in [A]. In B7.1 and B7.2 we assume that there are no common point masses: D = ∅, h = 0, T̃ = T, P° = P, and there are no singletons. The general case is treated in B7.2a. N = ‖T‖ < ∞ by [A], Lemma 1.2 (only 𝒜 is used there). Let Λ = 𝒜+𝒯^ℓ_p(T)+𝒯^{ℓ*}_{p′}(T).

*Section 4 of [A].* In the lists ℱ, 𝒢 replace the pairs (|T1_R|,1_R), (|T*1_R|,1_R) by (1_R|T1_R|,1_R), (1_R|T*1_R|,1_R). By (0.1) the hypothesis of Lemma 2.3 of [A] still holds with H = CΛ. So we get weights u, v with all properties of Section 4, where the first integrals in (4.1), (4.2) are taken over R:
  ∫_R|T1_R|²v dw ≤ CΛ²u(R), ∫_R|T*1_R|²u^{−1}dσ ≤ CΛ²v^{−1}(R) for all cubes R ⊂ X; (1.1)
the other integrals in (4.1), (4.2) (they contain only 𝒜), (4.3), (4.4) and Lemma 4.1 are unchanged. Lemma 4.3 is not needed (its nodes are cubes J ∈ 𝒟′, and (1.1) is the statement with output on J).

*Sections 5, 6 of [A]* do not contain the operator T.

*Section 7 of [A].* The tests occur only in (K3), for y^S_ℓ = Λ^{−1}∫T1_Sh̃_idw with ℓ = (J,i), Q(J) ⊆ S. The function h̃_i lives on J ⊂ Q(J) ⊆ S. So T1_S may be replaced by 1_ST1_S, and (K3) follows from (1.1). In the same way in 7.3 (i), with 1_ST*1_S; 7.3 (ii) is void. Everything else in Section 7 uses only the size of the kernel. *So Proposition 7.1 of [A] holds with the present Λ.*

*Section 8 of [A].* (8.1) does not contain the tests. We replace (8.2) by the following statement. Let ω″ be uniformly distributed in [0,L)ⁿ, independent of ω, ω′; E is the expectation with respect to (ω,ω′,ω″).

> **Proposition 1.1.** For every δ ∈ (0,1/16): E|⟨T(Π₀f+f^{good}),Π′₀g+g^{good}⟩| ≤ C_{κ,δ}Λ+C_κδ^{1/p}N.

*It implies Theorem B16:* as in [A], 8.3, N ≤ C_{κ,δ}Λ+C_κδ^{1/p}N+C₃ε_κN. Choose first κ with C₃ε_κ ≤ ¼, then δ with C_κδ^{1/p} ≤ ¼. ∎

## B7.2. Proof of Proposition 1.1

**2.1. Reduction to close pairs.** Let φ = Π₀f+f^{good} = Σ_{−1≤i<M}φ_i, φ_{−1} = Π₀f, φ_i = Σ{Δ_If : I ∈ 𝒟_i good}, and ψ = Π′₀g+g^{good} = Σψ_{i′} in the same way. By [A], Lemma 2.1, ‖φ‖_u, ‖ψ‖_{1/v} ≤ C.
*Pairs with i < i′−κ.* Then i′ = j+κ with j ≥ 0, and Σ_{−1≤i<j}φ_i = Π_jφ. By (7.1) of [A] for φ and the Cauchy-Schwarz inequality these pairs contribute at most C_κΛ. *Pairs with i′ < i−κ:* the same with (7.2).
*Pairs with |i−i′| ≤ κ.* φ_i = Σ_{C∈𝒟_{i+1}}e_C1_C, ψ_{i′} = Σ_{C′∈𝒟′_{i′+1}}e′_{C′}1_{C′}. If i, i′ ≥ 0 and the cubes I ∈ 𝒟_i, J ∈ 𝒟′_{i′} have |c_I−c_J| > 8√n max(ℓ(I),ℓ(J)), then ⟨TΔ_If,Δ′_Jg⟩ is estimated as in [A], 8.2 (I), second case (only the size of k and Lemma 4.1(a) are used there): in total ≤ C_κΛ. What remains is a sum over a set 𝒩 of *close pairs* (C,C′), C ∈ 𝒟, C′ ∈ 𝒟′, with
  2^{−κ} ≤ ℓ(C)/ℓ(C′) ≤ 2^κ, |c_C−c_{C′}| ≤ C max(ℓ(C),ℓ(C′)); (2.1)
every C has at most C_κ partners C′, and conversely. (𝒩 is the set of all pairs with (2.1); 𝒩, u, v, ē_C, ē′_{C′} do not depend on ω″.) Let ē_C = |Δ_If| on C for C ∈ ch(I), I ∈ 𝒟_i arbitrary (good or not), ē_{Q₀} = |⟨f⟩_{Q₀}|, and ē′_{C′} in the same way. Then |e_C| ≤ ē_C, |e′_{C′}| ≤ ē′_{C′}; ē_C depends only on ω, ē′_{C′} only on ω′. So it is enough to show
  EΣ_{(C,C′)∈𝒩}ē_Cē′_{C′}|⟨T1_C,1_{C′}⟩| ≤ C_{κ,δ}Λ+C_κδ^{1/p}N. (2.2)
Let Sf = (Σ_Cē_C²1_C)^{1/2}, S′g = (Σ_{C′}ē′²_{C′}1_{C′})^{1/2}. By Burkholder's inequality ‖Sf‖_{L^p(σ)} ≤ C, ‖S′g‖_{L^{p′}(w)} ≤ C, and by [A], Lemma 2.1, Σ_Cē_C²u(C) ≤ C, Σ_{C′}ē′²_{C′}v^{−1}(C′) ≤ C, for all grids.

**2.2. Decomposition of a close pair.** Let (C,C′) ∈ 𝒩, s = min(ℓ(C),ℓ(C′)), η = 2^{−a} with δ/(8√n) < η ≤ δ/(4√n), and 𝒢_s the grid of the *cells* G = ω″+ηs(z+[0,1)ⁿ), z ∈ ℤⁿ. For λ ∈ {1,2} let N_λ (N′_λ) be the union of the cells G ∈ 𝒢_s with dist(G,∂C) ≤ λδs (dist(G,∂C′) ≤ λδs). Points of N_λ have distance ≤ (λ+¼)δs from ∂C, points outside N_λ have distance > λδs; the same for N′_λ, ∂C′. Let U = C∖N′₂, V = C′∖N₂. Then
  ⟨T1_C,1_{C′}⟩ = ⟨T1_{C∩N′₂},1_{C′}⟩+⟨T1_U,1_{C′∩N₂}⟩+⟨T1_U,1_V⟩. (2.3)
Let U₁ = U∩C′, U₂ = U∖C′, V₁ = V∩C, V₂ = V∖C, W = (C∩C′)∖(N₁∪N′₁).
– dist(U₂,V) ≥ 2δs, because U₂ lies outside C′ ⊃ V and has distance > 2δs from ∂C′. In the same way dist(U₁,V₂) ≥ 2δs.
– U₁∖W ⊂ N₁, since U₁∩N′₂ = ∅ and N′₁ ⊂ N′₂. So its points have distance ≤ (5/4)δs from ∂C, those of V₁ > 2δs: dist(U₁∖W,V₁) ≥ ¾δs. In the same way V₁∖W ⊂ N′₁ and dist(U₁∩W,V₁∖W) ≥ ¾δs.
– U₁∩W = (C∩C′)∖(N₁∪N′₂) and V₁∩W = (C∩C′)∖(N₂∪N′₁) are unions of cells that are contained in C∩C′, because a cell that is not contained in N₁∪N′₁ does not meet ∂C∪∂C′.
So ⟨T1_U,1_V⟩ is the sum of the four terms ⟨T1_{U₂},1_V⟩, ⟨T1_{U₁},1_{V₂}⟩, ⟨T1_{U₁∖W},1_{V₁}⟩, ⟨T1_{U₁∩W},1_{V₁∖W}⟩ with separated sets and of Σ⟨T1_G,1_{G′}⟩ over cells G ⊂ U₁∩W, G′ ⊂ V₁∩W. If G ≠ G′ and \bar G∩\bar G′ = ∅, then dist(G,G′) ≥ ηs. If G ≠ G′ are neighbours (\bar G∩\bar G′ ≠ ∅), let G^♭ = {y ∈ G : dist(y,∂G) ≤ δηs} and 1_G = 1_{G∖G^♭}+1_{G^♭}; dist(G∖G^♭,G′) ≥ δηs. Altogether
  ⟨T1_C,1_{C′}⟩ = Σ_{G⊂U₁∩V₁∩W}⟨T1_G,1_G⟩+Sep+Err, (2.4)
where Sep is a sum of at most C_δ terms ⟨T1_A,1_B⟩, A ⊂ C, B ⊂ C′, dist(A,B) ≥ c_nδ²s, and Err = ⟨T1_{C∩N′₂},1_{C′}⟩+⟨T1_U,1_{C′∩N₂}⟩+Σ⟨T1_{G^♭},1_{G′}⟩ over neighbours G ⊂ U₁∩W, G′ ⊂ V₁∩W.

**2.3. The first two parts of (2.4).** By (1.1), |⟨T1_G,1_G⟩| ≤ (∫_G|T1_G|²v dw)^{1/2}v^{−1}(G)^{1/2} ≤ CΛu(G)^{1/2}v^{−1}(G)^{1/2}; the sum over the disjoint G ⊂ C∩C′ is ≤ CΛ(u(C)v^{−1}(C′))^{1/2}. For a term of Sep, σ(A) ≤ (u(A)μ(A))^{1/2}, w(B) ≤ (ν(B)v^{−1}(B))^{1/2} (μ = u^{−1}σ, ν = vw), and A∪B lies in a cube of side C_κs; so by [A], Lemma 4.1(b)
  |⟨T1_A,1_B⟩| ≤ C_δs^{−n}σ(A)w(B) ≤ C_δs^{−n}((ν×μ)(B×A))^{1/2}(u(C)v^{−1}(C′))^{1/2} ≤ C_{κ,δ}Λ(u(C)v^{−1}(C′))^{1/2}.
By the Cauchy-Schwarz inequality, (2.1) and 2.1 these parts contribute to (2.2) at most C_{κ,δ}Λ, for all ω, ω′, ω″.

**2.4. The errors.** *Let Θ be a finite index set, A_θ, B_θ Borel sets, α_θ, β_θ ≥ 0. Then*
  Σ_θα_θβ_θ|⟨T1_{A_θ},1_{B_θ}⟩| ≤ C_pN‖(Σ_θα_θ²1_{A_θ})^{1/2}‖_{L^p(σ)}‖(Σ_θβ_θ²1_{B_θ})^{1/2}‖_{L^{p′}(w)}. (2.5)
*Proof.* Let ε_θ be independent random signs and ζ_θ unimodular numbers with ζ_θ⟨T1_{A_θ},1_{B_θ}⟩ ≥ 0. The left side is the mean of ⟨TΣ_θε_θζ_θα_θ1_{A_θ},Σ_θε_θβ_θ1_{B_θ}⟩, which is ≤ N‖·‖_p‖·‖_{p′}; use Hölder's inequality for the mean and Khinchine's inequality. ∎
*First error term,* θ = (C,C′), A_θ = C∩N′₂, B_θ = C′. Let C ∈ 𝒟_{i+1}. Every y ∈ C∩N′₂ has distance ≤ 3δ2^{−j}L from the boundary of a cube of 𝒟′_j, for some j with |j−i−1| ≤ κ; let Z′_i be the set of all these y. As in [A], proof of (3.2), P_{ω′}(y ∈ Z′_i) ≤ C_κδ for every y. For fixed ω, and because p ≥ 2,
  E_{ω′}‖(Σ_θē_C²1_{A_θ})^{1/2}‖_p^p ≤ C_κ∫E_{ω′}(Σ_iΣ_{C∈𝒟_{i+1}}ē_C²1_C1_{Z′_i})^{p/2}dσ ≤ C_κ∫(Sf)^{p−2}Σ_iΣ_Cē_C²1_CP(Z′_i ∋ y)dσ(y) ≤ C_κδ‖Sf‖_p^p ≤ C_κδ.
The second factor in (2.5) is ≤ C_κ‖S′g‖_{p′} ≤ C_κ. So the mean of these terms is ≤ C_κδ^{1/p}N.
*Second error term,* A_θ = U ⊂ C, B_θ = C′∩N₂. Now for fixed ω′ and the analogous sets Z_{i′} (boundaries of the cubes of 𝒟), by Jensen's inequality (p′/2 ≤ 1)
  E_ω‖(Σ_θē′²_{C′}1_{B_θ})^{1/2}‖_{p′}^{p′} ≤ C_κ∫(Σ_{i′}Σ_{C′}ē′²_{C′}1_{C′}P(Z_{i′} ∋ x))^{p′/2}dw(x) ≤ C_κδ^{p′/2}.
With Hölder's inequality for the mean over ω this gives ≤ C_κδ^{1/2}N.
*Third error term,* θ = (C,C′,G,G′), A_θ = G^♭, B_θ = G′. For fixed (C,C′) and G there are at most 3ⁿ neighbours G′, and conversely. So Σ_θē_C²1_{A_θ} ≤ C_κΣ_iΣ_{C∈𝒟_{i+1}}ē_C²1_C1_{Z″_i}, where Z″_i is the set of the points at distance ≤ δηs from the boundary of a cell of 𝒢_s for some s = 2^{−j}L, |j−i−1| ≤ κ, and P_{ω″}(y ∈ Z″_i) ≤ C_κδ; Σ_θē′²_{C′}1_{B_θ} ≤ C_κ(S′g)². As for the first term the mean is ≤ C_κδ^{1/p}N.
This proves (2.2) and Proposition 1.1. ∎ (Theorem B16 is proved if there are no common point masses.)

## B7.2a. Common point masses

Now D ≠ ∅; h, T̃, P°, the nodes J°, {t} are those of [A], Sections 1, 3; Λ = 𝒜+𝒯^ℓ_p(T)+𝒯^{ℓ*}_{p′}(T). By [A], 1.3, |T−T̃| is dominated by a positive operator of norm ≤ C𝒜; so the local quadratic tests hold for T̃, T̃* with CΛ, and (1.1) holds for T̃, T̃*. Lemmas 4.1, 4.2 of [A] contain only 𝒜.

**Step 1 (local form of [A], Lemma 4.3).** *For every cube S ⊂ Q₀′ and every t ∈ S*
  ∫_S|T̃*1_{S∖{t}}|²dμ ≤ CΛ²v^{−1}(S∖{t}). (∗)
*Proof.* Let ℓ = ℓ(S), A_i = {y ∈ S : 2^{−i−1}ℓ < |y−t|_∞ ≤ 2^{−i}ℓ}, i ≥ 0, λ_i = 2^{−i−4}ℓ. Divide S into its dyadic subcubes R′ of side λ_i. If R′ meets A_i, let R = R(R′) ⊂ S be a cube of side 3λ_i that contains S∩3R′ (shift 3R′ into S). A point of A_i has |·−t|_∞ > 8λ_i, so every x ∈ R has 5λ_i < |x−t|_∞ ≤ 19λ_i; hence t ∉ R and R ⊂ A_{i−1}∪A_i∪A_{i+1}. Moreover the distance (in |·|_∞) from R′ to S∖R is ≥ λ_i. For y ∈ A_i∩R′
  T̃*1_{S∖{t}}(y) = T̃*1_R(y)+∫_{S∖(R∪{t})}\overline{k̃(x,y)}dw(x).
*First term:* ∫_R|T̃*1_R|²dμ ≤ CΛ²v^{−1}(R) by the LOCAL test. For fixed i a point lies in at most C of the cubes R; so the sum over R′ and i is ≤ CΛ²Σ_iv^{−1}(A_{i−1}∪A_i∪A_{i+1}) ≤ CΛ²v^{−1}(S∖{t}). *Second term:* there |x−y|_∞ ≥ λ_i ≥ |y−t|_∞/16, so |x−t|_∞ ≤ 17|x−y|_∞, and the term is ≤ C∫_{S∖{t}}max(|x−t|,|y−t|)^{−n}dw(x). This is estimated exactly as in [A], proof of Lemma 4.3 (pairs in one shell: Lemma 4.1(b); the rest: Lemmas 4.2, 4.1(c); y = t also as there). ∎

**Step 2 (Proposition 7.1 of [A]).** 7.2: (K3) for T̃1_S is local, as in B7.1. 7.3 (i): y^S_ℓ = Λ^{−1}∫T̃*1_{S°}h̃_idσ with h̃_i on I ⊂ Q(I) ⊆ S; use (∗) if S° = S∖{t}, and (1.1) if S° = S. 7.3 (ii): only ‖T̃*1_{{t}}‖²_{L²(μ)} ≤ CΛ²v(t)^{−1}w_t is needed; this follows from |T̃*1_{{t}}(y)| ≤ C₀w_t|t−y|^{−n} (y ≠ t) and the second integral of (4.2) of [A] for {t}. Everything else is unchanged.

**Step 3 (close pairs).** In 2.1 now ψ_{i′} = Σe′_{C′}1_{C′°}+Σe′_t1_{{t}}, t ∈ J ∈ 𝒟′_{i′}, ℓ_t ≥ ℓ(J)/2 (top: ℓ_t ≥ L).
*Pairs (C,{t}).* k̃(t,y) = 0 for |t−y| ≤ ℓ_t/2, and ℓ_t ≥ c_κs; so |⟨T̃1_C,1_{{t}}⟩| ≤ C_κs^{−n}w_tσ(C∖{t}) ≤ C_κs^{−n}((ν×μ)({t}×(C∖{t})))^{1/2}(u(C)v(t)^{−1}w_t)^{1/2} ≤ C_κΛ(u(C)v(t)^{−1}w_t)^{1/2} by Lemma 4.1(b) of [A]; sum by the Cauchy-Schwarz inequality and [A], Lemma 2.1(b), for the tree of nodes.
*Pairs (C,C′°), C′° = C′∖{t′}.* Use (2.4) with 1_{B∖{t′}} in place of 1_B. A cell G ∌ t′ and the separated terms are treated as before. For the cell G ∋ t′ (G ⊂ C∩C′)
  |⟨T̃1_G,1_{G∖{t′}}⟩| ≤ u(G)^{1/2}(∫_G|T̃*1_{G∖{t′}}|²dμ)^{1/2} ≤ CΛ(u(G)v^{−1}(G∖{t′}))^{1/2} by (∗) with S = G.
The errors: (2.5) for T̃, with S′g = (Σē′²_{C′}1_{C′°}+Σē′_t²1_{{t}})^{1/2} (Burkholder's inequality for the filtration of the nodes, as in [A], 8.1); the probabilities are estimated for every single point, so atoms do not matter.
So N = ‖T̃‖ ≤ C_{κ,δ}Λ+(C_κδ^{1/p}+C₃ε_κ)N, and ‖T‖ ≤ N+C𝒜. ∎ (Theorem B16 is proved.)

## B7.3. Proof of Corollary B17

(a) The upper bound is Theorem B16 for the components of T_{a,b}, which lie in one class 𝒦(C₀′,C₁′,…). Lower bound: local tests are weaker than the global ones, and 𝒜 ≤ C sup_{a,b}‖T_{a,b}‖ by [A], Theorem 2 and Section 9.
(b) For p = 2 the one-tailed A₂ conditions follow from the local tests: [Sheet], Theorem `t:locA` (i) with s = n (its constants 𝒮, 𝒮′ are at most sup_{a,b} of the local tests, because T_{a,b}1_R = T_a1_R on R for large b). By [A], Section 10, Remark (1), for p = 2 𝒜 is bounded by the one-tailed conditions. Both statements hold for all pairs of measures. ∎

## B7.4. Proof of Theorem B18

*Reduction to one kernel.* As in [B3], B3.0, ‖T_{a,b}−T_{(a,b)}‖ ≤ C𝒜_P; so the local tests for T_{(a,b)} hold with the constant 𝒯_{loc}+C𝒜_P. The lower bound 𝒜_P ≤ C sup‖T_{a,b}‖ is [B], Theorem B1(ii). So it is enough to prove Theorem B9 of [B3] with 𝒯, 𝒯* replaced by the local tests: ‖T‖ ≤ C(𝒜+𝒯^ℓ+𝒯^{ℓ*}); normalize the right side to ≤ 1.
*Where [B3] uses the tests.* (α) (K3) in 3.5: h_ℓ lives on J ⊂ Q(J) ⊆ S, so Σ_{ℓ∈S}|y^S_ℓc|² ≤ ‖1_ST(1_Sb^Tc)‖². (β) Section B3.7 (at its beginning read ∫_R|T1_R|²dw ≤ σ(R)): ∫_{R_I}|T1_{R_{I″}}|²dw after (7.9), with R_I ⊂ R_{I″}; ∫_R|T1_S|²dw, R ⊆ S, in n_R; ∫_B…|T1_B|²dw in (V); ∫_S|T1_S|²dw in (U) and in the last line. In all these integrals the output is taken on the tested cube. (γ) Section 2.2: the top cubes and the pairs (I), first case. So only (γ) has to be changed. Proposition 2.1 of [B3] holds with local tests, for all f ∈ L²(σ), and the analogous statement for T*.
*Change of 2.2.* As in B7.2.1 (now p = 2, u = v = 1): let φ = Π₀f+Σ_{I good}Δ_If, ψ in the same way. The pairs with i < i′−κ or i′ < i−κ are bounded by Proposition 2.1 for φ (which contains Π₀f), the pairs with |i−i′| ≤ κ that are not close as in 2.2 (I), second case. For the close pairs Δ_If = q_C on C ∈ ch(I), q_C ∈ 𝒴, Δ′_Jg = q′_{C′} ∈ 𝒳 on C′ (Π₀f = q_{Q₀}, Π′₀g = q′_{Q₀′}); let q_C be defined for all I, good or not; Σ_C‖1_Cq_C‖_σ² ≤ ‖f‖², Σ_{C′}‖1_{C′}q′_{C′}‖_w² ≤ ‖g‖². Use the decomposition (2.4) for ⟨T(1_Cq_C),1_{C′}q′_{C′}⟩, that is with 1_Aq_C, 1_Bq′_{C′} in place of 1_A, 1_B.
– ⟨T(1_Gq_C),1_Gq′_{C′}⟩ ≤ ‖1_Gq_C‖_σ‖1_Gq′_{C′}‖_w by the local test; sum over G by the Cauchy-Schwarz inequality.
– Separated sets: |⟨T(1_Aq_C),1_Bq′_{C′}⟩| ≤ C_δs^{−N}∫_B∫_A|x₁−y₁||q_C||q′_{C′}|dσdw ≤ C_δs^{−N}(∫_{R}∫_{R}(x₁−y₁)²dσdw)^{1/2}‖1_Aq_C‖‖1_Bq′_{C′}‖ ≤ C_{κ,δ}‖1_Cq_C‖‖1_{C′}q′_{C′}‖, R a cube of side C_κs, by (A) of [B3].
– Errors: ≤ ‖T‖‖1_Aq_C‖_σ‖1_Bq′_{C′}‖_w, and with the sets Z′_i, Z_{i′}, Z″_i of 2.4, E_{ω′}Σ_C∫_{C∩Z′_i}|q_C|²dσ ≤ C_κδ‖f‖², and so on. So their mean is ≤ C_κδ^{1/2}‖T‖‖f‖‖g‖.
As in [B3], 2.2, ‖T‖ ≤ C_{κ,δ}+(2δ_κ^{1/2}+C_κδ^{1/2})‖T‖; choose κ, then δ. ∎
(Common point masses do no harm here: k(x,y) = 0 for x₁ = y₁, and sizes occur only through ∫∫(x₁−y₁)².)

## B7.5. Ledger, points to attack

| Claim | Status | Rests on |
|---|---|---|
| Theorem B16 (local tests, 1 < p < ∞, all pairs of measures) | proved | the proof of [A], Theorem 1; Section B7.2a: proof of the auditor |
| Corollary B17 (a) | proved | Theorem B16, [A], Theorem 2 |
| Corollary B17 (b) (p = 2: local tests alone) | proved | (a), [Sheet], Theorem `t:locA` (i), [A], Section 10, Remark (1) |
| Theorem B18 (one Riesz transform) | proved | the proof of [B3], Theorem B9; [B], Theorem B1(ii) |

*Points to attack.* (1) 2.1: ē_C depends only on ω although the goodness of I depends on ω′; therefore the bad I are included in Sf. (2) 2.2: the distances; U₁∩W and V₁∩W are different unions of cells, the diagonal cells are those in both. (3) 2.4: which variable is averaged in which error term: the layer around ∂C′ is cut from the σ-side (independent of f's grid 𝒟), the layer around ∂C from the w-side. (4) (K3) of [A] is local, also for T*. (5) The order κ, δ.
*Sources.* The treatment of the close pairs is the surgery of Nazarov, Treil and Volberg; for two weights without common point masses, p = 2 and local tests it is Lemma 8.5 of Lacey and Wick (arXiv:1312.6163), and Sawyer, Shen and Uriarte-Tuero (arXiv:1505.07816) remark that it extends to general kernels; for p ≠ 2 we add random signs. *Known with local tests:* the Hilbert transform (Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen, arXiv:1312.0843, Theorem 1.1, for all pairs of measures); the vector of Riesz transforms (arXiv:2612.32079, 2612.37913, all pairs of measures, unrefereed, not used); general kernels under energy conditions (Sawyer, Shen, Uriarte-Tuero). *New as far as we can tell:* Theorem B16 and Corollary B17 for n ≥ 2 and kernels other than the vector of Riesz transforms.
