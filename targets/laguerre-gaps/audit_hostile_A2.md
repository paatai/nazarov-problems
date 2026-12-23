Curated by Paata Ivanisvili

# Hostile audit A2: sparse Laguerre sums, a path bound for the cost, and two criteria (laguerre-gaps, part A2; N134)

**Object:** `constructor_A2.md`, md5 87b4bc9e371249798c66dcccaacbd4da (with `READY_A2.txt`). Tuesday 22 December 2026, PT: start 14:24, FINAL 14:45. My programs and outputs: `code_audit_A2/`. No `blind_*` file of part A2 was opened. (I am also the auditor and the recorder of part A.) [S5-A], [S5-A2]: the reports in `targets/semi-one-sided-5/`.

## 1. Verdicts

| Claim | Validity | Remark |
|---|---|---|
| Theorem 4 (sums of n Laguerre polynomials with any gaps: abs(Q(a))² ≤ n‖Q‖_a², ‖Q‖_a ≤ ‖𝒯_n(b−a)‖·‖Q‖_b ≤ L_{n−1}(a−b)‖Q‖_b; sharp for {0,…,n−1}) | **VALID** | new as far as I can tell; credit F2 |
| Corollary 5 (Conjecture X for N equal atoms at the solutions of z^N = w̄, for Poisson kernels in z^N, plus constants) | **VALID** | new, short consequence of part A |
| Proposition 6, Theorem 7 (path bound: cost ≤ (n+1)^{1/2}(1+2/ε)ⁿe^{(1+ε)𝒫−M}) | **VALID** | new as far as I can tell |
| Corollary 8, first condition (𝒫 ≤ CM+C′abs(K) for one β and one C < 1/β implies N134) | **VALID** as an implication; the condition is open, not refuted | see Section 4 |
| Corollary 8, second condition (1.2) ("single distances") | implication VALID, **hypothesis FALSE for every β ∈ (0,½], every C < 1/β and every C′** (Section 3; mine) | this criterion is empty |
| Proposition 9 (criterion with fixed polynomials) | **VALID** as an implication; the condition is open, not refuted | |
| Remarks 1–3 of Section 1; Sections 5.1, 5.4, 5.5 (formulas) | correct | |
| Section 5.2 ("this suggests … c+c′log(1+ℓ)"), 5.3 (is sup G_ii finite?), 5.5, last sentence | **refuted / answered** | F1 |

**N134 stays PARTIAL.** Nothing here settles a new case. The part on single distances has to be withdrawn as a way to N134; the path bound and its first criterion remain.

## 2. Fixes

* **F1 (major, no proof is affected).** Condition (1.2) is never satisfied. Withdraw or change: the sentence of the status paragraph "It holds, for example, if along every ray of measures the distance of one vector C_k … cannot drop at almost the maximal speed for a long time, uniformly in all data"; the second half of Corollary 8 (keep it only as an implication with a false hypothesis); the ledger line "The hypotheses of Corollary 8 …: [open]" for (1.2); Section 5.2, last two sentences; in 5.3 replace "We do not know whether sup G_ii … is finite" by "it is infinite"; in 5.5 replace "we have no proof of (1.2)" by "(1.2) is false". The remark "any improvement of the trivial slope is enough" (also in `READY_A2.txt`) is true for 𝒫 and for (1.3), not for single distances.
* **F2 (credit).** Theorem 4 has the form of the half-line inequality of R. Zhang for exponential sums with k terms, arXiv:2607.10501 (Theorem 3.1 of version 1, Theorem A.1 of version 2): the same constant (number of terms) for the value at the end point, and the same majorants L_m(−αr). It is quoted in [S5-A2], but not here.

## 3. Condition (1.2) is false

> **Proposition N.** Let 0 < β ≤ ½, 1 ≤ C < 1/β, C′ ≥ 0. There are a measurable E with |E| = β, integers k > m ≥ 1 and 0 ≤ s ≤ t such that for μ̄ = β^{−1}χ_Edm and J = {0,…,k−1}∖{k−m}
> dist_s(C_k,span C_J) > e^{C′+(C−1)(t−s)}dist_t(C_k,span C_J).

*Proof.* **0. Densities instead of sets.** dist_t depends continuously on finitely many Fourier coefficients of μ̄, and every density ρ with 0 ≤ ρ ≤ 1/β, ∫ρdm = 1 is a weak-* limit of functions β^{−1}χ_E, |E| = β. So it is enough to find such a density.

**1. A limit.** By Section 5.5 of the report, dist_t² = 1+|φ̂_t(m)|²/Σ_{j<m}|φ̂_t(j)|², φ_t = exp(2tΣ_{q≥1}μ̄̂(q)z^q). Let a > 0 and ψ be smooth on 𝕋, ∫a dm = 1, |ψ| ≤ 1, and let ρ_m be the density a(1+Re(ζ^mψ)) divided by its integral 1+O(m^{−∞}). For 1 ≤ q ≤ m its coefficients are â(q)+½(aψ)^(q−m)+O(m^{−∞}). Let H = 2Σ_{q≥1}â(q)z^q, so Re H = a−1 on 𝕋. Expanding the exponential (the terms of second order in ψ have only negligible coefficients at positions ≤ m) we get φ̂_t(j) = (e^{tH})^(j)+t(e^{tH}aψ)^(j−m)+O(m^{−∞}) for 0 ≤ j ≤ m. With Y_t = e^{tH}aψ and P_− the projection to negative frequencies, as m → ∞,

 dist_t² → V(t) := 1+t²|∫Y_tdm|²/(∫e^{2t(a−1)}dm+t²‖P_−Y_t‖²).  (3.1)

**2. The example.** Let C < Γ′ < 1/β and θ > 0 with Γ′(1+θ) ≤ 1/β−θ. Take arcs F₀ ⊂ F₁ ⊂ F (each in the interior of the next) with |F| < 1/Γ′, a smooth with a = Γ′ on F, 0 < a ≤ Γ′, ∫a = 1, and a smooth χ, 0 ≤ χ ≤ 1, χ = 1 on F₁, supp χ ⊂ F. For 0 < ε < 1 let h be the outer function with |h| = ε^{1−χ₀}, where χ₀ is smooth, 0 ≤ χ₀ ≤ 1, χ₀ = 1 on F₀ and χ₀ = 0 outside F₁. So |h| ≤ 1, |h| = ε outside F₁, and |h(0)| = ε^{1−g} with g = ∫χ₀dm > 0. Given s > 0 let ψ = θe^{s(Γ′−1)}e^{−sH}χh. On F we have |e^{sH}| = e^{s(Γ′−1)}, so |ψ| = θχ|h| ≤ θ, and the densities ρ_m are at most 1/β for large m. We have Y_{s+u} = κe^{uH}χh for u ≥ 0, κ = θΓ′e^{s(Γ′−1)}. The function e^{uH}h is analytic with the value h(0) at 0, and |(1−χ)h| ≤ ε. Hence

 |∫Y_s| ≥ κ(|h(0)|−ε), ‖P_−Y_s‖ = κ‖P_−((1−χ)h)‖ ≤ κε, |∫Y_{s+u}| ≤ κ(|h(0)|+εe^{u(Γ′−1)}).

Moreover ∫e^{2s(a−1)} ≤ e^{2s(Γ′−1)} and ∫e^{2(s+u)(a−1)} ≥ |F|e^{2(s+u)(Γ′−1)}. Choose s = 1/(θΓ′ε). Then, by (3.1), for u ≤ s

 V(s) ≥ ½(ε^{−g}−1)², V(s+u) ≤ 1+(4/|F|)(ε^{−g}e^{−u(Γ′−1)}+1)².

Let ℓ > 0, choose ε by ε^{−g} = e^{ℓ(Γ′−1)}, and u = ℓ (for large ℓ we have ℓ ≤ s). Then V(s+ℓ) ≤ 1+16/|F|, so with a constant C₀ that depends only on |F|

 log(dist_s/dist_{s+ℓ}) → ½log(V(s)/V(s+ℓ)) ≥ (Γ′−1)ℓ−C₀ (m → ∞).

As Γ′ > C, this is larger than C′+(C−1)ℓ for large ℓ. ∎

**Remarks.** (i) So the trivial bound λ(s)−λ(s+ℓ) ≤ (1/β−1)ℓ is sharp up to a bounded term (take Γ′ = 1/β−1/ℓ and |F| = β/2), and over all measures the drop in a time ℓ > 0 is unbounded. In particular sup G_ii = ∞. (The unboundedness of G_ii at a fixed mass also follows from Proposition B of `semi-one-sided-5/audit_hostile_A2.md`, one reader.)
(ii) *The same with J = {0}*, the smallest admissible J. There dist_t² = Σ_{j<k}|δ̂_t(j)|², and for ρ_k = a(1+Re(ζ^kψ)) the limit is W(t) = ∫e^{2t(1−a)}dm+t²‖P_−(e^{−tH}aψ)‖². Let a = Γ′ on an arc F and a = a₀ < 1 on I = 𝕋∖F. The operator χ_IP_−χ_I on L²(I) is injective, and 0 belongs to its spectrum; so there is a bounded X₀ on I for which P_−X₀ ≠ 0 has all but the part e^{−2Γ′ℓ} of its L² mass on F. With e^{−sH}aψ = a₀e^{s(1−a₀)}X₀ and s → ∞ one gets liminf log(dist_s/dist_{s+ℓ}) ≥ (Γ′−1)ℓ−1. (a and ψ are smoothed at the end.)
(iii) *The price is time:* in both examples s is exponentially large in ℓ, and the drop is of the order log s. So a single distance can lose a power of the mass. One such factor for each index is also the loss (1+log(1/G))ⁿ in Nazarov's Lemma 2.5, which produces the logarithm in N134. So a bound for each distance separately, uniform in all data, cannot remove the logarithm in this way.
(iv) The numerical searches of the report used at most 6 atoms, k ≤ 16 and τ ≤ 20, and for two atoms one missing index with m ≤ 64; there the effect is not visible.

*Tests.* `path_test.py`: the formula for dist_t with one missing index against least squares, 60 random cases, 2·10^{−15}. `drop_one_missing.py`: formula (3.1) against the exact power series for m = 2000, 4000, 8000 (four digits); in the example, log(dist_s/dist_{s+ℓ}) = 0.22, 1.04, 2.58, 5.83 for ℓ = 1, 2, 4, 8 and Γ′ = 1.8 (trivial bound 0.8, 1.6, 3.2, 6.4), and 1.39, 3.65, 6.85, 15.66 for Γ′ = 3.2 (2.2, 4.4, 8.8, 17.6). `drop_limit.py`: J = {0}, limit s → ∞: 0.80, 1.60 for Γ′ = 1.8, ℓ = 1, 2; 2.5, 5.0 for Γ′ = 3.5.

## 4. What is left: the first condition of Corollary 8

It is not refuted by Section 3: there K has one element and the drop is O(log M) (remark (ii)), or K has about m elements, and m is much larger than M (Proposition N). For very lacunary K I can prove it, in a strong form.

> **Proposition L (mine, one reader).** Let B ≥ 0 be smooth on 𝕋^{n+1} with mean 1, n ≥ 1, M > 0, and let μ̄_k have the density B(ζ,ζ^{k_1},…,ζ^{k_n}), normalized. Then limsup_{k_1→∞}…limsup_{k_n→∞} 𝒫(μ̄_k,{k_1,…,k_n},M) ≤ M+n·log(c₀+2M/n), c₀ = 2−log 2.

*Proof.* Let a_i(ζ) be the average of the density over the phases of ζ^{k_i},…,ζ^{k_n}, and b_i(ζ,φ) the average over the phases of ζ^{k_{i+1}},…, as a function of ζ and the phase φ of ζ^{k_i}; so a_i is the mean of b_i in φ. Let E_i(t) = ∫e^{2t(1−a_i)}dm and u_i(ζ) = 2t|∫b_i(ζ,φ)e^{−iφ}dφ/2π|. As in Step 1, for k_i → ∞ the coefficients of δ_t at positions j < k_i are those of δ_{ta_i} near 0 and −2t(δ_{ta_i}b̂_i(1))^(j−k_i) near k_i, so
 E_i(t) ≤ lim dist_t(C_{k_i},span C_{J_i})² ≤ E_i(t)+∫e^{2t(1−a_i)}u_i²dm, and E_{i+1}(t) → ∫∫e^{2t(1−b_i)}dφ/2π dm.
(Lower bound: the first part is orthogonal to the polynomials of bounded degree in the limit.) Test the variational formula log∫e^g ≥ ∫gp−∫p log p with p = 1+cos(φ−φ₀): R := ∫e^{2t(a_i−b_i)}dφ/2π ≥ e^{u_i−(1−log 2)}, and R ≥ 1. So 1+u_i² ≤ (c₀+log R)², a concave function of R ≥ 1, and Jensen's inequality gives
 lim dist_t² ≤ E_i(t)(c₀+log(E_{i+1}(t)/E_i(t)))².
E_i is nondecreasing in t, because ∫a_i = 1 (in the limit, after the normalization), and E_i ≤ E_{i+1} by Jensen's inequality. So for a path with the times t_i each index loses at most log(c₀+Δ_i), Δ_i = log(E_{i+1}(t_i)/E_i(t_i)) ≥ 0, and ΣΔ_i ≤ Σ(log E_{i+1}(t_{i+1})−log E_i(t_i)) ≤ log E_{n+1}(M) ≤ 2M. By concavity the sum of the losses is at most n·log(c₀+2M/n). ∎ (`lacunary_limit.py` tests the main inequality for one level.)

By Remark 2 of the report a loss of this form is harmless. So the inequality to aim at is

 **𝒫(μ̄,K,M) ≤ M+C₁n·log(2+M/n), n = |K|, for all probability measures μ̄ (or for μ̄ = β^{−1}χ_Edm with one β).** (4.1)

It would settle N134. It holds for one atom (part A), and by Proposition L in the lacunary limit; I have no proof and no counterexample for general K. In 61 000 evaluations (hill climbs with 2 to 6 atoms, n ≤ 5, max K ≤ 30, M ≤ 25; `path_test.py`) the largest value of (𝒫−M)/(n·log(c₀+2M/n)) was 0.30; after Section 3 one should not trust such small searches. The mechanism in Proposition L is that a large drop of one distance has to be paid by the growth of a second quantity, E, whose logarithm can grow by at most 2M in all. For general K one needs a substitute for E_i that increases in t and in i.

## 5. Line by line

| Step | What I checked | Result |
|---|---|---|
| Theorem 4(a) | orthonormalization, abs(q_i(a)) ≤ 1 for every index set (Theorem 1 of part A), complex q | correct |
| Theorem 4(b) | X = 𝒬R, signs in T = R′R^{−1}, W_{mi}+W_{im} = δ_{im}−q_i(a)q_m(a), comparison from b down to a, E_j′ = Σ_{l<j}E_l, sharpness | correct |
| Corollary 5 | positivity of μ, conjugation of w, δ_μ(z) = δ_1(wz^N), ‖u(wz^N)‖ ≤ ‖u‖, monotonicity of D | correct |
| Proposition 6 | dist ≥ 1, Re⟨Af,f⟩ = ∫abs(f)²dμ̄−‖f‖², envelope argument, formula for 𝒫, G² ⪯ ΓG | correct |
| Theorem 7 | (i)–(iii) for 𝒱_i, ρ/(1−ρ) = ε/2, the factor 2ε, Y(0), w_i(M) = ρ^i | correct |
| Corollary 8 | choice of ε, A = (1+ε)C−1 with Aβ < 1−β, B, comparison with (1.1) of [S5-A], (1.2) ⟹ 𝒫 ≤ CM+C′n | correct as implications |
| Proposition 9 | dual formula, orthogonality, S*T_t = T_tS*, y(0) = 0, Σ_{q≥1}abs(μ̄̂(q))² ≤ 1/(2β), absorption of the factor M | correct |
| Remark 2, 3 | n log(2+M/n) ≤ ηM+C(η)n; other orders and bases: ⟨φ,T_{δ̄}p_j⟩ = conj p_j(0) | correct |
| 5.4 | Γ(q−1) ≤ q, one unit of time for each passage, start from the index 0 | correct |
| 5.5 | duality for general measures, one missing index | correct |

Uses verified results only: Proposition 5 of [S5-A2], Theorem 1 and formula (5.1) of [S5-A], part A of this target.

*Tests* (`checks_A2.py`): Theorem 4(b) for 60 random (K,a,b), 40 digits: quotient 1 for {0,…,n−1}, at most 0.66 otherwise; Theorem 4(a) in exact arithmetic for 400 cases (`code_audit_A/reduction_check.py`); Corollary 5 for 300 random measures and sets, no violation; Proposition 6, Theorem 7, the formula for cost² in Proposition 9: no violation.

## 6. Accepted wording for the sheet N134 (only after the blind reconstruction)

*Item (12), new part (d):* "For every sum Q of n Laguerre polynomials (with any indices, complex coefficients) and 0 ≤ a < b, |Q(a)|² ≤ n∫_a^∞|Q|²e^{−(s−a)}ds and ∫_a^∞|Q|²e^{−(s−a)}ds ≤ L_{n−1}(a−b)²∫_b^∞|Q|²e^{−(s−b)}ds. The conjecture in (9)(b) also holds for N equal masses at the solutions of z^N = w, for every N and K." (Credit: F2.)

*New item (13):* "Let G_ii(t) = ∫|e_i|²dμ̄ for the orthonormalization e_0,…,e_n of 1, C_{k_1},…,C_{k_n} at the measure tμ̄, and let 𝒫 be the largest integral ∫_0^MG_{i(t)i(t)}(t)dt over nondecreasing step functions i(t). Then cost_{Mμ̄}(K) ≤ (n+1)^{1/2}(1+2/ε)ⁿe^{(1+ε)𝒫−M} for 0 < ε ≤ 1. So the problem has a positive answer if 𝒫 ≤ CM+C′|K| for the measures in (9)(a) with one β and one C < 1/β; the bound 𝒫 ≤ M/β is trivial. This is open. It cannot be proved for each index separately: for every Γ′ < 1/β there is c > 0 such that for every large ℓ the distance of one C_k from the span of other C_j can decrease by the factor c·e^{−(Γ′−1)ℓ} while t grows by ℓ; the trivial bound for this factor is e^{−(1/β−1)ℓ}." The last sentence needs a second reader for Proposition N.

*Not acceptable:* any mention of (1.2) as a possible way to N134; "any improvement of a trivial exponent is enough" without saying for which quantity.

## 7. Limits
*Read completely:* `constructor_A2.md`, `READY_A2.txt`, `SKETCH.md`; the outputs in `code_A2/` (the programs there were not checked); in [S5-A], [S5-A2] and `semi-one-sided-5/audit_hostile_A2.md` the parts that are used. *Mine, one reader so far:* Propositions N and L. *Novelty:* no new literature search for part A2; the searches for part A (today) are the basis of the remarks above.
