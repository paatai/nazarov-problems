Curated by Paata Ivanisvili

# N129: hostile audit of the second text on the measurable Turán inequality (Propositions/Theorems B, C, E, F, G)
Audited: n129_C2b_audit_version.md, md5 190745438e52d6ad7b6adfbbe12f53a5 (Sections A–H). Started 30 December 2026, 04:52 PT, finished 05:17 PT. Quoted texts: first text of the constructor ([C], audited as valid), [C1] and line M (audited as valid), exact interval theorem. No other report on this text was opened. The numerical results of Section H and the remarks A3, A4 were not checked.

## Verdict: VALID WITH FIXES (fix 1 changes a counting argument, no statement; fixes 2–6 are wording and credit)
| Claim | Verdict |
|---|---|
| Theorem H+, Corollaries A1, A2 | **VALID**; A1 is contained in the theorem of the sheet N234 (fix 2) |
| (B.0), Proposition B | **VALID** |
| Lemmas C1–C4, Theorem C, Corollary C′ | **VALID** |
| Lemmas D0, D1, D2 | **VALID** |
| Theorem E, (E.1) | **VALID** |
| Theorem E, last statement (factor e^{C₅εn−θn/10}); Corollary E1 | **VALID WITH FIX 1** |
| Corollary E2 | **VALID** |
| Theorem F | **VALID** |
| Theorem G | **VALID**; its last sentence is contained in N234, its rate is new there (fix 2) |
| Lemma H | **VALID WITH FIX 3** (one line) |
| "(T4) for all lists is not proved" | correct |

## The points to attack
1. **Uniformity in E.** Correct. For E ∈ Efin only three facts on E are used: w_E lives on [0,1], |{t : 1 < |G(t)| < 1+σ}| = |E|σ, and U_E ≥ log(|E|/4). All constants (K(η), ρ, κ₀, κ₁, n₁) are chosen before E. Measurable E: the open set {|p| < M}, M > sup_E|p|, contains a set of Efin with almost the measure of E; the bound for D_{E₁} does not depend on E₁, so M ↓ sup_E|p| and |E₁| ↑ |E| are harmless.
2. **Loss in the removal steps.** One step costs at most C_R(|E|)+η ≤ log(4/|E|)−0.23+η, for every E and every base point. In Theorem E (η = 0.1) each step gains 0.13 against log(4/|E₁|), so no loss accumulates. The losses are: e^{ε} per term from the choice of the side, 7εn (D0) or εn (D1, D2) for the last block, one factor 4/|E₁|; together ≤ 10εn for large n.
3. **Order of the constants in Theorem E.** Correct: ε, δ₀ → K = K(0.1)/ε₂ with ε₂ = εδ₀/2 → ρ → κ₀ (from D1 with S ≤ Kn, and from D2 with s₀ = K, δ₀/3) → κ₁(q) for each q → n₀(q_max). κ₀ does not depend on q, because in D2 κ₀ is chosen before the number of intervals. There is no circularity: K depends on ε and δ₀ only.
4. **E2, "all vague limits purely atomic ⇒ sharp".** Correct. A block without (W) has after scaling a support in [0,K] and mass ≥ ε, so there is a weak limit σ ≠ 0; σ is dominated by a vague limit of σ_{n,c_n} with c_n = min B_n, so it is atomic; q atoms carry all but κ₀/2 of it; open neighbourhoods of length κ₁(q) contain all but κ₀n elements for large n. Mass may escape: blocks with escaping mass have (W). Small-gap lists (continuous limits) are covered by (G), not by E2.
5. **Overlap, contradiction with the sheet.** No contradiction (details below). Overlap: fix 2.

## Fixes
**Fix 1 (to be fixed: Theorem E, last statement, and the last line of E1).** A removal step takes one element from the exact list of p_j, but the smallest block that contains the new exact list can be smaller by many elements. So "either |B_0| ≤ (1−θ)n, or J ≥ θn−1" is false. Example: Λ = {0,K′,2K′,…,(n−1)K′}, p = 1+e^{i(n−1)K′x}: |B_0| = n, J = 1, |B_1| = 1. The conclusions hold, because every element that is lost without a step saves a whole factor 4/|E₁|.
Text for the last paragraph of the proof of Theorem E: "Let s = n−J−|B_J| ≥ 0 be the number of elements that are lost without a removal step (they are outside of B_0, or they are skipped when B_{j+1} is formed). By (E.2) and the bounds for the last block
 D(p) ≤ J(l−0.13)+|B_J|l+8εn = nl−sl−0.13J+8εn ≤ nl−0.13(s+J)+8εn = nl−0.13(n−|B_J|)+8εn,
since l ≥ log 4 > 0.13. If every block with more than (1−θ)n elements has (W), then |B_J| ≤ max((1−θ)n, εn), so n−|B_J| ≥ (θ−ε)n, and D(p) ≤ (n−1)l+10εn−0.13θn."
Text for the end of the proof of E1: "Here J+m_J ≤ n−1, and with s = n−1−J−m_J: D(p) ≤ J(l−0.13)+m_J(l+7) ≤ (n−1)l−0.13(n−1−m_J)+7m_J. If n < 200, then |B_J| = 1 and m_J = 0; if n ≥ 200, then m_J ≤ 0.01n−1 ≤ 0.01(n−1). So D(p) ≤ (n−1)(l−0.04)."

**Fix 2 (credit and overlap with the sheet N234).** The theorem of N234 says: sup_I|p| ≤ e^{B(1−|E|/|I|)n}sup_E|p| for all real frequencies, all measurable E and all n, with B(x) = C(log log(1/x))²/log(1/x) → 0. Hence
 (a) Corollary A1 (constant 2+τ for |E| ≥ (1−ε(τ))|I|) is weaker than N234, which gives 1+τ′ there; the same is true of Corollary H1 of the first text. Text after A1: "(For sets of almost full measure the theorem of the sheet N234 is stronger: its base tends to 1. New here is Theorem H+ for sets with lower density δ at all scales, and Corollary A2.)"
 (b) The last sentence of Theorem G ("So (T4) holds … for all lists with S|I∖E| ≤ c′(n−1), ε ≤ c′") follows from N234 without a condition on S. Text: "(For ε ≤ c′ (T4) holds for all lists by the theorem of the sheet N234. New in (G.1) is the rate.)"
 (c) The rate in (G.1) belongs to N234: for spread ≤ K(n−1)/|I| it gives B(x) = C(√x+Kx), up to the factor n⁴. Item (i) of N234 has B(x) = 7.2 max{√x,(Kx)^{1/3}}. So (G.1) gives the optimal order √x for K ≤ x^{−1/2}; the order of B in general is open there. This should be registered on N234.

**Fix 3 (Lemma H, choice of b).** "The function log|p(b′)|−m log(e−b′) tends to −∞ at −∞" is false if p is e^{iμx} times a polynomial of degree m. Text: "By approximation we may assume that the frequencies of p are different (this changes R by less than τ/8). Then |p| is bounded on ℝ, and the function tends to −∞."

**Fix 4 (cosmetic, Proposition B, Step 0).** Text: "take p_i with the same extreme frequencies as p", so that S(p_i) = S(p) ≥ K(η)m.

**Fix 5 (cosmetic, Example (1) after E2).** Mutual distances ≥ K/|I| give spread(B) ≥ K(|B|−1)/|I|, not K|B|/|I|. Write "≥ 2K/|I|".

**Fix 6 (for a paper: source of (0.1)).** The canonical measure and (0.1) are quoted from a reconstruction file. A short proof is given below, (a); it can be inserted after (0.1).

## The points that decide the validity, own derivation
**(a) (0.1): U_E ≥ log(δ/4).** Let P(z) = ∫log|t−z|dw_E(t), e = δ/2. For real x ∉ E P′(x) = −χ(x) = sgn(G(x))/(e√(G(x)²−1)); on E P′ = 0, since χ is imaginary there. So P is a constant c_j on the j-th interval of E; in a gap P increases up to the pole of G and then decreases. Let x be in the j-th interval. As P(−X) = log X+o(1),
 c_j = lim[log X+∫_{[−X,x]∖E}P′] ≥ lim[log X−∫ dt/(e√(G²−1)) over {−X < t < x, G(t) < −1}].
The set {t < x : −1−σ < G(t) < −1} has measure ≤ eσ, so the decreasing rearrangement of the integrand is ≤ 1/(e√((1+v/e)²−1)), and the integral is ≤ arcosh(1+(X+1)/e) = log(2X/e)+o(1). So c_j ≥ log(e/2) = log(δ/4). In the gaps and outside of E P ≥ min c_j, and P(x+iy) ≥ P(x).

**(b) Proposition B.** −F maps H into Π = {Im w ≥ S/2}, and by (F3) −F(ξ+iς) is close to iS for ς = (C₁m/S)^{1/2}. So for every convex increasing Ψ the mean of Ψ(|A|) over J is at most (1+small) times the harmonic measure integral seen from iS, that is the mean of Ψ over the uniform law on [0,π/2]. Hence |A|* is majorised by (π/2)(1−v/|J|). By (B.3) the cost is ≤ (2/(πδ))∫_{J∖E}|A|(G²−1)^{−1/2}, and the rearrangement of (G²−1)^{−1/2} is ((1+v/δ)²−1)^{−1/2} for every E. Hardy–Littlewood gives B(δ/|J|)+small. The part outside of J is moved to a ray in H, where |χ| ≤ 1/|Re z|. I recalculated all constants of the four steps.

**(c) Theorem C.** C1 is ReY(x;0,s) ≥ 1/(x−s); I recalculated Y₀ = (h/2)[cot(h(x−s)/2)+cot(hs/2)], N(α), N(β), |κ| ≤ αβ/cos²H ≤ 0.82 and M′(β) ≤ 0. C2: Re z ≥ hr cot(hr), |Im z| ≤ hr(1+0.41h), so |tan arg z| ≤ (1+0.41h)tan h = 0.963 for h = 0.65; two factors give Re > 0, and J(λ) increases. C4: the extremal argument in the parameter of a pencil is right (U ≠ sphere minus a point, because K is infinite). The order "move the zeros to 1, then compare with φ" is right.

**(d) Theorem E.** (W) is used only through S(p_j) = spread(B_j) ≥ K_B|B_j| ≥ K_B·(order of p_j); this holds after the change of the side because K = K_B/ε₂ and |I_+| ≥ ε₂|I|. The last block has spread ≤ K|B_J|, as D1 and D2 need. The count is Fix 1.

## Other steps checked
D0: w_E(A) ≤ (2/π)arccos(1−|A|/δ) ≤ (4/π)(|A|/δ)^{1/2}; C₂ = (16/π²)·316e², log(C₂/4) = 6.86 < 7. D1: Proposition P and the proof of Lemma 6.1 of line M are used for a ∈ E, |a−b| ≤ 1; ∫log(1+ρ/|a−x|)dw_E ≤ C(ρ/δ)^{1/2}. D2: ρ → κ₀ → C₄ → κ₁, n₁. H+: averaging over M scales, K₂ < ∞. F: N ≤ S|I|/2.19, P_k(cosh y) ≤ e^{ky}, r(δ) recalculated for δ = 0.5, 0.9, 0.99. G: k_r is a probability density with logarithmic singularities; the power of n is 10/3 ≤ 4. Lemma H: (b), (c) are R ≤ M for (E′,b,e) and (E,x,e).

## Comparison with the sheet N129
- "A natural stronger statement is false" (sheet): there the measure is the monotone image of the arcsine law, p = sin πt has the gap 2π, and the base point is in the middle. Theorem C has another measure (w_E), gaps ≤ 0.65 and the base point at the end. No contradiction.
- Frequencies in a progression with n terms: the sheet has the better constant ½(4|I|/|E|)^{n−1}, without a condition on the step; C′ is for all lists with small gaps.
- The lower bound 4·2^{−1/(n−1)} comes from lists of small spread; it does not contradict the gain e^{−c₁(n−1)} in E1.
- "Constant 4+η for |E| ≤ δ₀|I|" (sheet) and Theorem E (|E| ≥ δ₀|I|) complement each other. Item (1) of "Open" stays open: lists with a block of positive proportion, bounded normalised spread, continuous density at the scale n/|I| and large gaps.

## Own tests (folder n129_C2b_audit_code; floating point, no proof)
- `t1_canonical_and_B.py`: 300 random sets (up to 6 intervals): (0.1), mass 1, formula for χ (error 10⁻¹¹); min(log(4/δ)−C_R) = 0.2399 at δ = 0.668; 500 removal steps with sets E adapted to |p~/p| (random, clustered, power type): cost ≤ C_R−0.23 and ≤ log(4/δ)−0.57.
- `t2_small_gaps_and_G2.py` (50 digits): Lemmas C2, C3 for about 24000 random lists in all runs: no violation for gaps 0.65, 1.39, 3, 4.5, violations for gap 6; Theorem C with E at the zeros of p: smallest room 0.015 per zero for gap 0.65. (A first version gave negative values; this was the error of a 24-point rule at the zeros, and it disappears with 4000 points.) (G.2): no violation in 300 cases.
- `t3_potential_and_count.py`: U_E constant on the intervals of E; (D.1); bound for w_E(A); the example of Fix 1.
