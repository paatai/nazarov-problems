# Status — paper/density-zero-spectrum

- Target: density-zero-spectrum (problem **N161** = P113-Q1), `targets/density-zero-spectrum/`.
  - Source: Nazarov and Olevskii, *A function with support of finite measure and "small" spectrum*, in: 50 Years with Hardy
    Spaces, Oper. Theory Adv. Appl. 261 (2018), 389–393; arXiv:1701.09114. The paper quotes verbatim the Remark at the end of §2
    (p. 4 of arXiv v1; `data/src/P113/main.tex`, line 221): "It remains an open question, however, if Q can have *uniform*
    density 0, i.e., if it is possible that lim_{R→∞} sup_{x∈ℝ} (1/2R)|Q ∩ (x−R, x+R)| = 0."
  - §1.1 explains the reading: Q is the spectrum of a function vanishing off a set of finite measure; an earlier sentence of
    the same remark says |Q ∩ (−R, R)| cannot be bounded, so F ≠ 0; the theorem of the source concerns general F (with F an
    indicator as a refinement), and the question is read for general nonzero F (Question 1).
- Answer, with the scope of `targets/density-zero-spectrum/AUDIT.md` (coordinator's verdict: Theorem B and Theorem H with
  Corollaries H.1–H.2 VERIFIED; **N161 = PARTIAL**): **the question remains open; the results are partial.** This is said in
  the abstract, in §1.1 and §1.4 (Scope), and at the start of §8.
  - Theorem 1 (constructor's Theorem B): if Λ ∪ (Λ + Λ) is 4W-separated, no indicator of a set of finite positive measure has
    its spectrum in Λ + [−W, W]. Riesz skeletons with (S1), (S2) satisfy the hypothesis and have D*(Λ + [−W, W]) = 0.
  - Theorem 2 (constructor's Theorem H, in the audit's form without ℚ-independence): for a Riesz skeleton with (S1), the space
    H_{Λ,W} has no zero divisors; hence the support of every nonzero F ∈ H_{Λ,W} meets each of its translates and reflections
    in positive measure (Corollary 6.2) and the generic modulation F_θ is nonzero a.e. (Corollary 6.3).
  - Known results presented as known, with proofs: Benedicks periodization (Lemma 3.1, Corollary 3.2, Proposition 3.3),
    Corollary 3.4, the nested-interval Lemma 3.5 and Corollary 3.6 (the constructor's Theorem L and Corollary L_d, in the
    strongest verified form; case d = 1 is a special case of Nazarov 1993 §3.5).
  - Scope and novelty (revision 1, after both paper audits; stated in the abstract, §1.3 after Corollary 1.1, §1.4, after
    Corollary 5.3, and the first item of §8):
    - Nazarov 1993 §3.5 holds under his partition condition (3.4), which covers the dyadic condition and also skeletons whose
      differences of distinct elements are more than 4W apart (§1.2(5)); Riesz skeletons satisfying (S1) violate (3.4)
      (Remark 3.7(2), the proof of audit 1).
    - The periodization argument also excludes fast-growing Riesz skeletons (Corollary 3.6) and skeletons in a lattice pℤ with
      p > 2W (Corollary 3.4(a)). The density-zero skeletons carrying singular measures in Corollary 1.1 = Corollary 5.3 lie in
      4Wℤ and are excluded for every function by Corollary 3.4(a).
    - Theorem 1 is new in its generality (besides the separation of Λ ∪ (Λ + Λ), no growth or arithmetic hypotheses). It gives
      information not available from (3.4) or periodization only for separated sets whose periodizations Λ + [−W, W] + cℤ all
      have full measure (and which violate (3.4)). No such Riesz skeleton is known (Problem 2).
    - Theorem 2 is not affected (it concerns all of H_{Λ,W}, not only functions vanishing off sets of finite measure) and is
      the clearly new result.
  - Not claimed: any example; any exclusion of general F on skeletons for which Λ + [−W, W] + cℤ has full measure for every
    c > 0 (Problem 1); the existence of Riesz skeletons with (S1), (S2) and full periodizations (Problem 2, restricted to Riesz
    skeletons in revision 1, with a sentence of expectation labelled as such); anything about the general (non-Riesz) form of
    Problem 2, which both audits sketch by random constructions whose sets satisfy (3.4), so that Nazarov's theorem already
    handles them.
- Paper: `main.tex` / `main.pdf`, **revision 1, 15 pp.**, titled "Spectra on separated skeletons and a question of Nazarov and
  Olevskii". Changes from revision 0 (14 pp.) are listed fix by fix in `REVISIONS.md`.
  - `main.tex` md5 12770e67d3cca47fa024aede222df18d, `main.pdf` md5 da3d1bc7ec8ff2dc6be91e27c85900c1.
  - Revision 0 (audited by both paper audits): `main.tex` md5 d0f6e5b7af80fca38d7d7f438a80eac6, `main.pdf` md5
    6989ddada2e666aec013191ccefb97c8.
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`), with no
    affiliation, address or email. The PDF Author is "Curated by Paata Ivanisvili", the PDF Title is the title of the paper, and
    Creator and Producer are empty (checked with `pdfinfo`). hyperref is loaded with `hidelinks,hypertexnames=false`.
  - Built with three pdflatex passes: no errors, no warnings, no undefined references, no overfull or underfull boxes.
    Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), worded exactly as required (checked by grep over the directory, including `STATUS.md`,
    `REVISIONS.md` and `code/`; revision 1 rechecked).
  - Structure:
    - §1: the question (verbatim quote, Question 1), known results (1)–(5) ((5): Nazarov's theorem under his partition
      condition (3.4)), Theorems 1 and 2 with Corollaries 1.1, 1.2, scope, novelty and credits, organization;
    - §2: notation; Lemma 2.1 (uniform density is a limit and an infimum), Lemma 2.2 (Paley–Wiener facts), Lemma 2.3
      (amplitudes), facts on compact abelian groups;
    - §3: periodization (Lemma 3.1, Corollary 3.2, Proposition 3.3 = (A1), (A2), Corollary 3.4), nested intervals (Lemma 3.5),
      Corollary 3.6, Remark 3.7 (1)–(4) ((2) includes the failure of (3.4) for Riesz skeletons);
    - §4: Riesz skeletons (Lemma 4.1), singular measures (Proposition 4.2);
    - §5: Lemma 5.1 (convolution blocks), proof of Theorem 1, Corollaries 5.3–5.6, Remarks 5.7–5.9;
    - §6: Lemma 6.1 (zero-one law), proof of Theorem 2, Corollaries 6.2, 6.3, Remark 6.4;
    - §7: Proposition 7.1 (the Amit–Olevskii set has uniform density zero), Proposition 7.2 (variant of [AO, Theorem 1]),
      Proposition 7.3 (circle iteration), Proposition 7.4 (norm identity), Proposition 7.5 (fourth-moment criterion) and the
      kurtosis remark;
    - §8: summary of the frontier, Problems 1–3 (Problem 2 for Riesz skeletons only).
- Written from `targets/density-zero-spectrum/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`, and the scripts in `code_A/`, `code_audit/`, `code_blind/` (read, not copied).
  - Required fixes of `audit_hostile.md` §6, all applied:
    - Fix 1 (Theorem L, Corollary L_d not new): replaced by Corollary 3.6, proved by Lemma 3.5 and Proposition 3.3 (no (L2), no
      growth condition beyond ratio ≥ 4d + 1 and k_1 ≥ 9W); called known in §1.5 and Remark 3.7(2) (special case of
      [Na, §3.5] for d = 1). The fourth-moment method survives only as the conditional Proposition 7.5.
    - Fix 2 (Remark L.1): the "[open]" label is dropped; §8 states that Hadamard skeletons {0, ±k_j} carry no example
      ([Na, §3.5], first bullet; in revision 1 the bullet is stated under Nazarov's partition condition (3.4)) and the
      frontier bullets follow the audit's list.
    - Fix 3 (§9 M1): Problem 1 carries the hypothesis "Λ + [−W, W] + cℤ has full measure for every c > 0", necessary by (A1);
      the Diophantine question is recorded as Problem 2 (as an existence question; restricted to Riesz skeletons with (S1),
      (S2) in revision 1).
    - Fix 5 (Corollary B.1): the dilation for W ≥ 1/2 is written out (Corollary 5.3), and the proof says that Proposition 4.2
      uses integer k_j and the sub-skeleton with A_j = 1.
    - Fix 6 (Remark B.8): Remark 5.9 measures separation in the norm whose closed W-ball is the smear set (in revision 1 the
      disjoint sets are the norm balls μ + B_{2W}, audit 1 M1).
    - Fix 7 (Proposition F): "3 +" in the proof of Proposition 7.3.
    - Fix 8 (§7.3 identity): |F_0|² in Proposition 7.4.
    - Fix 9 (optional, Proposition D): Proposition 7.1 says that AO's Lemma 5 is stated with κ = 1 and that the explicit sets
      satisfy it with κ = 6, which suffices.
    - Fix 11: Lemma 6.1 is labelled folklore.
    - Fix 12 (Remark B.3, bullet 2): the full-projection heuristic and "Prop A does not cover Theorem B" are deleted;
      Corollary 3.6(b) and Remark 3.7(1) say that Proposition 3.3 excludes all F for fast-growing Riesz skeletons, and §1.4
      says that Theorem 1 is new only for skeletons without periodic gaps (in revision 1: and violating (3.4)).
    - Fix 13 (Corollary L.2): Proposition 7.5 has no "consequently" clause.
    - Fix 14 (integer skeletons): Corollary 3.4 and §8 say "Λ ⊂ cℤ with 2W < c" (for integer k_j: W < 1/2).
    - Fix 15 (Theorem H): Theorem 2 assumes only (S1), with the lift to 𝕋^ℕ through box coordinates; Corollaries 6.2 and 6.3
      use θ ∈ 𝕋^ℕ and θ_t = (k_jt)_j.
    - Fix 4 and fix 10 concern the note-keeper and constants of the removed proofs; not applicable.
  - The proof of Theorem 1 follows the blind reconstruction's route (block equations, a Lipschitz path of idempotents in L¹(K),
    ‖Φ_x − Φ_y‖_1 = ‖Φ_x − Φ_y‖_2²); the audit records that this route and the constructor's are both valid.

## Numbering: constructor (`constructor_A.md`) → paper
| constructor_A.md | paper |
|---|---|
| Lemma 1.1 | Lemma 2.1 |
| Lemmas 2.1, 2.2, Proposition A, Corollary A.3 | Lemma 3.1, Corollary 3.2, Proposition 3.3, Corollary 3.4 |
| Theorem L, Corollary L_d (fourth moments) | Corollary 3.6 (blind form, via Lemma 3.5 = blind Lemma 2.2); Remark 3.7 |
| Remark L.1 | dropped ("[open]" label invalid); its kurtosis point is the remark after Proposition 7.5 |
| Lemma S, Proposition C | Lemma 4.1, Proposition 4.2 |
| Theorem B (blind D1; blind Lemma A) | Theorem 1; Lemma 5.1 |
| Corollaries B.1, B.2, B.6, B.7 | Corollaries 5.3 (and 1.1), 5.4, 5.5, 5.6 |
| Remarks B.3 (bullets 1, 3, 4), B.5, B.8; Remark B.4 | Remarks 5.8 (1)–(4), 5.9; B.4 not reproduced |
| Lemma 7.4 (tail lemma), Theorem H, Corollaries H.1, H.2 | Lemma 6.1, Theorem 2, Corollaries 6.2 (and 1.2), 6.3 |
| Proposition D, Proposition E | Propositions 7.1, 7.2 |
| Proposition F (§7.1), §7.3 identity, Corollary L.2 | Propositions 7.3, 7.4, 7.5 |
| Lemma 7.2 (doubling), §8 (failed routes) | not reproduced |
| §9 M1, M3 | Problems 1, 3; Problem 2 is the Riesz case of the audit's Diophantine question (revision 1) |

## Contents and status of the results
"Verified" refers to `AUDIT.md`: the hostile audit together with the blind reconstruction. "BEYOND" means beyond the verified
list; these items are listed below for the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of [NO, Remark at the end of §2]; Question 1 | from the source (`data/src/P113/main.tex`, line 221; p. 4 of arXiv:1701.09114v1) |
| §1.2 | Known results (1)–(5): [Be], [AB], Nazarov's inequality [Na]; [Ka], [KV], [Ki], [KP]; the containing sets in [NO], [Ki, KP]; [AO, Theorems 1, 2]; [Na, §3.5] under the partition condition (3.4) | from `NOTE.md` and `audit_hostile.md` §2.1; (5) in revision 1 is audit 1's block S1 (checked by audit 1 against [Na, §3.5]); see "Weakened or hedged" below |
| Thm 1 | No indicator on Λ + [−W, W] when Λ ∪ (Λ + Λ) is 4W-separated | VERIFIED (hostile audit; blind D1; both paper audits); NEW in its generality; information beyond (3.4) and periodization only for separated sets with full periodizations violating (3.4), and no such Riesz skeleton is known (§1.4) |
| Cor 1.1 = Cor 5.3 | (S1)–(S2) skeletons for every W and (A_j): D* = 0, no indicators, and (for suitable k_j) a singular measure with Fourier transform supported in Λ + [−W, W] | verified (Corollary B.1 with fix 5); the written dilation is BEYOND as written; revision 1 adds that the skeletons constructed for (iii) lie in 4Wℤ and are excluded for every function by Corollary 3.4(a) (audit 2 S2) |
| Thm 2 | No zero divisors in H_{Λ,W} under (S1) | VERIFIED (hostile audit §3.13; blind D4; both paper audits); NEW as far as we can tell; not affected by the scope fixes |
| Cor 1.2 = Cor 6.2, Cor 6.3 | Recurrence of the support; generic modulation nonzero a.e.; {θ : F_θ vanishes off S} closed, null, contains 0 | VERIFIED (Corollaries H.1, H.2, in the 𝕋^ℕ form of fix 15) |
| Lemmas 2.1–2.3 | Fekete; Paley–Wiener facts; amplitudes | standard (constructor Lemma 1.1; blind §1) |
| Lemma 3.1, Cor 3.2, Prop 3.3, Cor 3.4 | Benedicks periodization; (A1); (A2) for c\|S\| < 1; lattice and finite-band exclusions | verified (Proposition A, Corollary A.3); KNOWN in substance (Benedicks), credited; the written route for (A2) is item 6 below |
| Lemma 3.5, Cor 3.6 | Nested intervals; no example for Λ^{[d]} with k_1 ≥ 9W, ratio ≥ 4d + 1, or Riesz skeletons with k_{j+1} ≥ 9j²A_jk_j | (a) verified (blind Lemma 2.2, Theorem 2.3, Remark 2.5(a); audit §2.2); KNOWN (fix 1); (b) in this form BEYOND (the audit's §2.2(c) has (2^{j+2} + 1)A_jk_j) |
| Remark 3.7 | (1) tails; variant of (a) without k_1 ≥ 9W; (2) comparison with [Na, §3.5], failure of (3.4) for Riesz skeletons with (S1) and for Λ^{[d]}, d ≥ 2; (3) H-sets; (4) density zero of the excluded sets | the variant of (a) in the last sentence of (1) = blind Remark 2.5(c); the failure of (3.4) in (2) is audit 1's block S2 (revision 1); the rest BEYOND (items 2–5 below) |
| Lemma 4.1 | (a) separation; (b) \|(Λ + [−W, W]) ∩ I\| ≤ 8W(C_J/k_J)ℓ; (c) k_j ∈ cℕ with (S1), (S2) | verified (Lemma S); the explicit recursion in (c) with k_j ∈ cℕ is BEYOND as written |
| Prop 4.2 | Riesz product ν with ν̂ supported in Λ_1 + [−W, W], W < 1/2 | verified (Proposition C); KNOWN method (Riesz products [Zy], [Pe]) |
| Lemma 5.1 | Convolution blocks h_μ | verified (blind Lemma A) |
| Cors 5.4–5.6 | Bounded perturbations; finitely valued F; \|F\| finitely valued | verified (Corollaries B.2, B.6, B.7) |
| Remarks 5.7–5.9 | Conditions for Riesz skeletons; scope remarks; ℝⁿ | 5.7 refines the constructor's paragraph after Corollary B.7 (BEYOND as worded, item 9 below); 5.8(1) = Remark B.3, first bullet; 5.8(2), (4) = Remark B.3, third bullet; 5.8(3) = Remark B.5; 5.9 = Remark B.8 with fix 6 (the written sketch is BEYOND, item 10) |
| Lemma 6.1 | Zero-one law on 𝕋^ℕ for Fourier support in Box_A | verified (Lemma 7.4); folklore (fix 11) |
| Remark 6.4 | (1) no independence needed; (2) Theorem 2 does not exclude examples; (3) instability of the support condition | (1), (2) from the audit; (3) BEYOND (derived from Corollary 6.3) |
| Prop 7.1 | AO's set Q has D*(Q) = 0; S has periodic gaps; approximate concentration; no exact concentration | verified (Proposition D, with fix 9: κ = 6) |
| Prop 7.2 | Periodic gaps and d_*(spec F) < ε_E(σ) imply F = 0 | verified (Proposition E); minor variant of [AO, Theorem 1]; the written form is item 11 below |
| Prop 7.3 | Circle iteration: indicator of A, \|A\| = 1/4, block count o(X) | verified (Proposition F with fix 7); KNOWN construction (circle version of [NO]); the paragraph after it is item 12 below |
| Prop 7.4 | Norm identity with \|F_0\|² | verified (§7.3 identity with fix 8); the "Consequently" sentence is BEYOND |
| Prop 7.5 | Fourth-moment criterion (⋆) | verified (main conditional statement of Corollary L.2; fix 13); new as far as we can tell, minor; the remark after it is item 14 below |
| §8 | Frontier bullets; Problems 1–3 | from the audit's fixes 2, 3; first bullet and Problem 2 with the paragraph after it are audit 1's blocks S4, S5 (= audit 2 S3) in revision 1; the expectation sentence is labelled ("we expect … we have not proved this") |

## Statements beyond the verified list (flagged for the paper audits)
Both paper audits checked items 1–16 on revision 0 and found no mathematical error. Revision 1 changes items 10, 14 and 16
(audit 1 M1, audit 2 P1, audit 1 S5 = audit 2 S3) and adds to item 3 the failure of (3.4) (audit 1 S2). Text written by the
writer in revision 1, not by an auditor, is limited to the merging of the scope statement (rows 1, 4, 5, 6, 9 and 13 of
`REVISIONS.md`) and the renaming C_J → L_{J,0} in row 7; it uses only Proposition 3.3, Corollary 3.4(a) and Remark 3.7(2).
1. Corollary 3.6(b) in the form k_1 ≥ 9W, k_{j+1} ≥ 9j²A_jk_j, with η_j = 1/(16j²A_j), (33/32)·8j²A_j ≤ 9j²A_j and
   Σ_j A_jη_j = Σ_j 1/(16j²) < 1/8.
2. Remark 3.7(1): the tail statement Λ + [−W, W] ⊂ Λ_{≥j_0} + [−W′, W′], W′ = r_{j_0} + W.
3. Remark 3.7(2): for d ≥ 2, and for Riesz skeletons under (b), the 2j + 1 disjoint intervals k_{j+1} + {0, ±k_1, …, ±k_j} +
   [−W, W] lie in [k_{j+1}/2, 2k_{j+1}), so the dyadic condition of [Na, §3.5] fails (the audit states the failure in §2.1).
4. Remark 3.7(3): for increasing integers k_j and η < 1/2, {P : ‖Pk_j‖ ≤ η for all j} is an H-set.
5. Remark 3.7(4): the skeletons of Corollary 3.6(b), and Λ^{[d]} with ratio ≥ 4d + 2, satisfy (S1) and (S2), so the excluded
   sets have uniform density zero (r_J ≤ (9/8)A_{J−1}k_{J−1} ≤ k_J/8; C_J/k_J ≤ k_1^{−1}∏_{j<J}(3j²)^{−1}; for A_j = d:
   k_J − 4r_J ≥ (4d + 2)k_{J−1}/(4d + 1) > 4W and C_J/k_J ≤ 2^{1−J}/k_1).
6. Proposition 3.3(A2): the written route (u = e^{2πiNt/p}·conj(g_α) has no negative coefficients and vanishes on E; F. and
   M. Riesz plus [Du, Theorem 2.2]); Borel measurability of the exceptional set B.
7. Lemma 4.1(c): the recursion k_J = c(⌊4(r_J + W)/c⌋ + 1 + JC_J), giving C_J/k_J ≤ 1/(cJ).
8. Corollary 5.3: the dilation s = 4W, W′ = 1/4, k_j = sk′_j, and ν̂(ξ) = ν̂′(ξ/s) for the image of ν′ under x ↦ x/s.
9. Remark 5.7: through the inclusions ⋃_{i≤n} iΛ ⊂ ι(Box_{nA}) and ⋃_{i≤n} i(Λ − Λ) ⊂ ι(Box_{2nA}), Corollary 5.5 applies
   when k_J > 4(d − 1)(r_J + W) and Corollary 5.6 when k_J > 8r(r_J + W) (the constructor's condition k_J > 4nr_J + ρ is
   stronger).
10. Remark 5.9: the written sketch for ℝⁿ (the Lipschitz bound of Lemma 2.2 along every line, so that Φ_x is constant along
    every line); in revision 1 with the norm balls μ + B_{2W} (audit 1 M1).
11. Proposition 7.2: Nazarov's Turán-type lemma is used in the weak form sup_I|p| ≤ A(A|I|/|E|)^{n−1} sup_E|p| (the extra
    factor A only weakens it), and the threshold is ε_E(σ) = π²σ²/(18 log(3A/σ)); the written proof (the kernel c_N cos^{2N}(πx),
    J′ = [σ/3, 2σ/3], Fatou over α) should be checked against the constructor's.
12. The interpretation paragraph after Proposition 7.3 (a proof through single fibres must use more than these two properties).
13. Proposition 7.4, "Consequently": sup_J‖F_J‖_2 < ∞ and F_0 ≠ 0 imply Σ_j a_j(t)² < ∞ a.e. (monotone convergence; F_0 ≠ 0
    a.e. since it is entire).
14. The remark after Proposition 7.5: M_J/σ_J⁴ = (35/18)^{|L|} for X_t = β(t)∏_{j∈L}(1 + cos 2πφ_j), and such amplitudes arise
    for the truncated Riesz products F_0∏_{j=J}^{N}(1 + cos 2πk_jt). In revision 1 (audit 2 P1) the hypothesis M_J ≤ Cσ_J⁴
    holds for them only with a constant C growing like (35/18)^{|L|}, instead of "fails".
15. Remark 6.4(3), derived from Corollary 6.3(ii).
16. Problem 2 as an existence question, and the sentence "We expect a positive answer, for instance for Riesz skeletons with
    A_j = 1 whose ratios k_{j+1}/k_j are bounded and whose k_j are chosen generically, but we have not proved this"
    (heuristic, labelled). In revision 1 Problem 2 asks only for Riesz skeletons with (S1), (S2) (audit 1 S5 = audit 2 S3).

## Weakened or hedged relative to the notes
- [Na, §3.5] is quoted with "C depending only on |E| and on the two bounds" of condition (3.4) (revision 1; revision 0 had
  the dyadic bound sup_k|Σ ∩ I_k|), without an explicit form of the constant.
- Nazarov's Turán-type lemma is used in a weak form (item 11 above).
- [NO] and [Ki, KP]: the statement "uniform density 1" is made for the containing sets only; the text says that these
  constructions give no information on the uniform density of the spectrum itself.
- [KV] is described as a nonzero function F (not an indicator) vanishing off a set of finite measure with |ℝ ∖ spec F| = ∞,
  following the description in [NO].
- [AO, Lemma 5] is used with κ = 6 (its explicit sets), not with the stated κ = 1.
- Bibliography: in revision 1 the pages 397–411 of the Russian original of [Ka], the series volume 28 of [HJ] and the
  Russian original of [Ki] (Zap. Nauchn. Sem. POMI 467 (2018), 108–115) are added (audit 1 P7, audit 2 O1 and O2; confirmed
  in zbMATH on 2026-12-08); [LS] is cited in the Russian original only. The pointers "[Kahane 1962, §VI.3]" and "[Zygmund, Vol. I, p. 317]" for the
  nested-interval argument, which could not be checked, were removed in favour of "[Zy, Vol. I, Ch. IX]" (H-sets), and the
  Kahane entry was dropped.
- Nothing in the verified list was weakened.

## References
Eighteen items. Bibliographic data checked in this session on Crossref (the twelve DOIs as printed: [AB], [Be], [HJ], [Ka],
[KV], [Ki], [KP] (Paper No. 33), [Ko], [NO] (Oper. Theory Adv. Appl., *50 Years with Hardy Spaces*, pp. 389–393), [OU1],
[OU2], [Pe]); [AO] and [NO] arXiv identifiers 1711.04131 and 1701.09114 from the arXiv abstract pages (writing session);
[Na], [LS], [Du], [Ru], [Zy] are printed without DOI; their data were not re-checked in this session, except the
chapter and section numbers of [Zy] (below). Revision 1: the Russian-original data of [Ka] and [Ki] and the series volume of
[HJ] were confirmed in zbMATH (open API) on 2026-12-08.
- Locators in cited works and their sources:
  - [NO, Remark at the end of §2; p. 4 of arXiv:1701.09114v1]: `data/src/P113/main.tex`, line 221; the containing set
    Q_0 ∪ ⋃((k_n + 2Q_{n−1}) ∪ (−k_n + 2Q_{n−1})) from the same source.
  - [AO, Theorem 1, Theorem 2, Lemma 5 and the proof of Theorem 2]: as recorded in `NOTE.md` and `audit_hostile.md`.
  - [Na, §3.5] (pp. 53–57 of the Russian original): as recorded in `audit_hostile.md` §2.1.
  - [Du, Theorem 2.2] (boundary function of a nonzero H^p function is nonzero a.e.): the same citation as in
    `paper/sat-composition/STATUS.md`, where it is corroborated by a citing paper.
  - [Zy, Vol. I, Ch. V, §7] (Riesz products, p. 208) and [Zy, Vol. I, Ch. IX] (Riemann's theory; §6 "Sets of uniqueness and sets
    of multiplicity", p. 344): checked against the table of contents of the second edition; H-sets appear in the corresponding
    chapter of the 1935 edition (§§11.12, 11.51).
  - [Ru, Ch. 1]: standard facts on compact abelian groups.

## Reproducibility (`code/`)
`code/checks.py` → `code/checks_out.txt` (9 KB, pure Python, single-threaded, no third-party packages, about 2 s, writes only
to standard output; run as `python3 -B checks.py`). Evidence only. It checks, mostly in exact rational arithmetic:
- Lemma 3.5 and Corollary 3.6: the nested-interval point for perturbed sequences with d = 2 (12 levels, max ‖Pλ‖ = 0.1016 ≤ 1/8)
  and for a Riesz skeleton with A_j = 2 (7 levels, max ‖Pλ‖ = 0.0367);
- Lemma 4.1: the recursion of (c), the separation of Λ + Λ, and the bound of (b) on 300 random intervals (max ratio 0.311);
- Proposition 7.3: the identities ∫G_n = ∫F_{n−1}G_n = 0, ∫G_n² = ½∫F_{n−1}²(1 − F_{n−1})², I_n = I_{n−1} − ∫G_n² and the
  spectral supports exactly for n ≤ 4; 0 ≤ F_4 ≤ 1 on a grid; the block-count bound 3 + 4n(X) + 16(X + 1)/(3n(X)) for R = 1, 3,
  10 and X up to 10¹²;
- the moments E(1 + cos 2πφ)² = 3/2, E(1 + cos 2πφ)⁴ = 35/8;
- the κ = 6 bound for the explicit Amit–Olevskii sets on sampled intervals (max 3.267).

## Audit record
- Revision 0 (2026-12-08): written against `targets/density-zero-spectrum/AUDIT.md` (N161 PARTIAL), with all required fixes of
  the hostile audit and the credits of its literature table. `main.tex` md5 d0f6e5b7af80fca38d7d7f438a80eac6, `main.pdf` md5
  6989ddada2e666aec013191ccefb97c8, 14 pp.
- Paper audit 1 (`AUDIT_paper_1.md`, on revision 0): **PASS WITH FIXES**. Required: S1–S5 (scope relative to Nazarov's
  partition condition (3.4): §1.2(5), Remark 3.7(2), §1.4, §8 first bullet, Problem 2), M1 (Remark 5.9, norm balls), C1
  (description of the sentence before the quote). Optional: P1–P7. No mathematical error in Theorems 1, 2 or their proofs.
- Paper audit 2 (`AUDIT_paper_2.md`, on revision 0, with scripts in `code_audit2/`): **PASS WITH FIXES**. Required: S1
  (abstract scope), S2 (lattice skeletons of Corollaries 1.1 and 5.3), S3 (Problem 2 for Riesz skeletons), C1 (integer N in
  Proposition 7.1), P1 (remark after Proposition 7.5). Optional: O1–O4. No mathematical error in Theorems 1, 2 or their
  proofs.
- Revision 1 (2026-12-08): every required fix of both audits applied with the auditors' texts, merged into one scope statement;
  optional wording and bibliographic items taken or declined as listed in `REVISIONS.md`. `main.tex` md5
  12770e67d3cca47fa024aede222df18d, `main.pdf` md5 da3d1bc7ec8ff2dc6be91e27c85900c1, 15 pp.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 12770e67…, main.pdf md5 da3d1bc7…, 15 pp.).
Credit as recorded in `targets/density-zero-spectrum/AUDIT.md` and the paper audits: Theorem 1 new in its generality (no known Riesz skeleton where it adds
information beyond Nazarov's condition (3.4) or periodization); Theorem 2 (no zero divisors; recurrence) new as far as we can tell; the question open
(N161 PARTIAL). Marked final 2026-12-08 00:58 PT. The paper is not final. Credit: Theorem 1 new in its generality,
with information beyond Nazarov's condition (3.4) and the periodization argument only for separated sets whose periodizations
all have full measure (no such Riesz skeleton is known); Theorem 2 (constructor's H) new as far as we can tell and not affected;
Theorem L and Corollary L_d known (Corollary 3.6; Nazarov 1993 §3.5); Propositions 3.3, 4.2, 7.3 known methods; Proposition 7.2
a minor variant of Amit–Olevskii Theorem 1. N161 PARTIAL; the question of Nazarov and Olevskii remains open.
