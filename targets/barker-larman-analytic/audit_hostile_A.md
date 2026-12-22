Curated by Paata Ivanisvili

# N116, real-analytic case: hostile audit A

**Object:** `targets/barker-larman-analytic/constructor_A.md`, md5 73a90dac3fc8c76562d4ef1d615bcf3f (the version of `MAIN_READY.txt`, 02:17 PT). First reading: an earlier state (md5 c3319eee9e6956817ca40877fb88b401); the second, complete reading: the final version. The mathematical sections 0–8 are the same in both. No `blind_*` file of this target was opened.
**Time:** 22 December 2026, 02:09 PT to the time at the end of the file. **Code:** `code_audit_A/` (own code, written before the constructor's programs were opened).
**Disclosure:** the auditor wrote the C^∞ case [P] (`paper/barker-larman-counterexample`), but had no part in the analytic proof.

STATUS: FINAL.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem A** (real-analytic bodies, all even N ≥ 4, p coprime to N, all k, ε) | **VALID** |
| **Addendum** (fixed complex strip, size Cδ, distance ≥ cδ) | **VALID** |
| **Corollary B** (centrally symmetric pairs near every disc of radius r ≥ 1) | **VALID** |
| Section 3 (Proposition P implies Theorem A; Lemma 3.1; formulas (3.3)) | VALID |
| Lemma R (reference loops, time shift (4.2), error (4.3)) | VALID |
| (5.1), Lemma L (one correction for both loops and all frequencies) | VALID |
| Section 6 (Newton iteration), Proposition P | VALID |
| Quoted parts (Q1), (Q2) of [P] | quoted correctly, hypotheses satisfied |
| Novelty | NEW AS FAR AS WE CAN TELL |

No mathematical fix is required. One sentence has to be corrected (Section 7). I tried to break the theorem in the ways of Section 3 and did not succeed.

---

## 1. The four points named in the task

**1.1. Is the functional equation solvable in analytic functions? Small divisors?** There are none. For an approximate pair of loops with residual ε the linearized equation is q(x) − q(x−1) = r(x), z(x+1) − z(x) = q(x)/𝖯(x), with r = y'(ν(y) − ε) = O(ω³). It is solved by sums along the orbit, without division by 1 − e^{2πikκ}. The only obstruction is the 1-periodic function Σ_n r(x+n). Its k-th Fourier coefficient is ∫r e^{−2πikx}dx, so there are two conditions for each k (one for each loop) and one unknown function V₁. The proof meets all of them at once with poles of V₁ on two arcs. I recomputed the operator:

* A pole of 𝖪(y_σ(x), y_τ(ξ))y_τ'(ξ) lies at x = ψ_{στ}(ξ) and has the residue y_τ'(ξ)/y_σ'(ψ_{στ}(ξ)) = ψ_{στ}'(ξ). Moving the path down gives −2πi ψ_{στ}'(ξ)e^{−2πikψ_{στ}(ξ)}.
* After the normalization by e^{2πkh_σ} the block of the own loop is exactly the identity, because ∫χ(s)e^{2πi(j−k)s}ds = 1 for j = k and 0 otherwise.
* The other block has the size exp 2πk[(h_σ − h_τ) + Im(ψ_{στ}(ξ) − ξ)]. With h_− − h_+ = ½b₀τ_* this is exp 2πk(0.5 − 1)b₀τ_* for (σ,τ) = (−,+) and exp 2πk(−0.5 + 0.27)b₀τ_* for (+,−), up to O(δ). Both are ≤ e^{−2πk𝗆}, 𝗆 = b₀τ_*/10. So for every k the 2×2 system has the form (1 ε; ε' 1) with |ε|, |ε'| ≤ e^{−2π𝗆} < 1, and the inverse is bounded independently of k and δ.

For large k the system becomes diagonal, so high frequencies are harmless; the worst case is k = 1, where the determinant is about 4π𝗆, small but absolute.

**1.2. Loss of analyticity width.** The step j loses 4d_j = 4·2^{−j}d₀ in the variable x. The total loss is 8d₀ ≤ ½, while the strips have the half-width τ_*/δ. The price of one step is (δd_j)^{−a} with an absolute exponent a, against e_j² ; with e_j = δ^B2^{−Bj} and B > a this is ≤ e_{j+1}. The final width is ≥ τ_*/(2δ), and φ is analytic in |Im u| ≤ ρ₀, ρ₀ absolute.

**1.3. Convexity; the disc inside; the bodies are different.** R − tan β is O(δ) on a complex neighbourhood of ℝ of fixed width (Section 3.4 with (3.3)), so it is O(δ) in C², and (Q1) gives positive curvature and B ⊂ int K. R(ϖ/2) − R(3ϖ/2) ≥ cδ gives Rot K ≠ K. Both follow from (ii) of Proposition P; I recomputed the constant 4δ/N.

**1.4. Exact equality of the chords.** Both loops belong to the same function φ, exactly, in the limit j → ∞. So the graph of R is invariant under F_f with f of period ϖ, and [P, Theorem 2] gives ℓ_K = ℓ_{Rot K} for all tangent lines. No approximation remains.

---

## 2. Line-by-line check

*Section 1.* (1.2), (1.3) recomputed. (1.4): sinh(a+ib) and cosh(a+ib) with |b| ≤ 0.3; the exponents combine to |a+b| + |a−b| − 2|a| ≥ 0. 𝗉 maps the strip onto 0 < Re u < ϖ.

*3.1.* Signs of U and L, F_f moves (y_−(x),U) to y_−(x+1) and (y_+(x),L) to y_+(x−1). Correct.

*Lemma 3.1.* (a) d_k = (1−λ^{k−1})(1−λ^{k+1}), μ_k/d_k ≤ 2/κ, contraction in ν; only φ(u) − φ'(0)u = O(δ²|u|³) is used, so an even part of φ is allowed. (b), (c): conjugation by −id. (d) r_{n+1} = (λ^{−1} + O(ε'))r_n, so r_n → 0 forces r_n = 0. This is a complete replacement for the stable manifold theorem.

*(3.3).* All four cases recomputed; the two formulas on the left and on the right of each fixed point agree. Checked numerically for a φ that is not odd (Section 4, test 3).

*3.4, 3.5.* The image of a disc under h contains a disc of absolute radius, since |h' − h'(0)| ≤ ½|h'(0)|-type bounds hold with absolute constants; the extensions agree on real intervals. The strip for ρ_K: contraction for u = φ − arctan R(u). Correct.

*Lemma R.* h₁ recomputed from the second-order expansions of F̂ and of the flow; P = cos(Ny/2) − (σ/6)tan β·𝔰, ∂_QG/𝔰 = cos(Ny/2) − (σ/2)tan β·𝔰, P₁ = (σ/3)tan β·𝔰 + O_A(δ). The multipliers at the two fixed points agree by periodicity and trace 0, for the two signs by F̂_−(−z) = −F̂_+(z). (4.7) has an absolute constant because P₁ − P₁(0) vanishes at both ends. (b): t_−(T) − t_+(T) = −⅔δ tan β(𝗉(T) − ϖ/2). (c): the double zeros at both ends are obtained by the factor 1+μ, the same for both signs.

*(5.1).* Im 𝗉(t−iη) = (4/N)∫₀^η cosh 2t cos 2s/(cosh²2t − sin²2s)ds; at t = 0 this is ≥ 4η/N, at t = 1 the quotient is ≤ 3.7622/(14.154 − 0.04) = 0.2666.

*(5.4)–(5.6).* (C1) changes y_σ(x) − y_σ(ξ) by at most 2δ⁴min{1,|x−ξ|}, which is δ³ times the lower bound. (5.6): in both cases the pole seen by the other loop lies at least 𝗆 below −h_σ.

*Lemma L, Step 3.* 𝖣_{σσ} is analytic at x = ξ although ξ lies on the line of integration: both terms have the residue 1. *Step 4.* 𝖤_σ is used on the boundary of S_σ(H), distance d below the arcs. *Step 5.* V₂ is given by one formula outside the arcs, so it is single-valued; there is no monodromy problem when the discs around y_+(x) and y_−(x) are combined.

*Section 6.* Mean value: ∫y'[Γ_σ(Δ(x)) − Γ_σ(Δ(x−1))]dx = −∫Δ'Γ_σ(Δ)dx = 0 and ∫y'φ^j(y)dx = 0, for *approximate* loops too. The identity y'(ℒy₁ − zε') = r and the formula for ε^{j+1} recomputed. The first bracket needs φ^j in discs around all earlier loops: S_σ(H_j) ⊂ S_σ(H_i − 4d_i) for i < j. (C2) for the new pair: telescoping sum, H_{j+1} − d_{j+1} ≤ H_{i+1} − d_{i+1} for all i ≤ j. Correct.

*Order of the constants:* (N,p) → r₀, τ_* → 𝖽, 𝗆, d₀ → the constants and the exponents a of Lemma L and Section 6 → B = A → δ₀. There is no circle: C_A enters Lemma L only through C_Aδ.

## 3. Attempts to break the theorem

1. *Two loops, one function.* The two strips have different widths (H and H+𝖽). I checked that at every step 𝖤_− is available in the wider one: V₁∘y_− is analytic in S_−(H−2d), because the arc 𝒜_+ is seen by y_− below −h_−.
2. *Behaviour at the ends.* Near the fixed points everything is measured relative to ω. The zeros of order 4 of V₁ give ν = O(ω³), so y₁ = O(ω), and the monotonicity and the limits 0, ϖ survive.
3. *The zero mode.* A non-zero flux would destroy the scheme. It vanishes identically (see Section 2); numerically the relative mean value is 10⁻¹⁸ to 10⁻¹⁰ (rounding).
4. *Wrong sign or size of the shift.* The margins in (5.1) are 0.4b₀τ_* and 0.13b₀τ_*; a wrong constant in (4.2) would matter. Test 4 shows that the constant is exactly ⅔.
5. *Ushiki's theorem.* S. Ushiki, *Sur les liaisons-cols des systèmes dynamiques analytiques*, C. R. Acad. Sci. Paris Sér. A 291 (1980), 447–449: an analytic diffeomorphism of the plane that extends to an automorphism of ℂ² has no saddle connections. This is the only general obstruction to analytic separatrix connections that I know. It does not apply: F_f contains arctan and does not extend to an automorphism of ℂ². The constructor does not claim that f is entire.
6. *Neighbouring cases.* For tan β = 0 the shift vanishes and Lemma L fails, as it must. For odd N the reduction (Q1) is not available. So the argument does not prove a false statement that I know.
7. *Consistency with [P] and the older results.* ∂K and ∂Rot K meet in exactly N points, N even.

## 4. Own numerical tests (`code_audit_A/`; evidence only)

| File | Test | Result |
|---|---|---|
| `scheme.py` | The whole scheme of Sections 4–6 in 80-bit arithmetic: approximate loops with a residual of size δ³–δ⁴, poles on the two arcs, one V₁ for both loops, Newton steps on lines in complex time that approach the real axis | own block: identity up to 10⁻⁹; k = 1 entries of the other blocks 0.61–0.95, as predicted by (5.1); residual (weighted with ω⁻², both loops together): N=4, p=1, δ=0.1: 1.2·10⁻³ → 2.2·10⁻⁵ → 2.7·10⁻⁹ → 5·10⁻¹⁵ (rounding); (6,1), δ=0.1: 5.7·10⁻⁴ → 1.0·10⁻⁵ → 1.1·10⁻⁹ → 4·10⁻¹⁵; (8,3), δ=0.05: 1.1·10⁻⁵ → 6.1·10⁻⁸ → 9.3·10⁻¹³ → 3·10⁻¹⁵ (all in `output.txt`) |
| `body.py` | The body from these loops; the chords found by intersecting L_v with the curve | max\|ℓ_K(v+2π/N) − ℓ_K(v)\| = 1.3, 1.1, 1.8 (·10⁻¹⁵) for (4,1), (6,1), (8,3), while max\|R − R(·−2π/N)\| = 0.20, 0.089, 0.17 and ℓ_K varies by 3·10⁻³, 6·10⁻⁴, 2·10⁻³; curvature factor ≥ 0.51; \|x(u)\| ≥ 1.13; the harmonics of R decay geometrically down to 10⁻¹⁴ or less |
| `lemmas.py` | (4.4); (3.3) for a φ that is not odd, both fixed points; (5.1) | F̂ − Φ₁ = O(δ³); invariance to 10⁻⁴¹, multipliers λ and λ^{−1}; ratios 1.0000–1.007 and 0.264–0.266 |
| `drift.py` | Is ⅔ the exact constant in (4.2)? Order in δ of the residual of 𝗉(T), T with the drift multiplied by c | order 4.00 for c = 1, order 3 for c = 0.9, 0, −1; both signs; (4,1), (6,1), (8,3), (10,3) |
| `cross.py` | The cross blocks 𝖮 in (5.9) from the formula for t_σ, k, j ≤ 12, δ = 0.1 to 0.00625, τ_* = 0.05 and 0.1, (4,1), (6,1), (8,3), (12,5) | ℓ¹ norms 0.77–0.97, all below the bound e^{−2π𝗆} (0.95–0.98) and < 1; the part off the diagonal k = j is O(δ), as claimed |

The statements of Section 9 of the report agree with `code_A/output_iteration.txt`.

## 5. Quoted results

(Q1) is [P, Lemma 2.1 and Theorem 2], (Q2) is [P, Lemma 9.1 with its proof]; I compared both with `main.tex`, md5 c9571e2afa4d85a2b49484b9a7139d30. The functions h_i do not depend on δ and are real for real arguments, as stated in (Q2): this is in the proof, not in the statement of Lemma 9.1.

## 6. Literature

*Searches (22 December 2026, 02:15–02:45 PT).* arXiv: "Barker" and "Larman" (8 hits, newest 2612.32525), "tangent chords" / "non-central sections" (12), separatrix, homoclinic or heteroclinic connections of area-preserving or twist maps (2); zbMATH and web for prescribed separatrix connections and for a planar pair. No planar pair besides [P]. The counterexamples of 2026 in ℝ³ (S. Chen), in ℝ⁴ (J. Haddad, arXiv:2612.32525) and an unrefereed manuscript for all n ≥ 4 have real-analytic boundaries, but there one of the bodies is a ball, which is impossible in the plane.

*Credit.* The description of Berger–Turaev (2019, Section 5) in the final version is right (I compared it with their Proposition 5.1 and Lemmas 5.2, 5.3; the corrigendum of 20 November 2026 in the arXiv version repairs a detail of that section and does not matter here). One work should be added: P. Berger, *Coexistence of chaotic and elliptic behaviors among analytic, symplectic diffeomorphisms of any surface*, J. Éc. polytech. Math. 10 (2023), 525–547. Its Corollary B gives a real-analytic area-preserving map of the disc with four pairs of unbroken separatrix connections, each pair between two saddles. The method is a surgery on surfaces (blow-up, quotient, blow-down). It says nothing on maps of the form F_f with a prescribed twist, so it does not give Theorem A, but one must not write that analytic maps with two unbroken connections are new. A preprint of Y. Lu (15 December 2026, unrefereed) on analytic maps with positive entropy does not restore connections.

**Novelty verdict:** Theorem A and Corollary B are NEW AS FAR AS WE CAN TELL. As far as I can see the method is new as well: two separatrix connections are closed by one analytic function of one variable, with poles at two places whose effects are separated by the time shift between the two connections. Known: the interpolating Hamiltonian; the reduction to a twist map ([P], after Barker and Larman); analytic area-preserving maps with pairs of unbroken connections (Berger 2023).

## 7. Required and optional changes

**Required (wording, no effect on the proof).**

* **F1.** Section 1: "Cauchy's estimate is always used on discs of radius at most 1 in the variable x" is not true in Section 3.4 (variable s = δ(x − x₁), radius c₅) and in Step 2 of Lemma L (radius c/δ). New: "In Sections 5.3 to 6 Cauchy's estimate in the variable x is used on discs of radius at most 1; on such discs ω (defined in Lemma R) changes by a bounded factor."

**Recommended.**

* **F2.** Section 10: add the credit to Berger (2023), see Section 6.

**Optional.** (a) Mention Ushiki's theorem (Section 3, item 5) and why it does not apply. (b) Theorem A implies [P, Theorem 1], and its proof uses only Sections 2–4 and Lemma 9.1 of [P]; this is a second, independent proof of the C^∞ case.

## 8. Wording that I accept for the record

> **Theorem.** Let N ≥ 4 be even, 1 ≤ p < N/2 coprime to N, β = πp/N. For every k ≥ 2 and ε > 0 there is a convex body K ⊂ ℝ² such that (a) ∂K is a real-analytic curve with positive curvature and K is invariant under the rotation by 4π/N; if 4 | N, then K = −K; (b) ‖ρ_K − sec β‖_{C^k} < ε and B ⊂ int K; (c) K and its rotation by 2π/N have chords of equal length on every tangent line of the unit circle; (d) K is different from its rotation by 2π/N.
>
> The bodies can be taken from a family K_δ, 0 < δ ≤ δ₀, whose radial functions extend holomorphically to one strip |Im φ| < ρ₁ with |ρ − sec β| ≤ Cδ there, while the largest difference between the radial functions of K_δ and of its rotation is at least cδ (c, C, ρ₁, δ₀ depend on N and p only).
>
> **Corollary.** For every r ≥ 1, k ≥ 2, ε > 0 there are two different convex bodies K₁, K₂ with equal chords on every tangent line of the unit circle, K_i = −K_i, with real-analytic boundaries of positive curvature, B ⊂ int K_i and ‖ρ_{K_i} − r‖_{C^k} < ε; K₂ is a rotation of K₁.

*Not to be written:* central symmetry for N ≡ 2 modulo 4 (there Rot K = −K ≠ K); explicit bodies or constants; anything on pairs that are not rotations of each other; "algebraic" or "entire".

*Still open:* a description of all pairs; two bodies with equal tangent chords that are not congruent by a rotation about the origin; an exact pair near the certified near-counterexamples of `targets/barker-larman-planar`.

## 9. The paper

The result settles the first open question of Section 1.5 of [P]. A draft of a section "Real-analytic bodies" with complete proof was written from the final text of the constructor; it uses from [P] only Sections 2 and 3, Lemmas 4.1 and 9.1. Statements in [P] that have to change if it is added: abstract, Sections 1.2, 1.4 (last sentence of the idea of the proof), 1.5, Organization.

End: 22 December 2026, 02:49 PT.
