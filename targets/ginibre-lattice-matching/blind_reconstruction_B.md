Curated by Paata Ivanisvili

# Blind reconstruction B (level 1) — Claim H, target `ginibre-lattice-matching`, problem N063

Started 18:42 PT, first version (complete proof) 18:44 PT, one line-by-line check after that; **FINAL** 18:45 PT. Monday 21 December 2026. Files opened: `blind_statements_B.md` and my own report `blind_reconstruction_A.md` (md5 246d2c6442448a56e68a5adeefdb76f5; below **[A]**). Nothing else; no literature search, no numerics.

## 0. Verdict

| Claim | Verdict |
|---|---|
| **H**: G1 and the first sentence of G2 for every translation-invariant simple point process of intensity 1/π with sub-Gaussian smooth linear statistics at the scales ℓ ≥ 1; constants depend only on C_0 | **VALID** (complete proof) |

The Ginibre process enters [A] only through six steps, which are replaced below: (1.2)–(1.3) (number of points), (2.4) (linear statistics), Lemma 3.1, Lemma 3.2(a), Lemma 4.2, and the remark 𝒢∩𝔾 = ∅. (1.4) (holes) is used only for optimality, which is not part of Claim H. Sections 5–8 of [A] are deterministic or use only the invariance of the law under Λ.

**Setting.** 𝒫 is the process, X_ψ = Σ_{a∈𝒫}ψ(a), n[B] = #(𝒫∩B). Hypothesis (H): log E exp(t(X_ψ−EX_ψ)) ≤ C_0A²t² for all real t, if ψ is real, C^∞, supported in a disc of radius ℓ ≥ 1, |ψ| ≤ A, ℓ²|Δψ| ≤ A. We may assume C_0 ≥ 1. In this file C, c > 0 depend only on C_0; "absolute" constants do not depend on C_0 either.

## 1. Line-by-line list

| Place in [A] | Property of 𝒢 used | Under (H) |
|---|---|---|
| (1.1) determinantal formula, ρ_n ≤ π^{−n} | only for (1.2) and Section 2 | not needed. EX_ψ = π^{−1}∫ψdm and E Σ_a\|g(a)\| = π^{−1}∫\|g\|dm for Borel g: intensity 1/π (Campbell) |
| (1.2), (1.3) counting | independent Bernoulli variables, all r > 0 | **replaced** by (2.3) below, r ≥ 1 only |
| (1.4) holes | Bernoulli variables | dropped: only for optimality (false in general, Remark 5.1) |
| Section 2, G3 and (2.4) | determinantal structure; C², all ℓ > 0 | **replaced** by (2.1), (2.2); only ℓ ≥ 1; C² by mollification, although all functions used later are C^∞ |
| (3.1) ES_k(z) = 0 | intensity, translation invariance | same proof (Campbell; Newton) |
| Lemma 3.1 existence and equivariance of S | (2.4) with ℓ = 4R_k, 3R_k | **rewritten**: only k ≥ 1, so ℓ ≥ 6 |
| Lemma 3.2(a) tail of S_ε | (2.4) with ℓ = 2^{j+2}ε for all ε > 0 | **replaced**: only ε ≥ 1 |
| Lemma 3.2(b) singular sum near z | none (structure of S) | unchanged, deterministic |
| Section 4: 𝒢∩𝔾 = ∅ | intensity | E#(𝒫∩𝔾) = m(𝔾)/π = 0 |
| (4.1), Lemma 4.1 | none | unchanged, deterministic, absolute constants |
| Lemma 4.2 | (1.3), Lemma 3.2(a), invariance | **rewritten**: ε = ηL ≥ 1, i.e. L ≥ 1/η |
| Section 5 | Lemma 4.2, invariance under Λ | unchanged; the constants in (5.3) now depend on C_0 |
| Section 6 | none; Z locally finite, Z∩𝔾 = ∅, points without multiplicity | unchanged; κ_0 and 14 are absolute |
| Section 7 | invariance of the law 𝐏 under the shifts of Λ | unchanged; no ergodicity (Section 4 below) |
| Sections 8, 9 (first part) | (5.3) | unchanged |
| Section 9 (optimality) | (1.4) | not claimed |

## 2. Consequences of (H)

**(2.1) Tails and second moments.** Let ψ be real as in (H), Y = X_ψ−EX_ψ. Markov's inequality with t = ±s/(2C_0A) gives P{|Y| ≥ As} ≤ 2e^{−s²/(4C_0)}, s ≥ 0. As 1+t²Y²/2 ≤ (e^{tY}+e^{−tY})/2, E Y² ≤ 2t^{−2}(e^{C_0A²t²}−1) → 2C_0A² (t → 0). If ψ is complex valued, C^∞, supported in a disc of radius ℓ ≥ 1, |ψ| ≤ A, ℓ²|Δψ| ≤ A, apply this to Re ψ and Im ψ:
P{|X_ψ−EX_ψ| ≥ As} ≤ 4e^{−s²/(8C_0)} (s ≥ 0), E|X_ψ−EX_ψ|² ≤ 4C_0A².

**(2.2) C² functions.** (H) and (2.1) hold also if ψ is only C². *Proof.* Let ρ_δ be a smooth radial probability density supported in D(0,δ), ψ_δ = ψ*ρ_δ. It is C^∞, supported in a disc of radius ℓ+δ, |ψ_δ| ≤ A, |Δψ_δ| = |(Δψ)*ρ_δ| ≤ A/ℓ²; so (H) applies with A(1+δ/ℓ)² in place of A. As δ → 0, ψ_δ → ψ uniformly, and all supports are in one disc, which contains finitely many points;
so X_{ψ_δ} → X_ψ a.s., EX_{ψ_δ} → EX_ψ, and by Fatou's lemma E e^{t(X_ψ−EX_ψ)} ≤ e^{C_0A²t²}. ∎ (Not needed below: all test functions below are C^∞.)

**(2.3) Number of points.** Let r ≥ 1. For all p∈ℂ and m ≥ 8r²: P{n[D(p,r)] ≥ m} ≤ e^{−c m²}. In particular all moments of n[D(p,1)] are finite and bounded in terms of C_0.
*Proof.* Fix θ∈C_c^∞(ℂ), 1_{D(0,1)} ≤ θ ≤ 1_{D(0,2)}, and ψ(w) = θ((w−p)/r). It is supported in a disc of radius ℓ = 2r ≥ 1, |ψ| ≤ 1, ℓ²|Δψ| ≤ 4sup|Δθ|. So (H) holds with the absolute constant A_1 = max(1,4sup|Δθ|). n[D(p,r)] ≤ X_ψ and EX_ψ ≤ π^{−1}·π(2r)² = 4r² ≤ m/2. So the probability is at most
P{X_ψ−EX_ψ ≥ m/2} ≤ exp(−m²/(16C_0A_1²)). ∎

## 3. The electric field and the flow for 𝒫

χ, R_k = 2^k, S_k[ω](z) = Σ_{a∈ω}χ(a/R_k)/(z−a)−z̄ are as in [A, Section 3]; now only k ≥ 1 is used. S_k = S_k[𝒫].

(3.1) E S_k(z) = 0 for |z| ≤ R_k. (The sum is absolutely integrable: E Σχ(a/R_k)/|z−a| = π^{−1}∫χ(w/R_k)|z−w|^{−1}dm < ∞. Campbell and Newton: π^{−1}∫χ(w/R_k)/(z−w)dm(w) = (πz)^{−1}∫_{|w|<|z|}dm = z̄.) The same holds for 𝒫−v in place of 𝒫, by translation invariance.

**Lemma 3.1'.** All statements of [A, Lemma 3.1] hold for 𝒫: almost surely S = lim S_k exists off 𝒫; for k ≥ 1, S−S_k is holomorphic in the interior of D(0,R_k/4) after removal of singularities; sup_{D(0,r)}|S−S_k| → 0 for each r; S(z)+z̄ is meromorphic with simple poles exactly at the points of 𝒫, with residues 1; and for each fixed v∈ℂ, a.s. S[𝒫−v](z) = S[𝒫](z+v) off 𝒫−v.

*Proof.* Let k ≥ 1, |z| ≤ R_k/2. D_k(z) = S_{k+1}(z)−S_k(z) = X_ψ, ψ(w) = [χ(w/R_{k+1})−χ(w/R_k)]/(z−w). ψ is C^∞, because it vanishes for |w| < R_k and |z| ≤ R_k/2; it is supported in D(0,4R_k), 4R_k ≥ 8, |ψ| ≤ 2/R_k, |Δψ| ≤ C/R_k³ with absolute constants. EX_ψ = 0 by (3.1). By (2.1), E|D_k(z)|² ≤ C/R_k². D_k is holomorphic in |z| < R_k (a finite sum over points with |a| ≥ R_k), so
sup_{D(0,R_k/4)}|D_k|² ≤ (16/πR_k²)∫_{D(0,R_k/2)}|D_k|²dm, hence E sup_{D(0,R_k/4)}|D_k| ≤ C/R_k. The sum over k ≥ 1 is finite, so a.s. ΣD_k converges uniformly on each D(0,R_j/4) (from k = j on). In |z| < R_k/4 the poles of S_k+z̄ are the points of 𝒫 (there χ(a/R_k) = 1), they are simple with residue 1 because 𝒫 has no multiple points.
Let v, z be fixed; a.s. z∉𝒫−v (intensity). For k ≥ 1 with R_k ≥ 4(|z|+|v|), S_k[𝒫−v](z)−S_k[𝒫](z+v) = X_ψ+v̄, ψ(w) = [χ((w−v)/R_k)−χ(w/R_k)]/(z+v−w). The bracket vanishes unless ¾R_k ≤ |w| ≤ 2¼R_k, and there |z+v−w| ≥ ½R_k; so ψ is C^∞, supported in D(0,3R_k), |ψ| ≤ C|v|/R_k², |Δψ| ≤ C|v|/R_k⁴. The left side has mean 0 by (3.1), so its second moment is
≤ C|v|²/R_k⁴ by (2.1). This is summable, so the left side tends to 0 a.s. Use this for z in a countable dense set and continuity. ∎

With ρ, ρ_ε, S_ε = S*ρ_ε, k_ε(ζ) = ε^{−1}k_1(ζ/ε) as in [A, Section 3]:

**Lemma 3.2'.** (a) P{|S_ε(z)| ≥ s} ≤ Ce^{−cε²s²} for all z∈ℂ, s ≥ 0 and **ε ≥ 1**. (b) |S(z)−S_ε(z)| ≤ Σ_{a∈𝒫,|a−z|<ε}|z−a|^{−1}, z∉𝒫, ε > 0.

*Proof.* (b) is [A, Lemma 3.2(b)]; its proof uses only the structure of S given by Lemma 3.1'. (a) By Lemma 3.1' with v = z and translation invariance S_ε(z) has the law of S_ε(0). Let εs ≥ 1 (otherwise enlarge C). Let j_0 ≥ 0 be the integer with ε ≤ R_{j_0} < 2ε, ψ_0(w) = χ(w/R_{j_0})k_ε(−w), ψ_j(w) = [χ(w/R_{j_0+j})−χ(w/R_{j_0+j−1})]k_ε(−w), j ≥ 1.
Since sup_{D(0,ε)}|S−S_k| → 0 and z̄*ρ_ε(0) = 0, S_ε(0) = lim_k(S_k*ρ_ε)(0) = lim_kΣ_aχ(a/R_k)k_ε(−a) = Σ_{j≥0}X_{ψ_j} a.s. The ψ_j are C^∞ (k_1 is smooth), EX_{ψ_j} = π^{−1}∫ψ_j = 0 because k_ε(e^{iα}w) = e^{−iα}k_ε(w), and ψ_j is supported in the disc D(0,ℓ_j), ℓ_j = 2^{j+2}ε ≥ 4 — this is where ε ≥ 1 is used —
with |ψ_j| ≤ A_j, ℓ_j²|Δψ_j| ≤ A_j, A_j = C_1/(2^jε), C_1 absolute. By (2.1), P{|X_{ψ_j}| ≥ ¼2^{−j/2}s} ≤ 4exp(−(¼2^{−j/2}s/A_j)²/(8C_0)) = 4exp(−c2^jε²s²). As ¼Σ_{j≥0}2^{−j/2} < 1, P{|S_ε(0)| ≥ s} ≤ Σ_{j≥0}4exp(−c2^jε²s²) ≤ Ce^{−cε²s²}, because εs ≥ 1. ∎

*The flow.* E#(𝒫∩𝔾) = m(𝔾)/π = 0, so a.s. 𝒫∩𝔾 = ∅. Define f, w as in [A, Section 4]. (4.1) (residue theorem) and Lemma 4.1 of [A] are statements about one configuration for which S has the structure of Lemma 3.1'; the constant in Lemma 4.1 is absolute. The equivariance f_{𝒫−v}(λ→μ) = f_𝒫(λ+v→μ+v), v∈Λ, holds a.s. by Lemma 3.1'.

**Lemma 4.2'.** For κ∈(0,1] there are C_κ, c_κ > 0, depending only on κ and C_0, with P{Σ_{μ∈Λ,|μ−λ|≤L}w(μ) > κL³} ≤ C_κe^{−c_κL⁴} for all λ∈Λ, L ≥ 1.

*Proof.* By equivariance and translation invariance λ = 0. Let η∈(0,1], L ≥ max(10,1/η), ε = ηL, so ε ≥ 1. Let E_1 = {n[D(0,3L)] ≤ 72L²}, E_2 = {∫_{D(0,2L)}|S_ε|dm ≤ ηL³}. By (2.3) with r = 3L, m = 72L² = 8r²: P(E_1^c) ≤ e^{−cL⁴}. Let c_1, C be the constants in Lemma 3.2'(a), c_2 = c_1/2. Integration of the tail gives
E exp(c_2ε²|S_ε(z)|²) ≤ 1+C for all z. (S_ε(z) is continuous in z and measurable in ω, so jointly measurable.) Let 𝒜 = (4πL²)^{−1}∫_{D(0,2L)}|S_ε|dm. By Jensen's inequality and Fubini E exp(c_2ε²𝒜²) ≤ 1+C, so P(E_2^c) = P{𝒜 > ηL/4π} ≤ (1+C)exp(−c_2η⁴L⁴/16π²).
On E_1∩E_2, by Lemma 3.2'(b) (if |z| ≤ 2L and |a−z| < ε ≤ L, then a∈D(0,3L)): ∫_{D(0,2L)}|S|dm ≤ ηL³+n[D(0,3L)]·2πε ≤ ηL³+72L²·2πηL ≤ 454ηL³. The discs D(μ,10), |μ| ≤ L, lie in D(0,2L) and have bounded multiplicity; so by [A, Lemma 4.1] Σ_{|μ|≤L}w(μ) ≤ C_4(L²+ηL³) with an **absolute** C_4.
Choose η = min(1,κ/(2C_4)). For L ≥ L(κ) := max(10,1/η,2C_4/κ) the sum is ≤ κL³ on E_1∩E_2. For L < L(κ) enlarge C_κ. ∎

## 4. End of the proof

*Section 5 of [A].* κ_0 is fixed in [A, (6.6)] by geometry only, so it is absolute. With Lemma 4.2' for κ = κ_0 the proof of [A, (5.3)] gives P{ℛ(λ) > t} ≤ Ce^{−ct⁴}, t ≥ 0, with C, c depending only on C_0. So a.s. ℛ < ∞, and ℛ is an equivariant function of 𝒫.

*Section 6 of [A]* is deterministic: for each locally finite set Z without points on 𝔾 for which (4.1) holds and ℛ < ∞ there is a bijection b: Λ → Z with |b(λ)−λ| ≤ 14ℛ(λ). Almost every realization of 𝒫 satisfies this (𝒫 is simple, so it is a set).

*Section 7 of [A]* uses: the space 𝖷 of locally finite sets is standard Borel; S, f, ℛ are Borel functions on an invariant Borel set 𝖷_0 of full measure (limits of Borel functions, countably many conditions; full measure by Lemmas 3.1', 4.2' and (5.3)); and 𝐏∘θ_v^{−1} = 𝐏 for v∈Λ. The measurable selection η⁰, the averages ϖ_n over the boxes Λ_n and the weak-* limit along a subsequence use nothing else.
**Ergodicity is not used:** the invariance of the limit ϖ comes from |Λ_nΔ(Λ_n+v)|/|Λ_n| → 0 and not from an ergodic theorem; the limit may depend on the subsequence, which is irrelevant; the first marginal of every ϖ_n, hence of ϖ, is 𝐏, because 𝐏 is invariant; and the tail bound is preserved because |η_λ| ≤ 14ℛ_ω(λ) holds for all η∈𝔅(ω), whatever the limit is.

*Conclusion.* Let (𝒫,ξ) have the law ϖ. ξ is invariant in law under the shifts of Λ (jointly with 𝒫), a.s. λ ↦ λ+ξ_λ is a bijection of Λ onto 𝒫, and P{|ξ_λ| > R} ≤ P{ℛ(λ) > R/14} ≤ Ce^{−cR⁴}, R ≥ 0. T(z) = λ+ξ_λ for z∈Q_λ is a transportation of (1/π)m to 𝒫: each point of 𝒫 receives one cell, of area π, and |T(z)−z| ≤ |ξ_λ|+√(π/2), so
sup_zP{|T(z)−z| > R} ≤ Ce^{−cR⁴}, R ≥ 1. All constants depend only on C_0. ∎

## 5. Remarks

**5.1 (optimality cannot be added).** The randomly shifted lattice 𝒫 = Λ+U, U uniform on Q, satisfies (H) with an absolute C_0: for a cell q with centre p, |ψ(p)−π^{−1}∫_qψ| ≤ C‖D²ψ‖_{L²(q)} (subtract an affine function; Poincaré and Sobolev), so |X_ψ−EX_ψ| ≤ CΣ_q‖D²ψ‖_{L²(q)} ≤ Cℓ‖D²ψ‖_{L²(ℂ)} = Cℓ‖Δψ‖_{L²(ℂ)} ≤ C'A, and Hoeffding's lemma applies.
It has no holes of radius > √(π/2), and ξ_λ = U is bounded. So the second sentence of G2 (optimality of R⁴) is false in the generality of Claim H, in agreement with its wording.

**5.2 (the Ginibre process is covered).** By [A, G3] applied to ψ/A, P{|Y| ≥ As} ≤ Ce^{−cs²} for all s ≥ 0, Y = X_ψ−EX_ψ. Hence E e^{c'Y²/A²} ≤ C with c' = c/2, and E Y = 0. If |t|A ≥ 1, then tY ≤ t²A²/(4c')+c'Y²/A² gives E e^{tY} ≤ Ce^{t²A²/(4c')} ≤ e^{C't²A²}; if |t|A ≤ 1, then e^x ≤ 1+x+x²e^{|x|} gives
E e^{tY} ≤ 1+t²E[Y²e^{|Y|/A}] ≤ 1+C't²A². So 𝒢 satisfies (H) with an absolute C_0, and Claim H contains G1 and the first sentence of G2 for 𝒢.

**5.3 (what is really used of (H)).** Only: second moments for ℓ ≥ 6 (Lemma 3.1'), the tail for the complex functions ψ_j at the scales 2^{j+2}ε with ε = ηL (Lemma 3.2'), and the count (2.3) at the scale 3L. Large t is used: deviations s ≈ ℓ² need |t| ≈ ℓ².
