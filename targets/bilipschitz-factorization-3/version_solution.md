Curated by Paata Ivanisvili

# N082: the variant "φ is a positive solution of Δφ + qφ = 0, chosen after F" (state of 29 December 2026)

Tags: [proved] = proof here or in the file that is named; [heuristic]; [open]. "B" = `constructor_B.md`, "A" = `constructor_A.md` (both in this folder). According to the commit message of 29 December 2026, 19:34 PT, B has passed a hostile audit (I have not read the report); the checks of A are running. Proposition 1 below is new here and has had no outside check.

## 0. Answer in brief

**The variant (V).** q real, ‖q‖ = sup_𝔻|q| ≤ ε_0. For every solution F of ΔF + qF = 0 in 𝔻 find a positive solution φ of the *same* equation (φ may depend on F) and a homeomorphism h of 𝔻 onto 𝔻 with F = φ·(U∘h), U harmonic, such that h is L-bi-Lipschitz with L independent of F. (The lower bounds below hold already on ½𝔻.)

| Question | Answer |
|---|---|
| Is L = 1 + O(‖q‖) possible, as in Theorem 1 of A? | **No.** For q = λq_0, λ → 0: L ≥ 1 + c‖q‖log(1/‖q‖), c = c(q_0) > 0 (B, Theorem 2) |
| Is L = L(‖q‖) < ∞, or an absolute L, possible? | **Open.** The lower bound tends to 1 as ‖q‖ → 0, so it does not exclude, say, L = 2 |
| Does the method of A give such an L? | **No.** It needs a linear theorem with a constant that is uniform in F and in small q. In (V) this theorem is false, also if φ is chosen after F (Proposition 1 below) |
| Exact obstruction | The factor ψ (P-moves) is lost. Where u = F/φ is almost constant at a level ≠ 0, nothing replaces it |
| What I expect | A positive answer with L = 1 + O(‖q‖log(1/‖q‖)) [heuristic] |

## 1. What follows from B

All items are [proved] in B, with the hypotheses given here.

1. *Lower bound* (Theorem 2). Let q = λq_0, q_0 ∈ C^∞(𝔻̄), q_0 ≢ 0 in ½𝔻. For 0 < |λ| ≤ λ_0 there is **one** F such that for **every** positive solution φ (no bounds assumed) no h with F = φ·(U∘h) is (1 + c|λ|log(1/|λ|))-bi-Lipschitz on ½𝔻; c, λ_0 depend on q_0 only. The same holds for each of the one-sided bounds, if h is (1 + c|λ|log(1/|λ|))-quasiconformal from 𝔻 onto 𝔻, h(0) = 0 (Theorem 2').
2. *φ must really depend on F.* φ given before F: no constant at all ((A1); one-sided: Theorem 1 of B). Finitely many F exclude every φ ((A2)).
3. *The map of the source is not enough.* One F defeats the maps h_φ of the source for all φ with C^{-1} ≤ φ ≤ C (Theorem 6). So h has to be constructed in another way.
4. *"Generic φ" must be meant in the sense of measure.* For generic F the φ that admit a quasiconformal h with bounded dh on the whole disc 𝔻 form a set of first category (Theorem 3).
5. *A positive proof must use that sup|q| is small.* If only sup(1−|z|²)²|q| is small, the answer to (V) with two-sided bounds for φ is negative, for all L at the same time (Theorem 4).
6. *Large potentials:* L(‖q‖) → ∞ as ‖q‖ → ∞ (Theorem 5).

There is no contradiction with Theorem 1 of A: its φ depends on F, is only Hölder continuous, and is in general not a solution. In fact, for every positive solution φ with |φ−1| ≤ C‖q‖, even one given before F, Theorem 1 of A gives F = φ·φ'·(U∘h) with |φ'−1| ≤ C'‖q‖ (put φ' := φ_A/φ). So the two versions differ exactly by the factor φ'.

## 2. The linear problem of the variant [proved]

F = φ·(U∘h) with U harmonic means u = U∘h for u := F/φ, and div(φ²∇u) = 0. So φ fixes u, and only h is free. Path: let ℓ = log φ, let g_t be the flow of V_t, u_t = u∘g_t, ℓ_t = ℓ∘g_t, φ_t = e^{(1−t)ℓ_t}. If div(φ_t²∇u_t) = 0 for 0 ≤ t ≤ 1, then u_1 is harmonic and h = g_1^{-1}. With f_t = 2∂_zu_t, differentiation in t (for smooth V_t) gives

 **4Re ∂_z(φ_t²μf_t) = 2φ_t²∇ℓ_t·∇u_t, μ = ∂_{z̄}V_t; wanted: |μ| + |Re ∂_zV_t| bounded.** (LV)

(For div(σ∇u) = 0 one has div(σ∇(V·∇u)) = 4Re ∂_z(σV_{z̄}f) − div((V·∇σ)∇u); use this with σ = φ_t² and ∂_tφ_t² = V·∇φ_t² − 2ℓ_tφ_t².) Compare with (0.1) in A: the term Δ(ψF)+QψF is missing.
*Dual form* (Q = 0, φ → 1, all real Ψ, Θ ∈ C_c^∞(𝔻), f = 2∂_zF): Theorem 2 of A implies, for every harmonic F,
 |∫eFΨ| ≤ C·sup|e|·( ∫|F||ΔΨ| + ∫|fΨ_z−Θ_zz| + ∫|ΔΘ| ).
In (V) one would need |∫(∇φ_1·∇F)Ψ| ≤ C( ∫|fΨ_z−Θ_zz| + ∫|ΔΘ| ), with φ_1 as below. The term ∫|F||ΔΨ| is exactly what is lost, and the second inequality is false, with the test functions of the proof of Proposition 1.

At φ → 1, that is q = λq_0, φ = 1+λφ_1+O(λ²), F → H harmonic, h = id+λV+O(λ²), the first order in λ is Δ(V·∇H) = −2∇φ_1·∇H with Δφ_1 = −q_0. The freedom "φ after F" is the freedom to add a harmonic function to φ_1 after H is known.

**Proposition 1 (the linear theorem fails, also for φ chosen after F).** Let q_0 ∈ C^∞(𝔻̄) be real, q_0 ≢ 0 in ½𝔻. For every K < ∞ there is **one** harmonic function H in 𝔻 such that for **every** φ_1 with Δφ_1 = −q_0, |φ_1| ≤ K in 𝔻, and every V ∈ W^{1,1}_loc(½𝔻) with Δ(V·∇H) = −2∇φ_1·∇H in ½𝔻,
 ess sup_{½𝔻} max(|V_{z̄}|, |Re V_z|) > K.

((A4) on the sheet is weaker for our purpose: there the right side is an arbitrary ρ with |ρ| ≤ |f|.)

*Proof.* We use Lemma 7 (i), (ii), (v) of B (I checked these parts, and Lemma 6 there, by hand): for every Λ ≥ ½ there are a simply connected Ω ⊂ {|ζ| < 4/3}, a harmonic 𝒰_0 in Ω, f_0 = 2∂𝒰_0, and real ψ_0, Θ_0 ∈ C_c^∞(Ω) with
 |∫f_0ψ_0 − πΛ/e| ≤ Λ/100, ∫|f_0ψ_0| ≤ C_3Λ, ∫|f_0∂ψ_0 − ∂²Θ_0| + ∫|ΔΘ_0| ≤ C_3 (C_3 absolute).
*Constants.* Write a := ∂_xφ_1+i∂_yφ_1. By interior estimates |a| ≤ K_1 and |a(z)−a(z')| ≤ K_1|z−z'| in ½𝔻, K_1 = K_1(K,q_0). Choose ϱ_0 < ½ with q_0 ≢ 0 in ϱ_0𝔻 and a real ξ ∈ C_c^∞(ϱ_0𝔻) with ∫q_0ξ = 1. Then ∫∇φ_1·∇ξ = 1, so max_{|z|≤ϱ_0}|a| ≥ a_0 := ‖∇ξ‖_1^{-1}. Let d = a_0/(8K_1) (enlarge K_1 such that d ≤ ½−ϱ_0) and r = c_*d with a small absolute c_* ≤ 1/16.
*Places.* Let p_1,…,p_n be a maximal d-separated set in ϱ_0𝔻̄. In each D(p_j,d/2) take two disjoint discs D(z_c,2r), one for ω = 0 and one for ω = π/2. In the place (j,ω) put ζ' = e^{−iω}(ζ−z_c)/r, 𝒰(ζ) = r𝒰_0(ζ'), ψ(ζ) = ψ_0(ζ'), Θ(ζ) = rΘ_0(ζ'), f = 2∂_ζ𝒰 = e^{−iω}f_0(ζ'). Then ∫fψ = r²e^{−iω}∫f_0ψ_0 and ∫|fψ_ζ−Θ_ζζ|+∫|ΔΘ| ≤ C_3r. The supports of ψ, Θ in all places lie in finitely many disjoint closed Jordan domains, so by Runge's theorem there is a harmonic H in 𝔻 with |∇H−∇𝒰| ≤ η on these supports; Λ and η are chosen below, depending on K and q_0 only.
*Test.* Let S := ess sup max(|V_{z̄}|,|Re V_z|), f_H = 2∂_zH. The equation is 4Re ∂_z(V_{z̄}f_H) = −2Re(af_H), so 2Re∫V_{z̄}f_Hψ_z = Re∫af_Hψ. Since Re∫V_{z̄}Θ_zz = ¼∫Re(V_z)ΔΘ,
 |Re∫af_Hψ| ≤ S(3C_3r + 2η∫|ψ_z|).
*Lower bound.* Given φ_1, take z_* with |z_*| ≤ ϱ_0, G := |a(z_*)| ≥ a_0, then j with |z_*−p_j| ≤ d, and ω with |Re(a(z_*)e^{−iω})| ≥ G/√2. In D(p_j,d/2) we have |a−a(z_*)| ≤ (3/16)a_0, so |Re(a(z_c)e^{−iω})| ≥ 0.51G and |a(z_c)| ≤ 1.2G; on the place |a−a(z_c)| ≤ 2rK_1 = c_*a_0/4. Hence |Re∫afψ| ≥ r²ΛG(0.51π/e − 0.012) − C_3Λr²c_*a_0/4 ≥ ½r²Λa_0, if c_* is small. This fixes r = r(K,q_0). Altogether
 ½r²Λa_0 ≤ S(3C_3r + 2η∫|ψ_z|) + ηK_1∫|ψ|.
Choose Λ with ½r²Λa_0 > 3C_3rK+1, and then η so small that 2ηK∫|ψ_z|+ηK_1∫|ψ| < 1 in all places. Then S ≤ K is impossible. ∎

So there is no bound "strain ≤ C‖q‖" that is uniform in F as ‖q‖ → 0. For ‖q‖ = λ > 0 the structure of the proof stays robust under all changes of φ only while e^{CΛ} ≤ 1/λ; this gives the factor log(1/λ) in Theorem 2 of B. For fixed λ > 0 it is **open**, already for the linear problem (LV), whether some φ gives a bound independent of F.

## 3. Where the proof in A breaks

* **Case 1 of Section 3.5 (F ≥ ¼ on T) uses a P-move**, ψF = −(Green potential of a source at the scale s(x)). For a positive solution φ, Harnack's inequality and interior estimates give |∇log φ| ≤ C/d_x and |∇log φ(z)−∇log φ(z')| ≤ C d_x^{-3/2}|z−z'|^{1/2} in D(x,d_x/2), d_x = 1−|x|. So log φ is affine on D(x,s) up to C(s/d_x)^{3/2}: it cannot oscillate at a scale s(x) ≪ d_x. The P-move is not available, and with V-moves alone no flow j can cross a place where |∇u| is tiny, because |j| ≤ C|f_u| is needed.
* **The gain in Lemma 3.1(b) is lost** [heuristic description]. In A a cell at x has the capacity |F(x)|, and small cells contribute little. For V-moves alone the capacity of a cell is |f_u(x)|·(size of the cell); it decreases with the size, so many small cells do not reduce the total strength in general. In the structure of (A1) there is no reduction at all over a long chain of scales.
* **Section 5 needs a linear theorem for all solutions,** because each step replaces G by a nearby exact solution. In (V) a good property of u = F/φ would have to be stable under such steps.

Zeros of F and the boundary of 𝔻 do not seem to give further obstructions (B, VI.4) [heuristic]. At q = 0, if f has no zeros and |log|f|| ≤ Λ in 𝔻, then V = w/f, with Δw = ρ, |ρ| ≤ |f|, w = 0 on the circle, has strain ≤ C(1+Λ)e^{2Λ} [proved, one line]. So at this level only large variations of |∇u| are dangerous.

## 4. The obstruction in terms of plateaus, and what is missing

*Structure of (A1)* [informal description]. A place of size δ, where a = ∇log φ ≠ 0, defeats all L-bi-Lipschitz h if u = F/φ has there, with positive harmonic measure seen from inside, plateaus |∇u| ≈ e^{−cM} (at levels ≠ 0) and pieces |∇u| ≈ e^{cM}, in a coherent arrangement, with M ≥ C(L)/(δ|a|). If |φ−1| ≤ C‖q‖, then |a| ≤ C‖q‖ in the interior, so M ≥ c(L)/(δ‖q‖) is needed: for a fixed L this mechanism requires extremely deep plateaus.

*Why φ after F should help* [heuristic]. If φ is replaced by φ', the plateau survives only if |∇log φ−∇log φ'| ≤ e^{−cM}. So one place excludes a set of vectors ∇log φ of measure e^{−c/(δ‖q‖)}, and there are at most Cδ^{-2} disjoint places of size δ. The sum over δ is much smaller than ‖q‖², so disjoint places cannot exclude all φ. For overlapping places there are only heuristic arguments (B, Part VI; `log_A.md`, Steps 4, 5, 8).

*Missing for a positive answer by this route* [open]:
1. a linear theorem for (LV) with a constant that depends only on the depth M of such structures (with zeros of f_u, at all scales);
2. a selection theorem: for every F there is a positive solution φ, C^{-1} ≤ φ ≤ C, for which u = F/φ has no such structure with M ≥ C/(δ‖q‖) at any place. "Few plateaus in the sense of area" is not enough: the plateaus of (A1) have tiny area but large harmonic measure;
3. stability of 1 and 2 along the path.

*Missing for a negative answer* [open]: one F whose quotients u = F/φ have such structures for all φ at the same time. No known construction does this.
