# Curated by Paata Ivanisvili

# N213, Task P4, part b: heat smoothing on the discrete cube for all p > 2, up to logarithms

Folder `targets/heat-smoothing-8/`. Found and written Wednesday 30 December 2026, 15:36 PT. Self-contained; it contains the case p = 4 of constructor_P4.md (k = 1, q = 2, A = C/2) with other constants.
**Version 2, 30 December 2026** (integrator). Base: the audited text `constructor_P4b.md`, md5 68959c69f19d87ee4908e03cb875bb7f. Changes only at the marks [Fix 2], [Fix 3], [c]; no formula was changed.
**Status: complete proof of Theorems 1 and 2; hostile audit: proofs VALID, the claim of novelty corrected; blind reconstruction PROVED (level 1). NOT claimed: the full rate exp(−c_p d t), a new rate for any p, anything for p < 2.**

## 1. Claims
{−1,1}^n with the uniform measure, E = mean, w_S = Π_{j∈S}x_j, N w_S = |S|w_S, P_t = e^{−tN}, T_d = {f : f^(S) = 0 for |S| < d}. Functions f are real, complex, or have values in a Hilbert space.
For p > 2 let k ≥ 1 be the integer with 2^k < p ≤ 2^{k+1} (k = 1 for 2 < p ≤ 4).

> **Theorem 1.** Let n, d ≥ 1, p > 2, f ∈ T_d. For all A > 0, τ > 0
>  ‖P_{(1+A)^kτ}f‖_p ≤ exp(−d∫_0^τ(1−e^{−2As})^{1/A}ds)·‖f‖_p.

> **Theorem 2.** For f ∈ T_d: ‖P_tf‖_p ≤ exp(−d t/(4[e(2+log(1/t))]^k))·‖f‖_p for 0 < t ≤ 1, and ‖P_tf‖_p ≤ exp(−d t/(8(2e)^k))·‖f‖_p for t ≥ 1.

[Fix 2, text of the auditor] No constant depends on n or d. For 2 < p ≤ 4 the rate is that of item (ix) of the sheet (one logarithm). For 4 < p ≤ 8 there are two logarithms, as in the bound of Cortooms (rate c_p d/(1+⌊log₂d⌋)² for all p ≥ 2, and a version with log(1/t) in his formal proofs). For p > 8 there are k ≥ 3 logarithms, and the bound of Cortooms is better for small t. So no new rate is claimed for any p. New are the proof for p > 4 by repeated squaring and averaging, without hypercontractivity and without random restrictions, and the explicit constants.

[Integrator] *The bounds of Cortooms.* B. Cortooms, Hexagon preprint 2612.03357, version 2 of 17 December 2026: rate (p−1)d/(256p²(1+⌊log₂d⌋)²) for all p ≥ 2. The formal proofs that accompany it (theorem `smallTimeBound`) contain for real f, p ≥ 2 and t > 0: ‖P_tf‖_p ≤ exp(−(p−1)dt/(65536p²m²))·‖f‖_p, m = min(1+⌊log₂d⌋, 1+max(0, log₂(1/t))); we compiled this proof, see `code_integrator/formal_check_smallTimeBound.md`.

[Fix 3, changed by the integrator] *Times t ≥ 1.* The linear rate for t ≥ 1 is not new, also not with explicit constants and without a factor in front. Known are, for f ∈ T_d: (a) Mendel–Naor, proof of Lemma 5.4 (Meyer's argument), formula (105), for all p ≥ 2 and t > 0: ‖P_tf‖_p ≤ exp(−2(p−1)(e^{2t}−1)·dt/(p((p−1)e^{2t}−1)))·‖f‖_p ≤ exp(−(2/p)(1−e^{−2t})·dt)·‖f‖_p; (b) Eskenazis–Ivanisvili, *Polynomial inequalities on the Hamming cube*, Theorem 11, formula (24), for all 1 < p < ∞ and t ≥ 0. For t ≥ 1 the bound (a) is better than the statement here for every p > 2. (The auditor proposed ‖P_{t+log(π/2)}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p, from the theorem on the torus; (a) is better than this for all p ≥ 2 and t ≥ 0.)

## 2. Notation and elementary facts
f^j(x) = f(x with x_j → −x_j), D_jf = f−f^j, N^j f = ½D_jf, N = ΣN^j, Γ(f,g) = ¼Σ_jRe⟨D_jf,D_jg⟩, Γ(f) = Γ(f,f) ≥ 0, Γ_2(f) := Γ(f,Nf)−½NΓ(f), κ(ρ) := 1/(e^{2ρ}−1).
(2.1) N(FG) = F·NG+G·NF−2Γ(F,G) for real F, G; N|f|² = 2Re⟨f,Nf⟩−2Γ(f).
(2.2) Γ_2(f) = (1/16)Σ_{i≠j}|D_iD_jf|²+¼Σ_j|D_jf|². *Proof.* With Γ^j(f) = ¼|D_jf|²: for i ≠ j, Γ^j(f,N^if)−½N^iΓ^j(f) = ¼[Re⟨D_jf,N^iD_jf⟩−½N^i|D_jf|²] = ¼Γ^i(D_jf) by (2.1); for i = j, D_jN^jf = D_jf and N^jΓ^j(f) = 0. ∎

[c] (Lemma 1 gives Lemma 3.2 of the paper `heat-smoothing-one-logarithm`; the proof here is different.)
**Lemma 1 (local Bochner identity).** For a point x and ρ > 0 let μ = μ_{x,ρ} be the law of y with independent coordinates, y_j = x_j with probability π = (1+e^{−ρ})/2, y_j = −x_j with probability π′ = 1−π; so P_ρF(x) = E_μF. Put N_μf(y) = Σ_j¼(1+μ(y^j)/μ(y))D_jf(y), y^j = y with y_j → −y_j. Then for all f, g
 (a) E_μΓ(g,f) = E_μRe⟨g,N_μf⟩;  (b) E_μ|N_μf|² = E_μΓ_2(f)+κ(ρ)E_μΓ(f).
*Proof.* (a) Let N_μ^j be the j-th term. E_μRe⟨g,N_μ^jf⟩ = ¼Σ_y(μ(y)+μ(y^j))Re⟨g(y),D_jf(y)⟩ = ⅛Σ_y(μ(y)+μ(y^j))Re⟨D_jg,D_jf⟩ = ¼E_μRe⟨D_jg,D_jf⟩ (exchange y ↔ y^j).
(b) μ(y^j)/μ(y) depends only on y_j, so for i ≠ j N_μ^j commutes with D_i, and by (a), twice, E_μRe⟨N_μ^if,N_μ^jf⟩ = ¼E_μRe⟨D_if,N_μ^jD_if⟩ = (1/16)E_μ|D_jD_if|². For i = j let the points y, y^j have the masses mπ, mπ′; |D_jf|² is the same at both, so the pair gives (1/16)|D_jf|²m²(1/(mπ)+1/(mπ′)) = |D_jf|²m/(16ππ′) to E_μ|N_μ^jf|² and ¼m|D_jf|² to ¼E_μ|D_jf|². As 4ππ′ = 1−e^{−2ρ}, E_μ|N_μ^jf|² = (1+κ(ρ))·¼E_μ|D_jf|². Add up and use (2.2). ∎

## 3. Flows
**Definition.** Let a > 0 be a constant, M(τ) > 0 and G(τ) ≥ 0 smooth in τ (functions on the cube), ε(τ) ≥ 0. (M,G) is an *(a,ε)-flow* if pointwise
 (F1) M′ = −(aNM+2G),  (F2) M·M″ ≥ a²M·N²M+4aM·NG+4G²−4εM·G.

**Lemma 2 (start).** u = P_τf ≠ 0, ρ(τ) = ρ_0+cτ > 0 with c ≥ 0, M = P_ρ|u|², G = P_ρΓ(u). This is a (1+c, κ(ρ))-flow.
*Proof.* By (2.1) (|u|²)′ = −N|u|²−2Γ(u), and Γ(u)′ = −2Γ(u,Nu) = −NΓ(u)−2Γ_2(u). Put a = 1+c. M′ = P_ρ(|u|²)′−cNM = −(aNM+2G), G′ = −aNG−2P_ρΓ_2(u), M″ = −aNM′−2G′ = a²N²M+4aNG+4P_ρΓ_2(u). By Lemma 1 and Cauchy–Schwarz at every x: G² = (E_μRe⟨u,N_μu⟩)² ≤ E_μ|u|²E_μ|N_μu|² = M·(P_ρΓ_2(u)+κG). ∎

**Lemma 3 (squaring).** Let (M,G) be an (a,ε)-flow, ρ(τ) = ρ_0+cτ > 0, c ≥ 0. Then M̂ = P_ρ(M²), Ĝ = P_ρ(g), g := aΓ(M)+2MG, is an (a+c, ε̂)-flow with ε̂ = max(ε, aκ(ρ)).
*Proof.* Put w = M², â = a+c. By (2.1) 2M·NM = Nw+2Γ(M). So w′ = 2MM′ = −(aNw+2g) and M̂′ = P_ρw′−cNP_ρw = −(âNM̂+2Ĝ): (F1).
Algebra: with g_2 := a²Γ_2(M)+4aΓ(M,G)+4G²
 (3.1) 2(aNM+2G)²+2a²M·N²M+8aM·NG+8G² = a²N²w+4aNg+4g_2.
 [Terms a²: apply N to 2M·NM = Nw+2Γ(M): 2M·N²M+2(NM)²−4Γ(M,NM) = N²w+2NΓ(M), and Γ(M,NM) = Γ_2(M)+½NΓ(M). So 2(NM)²+2M·N²M = N²w+4NΓ(M)+4Γ_2(M). Terms a: 8(G·NM+M·NG) = 8N(MG)+16Γ(M,G). Terms a⁰: 16G².]
 By (F2) w″ = 2M′²+2MM″ ≥ a²N²w+4aNg+4g_2−8εMG. As P_ρ preserves order,
 M̂″ = P_ρ[w″−2cNw′+c²N²w] ≥ P_ρ[(a+c)²N²w+4(a+c)Ng+4g_2−8εMG] = â²N²M̂+4âNĜ+4P_ρg_2−8εP_ρ(MG).
 At a point x, with μ = μ_{x,ρ}, Lemma 1 for the function M gives Ĝ(x) = E_μ[M(aN_μM+2G)] and P_ρg_2(x) = E_μ(aN_μM+2G)²−a²κ(ρ)E_μΓ(M). Cauchy–Schwarz: Ĝ² ≤ M̂·(P_ρg_2+a²κ(ρ)P_ρΓ(M)). So
 M̂M̂″ ≥ â²M̂N²M̂+4âM̂NĜ+4Ĝ²−4M̂P_ρ[a²κ(ρ)Γ(M)+2εMG], and a²κ(ρ)Γ(M)+2εMG ≤ ε̂·g. ∎

[c] (Lemma 4 is Lemma 3.1 of the paper `heat-smoothing-one-logarithm` with β = q−1.)
**Lemma 4.** Let 1 < q ≤ 2, M > 0, B = M^{q−1}. Then E[(q−1)M^{q−2}(NM)²+(2−q)NM·NB−M^{2−q}(NB)²] ≥ 0.
*Proof.* q = 2 is trivial. Let s = q−1 ∈ (0,1), B = M^s, and N = ΣN^i. It is enough to show, for all i, j,
  E[sM^{s−1}N^iM·N^jM+½(1−s)(N^iM·N^jB+N^jM·N^iB)−M^{1−s}N^iB·N^jB] ≥ 0, with the other coordinates fixed.
*i = j.* Let α ≠ β be the two values of M, D = α−β, δ = α^s−β^s, z = δ/D > 0, 𝖯 = α^{s−1}+β^{s−1}, 𝖰 = α^{1−s}+β^{1−s}. The claim is s𝖯+2(1−s)z−𝖰z² ≥ 0. As v^{s−1} is convex, z = s∫_0^1(θα+(1−θ)β)^{s−1}dθ ≤ s𝖯/2. With α/β = e^{2y}, 𝖰z = 1+sinh((2s−1)y)/sinh y.
  If s ≥ ½ this is ≤ 2s, so the left side is ≥ s𝖯−(4s−2)z ≥ s𝖯(2−2s) ≥ 0. If s < ½ it is ≤ 1, so 𝖰z² ≤ z ≤ 2(1−s)z.
*i ≠ j.* Let α, β, γ, δ be the values of M at the four points in cyclic order (α, γ opposite; β, δ opposite). The term of the point α, times 4, is
  sα^{s−1}(α−β)(α−δ)+½(1−s)[(α−β)(α^s−δ^s)+(α−δ)(α^s−β^s)]−α^{1−s}(α^s−β^s)(α^s−δ^s)
  = ½(1+s)[α(β^s+δ^s)−α^s(β+δ)]+sα^{s−1}βδ+½(1−s)(βδ^s+δβ^s)−α^{1−s}β^sδ^s.
 In the sum over the four points the brackets [ ] cancel (edge by edge). Put 𝗉 = (αγ)^{(1−s)/2}, 𝗋 = (βδ)^{(1−s)/2}, λ = 𝗋/𝗉, U = (α^{1−s}+γ^{1−s})/𝗉, V = (β^{1−s}+δ^{1−s})/𝗋, η = 2s/(1−s). Then α^{s−1}+γ^{s−1} = U/𝗉, βδ = β^sδ^s𝗋², βδ^s+δβ^s = β^sδ^s𝗋V, β^sδ^s = 𝗋^η, and the same with the roles exchanged. The sum is
  𝗋^η[sU𝗋²/𝗉+(1−s)𝗋V−U𝗉]+𝗉^η[sV𝗉²/𝗋+(1−s)𝗉U−V𝗋] = 𝗉^{1+η}{U[sλ^{η+2}+(1−s)−λ^η]+V[(1−s)λ^{η+1}+sλ^{−1}−λ]}.
 Both square brackets are ≥ 0 by the weighted arithmetic–geometric mean inequality: s(η+2) = η, (1−s)(η+1)−s = 1. ∎

**Lemma 5 (last step).** Let (M,G) be an (a,ε)-flow, 1 < q ≤ 2, J = E M^q. Then J > 0, J′ ≤ 0 and R := −J′/J satisfies R′ ≤ 2εR.
*Proof.* Let ⟨F⟩ = E[M^qF]/J, h = NM/M, b = N(M^{q−1})/M^{q−1}, ν = G/M ≥ 0. ⟨h⟩ = E[M^{q−1}NM]/J = ⟨b⟩, and ⟨h⟩ ≥ 0 since E[M^{q−1}N^jM] = ¼E[(D_jM^{q−1})(D_jM)] ≥ 0.
 J′ = −qJ⟨ah+2ν⟩ ≤ 0. By (F2), and since N is symmetric,
 J″ = q(q−1)E[M^{q−2}M′²]+qE[M^{q−1}M″] ≥ qJ⟨(q−1)(ah+2ν)²+a²bh+4abν+4ν²⟩−4qεJ⟨ν⟩.
 With ℓ = (q−1)h+b the bracket is 4qν²+4aνℓ+a²hℓ = q(2ν+aℓ/q)²+(a²/q)ℓ(qh−ℓ), qh−ℓ = h−b, and ⟨2ν+aℓ/q⟩ = ⟨2ν+ah⟩. So by Cauchy–Schwarz
 J″ ≥ q²J⟨ah+2ν⟩²+a²J⟨((q−1)h+b)(h−b)⟩−4qεJ⟨ν⟩. The middle term is a² times the left side of Lemma 4, so ≥ 0. Finally 2qJ⟨ν⟩ ≤ −J′. So J″ ≥ J′²/J+2εJ′, and R′ = −J″/J+J′²/J² ≤ 2εR. ∎

## 4. Proof of Theorem 1
Let f ∈ T_d, f ≠ 0, q = p/2^k ∈ (1,2], ρ_0 > 0, ϱ(τ) = ρ_0+Aτ, a_i = (1+A)^i, ρ_i = a_{i−1}ϱ, u = P_τf, M_1 = P_{ρ_1}|u|², M_{i+1} = P_{ρ_{i+1}}(M_i²), J = E M_k^q. [c] The second functions of the flows are G_1 = P_{ρ_1}Γ(u), G_{i+1} = P_{ρ_{i+1}}(a_iΓ(M_i)+2M_iG_i).
**4.1** M_i belongs to an (a_i, κ(ϱ))-flow. i = 1: Lemma 2 with c = A. i → i+1: Lemma 3 with a = a_i, c = Aa_i, a+c = a_{i+1}; ε̂ = max(κ(ϱ), a_iκ(a_iϱ)) = κ(ϱ), because x/(e^{2xϱ}−1) decreases in x > 0 and a_i ≥ 1.
**4.2** By Lemma 5 R = −J′/J satisfies R′ ≤ 2κ(ϱ)R. As (d/dτ)log(1−e^{−2ϱ}) = 2A/(e^{2ϱ}−1) = 2Aκ(ϱ), the function R(τ)(1−e^{−2ϱ(τ)})^{−1/A} is non-increasing.
**4.3** Fix τ and put m = R(τ)(1−e^{−2ϱ(τ)})^{−1/A}. Then R ≤ m on [τ,∞), so J(σ) ≥ J(τ)e^{−m(σ−τ)} for σ ≥ τ. On the other hand E(P_ρF)^r ≤ E F^r (F ≥ 0, r ≥ 1) gives J(σ) ≤ E|P_σf|^p ≤ C_fe^{−pdσ}. So m ≥ pd, i.e. −J′(τ) ≥ pd(1−e^{−2ϱ(τ)})^{1/A}J(τ) ≥ pd(1−e^{−2Aτ})^{1/A}J(τ).
**4.4** So J(τ) ≤ exp(−pd∫_0^τ(1−e^{−2As})^{1/A}ds)·J(0) and J(0) ≤ E|f|^p. By Jensen's inequality and induction M_i ≥ |P_{ρ_1+…+ρ_i}u|^{2^i}, so J(τ) ≥ E|P_{τ+ρ_1+…+ρ_k}f|^p, ρ_1+…+ρ_k = ϱ((1+A)^k−1)/A. Let ρ_0 → 0: the total time is (1+A)^kτ. ∎

## 5. Proof of Theorem 2
Let 0 < t ≤ 1, m = 1+log(1/t) ≥ 1, A = m, τ = t/(1+m)^k. For τ/2 ≤ s ≤ τ put X = mτ ≤ 1. Then 1−e^{−2As} ≥ 1−e^{−X} ≥ X/e and log(e/X) = 1+log(1/t)+k log(1+m)−log m ≤ m+(k−1)m+log 2 (log(1+m) ≤ m, log((1+m)/m) ≤ log 2). So (1−e^{−2As})^{1/m} ≥ e^{−k−log 2} = ½e^{−k}, and the integral in Theorem 1 is ≥ (τ/2)·½e^{−k} = t/(4[e(1+m)]^k), 1+m = 2+log(1/t).
For t ≥ 1 use t = 1 (factor exp(−d/(4(2e)^k))) ⌊t⌋ ≥ t/2 times. ∎

## 6. Remarks
1. Checks of the author (code_P4, not part of the audited folder and not available here): flowcheck.py ((F2) for M_1, M_2, M_3 with analytic derivatives, Lemma 5, the four-point formula, n = 2, 3, thousands of random real and complex f), allp.py (monotonicity in 4.2, p = 2.5 … 11, optimised f), bochner.py (Lemma 1).
2. The error ε = κ(ϱ) ≈ 1/(2ϱ) is the only source of the logarithms; it comes from Lemma 1(b).
