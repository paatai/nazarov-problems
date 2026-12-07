# Paper audit 1 — `paper/large-spaces/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; no other paper audit read). Date: 2026-12-07.
Version audited: `main.tex` (64 399 bytes) and `main.pdf` (443 991 bytes, 13 pp.), both dated 2026-12-07 00:46 UTC.
Sources used (all in /tmp, not in the repository): Nazarov, `coe.tex`, the archived copy of 22 March 2023 at the URL cited in
the paper (989 lines); Ball, `handall.pdf`, the archived copy of 15 October 2008 at the URL cited in the paper; the arXiv page of
Verreault's survey. Verification record read: `targets/large-spaces/AUDIT.md`.

## Summary

The paper studies two questions that Nazarov states in *The Bang solution of the coefficient problem*:
- Q3 (called Question 1.2 in the paper): the old "duality" conjecture, which says that X is large if and only if the dual
  condition (D) holds. Nazarov says that he and many others believe it is false.
- Q4 (called Question 1.3): must a space that is large with respect to every finite subsystem, with a uniform norm bound, be large?

The paper settles neither question and says so plainly in the abstract, in §1.3 and in §7. Its main results are:
- an exact splitting, Q3 ⇔ (Q4 and FD-Q3) (Theorem 1.5), where FD-Q3 (Question 1.4) is a question about finite-dimensional
  convex bodies;
- positive cases of FD-Q3 (Theorem 1.6) and of Q4 (Theorem 1.7);
- a "sections principle" (Theorem 5.3) with a new (1+ε)M proof;
- a conditional link with K. Ball's 2001 cotype-2 question (Proposition 6.1).

I checked every proof line by line. Every claim is correct. I found one genuine gap, in the proof of the second statement of
Proposition 5.1(b): a compactness (or constant-loss) step is missing. The statement is true, and one sentence closes the gap. All
quotations of Nazarov and Ball are verbatim, and all line numbers are correct; one small imprecision in an "omitting lines" range
is noted below. The paper compiles cleanly to 13 pages, the metadata is correct, and the writing rule is respected.

## FINAL VERDICT: PASS WITH MINOR REVISIONS

The single required mathematical change is R1 below; R2 and R3 are one-phrase precisions.

## 1. Mathematical correctness (line by line)

### 1.1 Definitions, compared with the source
- "Large" (§1.1): the paper's quotation is verbatim from `coe.tex` lines 48–53 (Part 1).
- Definition 1.1(ii), condition (D_c): matches the conjecture exactly (lines 72–77): b_j > 0, Σ b_j² = 1, ‖f‖_X = 1,
  Σ b_j |(f,ψ_j)| ≥ c. The remark that ‖f‖ = 1 may be replaced by ‖f‖ ≤ 1 is correct, because f ≠ 0 and normalizing only
  helps.
- Definition 1.1(iii), "finitely C-large": a faithful reading of "large with respect to all finite subsystems … with uniform
  estimate for the norm" (lines 634–637). Leaving the coefficients off J unconstrained is the natural reading, and the paper says
  explicitly that this is its reading.
- C-large (Definition 1.1(i)) is the uniform version of "large". Nazarov's remark (lines 58–68) says that largeness implies
  uniform largeness.
- Coefficient body K = Φ(B_X) (§1.3, §2): convex, symmetric, contained in the unit ball of ℓ²(I) by (2.1). The equivalences
  (2.2)–(2.4) are correct; for (2.3) the normalization argument is given.
- L(K) and d(K) (§1.2): well defined. For compact K, C-large ⇔ L(K) ≤ C and (D_c) ⇔ d(K) ≥ c (§3.1). The statement that
  "d(K) ≥ c means domination of c·a by convex combinations of |v|" is Lemma 3.1(b), which I checked.
- The Banach reading of Q3 and Q4 is well argued from the source: "some other space of functions" (lines 37–38); completeness is
  used in the de Leeuw–Kahane–Katznelson (DLKK) iteration (lines 148–150, quoted correctly); and "the space C(T) is complete"
  appears in the second quotation (line 631). The reading is also forced by Proposition 3.7.

### 1.2 Largeness is automatically uniform (Lemma 2.1, Corollary 2.2): correct
- N is 1-homogeneous and monotone, and a ≥ 2^{-k} a^{(k)} gives N(a) ≥ 2^k.
- Starting the series at k = 1 makes ‖ã‖₂ ∈ [1/2, 1], so a = ã/‖ã‖ ≥ ã. Nazarov's version starts at k = 0 (line 65) and then
  claims Σ a_j² ≤ 1, which is false: the norm can be close to 2. The paper fixes this tactfully ("we start the series at k = 1").
- λK ⊂ CK for λ < C uses 0 ∈ K. Corollary 2.2 is trivial and correct.
- Credit to Nazarov is correct: this statement is KNOWN.

### 1.3 Reduction Q3 ⇔ FD-Q3 and Q4 (Theorem 1.5): correct, with all the constants as required
- Lemma 3.3 (= Theorem 1.5(b)): finitely C-large ⇒ (D_c) only for c < 1/C (choose J with ‖b1_J‖ ≥ cC). This is the correct
  constant: (D_{1/C}) is not claimed, except trivially when I is finite.
- Lemma 3.2 (φ*):
  - φ* is nonincreasing; φ*(c) ≥ 1/c, witnessed by K = [−c, c].
  - The rescaling step is correct: L(K) = (c/d)L(K′) ≤ L(K′) because c/d ≤ 1.
  - So FD-Q3 holds with some φ ⇔ φ* < ∞, and φ* is automatically nonincreasing. This resolves the audit's "take φ
    nonincreasing" fix.
- Lemma 3.4 (projections): correct. The perturbation b^δ = (1−δ²)^{1/2} b + δe ∈ S₊(I) loses at most 2δ, because
  Σ_{j∉J} e_j|v_j| ≤ 1. Compactness of K_J comes from finite dimension.
- Proposition 3.5: correct, with C′ > C, i.e. finitely C-large for every C > φ*(c), not for C = φ*(c).
  - Here t = C/φ*(c) > 1, and tu ∈ C·cl P_J(K).
  - The coordinatewise approximation within (t−1)·min_J a_i gives |C v_j| ≥ a_j.
- Proposition 3.6 (gluing): correct.
  - The gauge of a compact convex symmetric K_n that spans V_n is a norm with closed unit ball K_n.
  - V is an ℓ²-sum of finite-dimensional spaces, hence reflexive.
  - B_V is ℓ²-closed (Fatou), using that convergence in ℓ²(I_n) is convergence in the finite-dimensional V_n.
  - (D_c): blocks β_n w_n give ‖y‖_V ≤ 1 and Σ b_j|y_j| ≥ c.
  - Non-largeness: the block-n restriction of a C-large solution of α = (1−δ²)^{1/2} a + δe gives λ_a(K_n) ≤ C(1−δ²)^{−1/2} < 2C,
    a contradiction.
  - The realization (Lemma 2.4) with e_j = ψ_j is correct. The ℓ²-sum claim holds: X ∩ span{ψ_j : j ∈ I_n} = U(V_n).
- Proof of Theorem 1.5(a), (c), (d): the logic is complete in both directions.
  - (⇒): Q3 ⇒ Q4 via (b); Q3 ⇒ FD-Q3 via (c), since L²[0,1] is an admissible L²(T).
  - (⇐): (D_c) and φ*(c) < ∞ ⇒ finitely C-large (Proposition 3.5) ⇒ large, by J = I if I is finite, or by Q4 if I is infinite.
  - (d) uses Proposition 5.1(c), which is correct.
- Remark 2.5 (Bessel → orthonormal via the quotient norm on E = Φ(X)): correct. {‖v‖_E < 1} ⊂ K ⊂ B_E ⊂ (1+δ)K, and largeness,
  (D) and finite largeness transfer, with constants changing by factors 1+δ. This resolves the audit fix "needs the quotient norm".
- Lemma 3.1 (convex combinations): correct.
  - Solidity of conv Sol(K) uses the τ_j trick; solidity of the closure W uses the min(x, w_n) trick.
  - In the Hahn–Banach step, θ ↦ θ⁺ is justified by w·1_{θ>0} ∈ W.
  - The final perturbation into S₊(I) uses continuity of s_K.
  - In (b), Sol(K) is compact, then Carathéodory applies with m+1 points.

### 1.4 FD-Q3 for special classes (Theorem 1.6): correct
- (a) Unconditional bodies: an unconditional K is solid (the cube [−1,1]^m is the convex hull of its vertices). Together with
  Lemma 3.1(b) this gives d·a ∈ K, so L ≤ 1/d, and L ≥ 1/d by (3.1). So L = 1/d. The inradius remark is correct.
- (b) Ellipsoids, upper bound L ≤ d^{−2}: Bang's sign-maximization argument, checked.
  - Flipping ε_i gives ε_i⟨w, φ_i⟩ ≥ a_i‖φ_i‖² ≥ a_i d², with ‖φ_i‖ = s_K(e_i) ≥ d by (4.1).
  - Also ‖w‖ ≤ ‖A^T(εa)‖ ≤ 1.
- (b) Example:
  - A is an isometry, because Σ_{j=1}^m cos(2πj/m − 2α) = 0 for m ≥ 2.
  - d(K) = (2/m)^{1/2}: the upper bound comes from e₁ by continuity, the lower bound from the expectation over random signs.
  - θ_j = πj/m runs over all multiples of π/m mod π, so some |cos(θ_j − α)| ≤ sin(π/2m). This gives r ≥ √2·m/π, i.e.
    L ≥ (2√2/π) d^{−2} ≈ 0.900 d^{−2}.
  - The consequence (4.3), φ*(c) ≥ (√2/π)c^{−2} with m = ⌊2/c²⌋ ≥ 2, is correct.
  - Attribution checked: Nazarov's Remark 1 is at lines 335–370 (Part 2), with ψ_j = √(2/n)(cos πj/n, sin πj/n) on the
    two-point probability space. These are exactly the coordinates used in the paper. Nazarov's conclusion there is
    ‖F‖_p ≥ (1/π)β^{−2}. "Rescaled" is accurate.
  - The paper does not repeat the wrong constructor claim (constructor §6.4).
- (c) Images of L^p-balls, 2 ≤ p ≤ ∞: correct.
  - K is compact (weak, resp. weak*, compactness of the ball). s_K(e_j) = ‖ψ_j‖_q, so ‖ψ_j‖_q ≥ d(K).
  - Nazarov's theorem then applies with β = d(K).
  - Citation checked: the theorem is stated in Part 2, lines 326–334, for a probability measure, a Bessel system
    (lines 302–305), 2 ≤ p ≤ ∞ and (B_p): ‖ψ_j‖_q ≥ β. The bound is ‖F‖_p ≤ (3π/2)^{1−2/p} β^{−2} ≤ 5β^{−2}. Equation (1.2)
    reproduces it exactly.
  - The comparability remark d(K) ≍ min‖ψ_j‖_q (via cotype 2 of L^q, 1 ≤ q ≤ 2) is correct. So is the conclusion that for
    X = L^p, (D) ⇔ inf‖ψ_j‖_q > 0, so that the conjecture holds there by Nazarov's theorem.

### 1.5 Finite largeness ⇒ largeness in special cases (Theorem 1.7, Propositions 5.1–5.2)
- Proposition 5.1(a): correct (weak compactness of C·cl K; coordinates converge weakly).
- **Proposition 5.1(b), second statement ("if cl K is C-large, then X is finitely C′-large for every C′ > C"): the statement is
  true, but the proof has a gap** (required change R1).
  - The proof says "let a ∈ S₊(J), and take u ∈ C·cl K with |u_j| ≥ a_j for j ∈ J".
  - But C-largeness of cl K is defined only for a ∈ S₊(I). For J ≠ I, an element of S₊(I) cannot dominate a on J, because its
    J-part has norm < 1.
  - The missing step: apply C-largeness to (1−δ²)^{1/2} a + δe ∈ S₊(I), and pass to a weak limit point as δ → 0, using weak
    compactness of C·cl K. Alternatively, absorb the factor (1−δ²)^{−1/2} into C′ > C.
  - This statement is used in the paragraph after Proposition 5.1 ("finitely C-large for some C ⇔ cl K is large"), so it should
    be fixed. The fix is one sentence (R1).
- Proposition 5.1(c): correct.
  - If B_X is L²-closed, it is weakly compact, so K = Φ(B_X) is weakly compact, hence closed.
  - For the ℓ²-sum, the Fatou argument of Proposition 3.6 applies.
- C(T) paragraph: correct.
  - Truncation is 1-Lipschitz, so the unit ball of C(T) is L²-dense in that of L^∞ (compare lines 645–646).
  - The coefficient body of L^∞ is weakly compact, since Φ is weak*-to-weak continuous.
  - Nazarov's direct proof is at lines 639–709. Both line ranges are correct.
- Proposition 5.2 (solid bodies): correct.
  - Solidity of K passes to the quotient norm ‖·‖_E.
  - On finitely supported vectors, ‖u‖_E ≤ C‖u‖₂.
  - Truncations of a ∈ ℓ² are Cauchy in E, and the limit is identified through ‖·‖₂ ≤ ‖·‖_E.
  - The ideal-property example (disjoint A_j) and the lattice-norm example are correct.

### 1.6 Sections principle (Theorem 5.3), new (1+ε)M proof: checked in full, correct
- Construction:
  - The order of choices is N_k first, then η_k (which depends on N_k), then u^k and g_k.
  - There is no circularity. Every choice is possible: tails of ℓ² vectors; density of K in cl K for g_k.
  - t^k > 0 on B_k, so the hypothesis applies to t^k/‖t^k‖ ∈ S₊(B_k).
- Norm estimate:
  - ‖t¹‖ ≤ 1+ε, because c¹ = 0.
  - For k ≥ 2: ‖a1_{B_k}‖ ≤ ε^{k−1} by (5.1) at step k−1.
  - Also ‖c^k‖ ≤ ‖(ΦG_{k−2})1_{(N_{k−1},∞)}‖ + ‖r^{k−1}‖ ≤ ε^{k−1} + η_{k−1}. This uses that u^{k−1} vanishes beyond N_{k−1}
    and (5.1) at step k−1.
  - Hence Σ‖F_k‖ ≤ M(1+ε)(1 + 2ε/(1−ε) + Σ_k η_k) ≤ M(1+ε)(1+5ε), using η_k ≤ 2^{−k}ε (since a_j ≤ 1) and 2ε/(1−ε) < 4ε for
    ε < 1/2.
  - So the series converges in the Banach space X, and Φ commutes with the sum.
- Coefficients, for j ∈ B_k:
  - (ΦF)_j = c^k_j + u^k_j + Σ_{i≥k} r^i_j: the earlier blocks sum to c^k_j, and u^i_j = 0 for i > k.
  - Since j ≤ N_k ≤ N_i, we have η_i ≤ 2^{−i}ε a_j, so Σ_{i≥k} |r^i_j| ≤ εa_j.
  - Hence |(ΦF)_j| ≥ (1+ε)(a_j + |c^k_j|) − |c^k_j| − εa_j = a_j + ε|c^k_j| ≥ a_j.
- Conclusion: X is M′-large for every M′ > M. The adaptive target a + |c^k| is what removes the constant loss (8M in the
  constructor's version). The proof is complete.
- The remark that the proof needs intervals not starting at 1, and that the initial-interval version is unknown, is consistent
  with the blind reconstruction (`AUDIT.md`, R5).
- Corollary 5.4 (bounded coordinate projections): correct. P = P_q − P_{p−1} maps cl K into 2M₁ cl K (convexity and symmetry;
  P₀ = 0), which gives M = 2M₁C. The operator criterion is correct (P_N is continuous).
- The consequence stated after the proof of Theorem 1.7 is a correct contrapositive: a Q4 counterexample has a body that is
  neither closed nor solid, and some interval section fails to be M-large for every M and every enumeration.

### 1.7 Normed-space reading of Q3 is false (Proposition 3.7): correct
- The span of an infinite orthonormal system with the L² norm satisfies (D_c) for all c < 1 (and not (D₁)), and it is finitely
  1-large.
- It is not large, because every element has finitely many nonzero coefficients.
- I infinite is assumed in the statement.
- Remark 3.8 (one DLKK scale gives (D_c) with c = (1−Δ₀)/A₀): correct, using (g, G) = 1 − (h, G) ≥ 1 − Δ₀. The citation
  "lines 101–110 and 193–195" is correct.

### 1.8 Link with K. Ball's 2001 question (Proposition 6.1, Remark 6.2): correct
- Reference checked: Ball, *Convex geometry and functional analysis*, Handbook of the Geometry of Banach Spaces I (2001),
  161–194. In the posted version the passage is in §3.4 "Related results and open problems". The quotation is verbatim, including
  "Nazarov's Theorem and Bang's Lemma show, respectively", the strict inequality |φ(x_i)| > w_i, and "A natural guess would be
  'Spaces of cotype 2.'".
- Proof of Proposition 6.1:
  - K_n ⊂ B₂ⁿ by the upper 2-estimate.
  - s_{K_n}(b) = M^{−1} max_ε ‖Σ ε_i b_i z_i‖ ≥ M^{−1}(E‖·‖²)^{1/2} ≥ 1/(M C_Z), by cotype 2 and ‖z_i‖ = 1. So d(K_n) ≥ c.
  - L(K_n) ≤ φ*(c) gives φ_n with the stated norm bound.
  - A weak* cluster point (Banach–Alaoglu; a cluster point suffices even for non-separable Z) keeps |φ(z_i)| ≥ w_i.
  - The passage to Ball's strict inequality and arbitrary square-summable (w_i), via 2|w_i| + 2^{−i}, is correct.
  - The implication "FD-Q3 positive ⇒ every cotype-2 space has property (B)" is therefore correct, and it is only one half of
    Ball's guess. The paper says so ("We do not consider whether it is necessary").
- Remark 6.2: correct.
  - Θ is weak*-to-weak continuous, because Σ y_i z_i converges by the upper estimate.
  - B_V = Θ(M^{−1} B_{Z*}) is weakly compact, hence ℓ²-closed, so X_V has an L²-closed ball.
  - (D) holds by truncation of the computation.
  - Largeness of X_V is equivalent to Ball's conclusion for (z_i).
  - Hence the cotype-2 case of Ball's question is a special case of Q3 for L²-closed balls, and Theorem 1.5(d) gives the same
    implication.

### 1.9 Minor mathematical precisions (not errors)
- The statement "Always L(K)d(K) ≥ 1" (§1.2 and (3.1)) involves 0·∞ when d(K) = 0. In that case L(K) = ∞, since d ≥ 1/L.
  Better: "L(K)d(K) ≥ 1 whenever d(K) > 0" (R3).
- Remark 2.3: "s_{K_X} ≥ c on S₊(I) … says sup_ε ‖Λ_{ε,b}‖ ≥ c‖b‖₂ for all b ≥ 0". The extension from S₊(I) to all b ≥ 0 uses
  homogeneity and the Lipschitz continuity of s_K shown just before. This is fine as written.

## 2. Quotations, locations, citations, attributions
- Definition of "large": verbatim, lines 48–53. ✔
- Q3 (conjecture and comments): verbatim, lines 70–100, including Nazarov's "not ?" spacing and his "then" for "than". ✔
  - The paper says "omitting lines 86–96". In fact the quoted sentence "In most cases … this dual problem exists." ends in the
    middle of line 86, and the omission starts there ("An interesting exception …") and runs to line 96. Write "omitting the end of
    line 86 and lines 87–96", or "omitting part of lines 86–96" (R2).
  - The summary of the omitted part (U(T), sup‖ψ_j‖_∞ < ∞, "only a very little bit easier then …") is accurate.
- Q4: verbatim, lines 622–637, in Part 3 under "From boundedness to continuity" (heading at line 621), immediately after the proof
  that L^∞(T) is large (line 620). ✔ The direct C(T) proof follows at lines 639–709. ✔
- Other locations, all correct ✔:
  - Part 1, lines 37–39, 58–68, 101–110, 110–150, 148–150, 193–195.
  - Part 2, Remark 1, lines 335–370.
  - Part 3, lines 645–647.
  - Part 5, lines 902–913 (Ball's plank theorem as recalled by Nazarov: Σ a_j < 1, |(f,ψ_j)| ≥ a_j, ‖f‖ ≤ 1; the paper's
    restatement matches).
  - Part titles, as listed in the paper: lines 27–28, 300–301, 453–454, 770–771, 882–883.
  - The switch to Bessel systems "from the end of Part 1" is at lines 286–295. ✔
- Ball's quotation (§3.4) is verbatim. ✔ The comparison with Ball's §3.2 is apt: the posted version says the infinite-dimensional
  plank theorem "does not follow formally from the finite-dimensional, except in reflexive spaces where there is weak-compactness".
- Attributions:
  - Lemma 2.1 is credited to Nazarov (KNOWN). ✔
  - Theorem 1.6(a) is called folklore; (b) and (c) are credited to Nazarov's theorem and Bang's argument; the example to
    Nazarov's Remark 1. ✔
  - Theorem 1.7(a) is called the standard weak-compactness argument, and (b) folklore. ✔
  - The claims of novelty ("as far as we can tell") are confined to Theorem 1.5, Theorem 5.3 with Corollary 5.4, and
    Proposition 6.1, all described as elementary. This is appropriately modest, and it agrees with the literature report in
    `AUDIT.md`.
- Bibliography:
  - Bang (PAMS 2, 1951, 990–993), Ball (Invent. Math. 104, 1991, 535–543), Ball (Handbook I, 2001, 161–194), de Leeuw–Katznelson–
    Kahane (CRAS 285, 1977, A1001–A1003) and Nazarov (Algebra i Analiz 9:2, 1997, 272–287; St. Petersburg Math. J. 9:2, 1998,
    407–419) all agree with my knowledge of these items.
  - The archive URLs resolve, and the downloaded files are those quoted.
  - Verreault, arXiv:2203.05540 (v1 10 March 2022, and v2): published in Bull. Lond. Math. Soc., DOI 10.1112/blms.70230, article
    e70230. Online 9 November 2025; MaRDI gives the publication date as 4 February 2026. This is consistent with
    "58 (2026), no. 1, e70230". ✔ (see O1)
  - Kislyakov (Ann. Inst. Fourier 38:2, 1988, 147–183) is cited only for the term "massive". I did not re-verify the definition.

## 3. Novelty
- Web searches:
  - Nazarov's duality conjecture, "large" spaces, finite subsystems, Bessel systems: the only hits are copies of Nazarov's own
    `coe` text.
  - Ball's cotype-2 / upper-2-estimate question: no paper answering it, and nothing linking it to Nazarov's conjecture. One
    related but different question on a mathematics Q&A site (no. 22587) on functionals over cotype-2 spaces.
  - Verreault's survey (arXiv HTML, full text grepped): §5.3 "Applications in harmonic analysis" presents Nazarov's theorem
    (Theorem 5.8), its corollary and its applications. There is no mention of the duality conjecture, the finite-subsystem
    question, "dual", or cotype. The paper's statement about [Ve, §5.3] is confirmed.
- Agreement with the record: the verification record (`AUDIT.md`) rates Lemma 2.1, Corollary 2.2 and Theorem 1.6(b,c) KNOWN, and
  the reduction, the sections principle and the projection corollary NEW AS FAR AS WE CAN TELL. The paper's attributions match
  this.
- Proposition 6.1 (the Ball link) was not covered by the target audits. I checked it here (§1.8) and found no prior statement of
  it.
- Assessment:
  - Every new result is elementary and the paper says so.
  - The value of the paper lies in the precise formulation of the two questions and the exact splitting (Theorem 1.5).
  - The sections principle with the sharp constant (1+ε)M and the Ball link are useful additions.
  - I found nothing contradicting the "as far as we can tell" novelty claims. The search was brief (three web searches plus the
    survey), as the time budget allowed.

## 4. Exposition, compilation, metadata, writing rule
- Compiled in /tmp (`main.tex` copied, three pdflatex passes): no warnings, no undefined references or citations, no over- or
  underfull boxes; 13 pages. Identical page count to the repository PDF.
- PDF metadata (repository PDF and fresh build):
  - Title correct; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
  - The only engine trace is the standard `PTEX.Fullbanner` (pdfTeX/TeX Live/Debian, which contains no company names).
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, rendered in mixed case on page 1, with no affiliation,
  address or e-mail. ✔
- Writing rule: a grep of `main.tex` and of the PDF text for company, AI-lab and product names, e-mail signs, etc. finds them only
  in the one-sentence acknowledgment line (`main.tex` line 498, quoted neither here nor elsewhere in this report), which is the permitted
  single acknowledgment line. ✔
  - The bibliography mentions Michigan State University, University College London and web.archive.org (a non-profit archive).
    None of these is a company, so the rule is not violated.
- Exposition: clear, precise and honest about what is and is not proved. The open questions are stated precisely, and the
  readings of Nazarov's informal formulations are flagged as readings.

## Required changes
- **R1 (Proposition 5.1(b), proof of the second statement).** Replace "For the second, let $J\subset I$ be finite, $a\in\Sp(J)$,
  and take $u\in C\cK$ with $|u_j|\ge a_j$ for $j\in J$." with:
  "For the second, let $J\subset I$ be finite and $a\in\Sp(J)$. We find $u\in C\cK$ with $|u_j|\ge a_j$ for $j\in J$: if $J=I$
  this is the hypothesis; otherwise fix $e\in\Sp(I\setminus J)$, and for $0<\delta<1$ apply the hypothesis to
  $(1-\delta^2)^{1/2}a+\delta e\in\Sp(I)$ to get $u^\delta\in C\cK$ with $|u^\delta_j|\ge(1-\delta^2)^{1/2}a_j$ for $j\in J$; a
  weak limit point $u$ of $(u^\delta)$ as $\delta\to0$ lies in the weakly compact set $C\cK$, and $|u_j|\ge a_j$ for $j\in J$."
- **R2 (§1.2, before the first displayed quotation).** "(Part~1, lines 70--100, omitting lines 86--96)" → "(Part~1, lines
  70--100, omitting the end of line 86 and lines 87--96)".
- **R3 (§1.2, last sentence before Question 1.4, and (3.1)).** "Always $L(K)\,d(K)\ge1$" → "Always $L(K)\,d(K)\ge1$ when
  $d(K)>0$". In (3.1) the inequality $L(K)\,d(K)\ge1$ can be read as $d(K)\ge1/L(K)$; or add "($d(K)>0$)".

## Optional suggestions
- O1. Verreault citation: add the DOI 10.1112/blms.70230. The article number is confirmed. I did not see the volume and issue
  "58, no. 1" on the journal page itself, but they are consistent with the February 2026 date.
- O2. Notation: P_N (N an integer) and P_J (J a set) clash for J = {1,…,N} versus N ∈ ℕ. Also, p, q are Lebesgue exponents in §4
  and interval end-points in Theorem 5.3. Consider [r, s] or {p..q} → {k, …, l} in Theorem 5.3.
- O3. Lemma 3.1 uses ⟨·,·⟩ for the ℓ² inner product without introducing it; add it to §1.4 (Notation).
- O4. After Lemma 2.1, consider noting explicitly that Nazarov's series starting at k = 0 has norm up to 2, so that his
  "Σ a_j² ≤ 1" needs either the start at k = 1 or a normalization. The current wording is tactful and acceptable.
- O5. §7: a sentence explaining why φ*(c) < ∞ for c close to 1 is not obvious would help the reader. d(K) ≥ 1−δ gives |v| close
  to a in ℓ², but not coordinatewise, and an iterative correction loses control of signs.

## Re-review (round 1)

Date: 2026-12-07, 01:14–01:35 UTC.
Version checked: `main.tex` md5 67e6abac90b8fd202e293fe22c77e603 (528 lines) and `main.pdf` md5 25ac8d82ae54a2fde278283d85cef768
(13 pp.). I verified both md5s myself before starting.

### Item 3: blind derivation of λ_a for Nazarov's example
I wrote this section before reading the new proof in `main.tex`, and before reading `REVISIONS.md`.

Setting (Theorem 1.6(b) and its proof): m ≥ 2, θ_j = πj/m (j = 1, …, m), φ_j = (2/m)^{1/2}(cos θ_j, sin θ_j), (Ax)_j = ⟨x, φ_j⟩,
K = A(B₂²), and a = m^{−1/2}(1, …, 1) ∈ S₊(m).

**Claim.** λ_a(K) = 1/(√2 sin(π/2m)).

**Derivation.**
1. A is an isometry (shown in the paper), hence injective, so v ∈ λK ⇔ v = Ax with ‖x‖₂ ≤ λ. Therefore
   λ_a(K) = min{‖x‖₂ : |⟨x, φ_j⟩| ≥ m^{−1/2} for all j}. The minimum exists by compactness.
2. Write x = r(cos α, sin α), with r ≥ 0. Then |⟨x, φ_j⟩| = r(2/m)^{1/2}|cos(θ_j − α)|. The constraints become
   r ≥ 1/(√2 |cos(θ_j − α)|) for every j. Hence, for a fixed direction α, the smallest admissible r is 1/(√2 g(α)), where
   g(α) = min_j |cos(θ_j − α)| (r = ∞ if g(α) = 0). So λ_a(K) = 1/(√2 max_α g(α)).
3. Put β = α + π/2. Then |cos(θ_j − α)| = |sin(θ_j − β)| = sin(dist(θ_j − β, πℤ)), since |sin t| = sin(dist(t, πℤ)) and
   dist ∈ [0, π/2]. Because sin is increasing on [0, π/2], we get g(α) = sin(δ(β)), where δ(β) = min_j dist(β, θ_j + πℤ).
4. Modulo π, the points θ_j = πj/m (j = 1, …, m; θ_m = π ≡ 0) are exactly the m points kπ/m, k = 0, …, m−1. These are equally
   spaced on the circle ℝ/πℤ with gap π/m. So δ(β) is the distance from β to the nearest of these points, and its maximum is half
   the gap, π/(2m). It is attained exactly at the midpoints β = (2k+1)π/(2m); for odd m one of them is α = 0.
5. Hence max_α g(α) = sin(π/2m), and λ_a(K) = 1/(√2 sin(π/2m)). The minimizers are x = r(cos α, sin α) with
   α = (2k+1)π/(2m) − π/2 and r = 1/(√2 sin(π/2m)).

**Consequences.**
- Since d(K)² = 2/m, we get L(K)·d(K)² ≥ λ_a(K)·2/m = √2/(m sin(π/2m)).
- With x = π/(2m), m sin(π/2m) = (π/2)(sin x)/x. Since (sin x)/x is strictly decreasing on (0, π/2] and x decreases as m grows,
  m sin(π/2m) increases strictly to π/2. So √2/(m sin(π/2m)) decreases strictly to 2√2/π ≈ 0.90032.
- At m = 2 the value is 1. This is consistent with the upper bound L ≤ d^{−2}: for m = 2, K = B₂², d = 1 and L = 1.
- The paper's earlier bound r ≥ √2·m/π follows from this exact value and sin(π/2m) ≤ π/(2m).

**Numerics** (`/tmp/aud1r/lam.py`).
- Method: minimize r(α) = max_j m^{−1/2}/((2/m)^{1/2}|cos(θ_j − α)|) over a grid of 2·10⁶ directions α ∈ [0, π]. Each grid
  point gives a feasible x, so the result is an upper bound for λ_a.
- Results: for m = 2, …, 12, 50 and 200 the grid minimum equals 1/(√2 sin(π/2m)) to relative error ≤ 5·10⁻¹⁴. Examples:
  m = 3 gives √2; m = 6 gives 2.7320508 = 1 + √3; m = 200 gives 90.03256.
- L·d² ≥ 1, 0.9428, 0.9239, 0.9153, … decreases to 0.90032; strict monotonicity checked for 2 ≤ m < 2000.

**Comparison with the paper's new proof** (new l. 373, read after the derivation above): it agrees with mine.
- Lower bound: "the last display of the proof of Theorem 1.6(b) … before its final step". That display gives
  m^{−1/2} ≤ r(2/m)^{1/2} sin(π/2m) for every admissible x, i.e. r ≥ (√2 sin(π/2m))^{−1}. This is my step 4 (some θ_j lies within
  π/(2m) of α + π/2 mod π).
- Attainment: α = π/(2m) − π/2 is my minimizer with k = 0.
  - θ_j − α = (2j−1)π/(2m) + π/2, so |cos(θ_j − α)| = sin((2j−1)π/(2m)).
  - The arguments (2j−1)π/(2m) lie in (0, π), and the minimum over j is sin(π/2m), at j = 1 and j = m.
  - With r = (√2 sin(π/2m))^{−1}: |(Ax)_j| ≥ r(2/m)^{1/2} sin(π/2m) = m^{−1/2}, and ‖x‖ = r. ✔
- Monotonicity: the decrease to 2√2/π via sin t/t is correct. The statement that "2√2/π is the largest κ with λ_a(K) ≥ κ d(K)^{−2}
  for all m ≥ 2" is correct, because the values are strictly decreasing with limit 2√2/π, which is not attained.
- "We have not determined L(K)" is accurate.
- Theorem 1.6(b) and (4.3) are unchanged and consistent with the new value.
- Optional exploration, evidence only, not a claim of the paper (`/tmp/aud1r/Lsup.py`): random search with local refinement over
  a ∈ S₊(m), for m = 3, 4, 5. It finds no a with λ_a(K) larger than the flat value. This suggests L(K) = λ_flat(K) for small m.
  The paper rightly makes no claim about L(K).

### Item 1: my R1–R3
- **R1 (Proposition 5.1(b), new l. 396): applied correctly.** The text is my replacement in the paper's notation.
  - (1−δ²)^{1/2}a + δe ∈ S₊(I): disjoint supports, norm 1, positive entries.
  - The hypothesis "cl K is C-large" gives u^δ ∈ C·cl K with |u^δ_j| ≥ (1−δ²)^{1/2}a_j on J.
  - A weakly convergent subsequence exists because C·cl K is closed, convex and bounded, as stated in (a). Its limit u lies in
    C·cl K and satisfies |u_j| ≥ a_j by coordinatewise convergence.
  - The case J = I is the hypothesis itself. The rest of the proof is unchanged and correct.
- **R2 (locator, new l. 63): applied correctly.** It now reads "(Part~1, lines 70--100; the omission marked [\dots] runs from the
  middle of line 86 to the end of line 96)".
  - I checked it against a fresh copy of `coe.tex` from the archived URL in [Na]: 989 lines, md5 c3402904982be7cf9e50b36405998875,
    byte-identical to my round-0 copy.
  - Line 86 reads "this dual problem exists. An interesting exception is the space". The quotation keeps the first sentence, and
    "[\dots]" (new l. 71) stands exactly where the omission begins.
  - Line 96 ends "then to solve the coefficient problem itself."; line 97 is blank; the quotation resumes with "Despite …" at
    line 98.
  - New l. 75, "The omitted passage says that …", is accurate.
- **R3 (new l. 116 and (3.1), new l. 232): applied correctly.** Both now read "L(K)d(K) ≥ 1 when d(K) > 0". The proof below (3.1)
  is unchanged and still proves d(K) ≥ 1/L(K). The only later use (Theorem 1.6(a), "equality holds by (3.1)") has d(K) > 0
  standing. The compiled equation has no overfull box.

### Item 2: other changes listed in `REVISIONS.md`
I made an exact `diff` against my saved copy of the audited `main.tex` (md5 60c02603593dda7b045a162d1db03c42, matching the
"audited" entry in `REVISIONS.md`). The diff contains exactly the eleven hunks that `REVISIONS.md` lists (l. 40, 63, 75, 116, 169,
197, 232, 373–374, 396, 497, 523). No statement of a theorem, proposition, lemma, corollary or question changed.
- **Abstract (l. 40):** "symmetric convex bodies K" → "compact convex symmetric sets K". This is exactly the class of
  Question 1.4. ✔
- **⟨·,·⟩ notation (§1.4, l. 169):** "⟨u,v⟩ = Σ_j u_j v_j for the inner product of ℓ²(I) and of ℝ^k; (f,g) for L²". The first
  occurrence of \langle in the file is this definition. Later uses (l. 245–249 Lemma 3.1, ℓ²; l. 343–352 Theorem 1.6(b), ℝ^k) are
  covered. ✔
- **Remark after Lemma 2.1 (l. 197):** "the sequences a^{(k)} are chosen for k ≥ 1 and the series is written from k = 0". This is
  accurate against the fresh source: line 61 has "for every k=1,2,…", and line 65 has Σ_{k=0}^∞ 2^{−k}a_j^{(k)}. It is stated
  factually and without blame. ✔
- **§7 sentence (l. 497):** correct.
  - If d(K) ≥ 1−δ, then by compactness some v ∈ K has Σ a_j|v_j| = s_K(a) ≥ 1−δ.
  - Hence ‖|v| − a‖₂² = ‖v‖² + 1 − 2Σ a_j|v_j| ≤ 2δ, which gives |v_j| ≥ a_j − (2δ)^{1/2}. That is no positive lower bound when
    a_j ≤ (2δ)^{1/2}.
  - The rest of the sentence describes a difficulty and makes no claim. ✔
- **[Ve] (l. 523):** I checked Crossref (api.crossref.org/works/10.1112/blms.70230) myself.
  - Record: W. Verreault, "Plank theorems and their applications: A survey", Bull. Lond. Math. Soc., volume 58, issue 1, article
    number e70230; online 9 Nov 2025, print Jan 2026.
  - The entry "58 (2026), no. 1, Paper No. e70230, doi:10.1112/blms.70230 [linked]; arXiv:2203.05540" is correct. ✔
- **O2 (not applied):** the stated reasons are acceptable. P_N is P_J for J = {1,…,N}, and the two usages of p, q never meet.
- **New paragraph (l. 373):** see item 3. Correct.
- New errors introduced by the revision: none found.

### Item 4: compilation, PDF currency, metadata, writing rule
- **Build:** `main.tex` copied to /tmp/aud1r/build, three pdflatex passes, all with exit code 0. The log scan finds no warnings, no
  undefined references or citations, no over- or underfull boxes, and no "Rerun" requests. 13 pages.
- **PDF currency:** the `pdftotext` output of the committed `main.pdf` (md5 25ac8d82…) is identical to that of the fresh build,
  both in raw and in layout mode. So the committed PDF is current. "??" count: 0.
- **Metadata (committed PDF):** Title unchanged; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; no metadata
  stream.
- **Author line:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, rendered in mixed case on page 1, with no affiliation or
  e-mail. ✔
- **Writing rule:** a grep of `main.tex` and the PDF text for company, AI-lab and product names and e-mail signs finds hits only
  in the single acknowledgment line (l. 500, the last line before the bibliography). ✔

### Re-review verdict: **PASS**
- All three required changes (R1–R3) are applied correctly.
- The optional changes O1, O3, O4 and O5, and audit 2's items, are correct and introduce no new errors.
- The one new mathematical statement, the exact value λ_a(K) = (√2 sin(π/2m))^{−1} at the flat vector, matches my blind
  derivation and the numerics.
- The build is clean, the PDF is current, and the metadata and writing rule are respected.
- No remaining required changes.
