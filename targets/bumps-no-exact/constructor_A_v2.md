Curated by Paata Ivanisvili

# N019, "how one can bump general measures?": no bump is exact, and what every bump for singular measures must look like

Version 2, 29 December 2026. Version 1 (md5 a89bec3d3ec9a8067f39759af63f693c, 09:30 PT) passed a hostile audit (VALID WITH FIXES, only in the text around the theorems) and a blind reconstruction (VALID, every claim proved independently). Version 2 makes the changes F1–F8 of the audit and adds statements that one of the two checkers proved and the other one checked (Theorem 1′, Theorem 5, (a′), (b′), (d′), the remark on Lemma 1). No proof was changed.

*What is proved.* (1) No family of one-cube bump conditions is necessary and sufficient for the boundedness of all operators T_μ from L²(μ) to L²(ν); one explicit pair (μ°,ν°) defeats all of them at once. "Family" means that *all* its conditions are required. Existential families ("for some ψ") are not excluded by this; for functions of the averages see Proposition 4.
(2) If all T_μ are bounded, then ⟨μ⟩_Q⟨ν⟩_Q tends to 0 at almost every point of the singular parts of μ and of ν; so every sufficient condition, of whatever kind, must force this.
(3) Let a sufficient bump be dominated by the supremum norm on bounded densities (all Orlicz bumps are). Then on every measure μ with μ_sing ≠ 0 whose maximal function is not identically infinite, for example on every finite singular measure, it exceeds inf_QMμ, and so the averages, by an unbounded factor. If the bump is in addition invariant under translations and dilations and monotone up to constants, then it is infinite for point masses (for the cubes that contain the point in their interior); if it is moreover homogeneous and local, it is infinite for the self-similar Cantor measure in (d).

*Not claimed:* anything about a single operator other than what (1) says about the Riesz transform; an analogue of (1) for measures with densities (see `blind_reconstruction_A.md`, Section 7, and the audit, (H3)).

*Remark on constants.* A functional with β_Q ≥ c⟨σ⟩_Q becomes a bump after division by c; so Orlicz norms and the numbers ⟨σ⟩_QΛ_Q(σ) of the sheet are covered.

*Origin.* The question whether (1) holds is the item "What is missing (2)" of the sheet N019. A first version of (1), with a quantitative form of necessity and n ≥ 2, was found on 29 December by the literature search of this project (`catalog/recheck/sweep_2026_12_29_older/report.md`, 1.3).

## Setting

*Measure* means positive, locally finite Borel measure on ℝⁿ, n ≥ 1. *Cubes* are half-open with sides parallel to the axes; ℓ(Q) is the side length, c_Q the centre, |Q| = ℓ(Q)ⁿ, and ⟨σ⟩_Q = σ(Q)/|Q|. σ_sing is the singular part of σ with respect to Lebesgue measure.

*Calderón–Zygmund operator* T: bounded on L²(ℝⁿ,dx), with a kernel K(x,y), x ≠ y, such that Tf(x) = ∫K(x,y)f(y)dy for bounded f with compact support and a.e. x ∉ supp f, |K(x,y)| ≤ C_K|x−y|^{−n}, and |K(x,y)−K(x′,y)|+|K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} if |x−y| > 2|x−x′|, where ω is increasing and subadditive, ω(0) = 0, ∫_0^1ω(t)dt/t < ∞.
Fix a smooth χ: ℝ → [0,1], χ = 0 on (−∞,1], χ = 1 on [2,∞). T_{μ,δ}f(x) = ∫K(x,y)χ(|x−y|/δ)f(y)dμ(y) (the kernel is 0 for x = y). "T_μ is bounded" means: the operators T_{μ,δ} are bounded from L²(μ) to L²(ν) uniformly in δ > 0.

**𝓑** is the set of all pairs (μ,ν) of measures without common atoms such that T_μ is bounded from L²(μ) to L²(ν) for every Calderón–Zygmund operator T.

A **bump** β assigns to every cube Q and every measure σ with σ(Q) > 0 a number β_Q(σ) with ⟨σ⟩_Q ≤ β_Q(σ) ≤ ∞. Nothing else is assumed; β_Q(σ) may even depend on σ outside of Q. For bumps β, γ put
[μ,ν]_{β,γ} = sup{β_Q(μ)γ_Q(ν): Q a cube with μ(Q)ν(Q) > 0}.
The pair (β,γ) is **necessary** if (μ,ν) ∈ 𝓑 implies [μ,ν]_{β,γ} < ∞, and **sufficient** if [μ,ν]_{β,γ} < ∞ implies (μ,ν) ∈ 𝓑. (If [μ,ν]_{β,γ} < ∞, then μ and ν have no common atom, because ⟨μ⟩_Q⟨ν⟩_Q → ∞ for cubes that shrink to a common atom.)

Mσ(x) = sup{⟨σ⟩_Q: Q ∋ x} is the maximal function.

## Claims

**Theorem 1.** *For every n ≥ 1 there are finite measures μ°, ν° on ℝⁿ without common atoms such that*
*(i) the Riesz transform with the kernel (x_n−y_n)|x−y|^{−n−1} (for n = 1 the Hilbert transform, kernel 1/(x−y)) does not define a bounded operator from L²(μ°) to L²(ν°);*
*(ii) [μ°,ν°]_{β,γ} < ∞ for every necessary pair (β,γ) of bumps.*
*Consequently no pair of bumps is both necessary and sufficient. More generally, there is no family 𝓕 of pairs of bumps such that, for all pairs of measures without common atoms, (μ,ν) ∈ 𝓑 if and only if [μ,ν]_{β,γ} < ∞ for all (β,γ) ∈ 𝓕. The same holds if 𝓑 is replaced by the set 𝓑_𝒯 of the pairs for which T_μ is bounded for all T ∈ 𝒯, where 𝒯 is any set of Calderón–Zygmund operators that contains the Riesz transform in (i).*

**Theorem 2.** *Let (μ,ν) ∈ 𝓑. Then for μ_sing-almost every x and for ν_sing-almost every x, ⟨μ⟩_Q⟨ν⟩_Q → 0 as ℓ(Q) → 0, Q ∋ x.*

**Theorem 3.** *(a) Let μ be a measure with μ_sing ≠ 0 and Mμ(x) < ∞ for at least one x (for example a finite measure), and let v = 1/Mμ. Then v is a locally bounded function, v > 0 almost everywhere, ⟨μ⟩_Q·sup_Qv ≤ 1 for all cubes Q, but (μ,v dx) ∉ 𝓑.*
*(b) Let (β,γ) be a sufficient pair of bumps such that, with some constant C_γ, γ_Q(u dx) ≤ C_γ sup_Qu for all cubes Q and all locally bounded Borel functions u ≥ 0 with ∫_Qu dx > 0. Then for every μ as in (a)*
*sup{β_Q(μ)/inf_QMμ: μ(Q) > 0} = ∞, in particular sup{β_Q(μ)/⟨μ⟩_Q: μ(Q) > 0} = ∞.*
*(c) Let (β,γ) be as in (b), and let β have the following three properties of the Orlicz norms: β_Q(tσ) = tβ_Q(σ) for t > 0; β_{λQ+b}(σ^{λ,b}) = λ^{−n}β_Q(σ) for λ > 0, b ∈ ℝⁿ, where σ^{λ,b} is the image of σ under x ↦ λx+b; there is C_0 with β_Q(σ) ≤ C_0β_{Q′}(σ) if Q ⊂ Q′, ℓ(Q′) ≤ 2ℓ(Q). Then β_Q(δ_a) = ∞ for every cube Q and every interior point a of Q.*
*(d) Let β be as in (c), and let β_Q(σ) depend only on the restriction of σ to Q. Let m be the natural probability measure on C×…×C ⊂ ℝⁿ, where C ⊂ [0,1] is the Cantor set of all numbers with base-4 digits 0 and 3. Then β_Q(m) = ∞ for every cube Q ⊃ [−1,2)ⁿ.*

*Remark on the hypothesis in (b).* ‖u‖_{L^Φ(Q)} ≤ sup_Qu/Φ^{−1}(1) for every Young function Φ, so all Orlicz bumps satisfy it. The bump ⟨σ⟩_QΛ_Q(σ) of the sheet satisfies it, too: with ⟨u⟩_Q ≤ (sup_Qu)^{1/2}⟨u^{1/2}⟩_Q ≤ C_A(sup_Qu)^{1/2}‖u^{1/2}‖_{L^A(Q)} one gets ⟨u⟩_QΛ_Q(u dx) ≤ ⟨u⟩_Q²/‖u^{1/2}‖²_{L^A(Q)} ≤ C_A²sup_Qu.

*Remark (what (a) and (b) say for finite μ).* For finite μ ≠ 0 the pair (μ,dx/Mμ) is never in 𝓑, also if μ has a density (because of large cubes; audit, F3), so the statements (a), (b) as they stand are not special to singular measures. The proof of (a) shows more: the failure takes place at the singular part, on cubes that shrink to its points. The local versions are (a′), (b′) in the audit, F3.

**Additions to Theorem 3** (each proved by one of the two checkers and checked by the other; proofs in `audit_hostile_A.md`, F3, and `cross_check_additions.md`, Section 9).
*(a′) Let μ be as in (a), B an open ball with μ_sing(B) > 0, and v_B = 1_B/Mμ. Then ⟨μ⟩_Q·sup_Qv_B ≤ 1 for all cubes Q, but (μ,v_B dx) ∉ 𝓑.*
*(b′) Let (β,γ), μ, B be as in (b) and (a′), and suppose that for every ε > 0 the numbers β_Q(μ) are bounded for the cubes Q with ℓ(Q) ≥ ε that meet B. Then β_Q(μ)/inf_QMμ, and so β_Q(μ)/⟨μ⟩_Q, is unbounded on the cubes with ℓ(Q) < ε that meet B, for every ε > 0.*
*(d′) In the situation of (d), β_Q(m) = ∞ for every cube Q with m(Q) > 0.*

**Theorem 1′ (weights).** *For every n ≥ 1 there are functions w, v ≥ 0, integrable and with bounded support, such that the pair (w dx, v dx) has the two properties of Theorem 1: the Riesz transform with the kernel (x_n−y_n)|x−y|^{−n−1} is unbounded from L²(w dx) to L²(v dx), while [w dx, v dx]_{β,γ} < ∞ for every pair of bumps, defined for absolutely continuous measures, that is finite on all absolutely continuous pairs in 𝓑.* So no family of one-cube bump conditions characterizes the absolutely continuous pairs in 𝓑 either. (Proof: `blind_reconstruction_A.md`, Section 7; line-by-line check: `audit_hostile_A_supplement.md`. A second, different proof with locally bounded weights, not integrable: `audit_hostile_A.md`, (H3), with four short additions in `cross_check_additions.md`, 7.3. For A_∞ weights the A₂ condition itself is necessary and sufficient; the weights of the theorem vanish on large sets.)

**Theorem 5 (more general conditions; audit, (H1)).** *Let Φ_α(a,b), α ∈ 𝔄, be functions on (0,∞]² with values in [0,∞], nondecreasing in a and in b, with Φ_α(a,b) ≥ ab, and let (β^α,γ^α) be pairs of bumps. The condition sup_αsup_QΦ_α(β^α_Q(μ),γ^α_Q(ν)) < ∞ is not equivalent to (μ,ν) ∈ 𝓑.* So suprema and monotone functions of two bumps, the maximum of several products, and conditions such as ⟨μ⟩_Q⟨ν⟩_Qψ(⟨μ⟩_Q)ψ(⟨ν⟩_Q) for a family of ψ are excluded, too. Alternatives in each cube are not excluded: the minimum of two products can be exact (audit, (H4); with the axiom of choice and without any use).

**Remark (sharpness of Lemma 1; audit, (H2)).** If (μ,ν) ∈ 𝓑 and μ,ν ≠ 0, then P_Q(μ)P_Q(ν) is bounded over all cubes Q, where P_Q(σ) = |Q|∫(ℓ(Q)+|x−c_Q|)^{−2n}dσ(x): the condition with two Poisson averages is itself necessary for 𝓑 (a multiple of P is a bump). So on measures whose support is porous the Poisson average is the largest necessary bump, up to a constant that depends on the measure and on the pair of bumps.

**Proposition 4.** *There is a pair (μ,ν) ∈ 𝓑 such that sup_Q⟨μ⟩_Q⟨ν⟩_Qθ(max{⟨μ⟩_Q,⟨ν⟩_Q}) = ∞ for every nondecreasing θ: (0,∞) → [1,∞) with ∫_1^∞dt/(tθ(t)) < ∞.*

(So the sufficient conditions of the sheet for functions of the larger average are not necessary, even if θ may be chosen after the pair is known.)

## Ledger
Theorem 1, Theorem 2, Theorem 3(a)–(d), Proposition 4: [proved] below. Everything else in this file is comment.

## Proof of Theorem 1

For a measure σ and a cube Q let P_Q(σ) = |Q|∫(ℓ(Q)+|x−c_Q|)^{−2n}dσ(x) ∈ [0,∞]. C denotes constants that depend only on n (and on s, A in Lemma 2).

**Lemma 1.** *Let σ ≠ 0 be a measure with support F, and suppose that for some κ ∈ (0,1) every cube Q with σ(Q) > 0 contains a point a with dist(a,F) ≥ κℓ(Q). Let (β,γ) be a necessary pair of bumps. Then there is a constant C_1 < ∞ with β_Q(σ) ≤ C_1P_Q(σ) and γ_Q(σ) ≤ C_1P_Q(σ) for all cubes Q with σ(Q) > 0.*

*Proof.* If dist(a,F) ≥ κℓ(Q), a ∈ Q, and y ∈ F, then
(1) |a−y| ≥ cκ(ℓ(Q)+|y−c_Q|), c = c(n) > 0.
Indeed |a−c_Q| ≤ √nℓ(Q). If |y−c_Q| ≤ 2√nℓ(Q), then |a−y| ≥ κℓ(Q) ≥ κ(ℓ(Q)+|y−c_Q|)/(1+2√n). If |y−c_Q| > 2√nℓ(Q), then |a−y| ≥ |y−c_Q|−√nℓ(Q) ≥ |y−c_Q|/2 ≥ (ℓ(Q)+|y−c_Q|)/4.

Suppose that there is no such C_1 for β. For every j ≥ 1 there is a cube Q_j with σ(Q_j) > 0 and β_{Q_j}(σ) > j³P_{Q_j}(σ); in particular P_{Q_j}(σ) < ∞, and P_{Q_j}(σ) > 0. Let a_j ∈ Q_j with dist(a_j,F) ≥ κℓ(Q_j), and put
t_j = |Q_j|/(j²P_{Q_j}(σ)) = j^{−2}(∫(ℓ(Q_j)+|x−c_{Q_j}|)^{−2n}dσ(x))^{−1}, τ = Σ_jt_jδ_{a_j}.

*τ is locally finite.* Let R > 0, x_0 ∈ F, and let |a_j| ≤ R. Then κℓ(Q_j) ≤ |a_j−x_0| ≤ R+|x_0|, so ℓ(Q_j) ≤ L with L = (R+|x_0|)/κ, and |c_{Q_j}| ≤ R+√nL. Hence ℓ(Q_j)+|x−c_{Q_j}| ≤ |x|+R′ with R′ = R+(1+√n)L, and t_j ≤ j^{−2}/e with e = ∫(|x|+R′)^{−2n}dσ(x) ∈ (0,∞]. So τ(B(0,R)) ≤ e^{−1}Σj^{−2} < ∞.

*(σ,τ) ∈ 𝓑.* σ and τ have no common atom, since a_j ∉ F. Let K be a kernel with |K(x,y)| ≤ C_K|x−y|^{−n}. By the Cauchy–Schwarz inequality and (1), for f ∈ L²(σ) and all δ > 0,
‖T_{σ,δ}f‖²_{L²(τ)} ≤ C_K²‖f‖²_{L²(σ)}Σ_jt_j∫|a_j−y|^{−2n}dσ(y) ≤ C(κ)C_K²‖f‖²_{L²(σ)}Σ_jt_jP_{Q_j}(σ)/|Q_j| = C(κ)C_K²‖f‖²_{L²(σ)}Σ_jj^{−2}.

*Contradiction.* σ(Q_j)τ(Q_j) > 0 and γ_{Q_j}(τ) ≥ ⟨τ⟩_{Q_j} ≥ t_j/|Q_j|, so β_{Q_j}(σ)γ_{Q_j}(τ) ≥ j³P_{Q_j}(σ)t_j/|Q_j| = j for every j. So [σ,τ]_{β,γ} = ∞, although (σ,τ) ∈ 𝓑 and (β,γ) is necessary.

For γ one uses the pair (τ,σ) instead of (σ,τ). The operators T_{τ,δ}: L²(τ) → L²(σ) satisfy the same bound, because
∫|Σ_jt_jK(x,a_j)χ(|x−a_j|/δ)f(a_j)|²dσ(x) ≤ ‖f‖²_{L²(τ)}∫Σ_jt_jC_K²|x−a_j|^{−2n}dσ(x). ∎

**Lemma 2.** *Let E ⊂ ℝⁿ be compact, 0 < s < n, A ≥ 1. Let μ be a measure with μ(ℝⁿ∖E) = 0 and μ(B(x,ρ)) ≤ Aρ^s for all x ∈ ℝⁿ, ρ > 0. Let ν be a measure with ν(B(x,ρ)) ≤ Aρ^{2n−s} for all x ∈ ℝⁿ and all ρ > 0 with ρ ≥ ½dist(x,E). Then P_Q(μ)P_Q(ν) ≤ C(n,s,A) for all cubes Q.*

*Proof.* Let c = c_Q, ℓ = ℓ(Q), d = max{ℓ,dist(c,E)}. For x ∈ E we have ℓ+|x−c| ≥ d. Hence
∫(ℓ+|x−c|)^{−2n}dμ ≤ d^{−2n}μ(B(c,2d))+Σ_{j≥1}(2^jd)^{−2n}μ(B(c,2^{j+1}d)) ≤ Cd^{s−2n}, so P_Q(μ) ≤ Cℓⁿd^{s−2n}.
The balls B(c,2^jd), j ≥ −1, have radius at least ½dist(c,E). So
∫_{|x−c|≥d/2}(ℓ+|x−c|)^{−2n}dν ≤ Σ_{j≥0}(2^{j−1}d)^{−2n}ν(B(c,2^jd)) ≤ CΣ_{j≥0}(2^jd)^{−s} ≤ Cd^{−s},
∫_{|x−c|<d/2}(ℓ+|x−c|)^{−2n}dν ≤ ℓ^{−2n}ν(B(c,d/2)) ≤ Cℓ^{−2n}d^{2n−s}.
As d ≥ ℓ, the sum is at most Cℓ^{−2n}d^{2n−s}, and P_Q(ν) ≤ Cℓ^{−n}d^{2n−s}. Multiply. ∎

**The pair for n ≥ 2.** Let E = [0,1]^{n−1}×{0}, let μ° be the (n−1)-dimensional Lebesgue measure on E, let 𝒟_k be the set of the 2^{k(n−1)} dyadic subcubes I of [0,1)^{n−1} of side 2^{−k}, with centres c_I, and
ν° = Σ_{k≥1}Σ_{I∈𝒟_k}2^{−k(n+1)}δ_{(c_I,2^{−k})}.
Then μ°(ℝⁿ) = 1, ν°(ℝⁿ) = Σ_k4^{−k}. There are no common atoms.

*Lemma 2 applies with s = n−1.* μ°(B(x,ρ)) ≤ Cρ^{n−1} is clear. Let ρ ≥ ½dist(x,E), x = (x′,x_n). If (c_I,2^{−k}) ∈ B(x,ρ), I ∈ 𝒟_k, then 2^{−k} ≤ |x_n|+ρ ≤ dist(x,E)+ρ ≤ 3ρ. For such k the number of I ∈ 𝒟_k with |c_I−x′| ≤ ρ is at most (2ρ2^k+1)^{n−1} ≤ (5ρ2^k)^{n−1}. So ν°(B(x,ρ)) ≤ Σ_{k: 2^{−k}≤3ρ}(5ρ2^k)^{n−1}2^{−k(n+1)} = (5ρ)^{n−1}Σ_{k: 2^{−k}≤3ρ}4^{−k} ≤ Cρ^{n+1}, and n+1 = 2n−s.

*Porosity.* Let F = E ∪ {(c_I,2^{−k})}; this closed set contains the supports of μ° and ν°. Every cube Q contains a point a with dist(a,F) ≥ κℓ(Q), κ = κ(n) > 0. Let Q = Q′×[h,h+ℓ). If h < −ℓ/4, take a = (c_{Q′},h) ∈ Q; as F ⊂ {x_n ≥ 0}, dist(a,F) > ℓ/4. If h ≥ −ℓ/4, consider the upper half U = Q′×[h+ℓ/2,h+ℓ); its points have height at least ℓ/4, so their distance to E is at least ℓ/4. The heights 2^{−k} in [h_0,h_0+ℓ/2), h_0 = h+ℓ/2 ≥ ℓ/4, satisfy h_0 ≤ 2^{−k} < 3h_0, so there are at most two of them; each is at least ℓ/4, so the atoms at this height have mutual distances at least ℓ/4, and at most 5^{n−1} of them have c_I ∈ Q′. So U contains at most 2·5^{n−1} atoms. Let U′ be the box concentric with U with half the side lengths (ℓ/2 in the horizontal directions, ℓ/4 in the vertical one); the atoms outside of U have distance at least ℓ/8 from U′. The balls of radius κℓ around the atoms in U do not cover U′ if κ = κ(n) ≤ 1/8 is small, by volume. A point a ∈ U′ outside of these balls has dist(a,F) ≥ κℓ.

*(i).* For I ∈ 𝒟_k and z_I = (c_I,2^{−k}), and δ ≤ 2^{−k−1}, the truncation does not change the integral over E, and
R_{μ°,δ}1(z_I) = ∫_{[0,1]^{n−1}}2^{−k}(|c_I−y|²+4^{−k})^{−(n+1)/2}dy ≥ ∫_I(…)dy ≥ c2^{−k}·2^{−k(n−1)}·2^{k(n+1)} = c2^k.
So ‖R_{μ°,δ}1‖²_{L²(ν°)} ≥ cΣ_{k: 2^{−k−1}≥δ}2^{k(n−1)}2^{−k(n+1)}4^k = c·#{k ≥ 1: 2^{−k−1} ≥ δ} → ∞ as δ → 0, while ‖1‖_{L²(μ°)} = 1.

**The pair for n = 1.** Let C = ∩C_k ⊂ [0,1] be the Cantor set of the numbers with base-4 digits 0 and 3: C_k consists of 2^k closed intervals I of length 4^{−k}; from I = [a,a+4^{−k}] one keeps [a,a+4^{−k−1}] and [a+3·4^{−k−1},a+4^{−k}] and removes the gap J_I = (a+4^{−k−1},a+3·4^{−k−1}). Let μ° be the natural probability measure on C: μ°(I) = 2^{−k} for I ∈ C_k. Two intervals of C_k have distance at least 2·4^{−k} (for k ≥ 1 the smallest distance is the length 2·4^{−k} of a gap J_I with I ∈ C_{k−1}). Let z_I^± = a+(2±½)4^{−k−1} ∈ J_I. The function h(z) = ∫dμ°(t)/(z−t) is differentiable on J_I, and h′(z) = −∫(z−t)^{−2}dμ°(t) ≤ −μ°(I)/|I|² = −8^k. So h(z_I^−)−h(z_I^+) ≥ 8^k4^{−k−1} = 2^k/4, and we can choose z_I ∈ {z_I^−,z_I^+} with |h(z_I)| ≥ 2^k/8. Put
ν° = Σ_{k≥0}Σ_{I∈C_k}8^{−k}δ_{z_I}.
Then ν°(ℝ) = Σ_k4^{−k} < ∞, dist(z_I,C) ≥ 4^{−k−1}/2 = 4^{−k}/8, and there are no common atoms.

*(i).* For δ ≤ 4^{−k}/16 and I ∈ C_k the truncated Hilbert transform of μ° at z_I is h(z_I). So ‖H_{μ°,δ}1‖²_{L²(ν°)} ≥ Σ_{k: 4^{−k}/16≥δ}2^k·8^{−k}·4^k/64 = #{k ≥ 0: 4^{−k}/16 ≥ δ}/64 → ∞.

*Lemma 2 applies with E = C, s = ½.* If 4^{−k−1} ≤ ρ < 4^{−k}, k ≥ 0, an open interval of length 2ρ meets at most one interval of C_k, so μ°(B(x,ρ)) ≤ 2^{−k} ≤ 2ρ^{1/2}; for ρ ≥ 1, μ°(B(x,ρ)) ≤ 1 ≤ ρ^{1/2}. Let ρ ≥ ½dist(x,C), and let z_I ∈ B(x,ρ), I ∈ C_k. Then 4^{−k}/8 ≤ dist(z_I,C) ≤ ρ+dist(x,C) ≤ 3ρ, so 4^{−k} ≤ 24ρ and I ⊂ B(x,ρ+4^{−k}) ⊂ B(x,26ρ). So for each such k there are at most 2^kμ°(B(x,26ρ)) ≤ C2^kρ^{1/2} such I, and ν°(B(x,ρ)) ≤ Σ_{k: 4^{−k}≤24ρ}C2^kρ^{1/2}8^{−k} = Cρ^{1/2}Σ_{k: 4^{−k}≤24ρ}4^{−k} ≤ Cρ^{3/2}, and 3/2 = 2n−s.

*Porosity.* Let F = C ∪ {z_I}, a closed set that contains both supports. Let Q be an interval of length ℓ. If Q∖[0,1] contains an interval of length ℓ/4, its midpoint has distance at least ℓ/8 from F ⊂ [0,1]. Otherwise Q′ = Q∩[0,1] is an interval with ℓ/2 ≤ |Q′| ≤ 1. Let k be the least integer with 4^{−k} < |Q′|/4; then k ≥ 1 and 4^{−k} ≥ |Q′|/16. Q′ contains two adjacent intervals of the form [i4^{−k},(i+1)4^{−k}]. They are not both in C_k: if the last digit of i is 0, then that of i+1 is 1; if i ends with exactly q ≥ 1 digits 3 and i has only the digits 0 and 3, then in i+1 these digits become 0 and the digit before them becomes 1 (or i+1 = 4^k, which is impossible here). So one of the two, V, is not in C_k. Then V is contained in the closure of a gap J_I of an earlier generation, because the union of C_k and of the closures of the gaps of the generations 0,…,k−1 is [0,1] and every closed gap of these generations is a union of intervals of this form. So V contains at most one of the points z_{I′} (every gap contains exactly one) and points of C only among its two end points. Remove from V the two end intervals of length |V|/8 and the points at distance less than |V|/8 from the point z_{I′} ∈ V, if there is one. What remains has length at least |V|/2 > 0, and its points have distance at least |V|/8 ≥ ℓ/256 from F.

*Conclusion of the proof of Theorem 1.* Let (β,γ) be necessary. By porosity, Lemma 1 applies to σ = μ° and to σ = ν°: β_Q(μ°) ≤ C_1P_Q(μ°) if μ°(Q) > 0, and γ_Q(ν°) ≤ C_2P_Q(ν°) if ν°(Q) > 0. By Lemma 2, [μ°,ν°]_{β,γ} ≤ C_1C_2 sup_QP_Q(μ°)P_Q(ν°) < ∞. This is (ii). If (β,γ) were also sufficient, (μ°,ν°) would be in 𝓑, against (i). If a family 𝓕 characterized 𝓑, then each of its members would be necessary, so [μ°,ν°]_{β,γ} < ∞ for all members by (ii), and (μ°,ν°) ∈ 𝓑, against (i). (For 𝓕 = ∅ the assertion is clear.) If 𝒯 is a set of operators that contains the Riesz transform in (i), then 𝓑 ⊂ 𝓑_𝒯, so every condition that is necessary for 𝓑_𝒯 is necessary for 𝓑, and (μ°,ν°) ∉ 𝓑_𝒯. ∎

## Proof of Theorem 2

A finite family S of cubes of one dyadic lattice is *sparse* if for every Q ∈ S the cubes of S that are strictly contained in Q cover at most half of Q.

**Lemma 3** (`paper/bumps-for-measures`, Proposition 8.1; proof repeated). *Let (μ,ν) ∈ 𝓑. There is N < ∞ with Σ_{Q∈S}|Q|^{−1}∫_Qf dμ∫_Qg dν ≤ N‖f‖_{L²(μ)}‖g‖_{L²(ν)} for all sparse S and all Borel functions f, g ≥ 0.*

*Proof.* Let φ be smooth, 0 ≤ φ ≤ 1, φ = 1 on [0,1]ⁿ, φ = 0 outside [−1,2]ⁿ, and φ_Q(x) = φ((x−z)/ℓ) for Q = z+[0,ℓ)ⁿ. For sparse S let T_S have the kernel K_S(x,y) = Σ_{Q∈S}|Q|^{−1}φ_Q(x)φ_Q(y). With E_Q = Q∖∪{Q′ ∈ S: Q′ ⊊ Q}, |E_Q| ≥ |Q|/2, and the E_Q are disjoint, so with the maximal function M over closed cubes
|∫(T_SF)G dx| ≤ Σ_{Q∈S}|Q|^{−1}∫_{closure of 3Q}|F|∫_{closure of 3Q}|G| ≤ CΣ_{Q∈S}∫_{E_Q}MF·MG dx ≤ C‖F‖_2‖G‖_2.
If φ_Q(x)φ_Q(y) ≠ 0, then |x−y| ≤ 3√nℓ(Q), and for given x and given side length only C(n) cubes occur. Summing over the side lengths ≥ |x−y|/(3√n) we get |K_S(x,y)| ≤ C|x−y|^{−n}, |∇K_S(x,y)| ≤ C|x−y|^{−n−1}. So T_S is a Calderón–Zygmund operator with constants that depend only on n.
Suppose that there is no N. For each j there are a sparse S_j and f_j, g_j ≥ 0 of norm at most 1, which we may assume to be bounded with compact supports, such that the sum is larger than 4^j. T = Σ_j2^{−j}T_{S_j} is a Calderón–Zygmund operator with kernel K = Σ2^{−j}K_{S_j} ≥ 0. As (μ×ν)({x = y}) = 0, Fatou's lemma gives liminf_{δ→0}∫T_{μ,δ}f_j g_j dν ≥ 2^{−j}∬K_{S_j}(x,y)f_j(y)g_j(x)dμ(y)dν(x) ≥ 2^{−j}4^j = 2^j. So T_μ is not bounded. ∎

**Consequence.** *If (μ,ν) ∈ 𝓑, then for every sparse S all of whose cubes lie in a cube R:*
(2) Σ_{Q∈S}⟨μ⟩_Q⟨ν⟩_Qμ(Q) ≤ N²μ(R).
Indeed, with f = 1_R and the supremum over g we get ∫(Σ_{Q∈S}⟨μ⟩_Q1_Q)²dν ≤ N²μ(R), and the left side is at least Σ_{Q∈S}⟨μ⟩_Q²ν(Q) = Σ_{Q∈S}⟨μ⟩_Q⟨ν⟩_Qμ(Q).

*Proof of Theorem 2.* The set 𝓑 is symmetric (pass to the adjoint operators, whose truncations have the adjoint kernels), so it is enough to treat μ_sing. There are finitely many dyadic lattices 𝓛_1,…,𝓛_J such that every cube Q lies in a cube P of one of them with ℓ(P) ≤ 6ℓ(Q); then ⟨μ⟩_P⟨ν⟩_P ≥ 6^{−2n}⟨μ⟩_Q⟨ν⟩_Q. Suppose that the assertion fails for μ_sing. Then there are a lattice 𝓛 = 𝓛_i, a number η > 0 and a bounded Borel set Y with |Y| = 0, μ(Y) > 0, such that every x ∈ Y lies in arbitrarily small cubes P ∈ 𝓛 with ⟨μ⟩_P⟨ν⟩_P ≥ η. (The set where the upper limit is positive is the union of countably many sets of this kind up to intersections with a Lebesgue null set that carries μ_sing; these sets are Borel because there are countably many cubes in the lattices.) Let 𝒫 be the set of the P ∈ 𝓛 with ⟨μ⟩_P⟨ν⟩_P ≥ η.
We may remove from Y a μ-null set and assume that ⟨μ⟩_P → ∞ for P ∈ 𝓛, P ∋ x, ℓ(P) → 0, for every x ∈ Y: for m ≥ 1 let Y_m be the set of the x ∈ Y for which there are arbitrarily small P ∈ 𝓛 with P ∋ x, ⟨μ⟩_P ≤ m. Given ε > 0 take an open U ⊃ Y with |U| < ε and the maximal cubes P ∈ 𝓛, P ⊂ U, ℓ(P) ≤ 1, with ⟨μ⟩_P ≤ m; they are disjoint and cover Y_m, so μ(Y_m) ≤ Σm|P| ≤ mε.
Choose R ∈ 𝓛 with μ(Y∩R) > 0 and put S_0 = {R}. If S_k is defined, let S_{k+1} be the union over Q ∈ S_k of the families S(Q) of the maximal cubes P ∈ 𝒫 with P ⊊ Q and ⟨μ⟩_P ≥ 2⟨μ⟩_Q. (Here μ(Q) > 0 for all Q ∈ S_k: for Q ∈ 𝒫 this is clear.) The cubes of S(Q) are disjoint, Σ_{P∈S(Q)}|P| ≤ Σμ(P)/(2⟨μ⟩_Q) ≤ |Q|/2, and they cover Y∩Q. So by induction every S_k is a disjoint family that covers Y∩R, and every finite subfamily of ∪S_k is sparse. For given K take a finite S ⊂ S_1∪…∪S_K which for each k ≤ K contains cubes of S_k with total μ-measure at least μ(Y∩R)/2. All cubes of S_k, k ≥ 1, are in 𝒫. So by (2), K·ημ(Y∩R)/2 ≤ N²μ(R) for every K. This is a contradiction. ∎

## Proof of Theorem 3

*(a).* Let Mμ(x_0) < ∞. If a cube Q with ℓ(Q) ≥ ε meets the ball B(0,r), it lies in a cube Q* ∋ x_0 with |Q*| ≤ C(ε,r,x_0)|Q|, so
(3) sup{⟨μ⟩_Q: ℓ(Q) ≥ ε, Q∩B(0,r) ≠ ∅} ≤ C(ε,r,x_0)Mμ(x_0) < ∞.
Averages over cubes of side less than 1 that meet B(0,r) are averages of the finite measure μ|_{B(0,r+√n)}, whose maximal function is finite almost everywhere by the weak type (1,1) inequality. So Mμ < ∞ a.e. and v = 1/Mμ > 0 a.e. If |x| ≤ r and Q_r ⊃ B(0,r) is a cube with μ(Q_r) > 0, then Mμ(x) ≥ ⟨μ⟩_{Q_r} > 0, so v is bounded on B(0,r). v is a Borel function by the next remark. For x ∈ Q we have Mμ(x) ≥ ⟨μ⟩_Q, hence ⟨μ⟩_Q·sup_Qv ≤ 1.

*Remark on measurability.* Let Q ∋ x be half-open. There are half-open cubes Q_i ⊃ Q with rational corners and |Q_i| → |Q|. Then ⟨μ⟩_{Q_i} ≥ μ(Q)/|Q_i| → ⟨μ⟩_Q. So Mμ(x) = sup{⟨μ⟩_Q: Q ∋ x with rational corners and rational side}, and Mμ is a supremum of countably many Borel functions ⟨μ⟩_Q1_Q.

*(μ,v dx) ∉ 𝓑.* For x ∈ ℝⁿ, t > 0 let Q(x,t) = x+[−t/2,t/2)ⁿ and h_x(t) = ⟨μ⟩_{Q(x,t)}. For μ_sing-a.e. x we have h_x(t) → ∞ as t → 0. (In the proof of Theorem 2 we saw this for the cubes of a dyadic lattice; the cube P ∋ x of the standard lattice with t/4 < ℓ(P) ≤ t/2 satisfies P ⊂ closure of Q(x,t) ⊂ Q(x,2t), so h_x(2t) ≥ (ℓ(P)/2t)ⁿ⟨μ⟩_P ≥ 8^{−n}⟨μ⟩_P.) Fix such an x. By (3), m_j = sup{h_x(t): t ≥ 2^{−j}} < ∞, and m_j → ∞. Choose t_j ≥ 2^{−j} with h_x(t_j) ≥ m_j/2. Since m_j → ∞ and h_x is bounded on [ε,∞) for each ε > 0, t_j → 0. Moreover
(4) h_x(t) ≤ 2h_x(t_j) for all t ≥ t_j.
Let Q = Q(x,t_j), t = t_j. We claim that
(5) |{y ∈ Q: Mμ(y) > Λ⟨μ⟩_Q}| ≤ |Q|/2 with Λ = Λ(n).
Let y ∈ Q and let P ∋ y be a cube of side p. If p ≥ t, then P ⊂ Q(x,4p), so ⟨μ⟩_P ≤ 4ⁿh_x(4p) ≤ 2·4ⁿ⟨μ⟩_Q by (4). If p < t, then P ⊂ Q(x,4t), so ⟨μ⟩_P ≤ M(μ|_{Q(x,4t)})(y). By the weak type inequality the set of the y with M(μ|_{Q(x,4t)})(y) > Λ⟨μ⟩_Q has measure at most C(n)μ(Q(x,4t))/(Λ⟨μ⟩_Q) ≤ C(n)4ⁿtⁿ·2⟨μ⟩_Q/(Λ⟨μ⟩_Q) = C′(n)|Q|/Λ. So (5) holds with Λ = max{2·4ⁿ,2C′(n)}.
By (5), ⟨v dx⟩_Q ≥ ½·1/(Λ⟨μ⟩_Q), that is, ⟨μ⟩_Q⟨v dx⟩_Q ≥ 1/(2Λ) for the cubes Q = Q(x,t_j) ∋ x, which shrink to x. This holds for μ_sing-almost every x, and μ_sing ≠ 0. By Theorem 2, (μ,v dx) ∉ 𝓑. (There are no common atoms, because v dx has no atoms.)

*(b).* Suppose that β_Q(μ) ≤ B inf_QMμ for all Q with μ(Q) > 0. Let v = 1/Mμ as in (a). Then sup_Qv = 1/inf_QMμ, and β_Q(μ)γ_Q(v dx) ≤ B inf_QMμ·C_γ/inf_QMμ = BC_γ for all Q with μ(Q) > 0 (and ∫_Qv dx > 0 always). So [μ,v dx]_{β,γ} < ∞, and (μ,v dx) ∈ 𝓑 by sufficiency. This contradicts (a). The second statement follows from inf_QMμ ≥ ⟨μ⟩_Q.

*(c).* Suppose that β_Q(δ_a) < ∞ for some Q and some interior point a of Q. By the invariance with λ = 1 we may assume a = 0; let ϑ ∈ (0,½] be such that [−ϑℓ(Q),ϑℓ(Q))ⁿ ⊂ Q. As δ_0^{λ,0} = δ_0, β_{λQ}(δ_0) = λ^{−n}β_Q(δ_0) for all λ > 0. Let P be a cube with 0 ∈ P, and λ = ℓ(P)/(ϑℓ(Q)). Then P ⊂ (−ℓ(P),ℓ(P))ⁿ ⊂ λQ. Between P and λQ there are cubes P = P_0 ⊂ P_1 ⊂ … ⊂ P_i = λQ with ℓ(P_{q+1}) ≤ 2ℓ(P_q) and i ≤ 1+log_2(1/ϑ) (interpolate the corners linearly). So β_P(δ_0) ≤ C_0^iβ_{λQ}(δ_0) = C_0^iλ^{−n}β_Q(δ_0) ≤ C(ϑ,Q,β)⟨δ_0⟩_P. This holds for all P with δ_0(P) > 0. For μ = δ_0 this contradicts (b).

*(d).* For k ∈ ℤ let 𝒢_k be the set of the cubes 4^{−k}(i+[0,1]ⁿ), i = (i_1,…,i_n), where every i_q ≥ 0 is an integer whose base-4 digits are 0 or 3. Let m_∞ be the measure on ℝⁿ with m_∞(G) = 2^{−kn} for all G ∈ 𝒢_k, k ∈ ℤ, that is concentrated on ∩_{k≥1}∪𝒢_k. (It exists: 2^{jn}m^{4^j,0} is concentrated on [0,4^j]ⁿ, and its restriction to [0,4^{j−1}]ⁿ is 2^{(j−1)n}m^{4^{j−1},0}. So these measures increase to a locally finite measure.) Two different cubes of 𝒢_k have distance at least 2·4^{−k} in at least one coordinate. For G = 4^{−k}(i+[0,1]ⁿ) ∈ 𝒢_k let 3G = 4^{−k}(i+[−1,2)ⁿ). Then m_∞|_{3G} = 2^{−kn}m^{λ,b} with λ = 4^{−k}, b = 4^{−k}i.
Suppose that B = β_{[−1,2)ⁿ}(m) < ∞. By locality, homogeneity and invariance β_{3G}(m_∞) = 2^{−kn}4^{kn}B = 2^{kn}B for all G ∈ 𝒢_k, k ∈ ℤ. Let Q be a cube with m_∞(Q) > 0 and 4^{−k−1} < ℓ(Q) ≤ 4^{−k}. Q meets some G ∈ 𝒢_k, and then Q ⊂ 3G; ℓ(3G) < 12ℓ(Q) ≤ 2⁴ℓ(Q). So β_Q(m_∞) ≤ C_0⁴2^{kn}B. On the other hand Mm_∞ ≥ ⟨m_∞⟩_{3G} = 3^{−n}2^{kn} on Q. So β_Q(m_∞) ≤ 3ⁿC_0⁴B inf_QMm_∞ for all Q with m_∞(Q) > 0. The measure m_∞ is singular, and Mm_∞(x) < ∞ for x = −(1,…,1): a cube of side p that contains x and has positive measure has p ≥ 1, and it is covered by at most C(n) cubes of 𝒢_k, 4^{−k} ≤ p < 4^{1−k}, so its average is at most C2^{−kn}p^{−n} ≤ C2^{kn} ≤ C, because 4^{−k} > p/4 ≥ 1/4, so k ≤ 0. This contradicts (b). So B = ∞. If Q ⊃ [−1,2)ⁿ, the third property in (c), used finitely many times as in the proof of (c), gives β_Q(m) = ∞. ∎

## Proof of Proposition 4
Let e = (1,0,…,0), x_j = 8^je, μ = Σ_{j≥1}2^jδ_{x_j}, ν = Σ_{j≥1}2^{−j}δ_{y_j}, y_j = x_j+e/2. These measures are locally finite and have no common atoms. For a kernel K with |K(x,y)| ≤ C_K|x−y|^{−n} and δ > 0 split T_{μ,δ}f(y_i) = Σ_j2^jK_δ(y_i,x_j)f(x_j) into the term j = i and the rest. The norm in L²(ν) of the function y_i ↦ 2^iK_δ(y_i,x_i)f(x_i) is at most 2ⁿC_K(Σ_i2^{−i}4^i|f(x_i)|²)^{1/2} = 2ⁿC_K‖f‖_{L²(μ)}. For i ≠ j, |y_i−x_j| ≥ 8^{max(i,j)}/2, so the rest is a Hilbert–Schmidt operator with norm at most C_K(Σ_{i≠j}2^{−i}2^j|y_i−x_j|^{−2n})^{1/2} < ∞. So (μ,ν) ∈ 𝓑. The unit cube Q_j = x_j+[−¼,¾)ⁿ contains x_j and y_j and no other atom, so ⟨μ⟩_{Q_j} = 2^j, ⟨ν⟩_{Q_j} = 2^{−j}. If the supremum is a number B < ∞, then θ(2^j) ≤ B for all j ≥ 1, so θ ≤ B, and ∫_1^∞dt/(tθ(t)) = ∞. ∎

## What this means for the question
The source (Nazarov–Reznikov–Treil–Volberg, §5.2) asks "how one can bump general measures?" and says that the approach with Orlicz spaces works only for densities. Known (sheet and paper `bumps-for-measures`): one can bump by a function of the averages; for all measures sup_Q⟨μ⟩_Q⟨ν⟩_Qθ(max{⟨μ⟩_Q,⟨ν⟩_Q}) < ∞ is sufficient if and only if ∫_1^∞dt/(tθ(t)) < ∞, for nondecreasing θ ≥ 1; and a minimum of two numbers contains the Orlicz bumps.
New here are the limits of the method.
- *No exact bump.* No condition of this kind, and no family of such conditions (all of them required), is necessary and sufficient. (The condition with θ(max) is the conjunction of two product conditions, because θ is nondecreasing.) The product structure is essential: if the number for a cube may depend on μ and ν jointly, then sup_Q of the norms for the restrictions to Q is exact for trivial reasons; and suprema of finite sums of products are exact by Section 8 of the paper.
- *The decay at singular points cannot be avoided.* The conditions of the sheet force ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost every point of the singular parts. By Theorem 2 this is not a defect of the conditions; it is necessary for the boundedness of all T_μ. So there is no sufficient condition that admits a pair for which ⟨μ⟩_Q⟨ν⟩_Q does not tend to 0 at the singular part.
- *No dilation-invariant bump.* The Orlicz bumps are homogeneous and invariant under translations and dilations. By Theorem 3(c) a sufficient bump that is dominated by the supremum norm on bounded densities, invariant under translations and dilations and monotone up to constants is infinite for point masses; if it is moreover homogeneous and local, it is infinite for the Cantor measure m (Theorem 3(d)). Homogeneity alone is no obstacle: for ψ₀ ≥ 1 with Σ_{k∈ℤ}1/ψ₀(2^k) < ∞ the bump C_A⟨σ⟩_Q·min{ψ₀(ℓ(Q)), ⟨σ⟩_Q/‖s^{1/2}‖²_{L^A(Q)}} is homogeneous, finite for all measures and sufficient, and it contains the Orlicz bumps, but it is not invariant under dilations. The bump ⟨σ⟩_Qψ(⟨σ⟩_Q) of the sheet is invariant under translations and under the dilations σ ↦ λⁿσ^{λ,b}, which preserve the averages, but it is not homogeneous.

## Literature and credits
- *The pair for n = 1* is, with base 4 in place of 3 and another choice of the points, the pair (ω,σ̈) of M. Lacey, E. Sawyer, I. Uriarte-Tuero, arXiv:1001.4043, Sections 10.1, 10.2 (Cantor measure and atoms in its gaps; the A_2 condition with two Poisson tails holds, the Hilbert transform is unbounded); see also M. Lacey, *The two weight inequality for the Hilbert transform: a primer*, arXiv:1304.5004, Theorem 9.1(1) and Lemma 9.9. That the condition with two Poisson tails is necessary and not sufficient is due to F. Nazarov (1997; N. Nikolski, S. Treil, J. Anal. Math. 87 (2002), Theorem 2.1).
- *Lemma 1:* testing with point masses is the usual proof that the A_2 condition is necessary; used here for an arbitrary functional.
- *Theorem 2:* the necessary condition (2) is in our paper `bumps-for-measures` (Section 8); the statement for all pairs in 𝓑 and dyadic cubes, with the same proof, was recorded in `targets/bumps-for-measures/AUDIT.md`, note of 22 December 2026 (one reader).
- *Theorem 3(a):* for μ = δ_0, v = |x|ⁿ in our paper (after Proposition 7.2) and in arXiv:1304.5004, 9.4.1 (n = 1). For densities the inequality ‖Tf‖_{L²(w)} ≤ C‖f‖_{L²(Mw)} fails by C. Pérez, *Weighted norm inequalities for singular integral operators*, J. London Math. Soc. 49 (1994), 296–308 (it holds with M³ in place of M for p = 2 and fails with M²).
- *Theorem 3(c), (d):* for bumps with the packing property these are Remark 6.4 of the paper (point masses) and 3.7 of the audit of 21 December (Cantor measure). New is that sufficiency together with the bound by the supremum norm replaces the packing property.
- *Proposition 4:* for densities it is contained in Example 6.1 of the paper.
- *Necessity of bumps in the literature:* L. Slavíková, *On the necessity of bump conditions for the two-weighted maximal inequality*, Proc. Amer. Math. Soc. 145 (2017), 109–118, arXiv:1509.08958, Theorem 1.2: a pair of weights for which the two-weight maximal inequality holds, but no Banach function space, even chosen after the pair, gives a bump condition of the known sufficient type. That bump conditions are not necessary is stated in D. Cruz-Uribe, arXiv:1412.4157, Section 6. S. Treil and A. Volberg, arXiv:1408.0385, Section 1, call a sufficient condition that is also necessary "extremely interesting" and "a very hard problem".
- Searches for "no bump condition is necessary and sufficient", "characterization by a one-cube condition is impossible": no statement like Theorem 1 for arbitrary functionals, like Theorem 2, or like Theorem 3(a) for singular μ was found. Verdict: NEW AS FAR AS WE CAN TELL, with the credits above.

## Steps that an auditor should attack (version 1; all checked in `audit_hostile_A.md`)
1. Lemma 1: local finiteness of τ when ℓ(Q_j) → ∞ or → 0; cubes with P_{Q_j}(σ) small; whether (σ,τ) ∈ 𝓑 for *every* Calderón–Zygmund kernel; the convention for cubes with μ(Q)ν(Q) = 0.
2. Lemma 2 for cubes whose centre is far from E and which contain an atom of ν.
3. Porosity of C ∪ {z_I}.
4. Theorem 2: Borel measurability, the passage to one lattice, sparseness.
5. (4) and (5) in Theorem 3(a); the case of infinite μ.
6. Theorem 3(d): the measure m_∞ for negative k.
