Curated by Paata Ivanisvili

# N017, Part B13: kernels of constant sign with zeros of finite order: a complete criterion for all 1 < p < ∞ and all pairs of measures

Constructor A. Wednesday 30 December 2026. Self-contained (Doob's maximal inequality is quoted). For n = 2, and for the Corollary of Theorem B23 for all n, this part contains the results of `constructor_B12_v2.md` (p = 2) with other test functions, and it goes further: all p, zeros of any real order, different orders at θ and −θ. For n ≥ 3 Theorem B23 itself is not contained here: the zero set of its polynomial Ω_m may be curved, for example Ω_m(z) = (z₁²+z₂²−z₃²)², while (H) below allows only zero sets that are locally linear. *Second version* with the corrections of the hostile audit (I1–I3: this sentence, the sources, two small additions); the proofs are unchanged.

## B13.0. Claims

n ≥ 2, Ω: S^{n−1} → [0,∞) Borel, k(x,y) = Ω(z/|z|)|z|^{−n}, z = x−y ≠ 0, k(x,x) := 0, Tf(x) = ∫k(x,y)f(y)dσ(y). For f ≥ 0 Tf ∈ [0,∞] is defined; as k ≥ 0, boundedness of T is the same as uniform boundedness of its smooth or sharp truncations. σ, w are arbitrary locally finite positive Borel measures; common point masses are allowed. A ≍ B means c ≤ A/B ≤ C.

*Hypothesis on the zeros.* There are linear subspaces V₁, …, V_s of ℝⁿ, 0 ≠ V_i ≠ ℝⁿ, orders m_i > 0 (real), open sets U₀, …, U_s and compact sets U′_i ⊂ U_i with ⋃U′_i = S^{n−1} such that, π_i the orthogonal projection onto the orthogonal complement of V_i,
  Ω ≍ 1 on U₀, Ω(θ) ≍ |π_iθ|^{m_i} on U_i, i = 1, …, s. (H)
For n = 2 this means: Ω has finitely many zeros θ_i, Ω(θ) ≍ |θ−θ_i|^{m_i} near θ_i, and Ω ≍ 1 away from them (V_i = ℝθ_i). The zeros may be one-sided, and the orders at θ and −θ may be different. For n ≥ 3 V_i may be a line (isolated zero) or a hyperplane.

> **Theorem B24.** Let (H) hold and 1 < p < ∞. For all pairs σ, w the operator T is bounded from L^p(σ) to L^p(w) if and only if for all cubes R, all i and all points c
>   ‖T1_R‖_{L^p(w)} ≤ Cσ(R)^{1/p}, ‖T(1_R|π_i(y−c)|^{m_i(p′−1)})‖_{L^p(w)} ≤ C(∫_R|π_i(y−c)|^{m_ip′}dσ(y))^{1/p}, (0.1)
>   ‖T*1_R‖_{L^{p′}(σ)} ≤ Cw(R)^{1/p′}, ‖T*(1_R|π_i(x−c)|^{m_i(p−1)})‖_{L^{p′}(σ)} ≤ C(∫_R|π_i(x−c)|^{m_ip}dw(x))^{1/p′}. (0.2)
> The norm and the best constant are comparable, with constants that depend on n, p and the data in (H). One cube at a time is enough, also for p ≠ 2.

> **Corollary (the absolute value of one Riesz transform).** The operator with the kernel |x_i−y_i||x−y|^{−n−1} is bounded from L^p(σ) to L^p(w) if and only if it satisfies the tests on 1_R and 1_R|y_i−c|^{p′−1} (for T) and on 1_R and 1_R|x_i−c|^{p−1} (for T*).

The tests are necessary: the functions are the extremal functions of the functionals f ↦ ∫_R|π_i(y−c)|^{m_i}f dσ. *Comparison.* For R_i itself and p ≠ 2 the tests on 1_R and 1_R|y_i−c|^{p′−2}(y_i−c) do not suffice (`constructor_B10.md`, Theorem B21). So there the change of sign is the obstacle, not the zeros. *Not claimed:* kernels that change sign; zeros of infinite order.

## B13.1. The dyadic theorem

𝒟 is a system of dyadic cubes in ℝⁿ, M ≥ 0; for P ∈ 𝒟 let A_P, B_P ⊆ P be dyadic subcubes of side 2^{−M}ℓ(P), and κ_P ≥ 0. X, Y are Borel maps from ℝⁿ to a Euclidean space E, bounded on bounded sets; μ₀ ≥ 0 is a real number, and |·|⁰ := 1. Let
  T₀f(x) = Σ_Pκ_P1_{A_P}(x)∫_{B_P}|X(x)−Y(y)|^{μ₀}f(y)dσ(y), T₀*g(y) = Σ_Pκ_P1_{B_P}(y)∫_{A_P}|X(x)−Y(y)|^{μ₀}g(x)dw(x).

> **Proposition 1.** Suppose that for all Q ∈ 𝒟 and c ∈ E
>   (t1) ‖T₀1_Q‖_{L^p(w)} ≤ σ(Q)^{1/p}, (t2) ‖T₀(1_Q|Y−c|^{μ₀(p′−1)})‖_{L^p(w)} ≤ (∫_Q|Y−c|^{μ₀p′}dσ)^{1/p},
>   (t1*) ‖T₀*1_Q‖_{L^{p′}(σ)} ≤ w(Q)^{1/p′}, (t2*) ‖T₀*(1_Q|X−c|^{μ₀(p−1)})‖_{L^{p′}(σ)} ≤ (∫_Q|X−c|^{μ₀p}dw)^{1/p′}.
> Then ‖T₀‖_{L^p(σ)→L^p(w)} ≤ C, C = C(n,p,M,μ₀).

By monotone convergence only finitely many κ_P are ≠ 0, and all cubes that occur lie in one cube Q₀ (otherwise T₀ is a direct sum). We write m for μ₀. C depends on n, p, M, m only. f, g ≥ 0, f(E′) = ∫_{E′}f dσ, g(E′) = ∫_{E′}g dw, ⟨f⟩_S = f(S)/σ(S), ⟨g⟩_S = g(S)/w(S); terms with σ(B_P) = 0 or w(A_P) = 0 vanish. The dyadic maximal function is bounded on L^p(σ) and L^{p′}(w) (Doob). As usual (Rubio de Francia) we replace f, g by larger functions with comparable norms such that
  f ≥ c₁⟨f⟩_S σ-a.e. on S, g ≥ c₁⟨g⟩_S w-a.e. on S, for all S ∈ 𝒟, S ⊆ Q₀, c₁ = c₁(p). (1.1)

**1.1. Medians.** For S with w(S) > 0 let d_S ∈ E be a minimizer of d ↦ ∫_S|X−d|dw; c_S the same for Y, σ. *For every c ∈ E*
  w{x ∈ S : |X(x)−c| ≥ ¼|d_S−c|} ≥ ¼w(S). (1.2)
(Otherwise |X−c| < ¼|d_S−c| on a set of measure > ¾w(S), and there |X−d_S|−|X−c| > ½|d_S−c|; elsewhere this difference is ≥ −|d_S−c|. So ∫_S|X−d_S|dw > ∫_S|X−c|dw.) Hence for r > 0 and c ∈ E, with C = C(r) and by (1.1)
  |d_S−c|^rw(S) ≤ C∫_S|X−c|^rdw, ∫_S|X−d_S|^rdw ≤ C∫_S|X−c|^rdw, ∫_S|X−d_S|^rg dw ≤ C∫_S|X−c|^rg dw. (1.3)
(For the last one: |d_S−c|^rg(S) = |d_S−c|^rw(S)⟨g⟩_S ≤ C∫_S|X−c|^r⟨g⟩_Sdw ≤ C∫_S|X−c|^rg dw.) Moreover for every cube G and r > 0
  ∫_Gsup_{S∋x,S⊆G}|d_S−d_G|^rdw(x) ≤ C∫_G|X−d_G|^rdw (S with w(S) > 0), (1.4)
because |d_S−d_G|^{r/2} ≤ C⟨|X−d_G|^{r/2}⟩_S by (1.3), and the maximal function is bounded on L²(w). The same holds for Y, σ, c_S, f.

**1.2. Sizes.** Let d_P := d_{A_P}, c_P := c_{B_P}, and Θ_P(φ) = κ_P∫_{A_P}∫_{B_P}|X(x)−Y(y)|^mφ(x)dσ(y)dw(x), Θ_P = Θ_P(1). By (1.3) with c = Y(y), y ∈ B_P, and with c = X(x), x ∈ A_P, respectively c = d_P,
  κ_Pσ(B_P)∫_{A_P}|X−d_P|^mdw ≤ CΘ_P, κ_P|d_P−c_P|^mσ(B_P)w(A_P) ≤ CΘ_P, κ_Pσ(B_P)∫_{A_P}|X−c_P|^mφ dw ≤ CΘ_P(φ), φ ≥ 0. (1.5)

**Lemma 2 (scalar form).** *For all f₁ ∈ L^p(σ), g₁ ∈ L^{p′}(w), f₁, g₁ ≥ 0:* Σ_PΘ_P⟨f₁⟩_{B_P}⟨g₁⟩_{A_P} ≤ C‖f₁‖_{L^p(σ)}‖g₁‖_{L^{p′}(w)}.
*Proof.* Stopping cubes 𝒮_f: Q₀ ∈ 𝒮_f, and with F also the maximal F′ ⊊ F with ⟨f₁⟩_{F′} > 2⟨f₁⟩_F; π_f(S) is the smallest F ∈ 𝒮_f that contains S; ⟨f₁⟩_S ≤ 2⟨f₁⟩_{π_f(S)}, and Σ_F⟨f₁⟩_F^pσ(F) ≤ C‖f₁‖^p, because the F′ belonging to F cover at most half of σ(F). The same for g₁. Let F = π_f(B_P), G = π_g(A_P); each of them is nested with P. Note Θ_P ≤ ∫_{A_P}T₀1_{B_P}dw ≤ w(A_P)^{1/p′}σ(B_P)^{1/p}.
– *P ⊆ F, and G ⊆ F:* for fixed F the sum is ≤ 4⟨f₁⟩_F∫_FT₀1_F·sup_G⟨g₁⟩_G1_Gdw ≤ 4⟨f₁⟩_Fσ(F)^{1/p}(Σ_G⟨g₁⟩_G^{p′}w(G))^{1/p′}, G running through the cubes G(P) for these P. Every G occurs for at most M+1 cubes F: if P ⊆ G ⊆ F, then F = π_f(G); if G ⊊ P, then A_P ⊆ G ⊊ P, P is one of the M next ancestors of G, and F = π_f(P). Sum over F by Hölder's inequality.
– *P ⊆ G, and F ⊊ G:* the same with T₀*1_G.
– *F ⊊ P and G ⊊ P:* Θ_P ≤ σ(F)^{1/p}w(G)^{1/p′}, and every F, every G occurs for at most M cubes P; Hölder's inequality. ∎

**1.3. Reduction to one sum.** As |X−Y|^m ≤ C(|X−d_P|^m+|d_P−c_P|^m+|c_P−Y|^m),
  ∫T₀f g dw ≤ CΣ_Pκ_Pf(B_P)∫_{A_P}|X−d_P|^mg dw+CΣ_Pκ_P|d_P−c_P|^mf(B_P)g(A_P)+CΣ_Pκ_Pg(A_P)∫_{B_P}|Y−c_P|^mf dσ.
The second sum is ≤ CΣΘ_P⟨f⟩_{B_P}⟨g⟩_{A_P} by (1.5), so Lemma 2 applies. The third sum is of the form of the first one for T₀*. So it remains to bound the first sum. For S with w(S) > 0 put
  H(S) = ∫_S|X−d_S|^mg dw, J_S = ∫_S|X−d_S|^mdw, E_S = ∫_S|X−d_S|^{mp}dw.
Let C₀ be a large constant (Lemma 3). The P with H(A_P) ≤ C₀⟨g⟩_{A_P}J_{A_P} contribute at most CC₀ΣΘ_P⟨f⟩_{B_P}⟨g⟩_{A_P} by (1.5); use Lemma 2. Let 𝓔 be the finite set of the other cubes S = A_P: H(S) > C₀⟨g⟩_SJ_S. For S ∈ 𝓔 E_S > 0; let τ_S = H(S)/E_S.
*Stopping cubes for τ:* 𝒮_τ ⊂ 𝓔 contains the maximal cubes of 𝓔, and with G also the maximal G′ ∈ 𝓔, G′ ⊊ G, with τ_{G′} > Aτ_G (the 𝒮_τ-children of G); A ≥ 2 is a large constant. π_τ(S) is the smallest G ∈ 𝒮_τ that contains S ∈ 𝓔; so τ_S ≤ Aτ_{π_τ(S)}.

**Lemma 3 (packing).** *If C₀ and then A are large, depending on p, m, then* Σ_{G∈𝒮_τ}τ_G^{p′}E_G ≤ C∫g^{p′}dw.
*Proof.* Let F_G = H(G)E_G^{−1/p}; F_G^{p′} = τ_G^{p′}E_G. Let G′ run through the 𝒮_τ-children of G, G* = G∖⋃G′, D_{G′} = |d_{G′}−d_G|. By (1.3) H(G′) ≤ C∫_{G′}|X−d_G|^mg dw, so
  Σ_{G′}E_{G′} ≤ Σ_{G′}H(G′)/(Aτ_G) ≤ (C/A)H(G)/τ_G = (C/A)E_G. (1.6)
We have H(G) ≤ H₁+C(H₂+H₃), H₁ = ∫_{G*}|X−d_G|^mg dw, H₂ = Σ_{G′}H(G′), H₃ = Σ_{G′}D_{G′}^mg(G′). By Hölder's inequality and (1.6)
  H₁ ≤ E_G^{1/p}‖1_{G*}g‖_{L^{p′}(w)}, H₂ = ΣF_{G′}E_{G′}^{1/p} ≤ (ΣF_{G′}^{p′})^{1/p′}((C/A)E_G)^{1/p}.
In H₃ let C₃ = 2/c₁. The G′ with ⟨g⟩_{G′} ≤ C₃⟨g⟩_G contribute ≤ C₃⟨g⟩_GΣD_{G′}^mw(G′) ≤ CC₃⟨g⟩_GJ_G ≤ (CC₃/C₀)H(G), by (1.3) with S = G′, c = d_G; for C₀ large this is absorbed by the left side. The others (*jumps*) contribute ≤ (ΣD_{G′}^{mp}w(G′))^{1/p}(Σ_{jumps G′}⟨g⟩_{G′}^{p′}w(G′))^{1/p′} ≤ CE_G^{1/p}(Σ_{jumps G′}⟨g⟩_{G′}^{p′}w(G′))^{1/p′}. Divide by E_G^{1/p}, take the power p′ and sum over G:
  Σ_GF_G^{p′} ≤ C∫g^{p′}dw+CA^{−p′/p}Σ_GF_G^{p′}+CΣ_{all jumps G′}⟨g⟩_{G′}^{p′}w(G′).
Take A large. For the last sum fix x and let G′₁ ⊋ G′₂ ⊋ … be the jumps that contain x. The 𝒮_τ-parent of G′_{i+1} is contained in G′_i; by (1.1) its average of g is ≥ c₁⟨g⟩_{G′_i}, so ⟨g⟩_{G′_{i+1}} > C₃c₁⟨g⟩_{G′_i} = 2⟨g⟩_{G′_i}. Hence Σ_i⟨g⟩_{G′_i}^{p′} ≤ C(sup_{S∋x}⟨g⟩_S)^{p′}, and the last sum is ≤ C∫g^{p′}dw by the maximal theorem. ∎

**1.4. End of the proof of Proposition 1.** For G ∈ 𝒮_τ let φ_G = τ_G|X−d_G|^{m(p−1)}1_G; since m(p−1)p′ = mp, ‖φ_G‖^{p′}_{L^{p′}(w)} = τ_G^{p′}E_G. Let
  Φ = sup_{G∈𝒮_τ}φ_G, Ψ(x) = sup{τ_G|d_S−d_G|^{m(p−1)} : x ∈ S ⊆ G ∈ 𝒮_τ, S ∈ 𝒟, w(S) > 0}.
By (1.4) with r = mp and Lemma 3 ‖Φ‖^{p′}_{p′}+‖Ψ‖^{p′}_{p′} ≤ CΣ_Gτ_G^{p′}E_G ≤ C‖g‖^{p′}_{p′}. (1.7)
Let S = A_P ∈ 𝓔, G = G(P) = π_τ(S), D = |d_S−d_G|; H(S) ≤ Aτ_GE_S.
– *If at least half of E_S comes from {|X−d_S| ≤ 2D}*, then E_S ≤ 2(2D)^{m(p−1)}J_S, and H(S) ≤ Cτ_GD^{m(p−1)}J_S ≤ C⟨Ψ⟩_SJ_S. By (1.5) these P contribute at most CΣΘ_P⟨f⟩_{B_P}⟨Ψ⟩_{A_P} ≤ C‖f‖_p‖Ψ‖_{p′} (Lemma 2).
– *Otherwise* E_S ≤ 2∫_{S∩{|X−d_S|>2D}}|X−d_S|^{mp}dw, and there |X−d_G| ≥ ½|X−d_S|. So H(S) ≤ C∫_S|X−d_S|^mφ_Gdw ≤ C∫_S|X−c_P|^mφ_Gdw+C|c_P−d_P|^m∫_SΦ dw. By (1.5) and Lemma 2 the last terms contribute at most CΣΘ_P⟨f⟩_{B_P}⟨Φ⟩_{A_P} ≤ C‖f‖_p‖Φ‖_{p′}. The first ones contribute, by (1.5), at most CΣ_P⟨f⟩_{B_P}Θ_P(φ_{G(P)}), the sum over these P. (1.8)
*The sum (1.8).* Let 𝒮_f, π_f be the stopping cubes of Lemma 2 for f, F = F(P) = π_f(B_P), ⟨f⟩_{B_P} ≤ 2⟨f⟩_F. G and P are nested, F and P too.
*(α) P ⊆ F and G ⊆ F.* For fixed F the sum is ≤ 2⟨f⟩_F∫_FT₀1_F·sup_Gφ_Gdw ≤ 2⟨f⟩_Fσ(F)^{1/p}(Σ_Gτ_G^{p′}E_G)^{1/p′} by (t1), G = G(P) for these P. As in Lemma 2 every G occurs for at most M+1 cubes F. Sum over F; Hölder's inequality and Lemma 3.
*(β) P ⊆ G and F ⊊ G.* For fixed G the sum is ≤ 2∫_GT₀*φ_G·sup_F⟨f⟩_F1_Fdσ ≤ 2τ_GE_G^{1/p′}(Σ_F⟨f⟩_F^pσ(F))^{1/p} by (t2*) with c = d_G, F = F(P) for these P (B_P ⊆ F). Every F occurs for at most M+1 cubes G: if P ⊆ F ⊊ G, then G is the smallest cube of 𝒮_τ that contains F, because every cube of 𝒮_τ that contains F contains A_P; if F ⊊ P ⊆ G, then P is one of the M next ancestors of F, and G is the smallest cube of 𝒮_τ that contains P. Sum over G as before.
*(γ) F ⊊ P and G ⊊ P.* By (t2*) Θ_P(φ_G) ≤ ∫_{B_P}T₀*φ_Gdσ ≤ σ(F)^{1/p}τ_GE_G^{1/p′}; every F and every G occurs for at most M cubes P; Hölder's inequality.
These cases are all cases. ∎

## B13.2. Proof of Theorem B24

*Necessity.* If N = ‖T‖ < ∞, apply T to 1_R and to 1_R|π_i(y−c)|^{m_i(p′−1)}, whose L^p(σ)-norm is the right side of (0.1), because (p′−1)p = p′; the same for T*.
*Sufficiency.* Let (0.1), (0.2) hold with C = 1. (Dyadic cubes are half-open; they are increasing unions of closed cubes, so it does not matter which cubes R are used in the tests.) Put π₀ = 0, m₀ = 0. Let 𝒟^α, α ∈ {0,1,2}ⁿ, be the 3ⁿ shifted dyadic systems; every cube R lies in a cube S of one of them with ℓ(S) ≤ 6ℓ(R). Let x ≠ y, ρ = |x−y|_∞, and P ∈ 𝒟^α with x, y ∈ P, ρ ≤ ℓ(P) ≤ 6ρ; A, B ⊂ P the subcubes of side 2^{−M}ℓ(P) with x ∈ A, y ∈ B. For x′ ∈ A, y′ ∈ B |(x′−y′)−(x−y)| ≤ 12√n2^{−M}|x−y|. Let i be an index with (x−y)/|x−y| ∈ U′_i. If M is large, depending on n and the distances of U′_i to the complement of U_i, then (P;A,B) is *i-admissible:* (x′−y′)/|x′−y′| ∈ U_i and |x′−y′| ≥ ℓ(P)/12 for all x′ ∈ A, y′ ∈ B. For an i-admissible (P;A,B) we have by (H)
  k(x′,y′) ≍ κ_P|π_ix′−π_iy′|^{m_i}, κ_P := ℓ(P)^{−n−m_i}, x′ ∈ A, y′ ∈ B. (2.1)
Number the subcubes of P of side 2^{−M}ℓ(P) by their position. For every α, i and every pair of positions let T₀ be the operator of B13.1 with 𝒟 = 𝒟^α, A_P, B_P the subcubes in these positions, κ_P as in (2.1) if (P;A_P,B_P) is i-admissible and 0 otherwise, μ₀ = m_i, X = Y = π_i. By (2.1) k is at most C times the sum of the kernels of these finitely many operators. On the other hand the kernel of each of them is ≤ Ck, because for given x′, y′ there are at most C cubes P ∈ 𝒟^α, x′ ∈ A_P, y′ ∈ B_P, with κ_P ≠ 0 (ℓ(P) ≍ |x′−y′|). As all kernels are ≥ 0, each T₀ inherits the tests with a constant C, with c replaced by π_ic. By Proposition 1 ‖T₀‖ ≤ C, so ‖T‖ ≤ C. ∎

*Remarks.* (1) The tests are used only for dyadic cubes R of the 3ⁿ systems. For p = 2 the test functions are 1_R and 1_R|π_i(y−c)|^{m_i}. (2) (From the hostile audit, R1.) If there is a zero, the tests on 1_R follow from the others: |π_ic|^{−m_i(p′−1)}|π_i(y−c)|^{m_i(p′−1)} → 1 uniformly on R for |π_ic| → ∞. Conversely, if the tests on 1_R are kept, one point c per cube is enough in the others: a minimizer of c ↦ ∫_R|π_i(x−c)|dw(x) for T*, of c ↦ ∫_R|π_i(y−c)|dσ(y) for T, because 1.4 uses only c = d_G. (3) If the zeros come from one subspace, Ω(θ) ≍ |π₁θ|^{m₁} on the whole sphere, the output is needed only on the tested cube: `constructor_B14_v2.md`, Proposition B30.

## B13.3. Ledger

| Claim | Status |
|---|---|
| Lemma 2, Lemma 3, Proposition 1 | proved |
| Theorem B24, Corollary | proved |
| kernels that change sign, p ≠ 2 | not claimed |

*Sources.* For μ₀ = 0 Proposition 1 is the theorem on positive dyadic operators (Sawyer; Nazarov, Treil, Volberg for p = 2; Lacey, Sawyer, Uriarte-Tuero, arXiv:0911.3437). If Ω ≍ 1 and there are no common point masses, Theorem B24 is Sawyer's theorem (Trans. Amer. Math. Soc. 308 (1988), 533–545, Theorem 1); for operators of potential type see also Sawyer, Wheeden, Zhao (Potential Analysis 5 (1996)). Their condition K(x,y) ≤ CK(x′,y) for |x′−y| ≤ C′|x−y| fails as soon as Ω has a zero. If w or σ lives on a hyperplane {x_i = ξ}, the Corollary follows from Sawyer's theorem on the Poisson integral (loc. cit., Theorem 2): on each side of the hyperplane |x_i−y_i||x−y|^{−n−1} is c_nP_t(x−y), t = |y_i−ξ|, the Poisson kernel of ℝ^{n+1}_+, for one measure on an (n−1)-plane of ℝⁿ and one measure on an n-dimensional half-space. He needs only two of the four tests: indicators on the side of the hyperplane, and t^{p′−1}1_R (for T) or t^{p−1}1_R (for T*) on the other side. For two measures in the whole space we know no earlier result.
*Points to attack.* (1) (1.2): the geometric median in E. (2) Lemma 3: the absorption of H₂ and of the good part of H₃; the order c₁, C₃, C₀, A. (3) The jumps: (1.1) gives the geometric growth. (4) 1.4: in the first alternative H(S) is estimated by a scalar term, which avoids the points where φ_G vanishes. (5) (α)–(γ): each G or F is counted a bounded number of times. (6) (2.1) for all x′ ∈ A, y′ ∈ B, also where π_ix′ = π_iy′ (both sides are 0).
