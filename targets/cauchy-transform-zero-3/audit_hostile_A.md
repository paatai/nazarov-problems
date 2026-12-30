Curated by Paata Ivanisvili

# N054 – hostile audit of `targets/cauchy-transform-zero-3/constructor_A.md` with `errata_A.md`

Start: Tuesday 29 December 2026, 11:33 PM PT. End: 11:43 PM PT. Status: **finished**.

Object: `constructor_A.md`, md5 9e79c1aa2faeb55956be047d0c26e6de, and `errata_A.md`, both read completely. No file `n054_3_*blind*` and no blind statements were opened.

## 0. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 1** (criterion for all finite complex measures), (a) and (b) | **VALID**. "⇐" is proved without hidden hypothesis: principal values, finite density and rectifiability are conclusions. (Q2) is literally the equation at the atoms |
| **Theorem 2** (approximation with exactly the same large atoms) | **VALID** |
| **Theorem 3** (a) all infinite summable families; (b), (c) finite families, exception (1,1,ω,ω²) | **VALID**; (b) is O'Neil's (his text was opened, the quotation is accurate) |
| **Theorem 4** (sets), with the remark on prescribed atoms | **VALID** |
| **Theorem 5** (uniqueness) | **VALID**; for 𝔪 ≠ ∅ and purely unrectifiable E it repeats the equation |
| Printed question of the sheet | second sentence answered for complex measures; first sentence only in the sense of a criterion (Section 8) |

Only credit and wording have to be added (Section 7, exact text). Sections: 1 Theorem 1; 2 quoted structure theorems; 3 Theorem 2; 4 Theorem 3 and O'Neil; 5 Theorem 4; 6 Theorem 5 and tests on examples; 7 issues; 8 the question; 9 novelty.

## 1. Theorem 1 (own derivation)

*What "approximate limit" means.* It is taken with respect to **area** A, at |ν|-almost every point x: A{z ∈ B(x,r): |h(z)−h_0| > η} = o(r²). F = 𝒞ν is defined only A-a.e., so this is the natural notion. |ν| enters only in "for |ν|-a.e. x".

| Step | What I checked | Result |
|---|---|---|
| (b) | near z: 𝒞ν_r = m/(w−z)+h, h holomorphic in \|w−z\| < r, h(z) = C_rν(z); residue 2mC_rν(z) | correct; so (Q2) is literally C(ν)(z) = 0 |
| "⇐", scaling | F_r = 𝒞σ_r, \|σ_r\|(B(0,R)) = RΘ(x,Rr), (3.1) | correct |
| (C) | far part = constant + O(CR'/R) from ∫_{\|w\|>R}\|w\|^{−2}d\|σ\| ≤ C't_k/R; near part compact in L¹; c_k(R) bounded because F_{r_k}/t_k is bounded in measure; Lebesgue point of f gives σ_{r_k}/t_k → f(x)λ | correct |
| Step 2 | record scales: Θ(x,r_k) ≥ ½S(ϱ_0) > S(δ) forces ϱ_0 ≤ r_k < δ and S(r_k) ≤ S(ϱ_0) ≤ 2t_k; F_{r_k}/t_k → 0 in measure; λ(B(0,1)) ≥ 1 on the *closed* disc | correct: finite upper density is a conclusion |
| Step 3 | F_∞ = s(2·1_P−1), ∇1_P = κλ with λ ≥ 0, κ = πf(x)/s constant: P is ∅, ℂ or a half-plane; c = 1/\|κ\| = \|s\|/π | correct; this uses the Lebesgue point of f |
| Step 4 | Θ ↛ 0: a(r) is continuous, its limit points are 0 or 1, so one of them; "𝒞ν has no approximate limit" is used here and only here. Largest scale τ_k with Θ ≥ c: τ_k/ρ_k → 0, then 2(R²−d'²)^{1/2} ≤ R for all R > 1, false | correct |
| Step 5 | mean of 1/(y−w) over the unit disc: −1/w or −w̄; C_rν(x) = π^{−1}∫F_r dA+∫_{B(0,1)}w̄dσ_r → 0 by symmetry of ±s and of ℓ_0 | correct: existence of the principal value is a conclusion |
| "⇒" | uses the two structure theorems (Section 2 below); atoms and the rest have density 0 at ℋ¹-a.e. point of E; F_r → ∓iπg(x)/τ in L¹_loc | correct |

So "⇐" is proved without any hidden hypothesis, and even pointwise: *at every x with ν({x}) = 0 that is a Lebesgue point of f, (Q1) at x implies C(ν)(x) = 0, positive finite density and a tangent.*

## 2. The quoted structure theorems (attack point 2; statements read in the two papers)

- `paper/pv-cauchy-structure`, **Theorem 2** (PDF number checked): for *every* finite complex ν the restriction of |ν| to X(ν) is atoms + Σg_iℋ¹|_{Γ_i} + μ°, with |ν|(B(z,r))/r → 0 for μ°-a.e. z. X(ν) contains every point at which C(ν) exists. **No hypothesis at the other points, atoms allowed.**
- `paper/cauchy-pv-zero-density`, **Theorem 1** (E1 is right: "Theorem 1", not "1.1"): for every finite complex ν the points with zero linear density at which C(ν) exists and equals 0 form a |ν|-null set. **Nothing is assumed about ν elsewhere.**

Let N_0 = {ν({x}) = 0} and C(ν) = 0 |ν|-a.e. on N_0. Then |ν|-almost all of N_0 lies in X(ν), and μ°(N_0) = 0 by the second theorem. So ν|_{N_0} = gℋ¹|_E, g ≠ 0 on E, E countably rectifiable. The hypotheses hold for complex measures with atoms, also if C(ν) does *not* vanish or exist at the atoms. **Correct.** The numbering of `pv-cauchy-structure`, Theorem 3 (criterion without atoms, rectifiability assumed) shows what is new here: in "⇐" no structure is assumed.

*Independent confirmation of "rectifiability is a conclusion".* Section 1 gives, at |ν|-a.e. x ∈ N_0 with (Q1), lim_{r→0}|ν|(B(x,r))/(2r) = c = |s|/π ∈ (0,∞). A measure in the plane whose 1-density exists and is positive and finite almost everywhere is rectifiable (Besicovitch for sets, Moore for measures; Preiss in general). So this part does not depend on the papers of the project.

## 3. Theorem 2 (attack point 3)

I re-read Steps 1–7 of the proof of Theorem 1(b) in `targets/pv-cauchy-measures-3/constructor_A.md`.
- *Step 1 with prescribed z_1,…,z_J.* The other atoms have mass < ε (strict), so K can be chosen with ‖η‖ < ε; K avoids the countable set of atoms, Γ avoids z_1,…,z_J. Correct.
- *Step 6.* η' has no atoms in K'∪{z_j}, so ν_2({z_j}) = m_j exactly. Correct.
- *New Step 7.* k_{a,l,0} = (z−l)/(z−a). Derivatives at (0,0): ∂_{μ_k}log Π(z_j) = −1/(z_j−b_k), ∂_{μ_k}(Π'/Π)(z_j) = (z_j−b_k)^{−2}. The 2J functions b ↦ (z_j−b)^{−1}, (z_j−b)^{−2} are linearly independent on every non-empty open set, so 2J points b_k with an invertible matrix exist off K'. Π depends on d² analytically near d = 0. So Π(z_j) = 1, Π'(z_j) = 0 can be solved with μ(d) → 0, and Πf_2 = m_j/(z−z_j)+O(z−z_j). The poles c_l are cancelled. **The masses are exactly preserved.**
- *Distance:* 2Σ|n_l|+ε+4ε+ε ≤ 14ε, as before; the segments at b_k carry O(d+|μ_k|) → 0.

**Theorem 2: VALID.** ("If" is part (A)(b) of the sheet; its proof was re-read: weak type (1,1) on C¹ arcs, Borel–Cantelli.)

## 4. Theorem 3 and O'Neil's theorem (attack point 4)

**O'Neil's text was opened** (machine-read copy of DOI 10.1090/S0002-9947-1987-0891628-1). *Theorem 5.1.1:* for n ≥ 3 there is a subvariety X_{n−1} ⊂ K_L of codimension 1 such that for every K ∈ K_L∖X_{n−1} there are exactly (n−2)! equilibrium configurations, nondegenerate. K_L is the (irreducible) variety Σ_{i<j}K_iK_j = 0 of *complex* non-zero circulations. *Definition 3.1.1:* e-regular = Σ_{i<j∈I}K_iK_j ≠ 0 for all proper I. His proof shows π(V_a) = U, that is, existence for *all* e-regular K with L = 0. So the quotation in Section 5 and the correction E2 are accurate: Theorem 3(b), sufficiency, is O'Neil's.

| Claim | What I checked | Result |
|---|---|---|
| necessity | Σm_jz_jF_j = σ(J) | correct |
| (b), limit argument | good masses are dense in {σ = 0} (irreducible quadric, n ≥ 3); collision set I with 2 ≤ \|I\| < n; σ(I) = 0 in the limit | correct |
| n = 3 | 0, 1, −m_3/m_2; −m_3/m_2 = 1 would give σ = m_2m_3 ≠ 0 | correct |
| n = 4 | a triple with σ = 0 forces e_1 = e_2 = 0, so (1,ω,ω²,μ); (5.1), (5.2) recomputed with the discrete Fourier transform: v = μu, (μu/3)(μ²u−p) = 0; factorizations of 3z_1, 3z_2, 3z_3; coincidences exactly for μ ∈ {1,ω,ω²} | correct |
| Lemma 6 | D_{j+1}/D_j = μ_{j+1}/μ_{j−1}; A_j = μ_{j+1}(1+O(θ4^{−j})), G_j = (μ_{j−1}/δ_j)(1+O(θ4^{−j})), G_0 = e_n(1+O(θ)); β_{j+1}−β_j = C_0θ2^{−j−1} ≥ Cθ4^{−j}; order: absolute O-constants for \|ε\| ≤ 1/10, then C_0, then θ | correct |
| continuity of Φ | series dominated by 2\|μ_i\| and by \|μ_{n',i}\|/ρ_n (the discs B(p_n,ρ_n) have distance ≥ ρ_n+ρ_{n'} by (H0)); G_j ≠ 0 on 𝒦 | correct; Schauder–Tychonoff applies |
| no collision | z_{n,i} → z_{n,∞}, \|z_{n,∞}−z_{n,j}\| ≥ ½\|δ_{j+1}\| > 0; other clusters at distance ≥ ρ_n | correct: each atom has a positive distance from all others, absolute convergence |
| induction | elements used before stage n' give e_{n'} up to θ/2; all later ones satisfy (6.1), sum Σ2^{−n−j−2} = ½; S_N ≠ 0 excludes one value, and the unused m_i take infinitely many values; the smallest unused index is always taken | correct |

*Consistency test.* For positive masses σ > 0, so the identity Σm_jz_jF_j = σ must fail to converge absolutely. It does: along a chain μ_jμ_{j+1}/(z_j−z_{j+1}) = −μ_0e(1+O(θ)) does not tend to 0; the chain carries an almost constant force into the accumulation point. Hence C_*ν ∉ L¹(ν), in agreement with part (F) of the sheet. **Theorem 3: VALID.**

## 5. Theorem 4(b): atoms with given masses on a set that is not purely unrectifiable

| Step | What I checked | Result |
|---|---|---|
| (7.1) | w'(s)/(w(t)−w(s))−1/(t−s) = i[γ'(s)−(γ(t)−γ(s))/(t−s)]/(w(t)−w(s)): Calderón–Zygmund norm O(κ_0); \|{\|p.v.∫_{A'}ds/(t−s)\| > λ}\| = 2\|A'\|/sinh λ; Hölder with exponents 7/6 and 7, John–Nirenberg; translates: Poisson means and Jensen, second operator uniformly bounded | correct; the local integral is finite although 1/sinh λ is not integrable at 0, because it is taken over a disc |
| choice of points | \|z_i−z_j\| ≥ 8ρ_i for i < j; the circles \|z−z_∞\| = R_k miss all discs: 0.531·4^{−k}d_0 < 0.75·4^{−k}d_0 < 0.875·4^{−k}d_0 | correct |
| (7.2) | \|b_{A_j}(z_j)\| ≤ η; \|b'_{A_j}(z_j)\| ≥ (1−O(κ_0))ηr_j/(4r_j²); others ≤ Cηs/ρ_j ≤ Cηs/r_j | correct; order of choices: κ_0, η, then s |
| (7.3) | ‖Tx−Ty‖_1 ≤ C(s/η)‖x−y‖_1; ‖x‖_1 ≤ η‖𝔪‖_1 for s ≤ cη² | correct |
| H | residue a_j+c_j = m_j; constant term = left side of (7.3) with a_ie^u+c_ie^{−u} = m_i cosh u+x_i sinh u | correct |
| ‖β‖ | ∫_{A_j}e^{\|Re b\|/2} ≤ (ηr_j)^{1/3}(Cr_j)^{2/3}; sum ≤ C''η^{1/3}‖𝔪‖_1 | correct |
| H = 𝒞ν | jump of 𝒞β is −2πi·(i/π)H_+ = 2H_+; local Smirnov class E^{3/2} on both sides; removable singularities at z_j; at z_∞ the coefficients of order ≥ 2 vanish because D = O(1/R_k) on circles with R_k → 0, and the residue is 0 by dominated convergence and ν({z_∞}) = 0 | correct |
| Remark (prescribed atoms) | ½(b_j−b_i)/(z_j−z_i) = −½Σ_kΔ_kV_{jk}V_{ik}, diagonal the same; Cauchy matrix, \|Δ_k\| ≥ cℓ | correct |

*Independent numerical test* (evidence only; `n054_3_audit_code/test_thm4b.py`): E ⊂ ℝ, two atoms at 0 and 1 with the masses 1 and 2i, for which no purely atomic equilibrium exists. For (η,r) = (0.1,10^{−4}), (0.01,10^{−6}), (0.001,10^{−8}): 𝒞ν = H at three test points with relative error ≤ 2·10^{−31}, |C(ν)(z_j)| ≤ 10^{−26}, ‖β‖ = 0.076, 0.0079, 0.00080. **Theorem 4: VALID.** (a) is the identity m_2/(z_1−z_2)+m_3/(z_1−z_3) = 0; (c): if ν is carried by E, then ν without atoms = gℋ¹|_{E'}, g ≠ 0 on E', and E' ⊂ E up to length 0.

## 6. Theorem 5 (attack point 5)

*Logic.* E not purely unrectifiable: 𝔪 = ∅ is item (4) of the sheet, 𝔪 ≠ ∅ is Theorem 4(b); the statement in quotation marks fails. E purely unrectifiable: every solution on E is Σm_jδ_{z_j}, so for 𝔪 ≠ ∅ the statement says exactly that E contains no equilibrium positions of 𝔪. Both directions are proved; infinite 𝔪 and |J| = 1, 2 are covered. **VALID.** *What it contains:* a real theorem is the first half (rectifiable part ⇒ every mass family occurs, with arbitrarily small β). The second half is the equation for atoms: "E contains no equilibrium positions" is not a condition that can be checked without solving the equilibrium problem. Only (a) and (b) are conditions on E alone.

### Tests of (Q1), (Q2) on examples (attack point 1)

| Measure | What the criterion says | Agreement |
|---|---|---|
| purely atomic, infinitely many atoms | (Q1) is empty (no point without mass is charged); (Q2) is the equation lim_{r→0}C_rν(z_j) = 0 at every atom | yes, but the theorem adds nothing here |
| atoms accumulating at an atom z | ν_r has no charge in 0 < \|w−z\| ≤ r, so (𝒞ν_r)² is meromorphic near z; the limit r → 0 is the principal value, no absolute convergence needed | yes; without truncation the residue would not be defined |
| arcsine measure on [−1,1] | (𝒞ν)² = (z²−1)^{−1} is continuous on (−1,1), 𝒞ν changes its sign | solution |
| g dx on ℝ | boundary values C(ν)∓iπg; the squares agree iff g·C(ν) = 0 | yes |
| part ν_a of ν absolutely continuous with respect to area | 𝒞ν ∈ L^p_loc has an approximate limit (Lebesgue point) at A-a.e. point, so "𝒞ν has none" fails |ν_a|-a.e. | so no solution charges area, in agreement with [MPoV08, Corollary 4.4] |
| length on a purely unrectifiable set of finite length | density does not exist (Besicovitch), so (Q1) fails a.e. by Section 1 | yes |
| sum of two solutions | at \|ν_1\|-a.e. x not charged by ν_2: (±s+b)² with b = C(ν_2)(x); the two values agree iff b = 0 | the set of solutions is not linear, and (Q1) sees it |
| two crossing arcs, 𝒞ν = ±s in four sectors | possible only at \|ν\|-null points, because x must be a Lebesgue point of dν/d\|ν\| | consistent with Step 3 |

## 7. Issues

No fatal and no major issue. No mathematical fix is necessary.

1. *(Credit, to be put into the text.)* E1, E2, E3 are correct and should be merged. I confirm E2 from O'Neil's text: for real masses every n = 4 vector with σ(J) = 0 is e-regular (a triple with m_1+m_2+m_3 = 0 and σ = 0 has m_1²+m_2²+m_3² = 0). In O'Neil's paper circulations are real by definition (complex ones only in Chapters 3 and 5), so his Theorem 8.1.1 (exactly two equilibria for n = 4) does not contradict the exception (1,1,ω,ω²). Say so, because his statement is printed without the word "real".
2. *(Credit, new.)* Melnikov, Poltoratski and Volberg write in the introduction of [MPoV08]: "Examples of infinite discrete measures with vanishing Cauchy transforms can also be constructed with little effort." **Add to "Credit":** "The existence of solutions with infinitely many atoms is noted without details in the introduction of [MPoV08]. New in Theorem 3(a), as far as we know, is that every summable family of non-zero masses occurs."
3. *(Credit, new.)* The step "F_∞² constant ⇒ F_∞ = s(2·1_P−1), ∂̄1_P a measure" is in the spirit of Section 3 (sets of finite perimeter) of the same paper. **Add:** "Compare [MPoV08, Theorem 3.1]."
4. *(Cosmetic.)* Section 1 uses A without a definition. **Add:** "A is the area measure; 'a.e. defined' refers to A."
5. *(Recommended, for honesty.)* **Add after (Q2):** "By (b), (Q2) is the equation C(ν)(z) = 0 at the atom z, written for q. For purely atomic ν Theorem 1 contains no information beyond the equation."
6. *(Recommended.)* **Add to Theorem 1:** "(c) If ν({x}) = 0, x is a Lebesgue point of dν/d|ν|, and (Q1) holds at x, then C(ν)(x) = 0, and |ν|(B(x,r))/(2r) has a limit in (0,∞)." This is what is proved, it is stronger, and with the density theorem of Besicovitch, Moore and Preiss it gives the rectifiability without the papers of the project.

## 8. Is the printed question answered? (attack point 6)

*In one paragraph.* **For "yes":** (Q1), (Q2) hold for a finite complex measure if and only if it is a solution, with no hypothesis at all; (Q1) contains no principal value, and the existence of principal values, finite density and rectifiability come out; it is the analogue, for all measures, of the S-property of potential theory; positive measures, the class of the source, are included; together with the structure theorem, the approximation by explicit solutions with the same large atoms, and Theorem 5(a), (b), the second sentence of the restatement ("under which conditions does this force ν = 0?") has a complete answer in terms of the set, for complex measures: without atoms if and only if the set is purely unrectifiable, with atoms if and only if it has at most two points (then 0 or a point mass). **For "no":** (Q2) *is* the equation at the atoms, so for purely atomic measures nothing is characterized; there the problem is the classical equilibrium problem of point vortices, which stays open (n ≥ 5 with σ(I) = 0 for a proper I; the positions); (Q1) is Plemelj's formula 𝒞ν_++𝒞ν_− = 2C(ν) in squared form, and for a given pair (E,g) it is not easier to test than C(ν) = 0; the solutions are not parametrized off a line or a graph, and the sets that carry positive solutions are not described (there is no Borel criterion for them). **My opinion:** the second sentence is answered for complex measures; the first one is answered only in the sense of a criterion. For measures without atoms (Q1) is a real theorem and may be called a characterization; at atoms it is a restatement. I would keep the sheet at *partial* unless a panel accepts "criterion" as the meaning of "characterize"; in both cases the text of item 5 should be printed.

## 9. Novelty

Two searches (29 December 2026, 11:41 PM PT) and the papers [MPoV08], [TV06], O'Neil 1987: no criterion for general measures like Theorem 1 and nothing like Theorem 3(a) for all families, 4(b) or 5 was found. For rectifiable measures without atoms the criterion is Theorem 3 of `paper/pv-cauchy-structure`; for real signed measures with rational (𝒞ν)² compare Martínez-Finkelshtein and Rakhmanov.
