Curated by Paata Ivanisvili

## Version 2.1 (03:18 PT, 22 December 2026): the question on U(𝕋) has been answered

Nazarov's question on U(𝕋), which stands in the same passage as the question on H^∞, has a positive answer: N139, `targets/coefficient-problem-u`, Theorem 1 of `paper/coefficient-problem-u`. The last sentence of "Scope" in Section 1.4 and the remark "The space U(𝕋)" in Section 10 now say so; before, they called the question "not addressed here". New: the version line, one entry of the bibliography ([CP2]), the prescribed acknowledgment.

No theorem, proof or number changed. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 2.1".
22 pages. `main.tex` md5 `e237bcb6ebe2514387ea45c25ed4222f`, `main.pdf` md5 `a640a50b7034aa2d5c5d9638cfd364aa`; clean log.
**The paper cites Theorem 1 of the companion paper. If this number changes, the citation must be changed.**
The record of version 2 follows; what it says on U(𝕋) describes the state of 8 December 2026.

# Status — paper/hinf-large

- Target: hinf-large (problem N140). Nazarov's question whether H^∞(𝔻) is large in H²(𝔻), from *The Bang solution of the
  coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287 (English transl. St. Petersburg Math. J. 9 (1998), no. 2,
  407–419). Quoted verbatim from the English draft `data/pdf/arch_coe.tex` (the archived copy of 22 March 2023 cited in the
  paper): the question in Part 5, lines 888–897; the definition of "large" in Part 1, lines 48–53; the a priori assumption in
  lines 288–295 and 303–306; the trivial necessary condition in Part 2, lines 313–321. Every line locator used in the paper was
  re-checked against this file.
- **Answer and scope: N140 is SOLVED.** The answer is YES, with a uniform constant: ‖F‖_∞ ≤ (π/2)K₀β⁻⁴ < 143β⁻⁴. The sharp
  constant is open: 1.144β⁻¹ < C_*(β) < 143β⁻⁴, so the exponent of 1/β lies between 1 and 4. The paper says this in the
  abstract, in §1.3 ("Scope") and in §9. Nazarov's U(𝕋) question from the same passage is not addressed, and the paper says so.
- Paper: `main.tex` / `main.pdf`, **15 pp.**, "On the largeness of $H^\infty$ in $H^2$: an answer to a question of Nazarov".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or email.
  - PDF Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
  - Built with `hyperref` options `hidelinks,hypertexnames=false`. For revision 1, four pdflatex passes give no warnings, no
    undefined references and no over- or underfull boxes, and the paper is still 15 pp. Auxiliary files removed.
  - The last line before the bibliography is the required acknowledgment line, verbatim. It is the only mention of companies
    or software agents in the paper and the code; this file does not repeat it.
- Sources: written from `targets/hinf-large/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`). The numerics in `code_A/`, `code_audit/` and `code_blind/` are reported in Appendix A as
  evidence only. The companion paper `paper/large-spaces/main.tex` is cited as [CP], and its conventions are reused (quotation
  by part and line of `coe.tex`; preamble; bibliography entries [Ba2], [Bg], [dLKK], [Ki2], [Na] and [Ve], copied verbatim).
- md5 (revision 1): `main.tex` 35372423875ff14f355fbd6e0308062b (679 lines); `main.pdf` 8abef5bca30b4ecd47936b904e8122f9.
- md5 (revision 2, cosmetic: a paragraph break restored in the proof of Proposition 1.7; "gives" → "would give" twice in Remark 4.11):
  `main.tex` df07c301bc917646a219f4cb878d718e; `main.pdf` 7eb603f0c08e91eb52ebacb10092415d.
  The audited version 0 was `main.tex` 27a3b64ef478e2bf1ef8c52288ccc326 (680 lines) and `main.pdf`
  4edc9258bd2255a510e5d24b8c6a179f. The changes are listed fix by fix in `REVISIONS.md`.

## Required fixes of the result audits (all applied in the draft)
- **λ = 0.** The paper never claims that the gradient is analytic at λ = 0. Lemma 4.2 and the paragraph after it,
  Theorem 4.1, Step 3 of Theorem 5.1, and Remark 4.10 all work with λ > 0 and pass to weak limits. Existence of a minimizer at
  λ = 0 is stated as unknown and is not used. (audit F1)
- **Exponent-2 reading withdrawn.** The small-dictionary stress test (constructor §6.2) is not reported. Remark 9.2 proves
  that, with only I(g), I(g') ≤ ½, the test-function estimate cannot beat b⁴log²(1/b). Appendix A reports the audit's
  1.25β⁴log²(1/β). (audit F2)
- **Conditional exponent 2.** Remark 9.3 states it as conditional, with a complete proof: if ‖g‖² + ‖g'_j‖² ≤ S uniformly,
  then C_*(β) ≤ (π/2)(1+S)β⁻². It says the existence of S is unknown, and that the minimizer numerics are weak evidence on one
  family only.
- **Kislyakov.** The reference is [Ki1], Trudy Mat. Inst. Steklov. 155 (1981), 77–94, Zbl 0506.42006, for the z^j case; the
  1988 Ann. Inst. Fourier paper [Ki2] is "see also". (audit F3)
- **H^p.** The bound is p-dependent: ‖F‖_{H^p} ≤ πβ⁻²/sin(π/p) ≤ (p/2)πβ⁻². Remark 7.2 proves that a p-uniform bound would
  give an H^∞ bound. The paper explicitly does not claim C_*(β) ≤ 3πβ⁻², and notes that 3πβ⁻² holds for ‖F‖_{H^p} only when
  p ≤ π/arcsin(1/3) = 9.244….
- **BMOA wording.** BMOA is presented as a weaker conclusion: Proposition 1.6, and "What does not work" item (1). (audit F4)
- **Novelty wording.** §1.6 says that the survey [Ve, §5.3] presents Nazarov's theorem and does not mention Hardy spaces,
  that no later work was found, that the z^j case is Kislyakov's, and that the theorems and the combination of ingredients are
  new as far as we can tell. (audit F6)
- **Interpretation choices A1–A7** of `NOTE.md` are stated in §1.2.
- **Constants recomputed** (`code/constants.py`): c₂ = 1.1394075 (the constructor's 1.139417 is a slip with no effect),
  K₀ = 90.4547, (π/2)K₀ = 142.086.

## Contents and status of the results
Numbering is that of the compiled paper.

| Item | Statement | Status |
|---|---|---|
| Question 1.1, (A1)–(A7) | Nazarov's question for countable Bessel systems with (B_ℝ) and (N_β); interpretation choices | as locked in `NOTE.md`, verified in `audit_hostile.md` |
| Thm. 1.2 | (B_ℝ) + (N_β) ⟹ F ∈ H^∞, ‖F‖_∞ ≤ (π/2)K₀β⁻⁴ < 143β⁻⁴, \|⟨F,ψ_j⟩\| ≥ a_j (also with \|Re⟨F,ψ_j⟩\|) | NEW as far as we can tell; verified (constructor Thm 3.1 / Cor 3.8; audit; blind) |
| Thm. 1.3 = Thm. 5.1 | disc algebra, every C > (π/2)K₀β⁻⁴; explicit form (π/2)K₀(1−2θ)^{−1/2}(1−η)^{−4}β⁻⁴ | NEW as far as we can tell; verified (constructor Thm 4.4; blind Thm 3 by a different route). The z^j case is Kislyakov 1981 |
| Thm. 1.4, Thm. 4.1, Lemma 4.9 | non-uniform: ‖F‖_∞ ≤ π/2, \|⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*⁴/K₀ (real-part form proved; see the sentence after Thm 1.4); finite form; passage to countable J | NEW as far as we can tell; verified (constructor Cor 3.10; blind Thm 1). (4.2) now restricted to a_jb_j > 0 (fix M2 of audit 1) |
| Cor. 1.5 | for countable J and (B_ℝ) systems: H^∞ large ⟺ A large ⟺ inf‖ψ_j‖_* > 0 | verified (audit F5, first half). "J countable" added (fix M4 of audit 1) |
| Lemmas 2.1–2.2, Remark 2.3, (F1)–(F2) | dual norm = L¹/H¹₀ distance, norming function, same over A; reduction to H²; necessity of (N_β) | classical / elementary |
| Lemmas 3.1–3.2 | properties of Φ(z) = φ(\|z\|), φ' = arctan; I, Bregman bound, I ≤ ½ ⟹ A(\|g\|) ≤ c₂ | elementary; verified |
| Lemmas 4.2–4.8 | partial minimization (λ > 0), splitting identity, sign maximization, Bregman term tested on H^∞, outer test function, integral bounds, key estimate | verified (constructor Lemmas 3.2–3.7, audit) |
| Remark 4.10 | the λ = 0 case: not claimed, not used | fix F1 |
| Remark 4.11 | an independent argument, not reproduced here, with K ≈ 77.47, i.e. (π/2)K ≈ 121.7β⁻⁴ | worded as unproved (fix S1); not claimed, not used |
| Remark 6.1 | special classes: bounded functions (‖ψ‖_* ≥ ‖ψ‖₂²/‖ψ‖_∞), inner functions, kernels (F = 1/β, trivial), z^j (Kislyakov) | (a) elementary, beyond the verified list (see below); (b) verified (trivial); (c) literature |
| Remark 6.2 | L¹ reading ‖ψ_j‖₁ ≥ β ⟹ ‖ψ_j‖_* ≥ cβ/log(e/β) ⟹ C ≲ β⁻⁴log⁴(e/β) | audit F5, second half: was a sketch; **proof completed here** (Kolmogorov weak (1,1)). Beyond the verified list (see below). Conjugation slip corrected (fix M3 of audit 1 = fix M1 of audit 2) |
| Prop. 7.1, Prop. 1.6 | complex L^∞ with πβ⁻²; F = P₊G with \|F(0)\| ≤ πβ⁻², Garsia norm ≤ πβ⁻², (H¹)*-norm ≤ πβ⁻², ‖F‖_{H^p} ≤ πβ⁻²/sin(π/p) | KNOWN IN SUBSTANCE (Nazarov + Riesz projection, constant 3π); constant π from blind Prop 4 / Cor 5, verified |
| Remark 7.2 | a p-uniform H^p bound would give an H^∞ bound; 3πβ⁻² not claimed | blind Cor 5; verified |
| Prop. 1.7 (proved in §8) | (a) C_*(β) ≥ (1+√5)/(2√2)β⁻¹ > 1.144β⁻¹ (Schwarz–Pick); (b) Nazarov's example, for n ≥ 2: real coefficients force ‖F‖₂ ≥ (√2/π)β⁻², but (1+iz)/√2 works; (c) degree < k: ≤ √kβ⁻¹ via Ball's complex plank theorem | verified (constructor §4.2, blind §4). (b) restricted to n ≥ 2, since (B_ℝ) fails for n = 1 (fix M1 of audit 1) |
| Problem 9.1 | the order of C_*(β) | open |
| Remark 9.2 | Szegő-kernel example: Q(ψ,V) ≤ (e²π²/2)ε²log²(1/ε) ≤ 2e²π²b⁴log²(√2/b) | **beyond the verified list** (see below); numerics in `code/constants.py` |
| Remark 9.3 | conditional bound (π/2)(1+S)β⁻² | verified as conditional (constructor §4.3, audit) |
| Remark 9.4 | U(𝕋) not addressed; why the method does not transfer | informal remark; no claim |
| Remark 9.5 | link to K. Ball's question for Z = L¹/H¹₀ (cotype 2 by Bourgain): Theorem 1.2 gives Ball's conclusion for unit vectors whose upper 2-estimate comes from (B_ℝ) | **beyond the verified list** (see below) |
| Appendix A | numerics, evidence only | from `code_A`, `code_audit`, `code_blind`, `code/constants.py`. The λ = 0 pipeline is labelled discrete-model only, and the variant is labelled not proved (fixes S4 and S2 of audit 2) |

## Items beyond the verified list (flagged for the paper audits)
1. **Remark 9.2**, the explicit Szegő-kernel upper bound with complete proof. It quantifies audit F2 and §5.2, where it was
   only a numerical observation. Choices: ε = 1−r ≤ 1/10, ℓ = ε log(1/ε), ℓφ(H) = ½. The proof uses the outer function h with
   \|h\|² = 1+V², point evaluation in H², the bound 1−ω ≤ (1−r²)/(4rℓ) < 1/L, and ℓ^{−2/L} ≤ e². `code/constants.py` checks the
   bound for 1−r = 10^{−k}, k ∈ {1,2,3,4,6,8,12,16}; the ratio to the bound is 0.011–0.049.
2. **Remark 9.5**, the Ball/Bourgain link. It uses the real-part form \|Re⟨F,ψ_j⟩\| ≥ a_j, which the proofs give. The
   attribution of "L¹/H¹ has cotype 2" to Bourgain, Acta Math. 152 (1984), was checked against two abstracts that credit that
   paper with it: Pisier, arXiv:math/9201228, and Trans. AMS 294 (1986), no. 2. The audit's literature report §6 item 5 names
   the same result.
3. **Remark 6.2**, the L¹ reading. The audit gave a sketch; the paper gives a complete short proof, but without explicit
   constants (absolute c, C₁).
4. **Real-part strengthening.** Theorems 4.1, 5.1 and Lemma 4.9 are stated with \|Re⟨F,ψ_j⟩\|. This is immediate from the
   sign inequality. Since revision 1, a sentence after Theorem 1.4 says so, and Remark 9.5 points to the proof (fix P1 of
   audit 2; optional P5 of audit 1).
5. **Remark 6.1(a)**, bounded and inner systems; elementary.
6. **Remark 4.11** gives the blind constants K ≈ 77.47 and 121.7β⁻⁴ as the outcome of "an independent argument, not
   reproduced here". It says that the argument has not been verified in full, that the constants are not claimed, and that
   nothing in the paper depends on them (revision 1: fixes S1 of both audits, merged). Its one-sentence description of the
   argument follows blind_reconstruction H3: polynomial anti-analytic corrections of bounded degree, weak duality through
   Φ* = −log cos\|·\|, and an outer cutoff of the single minimizer.
7. **"What does not work", items (2) and (3)**, hard and analytic truncation. Since revision 1 (fixes S2 and S3 of
   audit 1), the Lagrange-multiplier description is labelled formal. The estimates for truncation are described as "the
   estimates we tried, which are not included here". The non-self-adjointness of the analytic truncation is labelled as a
   numerical check, not reproduced here. These are heuristic (constructor §5) and make no claim.

## Weakened or not included
- The blind constants 77.47 and 121.7 are not proved in the paper. They appear only in Remark 4.11 and Appendix A, worded
  as unproved, and the theorems use K₀.
- The abstract no longer speaks of "best anti-analytic corrections". The corrections come from a regularized partial
  minimization, and no minimizer at λ = 0 is assumed (fix S3 of audit 2).
- The sharpness example of the log loss in the L¹ comparison (audit §2: ψ = δ^{−1/2}P₊1_I) is omitted.
- Constructor §6.2 (the stress test) is omitted.

## References
Twelve items. Bibliographic data were checked against primary sources (kept in `/tmp`, not in the repository) or taken from
the audited companion paper.
- [Ba1] Ball, *The complex plank problem*, Bull. London Math. Soc. 33 (2001), no. 4, 433–442, DOI 10.1017/S002460930100813X
  (Crossref). The statement used (finitely many unit vectors, Σt_j² = 1) was checked in the survey source.
- [Ba2] Ball, Handbook survey (2001), §3.4: copied from [CP]. Revision 1 adds DOI 10.1016/S1874-5849(01)80006-1 (fix C4 of
  audit 2; Crossref, pp. 161–194).
- [Bg] Bang, Proc. AMS 2 (1951), no. 6, DOI 10.1090/S0002-9939-1951-0046672-4 (Crossref). "no. 6" was added in revision 1
  (optional C2 of audit 1 and O8 of audit 2).
- [Bo] Bourgain, Acta Math. 152 (1984), no. 1–2, 1–48, DOI 10.1007/BF02392189 (Crossref). Zbl 0574.46039 is printed since
  revision 1 (optional O8 of audit 2).
- [CP] the companion paper; cited for its Lemma 2.1 and Section 6 (numbering checked in its PDF).
- [dLKK]: from [CP]. Revision 1 adds Zbl 0372.42004 (fix C1 of audit 2; audit 1 cites the same zbMATH entry).
- [Ga] Garnett, *Bounded Analytic Functions*, revised first ed., GTM 236 (2007), DOI 10.1007/0-387-49763-3. Cited by chapter
  only: II (outer functions), III (Kolmogorov), IV (duality), VI (BMO, Garsia norm).
- [HV] Hollenbeck–Verbitsky, J. Funct. Anal. 175 (2000), no. 2, 370–392, DOI 10.1006/jfan.2000.3616 (Crossref).
- [Ki1] Kislyakov, Trudy Mat. Inst. Steklov. 155 (1981), 77–94, Zbl 0506.42006 (zbMATH). The content claim is from the audit's
  literature report.
- [Ki2]: from [CP]. Revision 1 adds DOI 10.5802/aif.1138 (fix C2 of audit 2, optional C1 of audit 1; Crossref and the journal
  page were checked by audit 2).
- [Na] Nazarov: from [CP]; quotations re-checked line by line. Revision 1 adds Zbl 0908.42002 (fix C3 of audit 2; audit 1
  cites the same zbMATH entry).
- [Ve] Verreault, Bull. LMS 58 (2026), e70230: from [CP] (§5.3: Nazarov's theorem; no Hardy spaces).

## Code
`code/constants.py` (single-threaded, under 1 s) recomputes c₁, c₂, K₀, (π/2)K₀, the cutoff 16√2c₂/e, the blind K, and
(1+√5)/(2√2), and checks the bound of Remark 9.2. Its output is in `code/constants_output.txt`; the folder is 12 KB.
The code is unchanged in revision 1. The paper no longer points to the script from the proof of Prop. 1.7(a) (optional O4 of
audit 2); only Appendix A refers to it.

## Audit record
| Round | Version | Verdict | Required items | Result |
|---|---|---|---|---|
| Paper audit 1 (`AUDIT_paper_1.md`, completed 2026-12-08 02:40 UTC) | version 0 (md5 27a3b64e…, 4edc9258…) | PASS WITH FIXES | M1–M4 (math), S1–S3 (scope) | all applied in revision 1 |
| Paper audit 2 (`AUDIT_paper_2.md`) | version 0 (md5 27a3b64e…, 4edc9258…) | PASS WITH FIXES | M1, S1–S4, C1–C4, P1, the two `STATUS.md` rows | all applied in revision 1 |
| Revision 1 (`REVISIONS.md`) | `main.tex` 35372423…, `main.pdf` 8abef5bc…, 15 pp. | — | — | (History) awaiting confirmation; both confirmed, see below |

- In three places the two audits address the same passage, and their texts are merged:
  - Remark 6.2 (audit 1 M3, audit 2 M1);
  - Remark 4.11 (both S1): audit 1's text, with audit 2's "not verified in full / not claimed / not used";
  - [Ki2] (audit 2 C2, audit 1 optional C1; the texts are identical).
- Optional items taken: presentation and bibliography only, with no change of content. These are P1–P6 (P4 without the
  k → l rename) and C2 of audit 1, and O4, O7 and O8 of audit 2.
- Optional items declined because they change content: O1, O3, O5 and O6 of audit 2. The reasons are in `REVISIONS.md`.

## Status
- Re-reviews of revision 1: audit 1 PASS (cosmetic note: a blank line lost in the proof of Proposition 1.7); audit 2 PASS (optional polish
  "gives" → "would give" in Remark 4.11).
- Revision 2 (cosmetic only; no mathematical text changed) applies these two points.
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS and both confirmations of the cosmetic revision 2 PASS on
  main.tex md5 df07c301…, main.pdf md5 7eb603f0…, 15 pp.). Credit as recorded in `targets/hinf-large/AUDIT.md`: Theorems 1.2–1.4 new as far as
  we can tell (the case ψ_j = z^j is due to Kislyakov); N140 SOLVED; the sharp exponent of 1/β (between 1 and 4) open. Marked final 2026-12-07 18:44 PT.

(History) **Awaiting confirmation of revision 1 by both paper auditors** (revision 1 written 2026-12-08 02:36 UTC by the system clock; draft
written 02:00 UTC; no git operations performed). The paper is not final.

---

# Version 2 (exponent 2)

Written 2026-12-08, finished 11:32 UTC by the system clock; the writer performed no git operations. The v1 record above (FINAL; `main.tex`
df07c301…, `main.pdf` 7eb603f0…, 15 pp.) is kept as it was. Version 2 edits `main.tex` in place.

- Paper: `main.tex` / `main.pdf`, **22 pp.**, same title. Author line and PDF Author "Curated by Paata Ivanisvili"; Creator and
  Producer empty. The acknowledgment line is byte-identical to v1 and is still the only mention of companies or software agents in
  the paper and the code.
- Build: four pdflatex passes (version 2 at 11:28 UTC, revision 1 at 11:57 UTC); no warnings, no undefined references, no over-
  or underfull boxes. Auxiliary files removed.
- md5 (version 2, audited): `main.tex` de8f32928bd39f44741b6f163efc6544 (974 lines); `main.pdf` cd0c7e0de3134eb4cd6f42dfa189a020;
  22 pp.
- **md5 (version 2, revision 1; current files): `main.tex` e86566b1d24d79d03f6ebcb61f5829cc (974 lines); `main.pdf`
  0f1474f1a8e23fddfb81a784bb72ea80; 22 pp.** Revision 1 applies the presentation fixes P1–P3 of both version-2 paper audits
  (`REVISIONS.md`, "Version 2, revision 1"); no statement, proof or constant changes.
- Numbering: new §1.4 "Exponent 2" (Theorems 1.8, 1.9, Proposition 1.10) and new §9 "Exponent 2" (Lemmas 9.1–9.4, Corollary 9.5,
  Lemmas 9.6, 9.7, Theorems 9.8, 9.9, Lemma 9.10, Corollary 9.11, Lemma 9.12). The old §1.4–§1.7 are now §1.5–§1.8; the old §9 is now §10 (Problem 10.1, Remarks
  10.2–10.5, new Remark 10.6). The proof of Proposition 1.10 is at the end of §8.
- Sources: `targets/hinf-large/constructor_B.md` (Lemma B.1, Corollary B.2, Theorem B.3, Lemma B.4, Corollaries B.4 and B.5,
  Proposition B.10, §7(c), §8.2), `audit_hostile_B.md` (fixes F1–F9, Remark B.9, literature), `blind_reconstruction_B.md`
  (Lemma L2, Lemma P, Corollary J′, Lemma K2, E1–E4), and the coordinator's verdict on the second pass in `AUDIT.md`.
- Answer and scope: N140 stays SOLVED. New: the uniform constant has Nazarov's order β⁻². C_*(β) ≤ C_*^{Re}(β) ≤ 27.09β⁻²
  (24.19β⁻² optimized) is verified; C_*^{Re}(β) ≤ π√6β⁻² < 7.70β⁻² is flagged (item 1 below). The real-part form is of exact order
  β⁻² (Proposition 1.10). For the modulus form the order is open, between β⁻¹ and β⁻²; the paper says this in the abstract, in §1.4
  ("Scope") and in §10.

## Version 2: new results and their sources
| Item (v2 numbering) | Statement | Source | Status |
|---|---|---|---|
| Thm. 1.8(a), Thm. 9.8 | (B_ℝ) only: F ∈ H^∞, ‖F‖_∞ ≤ m_{3/4}(2σ_{3/4})^{1/2} < 13.543, \|Re⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*²/2. Finite form: ‖F‖_∞ ≤ s·m_α, \|Re⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*²/(1+2σ_α/s²) | constructor Cor. B.4 | VERIFIED (hostile B; blind B E2). "13.55" corrected to 13.543 (F4) |
| Thm. 1.8(b), Thm. 9.9 | (B_ℝ) + (N_β): F ∈ A, ‖F‖_∞ ≤ 27.09β⁻², \|Re⟨F,ψ_j⟩\| ≥ a_j; with α = 0.8407: 24.19 and 12.091 | constructor Thm. B.3, Cor. B.5 | VERIFIED (hostile B; blind B E1 and E3, with its own constant) |
| Lemmas 9.1, 9.2 | properties of Φ_{α,s}, φ'' = (1+r²/s²)^{−α}; transfer of Lemmas 3.2(i)–(iii), 4.2–4.5 and of the limit argument | constructor Lemma 1.1 (class (G)) | verified in substance (hostile B). Hessian at 0 written as ω(0)I = I (F1). Lemma 9.1(iii), (iv) also list the Lipschitz bound for ∇Φ and the upper Bregman bound, so the transfer covers every property of Lemma 3.1(i)–(iv) |
| Lemma 9.3 | identity (9.1): ∫v w̄ dm + λ∫\|k\|² w̄ dm = ⟨f, Gw⟩ for w ∈ H^∞, v = gḠ | constructor (proof of Lemma B.1); blind B (Remark 2.1, Lemma L2) | stated here as a separate lemma (item 2) |
| Lemma 9.4(a) | weak L²: X_R ≤ 2M²‖f‖₂²/(φ'(R)²R), with no λ-term | constructor Lemma B.1 (which has an extra 8√λ‖f‖²/φ'(R)) | streamlined (item 2) |
| Lemma 9.4(b), Cor. 9.5 | ‖W‖₂² + (∫W)² = 2‖P₊(fḠ)‖₂² ≤ 2M²‖f‖₂²; ‖g‖₂² ≤ 8 + c₂ for ‖f‖₂ ≤ 1 | blind B Lemma L2; hostile B Remark B.9 and F9 (re-derived) | item 3 |
| Lemma 9.6 | moment bound ∫Υ_α(\|g\|/s) dm ≤ σ_α/s², Υ_α(x) = (1+x²)^α − 1 (called Ψ_α before revision 1) | constructor Cor. B.2 | VERIFIED. σ_α is defined directly as α2^αA_α + ∫₁^∞Υ_α''b_α; this equals the constructor's σ, since min(A₁, B₁) = A₁ |
| Lemma 9.7 | Br(g',g) ≥ t²b²/(2(1+2σ_α/s²)) | constructor Lemma B.4 | statement VERIFIED; proof streamlined (item 2) |
| Lemma 9.10, Cor. 9.11, Lemma 9.12, Thm. 1.9 | r² ≤ 2φ(r) + (4/π²)(r arctan r)²; ‖g‖₂² ≤ 3‖f‖₂²; Br ≥ t²b²/(2(1+6ρ²)); π√6/2 (non-uniform), π√6β⁻² (H^∞), 7.70β⁻² (A) | blind B (Lemma P, Cor. J′, Lemma K2, E1–E3) | **beyond the double-verified list** (item 1) |
| Prop. 1.10 (proof in §8) | C_*^{Re}(β) ≥ (3/(√2π))β⁻² − √2/π > 0.675β⁻² − 0.451 for 0 < β ≤ √3/2 | constructor Prop. B.10; blind B E4 | VERIFIED; known in substance (credits below). The proof of ‖ψ_j‖_* ≥ (3/(2n))^{1/2} uses the Möbius map of the constructor and the arithmetic–geometric mean inequality |
| Constants (§9.3) | m_{3/4} = 2.622057…, q_{3/4}(1) = 0.452481…, σ_{3/4} = 13.33754…, 27.08476…, 13.54238… (all truncated); Riemann-sum upper bounds σ_{3/4} < 13.3377 and 27.085; α = 0.8407: 24.1813…, upper bound < 24.1815 | constructor; hostile B (F7) | recomputed in `code/constants_v2.py`. The Riemann-sum bound at α = 0.8407 is new here (C ≤ 24.181449, C/2 ≤ 12.090725) |

## Version 2: credits (as printed in the paper)
- The profile φ'' = (1 + r²/s²)^{−α}, ½ < α < 1, is Nazarov's L^p functional (coe.tex Part 2, lines 410–442, with s = 1 and
  α = 1 − 2/p). Credited in §1.5, §1.7 and §9.1, with the difference in use: Hölder's inequality against ‖ψ_j‖_q there; a bounded
  gradient and integrability against weak-L² tails here (F3).
- Proposition 1.10 is "known in substance": it is Nazarov's lower bound for real L^∞ (coe.tex Part 2, Remark 1, lines 335–370),
  transferred to the real-part form as in the paper's Proposition 1.7(b); the new point is the bound (3/(2n))^{1/2} for the dual
  norms. Credited in §1.7 (F2).
- The L² identity of Lemma 9.4(b) is due to blind reconstruction B (Lemma L2) and was re-derived in hostile audit B (Remark B.9).
  The paper does not cite internal documents; the credit is recorded here.
- Novelty: §1.7 says that Theorems 1.2–1.4, 1.8 and 1.9 and the combination of ingredients in their proofs are new as far as we
  can tell. Hostile audit B found no earlier bound of order β⁻² for H^∞.

## Version 2: items beyond the double-verified list (flagged for the paper audits)
1. **Theorem 1.9 and its proof** (§9.5: Lemma 9.10, Corollary 9.11, Lemma 9.12): K = π√6, K' = π√6/2, and 7.70β⁻² in the disc
   algebra. This is the route of blind reconstruction B. By `AUDIT.md` it rests on Lemma L2, which the hostile auditor re-derived,
   and it may be used only with its complete proof, which the paper gives. The proof of Lemma 9.10 uses two numerical evaluations,
   √(1+1.43²) ≤ 1.745 < 1/(π/2 − 1) = 1.7519… and G(1/1.43) = 0.0257… > 0, which `code/constants_v2.py` checks. Places that quote
   Theorem 1.9: the abstract (π√6β⁻² < 7.70β⁻², and π√6/2 for the non-uniform form), the paragraph after Proposition 1.6, the
   display after Proposition 1.10 in §1.4, Remark 6.1(a), the display at the start of §10, Remark 10.3 (last two sentences) and
   Remark 10.5 (7.70). If Theorem 1.9 is not accepted, these places must fall back to 27.09β⁻² and 13.543 (in Remark 10.3, to
   S = 16 + 2c₂ only).
2. **Streamlined proofs for Theorem 1.8.** The statements and constants are the verified ones, but the proofs are shorter than the
   audited ones. (a) Lemma 9.4(a) has no λ-term, because the λ cross terms in identity (9.1) cancel exactly (blind B, Remark 2.1);
   the constructor's Lemma B.1 carried an extra 8√λ‖f‖²/φ'(R). (b) Lemma 9.7 uses the plain norming function ν_ψ and the
   subadditivity of y ↦ (1+y)^α − 1, without the outer cutoff, θ, Y or λ₀ of the constructor's Lemma B.4. (c) σ_α is defined
   without min(A₁, B₁); the value is unchanged. (d) Identity (9.1) is stated once (Lemma 9.3) and used for both parts of Lemma 9.4.
3. **Lemma 9.4(b), Corollary 9.5 and Remark 10.3.** Remark 10.3 now says that S = 16 + 2c₂ is admissible, giving
   (π/2)(17 + 2c₂)β⁻² < 30.3β⁻²; that S = 6 is admissible, giving (7π/2)β⁻² < 11β⁻²; and that rescaling gives π√6. These come from
   blind B Lemma L2 and hostile B Remark B.9 and F9; they are not in the coordinator's VERIFIED list.
4. **Remark 4.10** (consistency update). For ‖f‖₂ ≤ 1 the minimizers k_λ(f) are bounded in L² uniformly in λ (Corollary 9.5), so a
   weak limit point attains the infimum at λ = 0, by weak lower semicontinuity of I. This is new, with a short proof in the remark,
   and it is not used. In v1 the remark said that attainment was unknown.
5. **Remark 10.2** (new last sentences). By Lemma 9.4(b), ∫(|g| arctan|g|)² dm ≤ π²/2 for minimizers with ‖f‖₂ ≤ 1, while the
   function u gives ℓ(H arctan H)² ≥ arctan²(1/(πℓ))/(π²ℓ) > 5.29 when ℓ ≤ 1/25, in particular when ε ≤ 0.008. New; the numbers are
   in `code/constants_v2.py`.
6. **Remark 10.6** (real signs and complex phases). The proved parts (r_j ≥ 0, r_j ≥ a_jQ(ψ_j, V_η), Q ≤ ‖ψ‖₂², and
   ‖ψ_j‖₂² = 2/n < 4β²/(3 − 2β²) on the system of Proposition 1.10) follow constructor §7(c), which hostile B marked valid. The
   conclusion is worded "suggests, but does not prove" (F5).
7. **Immediate consequences added for consistency:** Remark 6.1(a) (π√6 for inner functions); Remark 6.2 (Cβ⁻²log²(e/β) with
   Theorem 1.8); Remark 7.2 and the paragraph after Proposition 1.6 (admissible constants of order β⁻² now exist, by a different
   argument); Remark 10.5 (143 improved to 27.09 and 7.70 in Ball's question); Appendix A, paragraph "Minimizers", whose last
   sentence now points to Corollary 9.11 instead of the hypothesis of the old Remark 9.3.
8. **Constants at α = 0.8407** (24.19 and 12.091). Hostile B recomputed 24.1813 by quadrature; the Riemann-sum upper bound is new
   here. §9.3 states that the numerical constants of Theorem 1.8 rest on these computations, and that the order β⁻² needs only
   σ_α < ∞ (F7).
9. **Appendix A, paragraph "Section 9"**: the new script `code/check_v2.py` (discrete model, evidence only) and the constructor's
   pipeline (§8.2: splitting identity to 1.1·10⁻¹⁰; the final ratio is at least 1.97 against a prediction of at least 1).

## Version 2: fixes of hostile audit B
F1: Lemma 9.1(ii), Hessian ω(0)I = I at 0. F2: §1.7, credit for Proposition 1.10. F3: §1.5, §1.7 and §9.1, credit for the L^p
profile. F4: 13.543 in Theorem 1.8(a). F5: Remark 10.6, conclusion labelled as not proved. F6: no undefined exponent symbol; the
orders are written out ("between β⁻¹ and β⁻²", "exact order β⁻²"); the κ in Remark 6.2 is v1 text and a local quantity, defined
there as κ = C₁δ. F7: §9.3 (quadrature, Riemann-sum upper bounds, the order needs only σ_α < ∞). F8: optional and not applicable
(it concerns the constructor's Remark B.6, which the paper does not use). F9: Lemma 9.4(b), Corollary 9.5 and Remark 10.3.

## Version 2: weakened or not included
- Nothing from version 1 is weakened. Theorems 1.2–1.4 and 5.1, Propositions 1.6 and 1.7 and their proofs are unchanged.
  Theorem 1.2 (143β⁻⁴) stays as the first, simpler bound.
- The abstract no longer mentions BMOA and H^p; Proposition 1.6 is unchanged.
- Not included: the constructor's Remark B.6; the condition (ME_γ) and the discussion of non-local estimates in its §7; any choice
  of s other than s = (2σ_α)^{1/2}; the numerics of blind B and of hostile B §3 (Appendix A reports `code/check_v2.py` and the
  constructor's §8.2 only).

## Version 2: code
`code/constants_v2.py` (about 5 s on one core; output `code/constants_v2_output.txt`) computes the constants of §9.3 (quadrature, a
ternary search for the optimal α, monotone Riemann sums at α = ¾ and α = 0.8407) and checks the numbers in Lemma 9.10, Remarks 10.2
and 10.3 and Proposition 1.10. `code/check_v2.py` (about a second on one core; output `code/check_v2_output.txt`) tests Lemma 9.4(a)
and (b), Lemma 9.6 and Corollary 9.11 on 1024 grid points; every predicted ratio is below 1 (worst values 0.149, 0.642, 0.054 and
0.453). `code/constants.py` is unchanged. The code folder is 40 KB. In revision 1 the comments of both scripts and one local
variable name in `constants_v2.py` follow the rename Ψ_α → Υ_α; both scripts were rerun at 11:56 UTC and reproduce their output
files byte for byte. md5: `constants_v2.py` 0d38ea22… (version 2: dd9a6d21…), `constants_v2_output.txt` 31e2e6c0… (unchanged),
`check_v2.py` 2f84f5f9… (version 2: 861a5b13…), `check_v2_output.txt` b2cd7ac1… (unchanged).

## Version 2: audit record
| Version | Files | Paper audit 1 | Paper audit 2 | Status |
|---|---|---|---|---|
| Version 2 | `main.tex` de8f3292…, `main.pdf` cd0c7e0d…, 22 pp. | PASS WITH FIXES (`AUDIT_paper_1_v2.md`): presentation fixes P1–P3; no mathematical, scope or citation fix; items 1–9 above checked completely, no error | PASS WITH FIXES (`AUDIT_paper_2_v2.md`): presentation fixes P1–P3; no mathematical, scope or citation fix; all new mathematics re-derived; items 1–9 above confirmed | required fixes applied in revision 1 |
| Version 2, revision 1 (`REVISIONS.md`) | `main.tex` e86566b1…, `main.pdf` 0f1474f1…, 22 pp. | PASS (re-review appended to `AUDIT_paper_1_v2.md`: only the 12 listed lines changed; P1–P3 verbatim; clean /tmp build; md5 match) | PASS (re-review appended to `AUDIT_paper_2_v2.md`: only the listed passages changed; P1–P3 exact; the other audit's truncated constants correct a rounding it had missed) | **FINAL** |

The optional suggestions O1–O7 of audit 2 are not applied; revision 1 applies the required fixes only (see `REVISIONS.md`).

## Version 2: status
**Version 2 FINAL** (passed two independent paper audits; both confirmations of revision 1 PASS on `main.tex` md5 e86566b1…, `main.pdf`
md5 0f1474f1…, 22 pp.). Credit as recorded in `targets/hinf-large/AUDIT.md` (second pass): exponent 2 new as far as we can tell; N140 stays
SOLVED; the order of the modulus form (between β⁻¹ and β⁻²) open. Marked final 2026-12-08 04:13 PT. Version 2 replaces version 1 as the paper of N140.

(History) **Version 2: awaiting confirmation of revision 1 by both paper auditors**

(History) Version 2: awaiting two independent paper audits (version 2 finished 11:32 UTC); both audits returned PASS WITH FIXES.
Revision 1 written 2026-12-08, finished 11:59 UTC by the system clock; the writer performed no git operations.
