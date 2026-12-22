Curated by Paata Ivanisvili

# Hostile audit A3 of `constructor_A3.md` (N058, all odd kernels, positive pairs, s > 1)

Audited text: `constructor_A3.md`, md5 **cf552e0b485d4b4bfc28c54c2c46a543** (frozen), with `MAIN_READY_A3.txt` (c4c282e1…). [A] = `constructor_A.md`, [A2] = `constructor_A2.md` (266623ee…; my report: `audit_hostile_A2.md`), [I] = `targets/riesz-square-function/constructor_A.md`, [NF] = `targets/riesz-null-forms-integer/` (`AUDIT.md`, md5 1fbcaca7…). No blind file was opened.
Times: 22 December 2026; started 05:24 PT, verdict 05:38 PT. Code: `code_audit_A3/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (uniform constants for a positive pair) | **VALID** |
| Lemma 2 (averages with cancellation) | **VALID** |
| Proposition 3 (one scale, profile depends on the scale) | **VALID** |
| Proposition 4, Steps 1–6 (two scales, unrelated profiles) | **VALID** |
| Theorem I (a), (b) | **VALID** |
| Corollary J (1), (2): (iii) ⇒ (i), (ii) ⇒ (i), hence (iii) ⇒ (ii) | **VALID** |
| "Direct": no energy (iv), planes, compactness, also in the inputs | **CORRECT** |
| Sections 6, 7, 9 (corrections, inputs, sheet text) | **VALID WITH FIXES** (G1–G5, wording) |
| The question of the source | **ANSWERED for every positive pair**; with part 1 for the range in Section 3. Strict reading: **partial** |

No estimate, exponent or hypothesis in a statement or proof has to be changed.

## 2. What was checked

**Lemma 1.** B^R has vertex sum 2(s−1)p_s (the other terms cancel in pairs), and [I], Theorem 2(b) gives its representation for all 1 < s < d, good or not. (α) is [A2], Lemma 4.3. (β): |k_l| ~ |τ/2|^{−(d+1−s)}, Im log k_l ~ (d+1−s)(s+1)/(2τ). (γ): k_l is smooth and real at 0 for l ≠ 1. Only finitely many l and |τ| ≤ T₀ remain, so constants c_l, N_l without uniformity are enough. For l ≥ L₀ one uses only b_l ≥ 0.

**Lemma 2.** (i) On {p,q > δ ≥ r}: 𝔪 = r, and ∫_{r≤δ}r^{1−s}dν ≤ CΛδ (growth). (ii) Mollification needs B only away from x; dominated by r^{1−s}; Fatou needs b_l ≥ 0. (iii) Discrete scales and the supremum over η: as in [A], Lemma 6.1, with N chosen after N₀.

**Proposition 3.** Theorem A′ of [A2] is linear with constants that depend only on a, b, s, so it can be applied for each t separately, also to f of class C^{N′} (mollify and correct Φ₀, Φ₁ with two fixed forms). I went through the proof of Theorem A′ a second time, since everything rests on it: the cut-off term, the class ℋ, and the smoothness of g_v at y and z also for z → y. No gap. The pairs (t_i < 16δ, 2t_j ≥ δ) contribute CΛ²ν(ℝ^d).

**Step 2.** b^m is odd; exchange of x and z; (z−y)/t = u+e^{−μ}u′. Correct.

**Step 3.** Correct. *A shorter proof (mine), which also makes the limit μ → ∞ unnecessary:* in the variables X = |u|², Y = |u′|², Z = u·u′ of (4.3) the functionals are, for fixed t and t′, combinations of ∫G(ς;X,Y,Z)w(XY−Z²)dXdYdZ with w(D) = D^{(s−3)/2} and D^{(s−3)/2}log D. The map (X,Y,Z) ↦ (X+2ςZ+ς²Y, Y, Z+ςY) has determinant 1 and preserves XY−Z². So these integrals do not depend on ς. At ς = 0 the form is odd in Z, so they are 0 for every ς. Differentiate in ς: they vanish on every 𝒯_k, and on 𝓡 as a difference.

**Step 4.** (4.1): ∇^k(v·∇f) = (v·∇)∇^kf+k∇^kf; both signs are correct. (4.2): correct.

**Step 5.** In I, II, III the profile keeps the index t of the outer scale while the average is taken at t′, τ or σ. This is allowed: Proposition 3 admits any family, and 𝒰_{l,i} contains the supremum over η. After t ↦ τ = te^{−λ} all scales are ≥ δ. The components of both averages in III have the profiles −(ρ^sg)′ρ^{1−s}, with s-weighted integral 0.

**Step 6.** The supports are right (this repairs F1 of my report on [A2]). Each derivative costs at most e^{2μ}; the exponent is s+2N′−K₀−1 ≤ −1.

**Order of the constants.** (s,d) → B, N₀ → N, N₁ → A, N′ (Proposition 3 for the three windows (1/20,3), (1/3,3), (1/5,4)) → K₀ → M₁ → N_* → decay in n → M(s,d). No circle. Everything is polynomial in n, because l ≤ n+K₀ and |P_n^{(j)}| ≤ Cn^{2j}.

**Theorem I.** (a) The squares are added over all m with one ψ; b_t = a_{te^{−μ}} may depend on μ. (b) φ = 0 on (0,δ/2], φ = 1 on [2δ,∞): [A], Lemma 3.1 with δ/2 and b = 4, valid for all s > 0. F″: at most two factors μ. Absorption: ∫|R^s_δν|²dν < ∞.

**Corollary J.** The rescaled measure μ/N has growth C and testing constant C, so ‖T_K‖ ≤ CN. T1 theorem as in part 1.

**Positivity.** The definition is the one of [NF]. The list in the text agrees with [NF], `AUDIT.md`: 1 < s ≤ 13 with every d; d ≤ 50; d−s ≤ 3; the 14 further pairs.

**Direct.** Inputs: explicit operator identities, Plancherel, Gamma functions, and for [NF], Theorem 1, change of dimension and finite exact computations; the T1 theorem. The theorems of [I] that use compactness (4, 5) are not used. The only quantity between S_ν and T_Kν is ∫|R^s_δν|²dν. By other results the boundedness of R^s is equivalent to the energy conditions (iv) for these pairs; this is not used. (For s < 1, in part 1, the density of the Wolff energy did appear.)

## 3. What the sheet may say

With part 1 (0 < s ≤ 1, d ≥ 2) the question is answered
- for every s ∈ (0,d) if 2 ≤ d ≤ 50;
- in every dimension for 0 < s ≤ 13 and for d−3 ≤ s < d;
- for the further pairs of [NF].

It is open for the other pairs with d ≥ 51, s > 13, d−s > 3. The source fixes an arbitrary s ∈ (0,d), d ≥ 2. So N058 is **partial** (`progress: partial`, `result: partial`), not solved. Literature status UNCLEAR, unchanged.

## 4. Fixes (wording)

- **G1 (Section 7, inputs).** Add "[A2], Lemma 4.3 (in Lemma 1, (α))".
- **G2 (Section 6, item 2).** "The exceptional values s_d are covered" holds for s = s_d, and for s = d−s_d if d ≤ 51. For d ≥ 52 the pair (d−s_d,d) is not in the recorded list. Say so, or use Section 5 below.
- **G3 (Section 7, open).** "Steps 1–6 hold (they do not use positivity)": Steps 1, 5, 6 quote Proposition 3 and Lemma 2, which do. Write: "Proposition 3 and Steps 1–6 hold for all s > 1 with 𝒬_δ replaced by Λ²ν(ℝ^d)+Σ_l(1+l)^{−A}Σ_{t_i≥16δ}∫𝒰_{l,i}²dν".
- **G4 (Section 5(a)).** Add "K is real; for complex K take real and imaginary parts".
- **G5 (Section 9).** "for s ≥ 62, d−s ≥ 36 there is none" → "for s ≥ 62, d−s ≥ 36, and for s ≥ 32, d−s ≥ 60, there is none"; "There are M and C" → "There are M and C, depending only on s, d and φ". Add the credits of Section 6.

## 5. Every good pair is positive (closes G2; mine, one check only, not for the sheet)

Let equality hold in the condition for good pairs; then only b₀^R ~ c₀τ⁴ fails. Let λ = Area^{−s−1}λ̃, where λ̃ is a smooth function of the shape, antisymmetric in P, Q, R, with compact support in the interior of the space of shapes, λ̃ ≥ 0 and not 0 for P > Q > R. Then N = L_x(Rλ) is symmetric in y, z and a null form, because L_x(Rλ)+L_y(Qλ)+L_z(Pλ) = 0. (A2) is clear. With t = log(p/q), pq = 1, its multipliers are n_l(τ) = cτ∬Rλ sin(τt)P_l(cos θ)sin^{d−2}θ dt dθ, c > 0. So |n_l(τ)| ≤ C_Aτ²(1+l+|τ|)^{−A}, and n₀(τ)/τ² tends to c′∫λ̃·Area^{d−s−1}(PQR)^{−α}D dA with α = (d−s)/2 and D = R^{1+α}log(P/Q)+P^{1+α}log(Q/R)+Q^{1+α}log(R/P). D > 0 for P > Q > R, since x^{1+α} is strictly convex in log x. So B^R+εN satisfies (A3) for small ε: for l ≥ 1, b_l^R ≥ c(1+l+|τ|)^{−(d+3−s)}τ² absorbs εn_l; for l = 0 use n₀ near τ = 0 and b₀^R away from 0. ∎

## 6. Novelty

- **J(1) as a statement:** KNOWN (Jaye–Nazarov–Tolsa with Mateu–Prat–Verdera and Girela-Sarrión).
- **J(2) as a statement:** KNOWN for s = d−1 — D. Dąbrowski, X. Tolsa, Mem. Amer. Math. Soc. 321 (2026), no. 1634, **Corollary 1.4**, says exactly this; for d−1 < s < d (Jaye–Nazarov–Reguera–Tolsa); and for AD-regular measures and integer s through uniform rectifiability (the preprint that solves N046). For general measures and the other pairs it follows, through (iv), from the results recorded for N041 and N050; not found in the literature. The sheet must cite Corollary 1.4.
- **The direct proofs, Theorem I, Propositions 3 and 4:** NEW AS FAR AS WE CAN TELL.
- *Search (05:34–05:37 PT), in addition to the one in `audit_hostile_A2.md`:* eight arXiv queries, two web searches; arXiv:2612.21895 (14 December 2026, Heisenberg group, AD-regular measures, through geometry): not related.

## 7. Accepted wording for the sheet

*Head line:* "partial: direct proofs of (iii)⇒(i) and (ii)⇒(i), hence of (iii)⇒(ii), for all s ∈ (0,d) if d ≤ 50, and in every dimension for s ≤ 13 and for s ≥ d−3 (and for some further pairs). In (ii)⇒(i) the Riesz transform alone suffices. Open for d ≥ 51, s > 13, d−s > 3 (some of these pairs are also settled)."
(That the Riesz transform suffices was known for s < 1, for s = 1, d = 2, and for d−1 ≤ s < d; credits in the text.)
*Theorem, idea:* Section 9 of the text with G5. Add: "For d ≥ 12 and 3 < s < d−3 the positivity of the representation rests in general on a finite exact computation (problem N041)."
*Obstruction:* as in `audit_hostile_A2.md`, Section 7.
*Not claimed:* anything for the remaining pairs. That some of them have no positive representation limits the method and is no evidence against direct proofs.

## 8. Numerics (evidence only)

- `aud5_steps.py`: the map in Step 3 and the formulas at the vertex y (symbolic); (4.1) for n = 1, 3, k = 1, 2, 3 on power functions; (4.2) for a random point measure in ℝ³ and unrelated profiles, 10 decimal places; the exchange of x and z.
- `aud6_positivity.py`: (i) the multipliers of B^R by direct integration of the kernel agree with [I], Theorem 2(b) for (s,d) = (2,3), (1.5,3), (2.5,4), (3.5,5), l ≤ 6, relative error ≤ 3·10^{−8} (a first run of mine disagreed because of cancellation in floating point for large t; corrected). (ii) For the pairs (6,12), (10,20), (25,50), (13,60), (30,52), which are not good, only finitely many degrees have negative values (l ≤ 0, 1, 30, 26, 32 among l < 80), and (β) holds. (iii) Section 5 for d = 12, 52, 60.
- `aud7_endtoend.py`: Proposition 4 with random unrelated profiles at every scale. Self-similar measure (s = 1.5, d = 2, five generations): the bound holds with a constant that decreases in μ. Unit sphere (s = 2, d = 3): e^μ times the integral stays between 0.16 and 1 for μ ≤ 7.3; so the rate e^{−μ} is right and cannot be improved.
