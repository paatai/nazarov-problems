Curated by Paata Ivanisvili

# N129: hostile audit of Theorem Z (all lists, small relative measure) and of the text P2 (Theorems L, L+, D)
Audited: (1) n129_Z_audit_version.md, md5 30e6d3efcf335073b3c813cda879630f, completely; (2) n129_P2_audit_version.md, md5 7fcd452023710f155b58ef92e1649003, by diff against n129_P_audit_version.md. Started 30 December 2026, 05:42 PT, finished 06:02 PT.

## Verdicts
| Claim | Verdict |
|---|---|
| (1) Lemmas 1, 2 (zeros), Lemma 3 (canonical measure), Lemma 4 (a), (b), (c) | **VALID** |
| (1) Proposition 5 (removal step for S ≥ 3m, small \|E\|, any E, any base point) | **VALID** |
| (1) Lemma 6 (comparison with polynomials, S ≤ 4m) | **VALID** |
| (1) Proposition 7 (one well) | **VALID** |
| (1) **Theorem Z, Corollaries Z1, Z2** | **VALID**, no step has to be changed. Credit for the qualitative part of Z1: issue 1 |
| (2) Theorems L, L+, D and all lemmas | the mathematics is identical to the audited version (two insertions only); its verdict stays: **VALID WITH A FIX** (source for Proposition 2.1). The fixes asked for there are not yet made: issue 3 |
| (2) the two insertions | the status line is correct; the numerical statement agrees with a sample of mine |

## Answers to the attack list in Section 8 of text (1)
1. *Lemma 4 (a).* Both uses of Cauchy's theorem are right. log f has logarithmic singularities, χ has singularities |x−x₀|^{−1/2}; their product is integrable even if they coincide, and small half circles contribute O(ε^{1/2}log(1/ε)). Arc: log f = −N/(cz)+O(z^{−2}), so ∫θ = πN/c. On R∖E χ = −sgn(G)/(e√(G²−1)), so ∫log|f|dw_E = (1/π)∫θ sgn(G)/(e√(G²−1)) ≤ (1/π)∫_{G>1}. Bathtub: 0 ≤ θ ≤ π, mass πN/c, rearrangement 1/(e√((1+v/e)²−1)); the integral up to N/c is arcosh(1+2N/(cδ)).
2. *Proposition 5.* Far zeros: at most m+S2^{k+2}r/(2π) zeros with |x−w| < 2^{k+1}r, so the dyadic sum is ≤ m/r+S log₂(2/r). Complex zeros: 1/(x−w) and 1/(x−w^) have the same real part, and |Im ψ| ≤ |Im q|, so |ψ| ≤ |q| on R. C₁ = C(m+S)/r and N ≥ (m+S)/7 give C₂δ/N ≤ Cδ^{1/2} without a condition on S/m. 2N/S ≤ 2/3+1/π+r = 0.98498+r, log 0.98498 = −0.0151.
3. *Proposition 7, Step 2.* 1+4(1+2η)/(2π) = 1.6366+O(η) ≤ 1.64. If dist(J_i,J_{i₀}) ≥ 2η, no zero has distance < η from both. So N_i ≤ 0.7m, and θ ≤ (10/3)(ε₁+3η).
4. *Step 3.* N_a > m is possible only up to the factor 1+16η. The term (m−N_a)log(1/(2R)) is ≤ ε₁m log L if N_a ≤ m and ≤ 0 otherwise; the surplus (N_a−m)log(4/|E′|) ≤ 16ηm(L+2) is O(m/L). Harnack: factor 3 from z₁ to x₁, factor 3 from x₁ to x ∈ J.
5. *Section 7.* The extreme frequency is chosen from p_j and b only. So the whole chain p_0, …, p_J is fixed before E′. (7.1) holds for every E′ ∈ Efin with |E′| ≤ δ₁.

## Issues
1. **Credit (to be fixed, text (1), after Corollary Z1).** "So the best constant tends to 4 as |E|/|I| → 0" is already on the sheet N129: for every η > 0 there is δ₀ > 0 with sup_I|p| ≤ ((4+η)|I|/|E|)^{n−1}sup_E|p| for all n, all real frequencies and |E| ≤ δ₀|I| (first report of `turan-measurable-sharp`, audited). Text: "The qualitative statement A(δ)→4 was proved before in this project (first report of turan-measurable-sharp, sheet N129). New are the rate eps(δ)=O((log 1/δ)^{−1/2}), the dependence on m_*, Corollary Z2, and a short self-contained proof."
2. **Optional additions to text (1).**
 (a) [A] is used only with some absolute constant (Lemma 2; Step 1 of Proposition 7). So Turán's lemma for complex frequencies with the classical constant 4e is enough: "(16 becomes 16e; so Theorem Z does not depend on [A])".
 (b) (1.1) contains more cases without loss than Z2: "If m_*≤(1−200CL^{−1/2})(n−1), then (T4) holds without any loss." So for small δ only lists with one block of almost n elements and spread < 3n/|I| remain open; this makes the sentence "Open" in Section 8 precise.
 (c) Relation to the second text of constructor C: its Proposition B has the gain 0.23 for all ratios if S ≥ Km with an unspecified K; Proposition 5 has the explicit condition S ≥ 3m for small |E|. The two results complement each other (its Corollary E1, here Z2).
3. **Text (2): not yet done.** The version P2 does not contain the corrections asked for in n129_P_audit_hostile.md: the source and the text for h = 0 in Proposition 2.1 (issue 1 there), the description of the open lists in 8.1 (issue 2), the bracket after Corollary L1 (issue 3).
4. **Text (2), Section 8.1 (to be fixed because of text (1)).** The example "n frequencies with random gaps between 3/|I| and 6/|I|" is no longer open for small sets. Text: "e.g. n frequencies with random gaps between 3/|I| and 6/|I|, if |E|/|I| is not small (for |E| ≤ δ₀|I| these lists are settled, without loss, by Corollary Z2 of constructor_Z.md)".

## The points that decide the validity, own derivation
**(a) Why one step costs less than 4/|E|.** On R |p′/p−iλ| ≤ |q|+C₁, where q is the Cauchy transform of ≤ N point masses in the closed lower half plane, N = m+S(1+2r)/(2π). For real c, f = 1−q/c maps H into H, ∫arg f = πN/c. The identity with χ and the rearrangement give ∫log|q−c|dw_E ≤ log(4N/δ+2|c|) for EVERY E; averaging over c with the Cauchy density removes c. The gain at b is ≥ S/2. So the factor is (4/δ)·2N/S, and 2N/S < 1 as soon as S > 2m/(1−1/π) = 2.94m.
**(b) Why one well costs nothing on the exponential scale.** If ∫log|p|dw_E is smaller than log M_I−m log(4/δ), then (Step 1, w_E(A) ≤ (2|A|/δ)^{1/2}) Σ N_iθ_i ≥ m(1−ε₁); as there are only 1.64m zeros near [0,1] for S ≤ 4m, almost all of w_E and of the m zeros sit in one interval J, |J| ≤ 10L^{−2}. At the scale R = 1/L p is comparable with ∏(z−w) (Harnack), Lemma 4 (c) gives the constant 4 for this product, and Lemma 6 (ii) goes from the scale R to [0,1] with the factor R^{−m}e^{O(m√R)}. The loss is √R = L^{−1/2}. All steps are uniform in E.
**(c) Lemma 6.** D^{m+1}∏(1−iℓ_jJ)p_c = ∏(D−iℓ_j)p_c = 0; the bounds for ∏(1−iℓ_jJ)^{±1} on |z| ≤ R are Σ(16m²R)^k/(2k)!+tail ≤ e^{4m√R}, e^{5m√R}. (ii): p_j = j!D^{m−j}q₁ by the Borel transform; Cauchy's estimate at the scale √R.
**(d) The combination.** D(p;b) ≤ J(log(4/|E′|)−1/100)+D(p_J;b), J+m_J ≤ n−1, m_J ≤ m_*; the right side of the final estimate increases in m_J, and missing elements only help, since log(4/δ) > 1/200.

## Own tests (folder n129_Z_audit_code; floating point, no proof)
- `z1_lemma4_step.py`: Lemma 4 for 1500 random (E, q), poles also in E: smallest slack 0.004 (a), 0.18 (b); (c) holds up to the quadrature error 0.003. Proposition 5, 579 lists with S/m = 3 … 12, E = superlevel sets of |p~/p| or sublevel sets of |p|, |E| = 0.01 … 0.3: cost−log(4/|E|) ≤ −0.35 (allowed: −0.01).
- `z3_lemma6.py` (40 digits): Lemma 6 for 160 sums: slack ≥ 9m√R (i), ≥ 21m√R (ii).
- `z2_small_cases.py`: n = 2, 3, optimal E for each p, |E| = 0.003 … 0.3, maximised over zeros and gaps. sup_I|p|/sup_E|p| divided by (4/|E|)^{n−1}: n = 2: ≤ 0.50 (exact value (2/δ−1)δ/4; the 0.504 found for δ = 0.003 is the grid error), with gaps ≥ 3: ≤ 0.34; n = 3: ≤ 0.48 (polynomials: 0.499 for δ → 0), with gaps ≥ 3: ≤ 0.22. Both agree with Theorem Z and Z2.
- Constructor's programs: z5.py (400 cases) and z7.py (two choices, 200 lists each) run unchanged: no violation; largest cost−log(4/|E|): −0.405. jrand.py (second insertion in text (2)): 59 cases: smallest defect −0.070 (n = 20), +0.040 (n = 40), in agreement with the text.
