Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 2, 29 December 2026, 17:38 PT).

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Question 1.2(a) of Jaye and Nazarov has a positive answer, and the maximum principle of Eiderman and Nazarov holds, for 1 < s ≤ 1.4012 in every dimension d ≥ 3 (`paper/reflectionless-every-dimension`) and for d = 3 for 1 < s ≤ 1.471 (for s > 1.4012 only in `targets/riesz-reflectionless-middle-range`, not in a paper); computer-assisted for s > 4/3; sheets N047 and N052. Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 23 pages. `main.tex` md5 `3c818f293362b98a0fcdc7961e332213` (before: `3e85f3d80c7cf183b9ec2f62d3f1b113`), `main.pdf` md5 `7f9a45585cabcb575e0a14e3f23d52aa` (before: `ec0c6c448dddcb567cd19d599385d63c`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**30 December 2026, 19:47 PT: note on later results; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** Question 1.2(a) of Jaye and Nazarov is now answered with yes in every dimension d ≥ 3 for all 1 < s ≤ 1.4012 and slightly beyond (`targets/riesz-reflectionless-all-dimensions/AUDIT.md`; sheet N052, Theorem VII), and for d = 3 for all 1 < s < 1.471 + ε₀, where ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range/AUDIT.md`, Part III; Theorem VI). For s > 4/3 the proofs are computer-assisted; they have passed hostile audits and blind reconstructions, and they are not in a paper yet, except for d = 3 and s ≤ 7/5. (Added at 23:05 PT: the part s ≤ 1.4012, for every d ≥ 3, is in the final paper `reflectionless-every-dimension` now.) So the maximum principle of Eiderman and Nazarov holds for these s (sheet N047). The open non-integer s that Section 8 names begin now at 1.471 + ε₀ for d = 3 and at 1.4012 + η′_d for d ≥ 4, with some η′_d > 0 that is not computed.

**30 December 2026, 14:32 PT: note on a later paper; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** For d = 3 Question 1.2(a) of Jaye and Nazarov is now answered with yes for all 1 < s < 7/5 + ε₀, with some ε₀ > 0 that is not explicit (computer-assisted; `paper/reflectionless-middle-range`, draft at that time, final since 15:50 PT; `targets/riesz-reflectionless-middle-range/AUDIT.md`, Part II; sheet N052, Theorem VI). So the maximum principle of Eiderman and Nazarov holds for d = 3 and 1 ≤ s < 7/5 + ε₀ (sheet N047, fifth Theorem). In the range 4/3 + η₃ ≤ s < 2, which Section 8 calls open for d = 3, this is the first interval of explicit length. Theorem E of this paper is used there.

**30 December 2026, 05:47 PT: note on later papers.** Abstract, and dated note after the first paragraph of Section 8: the maximum principle is proved for more orders, among them all integers 1 ≤ s ≤ d − 1 if d ≤ 11 (`paper/riesz-max-principle-integers`, draft of 30 December 2026; `paper/reflectionless-near-integers` and `paper/reflectionless-below-codimension-one`, both final). Three references added; no theorem and no proof changed. `main.tex` md5 3e85f3d80c7cf183b9ec2f62d3f1b113 (before: 210ae0e9669208a2d16ff09c5f2f2d6f), `main.pdf` 23 pages.

| | |
|---|---|
| Version | 2: Theorem F and Section 9, the maximum principle for s = 1 in every dimension (problem N047) |
| Pages | 23 (draft of version 2: 22; version 1.1: 17) |
| `main.tex` | md5 210ae0e9669208a2d16ff09c5f2f2d6f (audited draft: cec4b378bf8aadfec83c9de70b6df3ba) |
| `main.pdf` | md5 0af53ee3651ff1c9d75fb2f2f20484a4 |
| Audit 1 | `AUDIT_paper_1_v2.md`, md5 b2840aa9a712464657fa63ac052025aa: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 4 cosmetic or optional); programs in `code_audit1_v2/` |
| Audit 2 | `AUDIT_paper_2_v2.md`, md5 462e30a54d10693083bdc4173f8626bd: ACCEPT WITH FIXES (0 fatal, 0 major, 1 minor, 1 cosmetic, 1 optional); programs in `code_audit2_v2/` |
| Sources | `targets/riesz-reflectionless-additions/`: `constructor_A.md`, `audit_hostile_AD.md`, `blind_reconstruction_AD.md`; verdicts in `AUDIT.md` there |
| Changes | `REVISIONS.md`, sections "Version 2" and "Version 2, final" |

**Fixes of the two paper audits.** (In the reports the program folders are called `riesz_code_audit1/` and `riesz_code_audit2/`.)

| Item | Place | What was done |
|---|---|---|
| Audit 1 M1 = audit 2 no. 1 (minor) | Section 9, "Idea of the proof", item (1) | the reason for "at most one half" is corrected; text of audit 2 |
| Audit 1 M2 (minor), audit 2 no. 2 (cosmetic) | paragraph after Lemma 9.4 | the formula of [MPV11] is given, and (9.7) with an error term is credited to [MPV11, Section 3]; the words "for the coordinate directions" and "with φ = 1" were added in the merge |
| Audit 1 C1 (cosmetic) | Theorem F | ν ≠ 0 |
| Audit 1 C2 (cosmetic) | Remark 9.23, first sentence | new text |
| Audit 1 C3 (cosmetic) | Section 1.4 | the step used is Lemma 9.19 |
| Audit 2 no. 3 (optional) | Theorem F, last sentence; end of its proof | applied: the density bound also holds for the measures with growth exponent β > 1. The proof is complete in audit 2, and auditor 1 checked it during the merge |
| Audit 1 C4 (optional) | – | not applied: a sentence on the announcement of a talk; not needed |

No number of a theorem, lemma or equation changed. Merged by paper auditor 1; every changed place was read again in the compiled PDF.

**What is new.** Theorem F: θ_μ ≤ C(d) sup_{supp μ}|R¹μ| for all μ = ρ dm_d with ρ ≥ 0 continuous and compactly supported; so C*(d,1) < ∞ for every d ≥ 2, and the same constant serves for all measures with ν(B(x,r)) ≤ Λr^β, β > 1 (round m-spheres, m-planes, m ≥ 2). For d = 2 it is classical. The constant is not explicit. Problem 1 is solved for s = 1, Problem 3 (stability of lines) is answered (Corollary 9.22). Open: 4/3+η_d ≤ s < d−1.

**Which proof.** That of the blind reader (Sections 1 to 5 of the reconstruction). It is shorter than the constructor's: a line is excluded by the virial identity (9.10) instead of a principal value computation, no blow-up on the line is needed, and the bound for the curvature is linear in the density at infinity. The integrator re-derived every step while writing.

---

Record of the earlier versions:

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Abstract, Sections 1.2, 1.4 and 8 (the maximum principle holds for 1 < s < 4/3 + η_d; variant of the compactness step for 1 < s < d − 1; Question 6 is answered); references [Iva], [N047]; 17 pages instead of 16. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 7d603df298ad6d7356640daa99275472, `main.pdf` md5 20f9516aed3584f884d30f8c132451fa, 17 pages (other md5 sums in this file are older).

## Version 1.1 (00:27 PT, 22 December 2026): one passage on the state of two related questions; the paper stays FINAL

Section 1.1 quotes the David–Semmes question for integers 1 < n < d−1, and the unboundedness of the s-Riesz transform for non-integer 1 < s < d−1, as questions that wait for a maximum principle. Three sentences are added: the first question is answered (unrefereed preprint of 24 September 2026; proof checked twice by this project, problem sheet N046), the second in part (problem sheet N045), both without a maximum principle; the maximum principle itself is not settled by this. References [N045], [UR26] added.

No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
16 pages. `main.tex` md5 `d45f5bf1b5b4b7c8e22a0d8bcdee7516`, `main.pdf` md5 `2b86d6793a4ac13b2aa06b28746adb2b`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the audited text: `main.tex` md5 `807c0c3001c0b8861150e3a6298f39e8`, `main.pdf` md5 `50c9254de1c53559aa8ea8d6282094e8`; its record follows.

# Status — paper/riesz-max-principle

- Target: riesz-max-principle (problem N047).
  - The question is Conjecture 1.1 of Eiderman and Nazarov, *On the maximum principle for the Riesz transform* (arXiv:1701.04500;
    Oper. Theory Adv. Appl. 261 (2018)). The paper quotes it verbatim from `data/src/P118/main.tex`, lines 102–108, together with
    the convention on constants (line 100) and the abstract (line 75).
  - Further verbatim quotes in §1.1, §2.1 and §8:
    - [EN18]: lines 121 ("this method does not work for s<d−1"), 129 (the obstacle sentence), 133 (the Melnikov sentence) and 252
      (the Prat–Tolsa sentence).
    - Jaye's formulation of the question: Oberwolfach Report 34/2017, p. 2124 (PDF text kept in /tmp only).
    - [JNV13]: `data/src/P083/JNVJul2012.tex`, line 135.
    - [NToV14]: `data/src/P082/main.tex`, line 196.
    - [Tol26]: §4 of the arXiv:2607.16457 source (kept in /tmp only), lines 856–857. The label [90] printed in [Tol26] is
      written \cite{NToV14} in the quotation, with an explicit note in the text (revision 1, audit 2 C2).
  - The display tag inside the [EN18] quotation is "(1.1)", as printed in the source. The text then says "We refer to this
    inequality as (f2)" (revision 1, audit 2 C1).
- Answer, with the scope of `targets/riesz-max-principle/AUDIT.md` (coordinator's verdict, 2026-12-07 16:57 PT): **N047 is
  PARTIAL.**
  - Open: MP(d,s) for 1 ≤ s < d−1, with main instance d = 3, s ∈ [1, 2). The missing lemmas (ML_s) and (ML_1) are stated as
    Problems 2 and 3.
  - Proved:
    - Theorem A: on m-planes in ℝ^d with 2 ≤ m < d and m−1 ≤ s < m the best constant is ρ_m(s). It is a supremum, not
      attained, and the upper bound also holds for signed densities. In ℝ³ at s = 1 it is π/2. New as far as we can tell. For
      m = 1 only the lower bound ρ_1(s) is proved (Theorem B); the abstract says 2 ≤ m < d (revision 1).
    - Theorem B: C*(d,s) ≥ ρ_m(s) for every integer 1 ≤ m ≤ d−1 and every 0 < s < m. So C*(d,s) → ∞ as s ↑ m, including the
      constant of [EN18, Theorem 2.3] as s ↑ 1 (ρ_1(s) ~ 2/(π(1−s))). New as far as we can tell.
    - Theorem C: C*(d,s) ≥ (1+ρ_m(s)²)^{1/2}, and C*(3,1) ≥ (1+π²/4)^{1/2} > 1.8620. New as far as we can tell.
    - Theorem D: s = 1, measures with continuous density on a round sphere in ℝ³; constant 19.2. Partly known (the constant
      normal component is classical).
    - Theorem E: (V3) with coefficient 1 and an explicit C_1; for 0 < s < d−1, MP ⟺ the density form. Known in essence.
  - The abstract, §1.4 ("Scope and credit") and §8 (first paragraph and "Summary") all say that the result is partial.
  - The abstract and §1.4 say that the two missing lemmas would settle d = 3 only together with a compactness step that is not
    verified for s ≥ 1 and, for s = 1, the flatness of 1-reflectionless measures in ℝ³ (revision 1, audit 1 S2–S3, audit 2 S2).
- Paper (revision 1): `main.tex` / `main.pdf`, **16 pp.**, titled "The maximum principle for Riesz transforms below codimension
  one: sharp planar constants and lower bounds" (`main.tex` md5 807c0c3001c0b8861150e3a6298f39e8, `main.pdf` md5
  50c9254de1c53559aa8ea8d6282094e8). Audited version: `main.tex` md5 2e8b4739a99a7aaa50421ce0750112ed, `main.pdf` md5
  dd28b36a0971e0d237389baede185a2f. The changes are listed in `REVISIONS.md`.
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). The PDF Author is "Curated by Paata Ivanisvili",
    and Creator and Producer are empty. hyperref is loaded with `hidelinks,hypertexnames=false`.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection): the prescribed acknowledgment sentence
  - Structure:
    - §1: the question (verbatim), the precise question (Problem 1), Theorems A–E, scope and credit, numerical checks;
    - §2: known results (K1)–(K7) and preliminaries (kernel estimates, continuity, thickening, heredity, ρ_m);
    - §3: the planar extension identity, the representation formula, the duality bound, the in-plane principle, the upper bound of
      Theorem A;
    - §4: the homogeneous flat field, log-scale truncation, sharpness, Theorems A and B;
    - §5: Theorem C and Table 1;
    - §6: Theorem D;
    - §7: Theorem E and the constraints on counterexample sequences;
    - §8: open problems, the missing lemmas, Questions 4–6;
    - Appendix A: numerical evidence (labelled evidence only; [numerical] tags).
- Written from `targets/riesz-max-principle/`: `NOTE.md` (§§1–3 for the quotes), `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`, `AUDIT.md`, and the outputs in `code_A/`, `code_audit/` and `code_blind/` (evidence only).
  - The proofs of Theorems A, B, C, D and E are those of the blind reconstruction:
    - Theorem A: §§0–3;
    - Theorem B: §4;
    - Theorem C: §5, the tangent-plane construction for all 0 < s < m;
    - Theorem D: §6;
    - Theorem E: §7.
  - The proof of Proposition 3.2 (identities (I0)–(I2)) is the blind's §1, Steps 1–3: Gaussian subordination, analytic
    continuation in the exponent, then differentiation in w and t, and s = 1 by continuity.
  - Exception: Corollary 3.6 (Θ_m(s) = ρ_m(s) for m ≥ 2, s ≥ 1) has a new short proof by the Cauchy–Schwarz inequality with
    weight |u|. It replaces the blind's concavity argument.
  - **Theorem D, constant 19.2.** The argument is that of `blind_reconstruction.md` §6 (cap flux θ_μ ≤ 4A, then cap averaging
    with a near/far split). It is **not the constructor's argument**: the constructor's constant 2121 comes from (V3) with
    θ_μ ≤ 4A. The 19.2 argument is given in full and was rechecked line by line while writing, but it was **not hostile-audited**.
    The hostile audit covered the 2121 version. The paper also notes, after the proof, that Steps 1–3 with Theorem E(a) give the
    cruder constant 1 + 4C_1(3,1) < 8300.
  - From the constructor (statements as verified by the hostile audit):
    - Lemma 7.3 (two-point diametral bound, L13), Lemma 7.4 (far-field bound, L4), Proposition 7.5 (isolated clusters, L13);
    - Proposition 8.2 (MP(3,1) ⟹ (ML_1), L11);
    - the formulations of (ML_s) and (ML_1) (constructor §5.3).
  - The hostile fixes:
    - F1: every decimal lower bound is rounded down (1.5707, 1.9279, 10.676, 1.8620, 2.1718, 2.8062, 4.7605, 10.723; for m = 1,
      1.6692, 2.9630, 6.7970, 64.102 and 1.9458, 3.1272, 6.8701, 64.109; 1.19967; ρ_2(1.8) = 5.6615). The decimals were
      recomputed with 30-digit arithmetic by `code/check_constants.py`.
    - F2: Theorem A and its proof say "supremum ... not attained", with the reason (equality forces |F| ≡ A a.e.).
    - F3: the thin shells of Theorem D use g_δ continuous on ℝ with support in [1, 1+δ], so μ_δ has a continuous density.
    - F4: the numerical claims of NOTE §5 that the paper uses (the plane is best among homogeneous cones; no cone has vanishing
      radial component) are in Appendix A.4 with [numerical] tags. The heuristic "curvature at a fixed larger scale helps only
      by a bounded factor" is omitted.
    - F5: the sentence after the proof of Theorem D says that thin shells are treated only as δ → 0 with a fixed angular
      profile, and that nothing is proved at a fixed positive thickness. Lemma 2.3 treats thickenings likewise.
    - F6: Remark (b) of the constructor's Theorem 4.7 is Question 5, not a claim.
    - F7: (8.1) is cited as known [Mel95, MV95, Far00].
    - F8: Proposition 7.5 uses the strict inequality A_n < 2^{−s−3}c.
    - F10: §8.1 contains the sentence "This is an inference: we have not re-verified the hypotheses of [JN18, Lemma 8.4] and of
      [Vih96, Lemma 2] for s ≥ 1", so (C_s) is conditional.
    - F9 (optional; the constructor's Step 1(i) integration by parts) does not apply: the paper uses the blind's proof.
- Not claimed:
  - the constructor's L8 (line × cross-section infinite model) and the heuristics of NOTE §5;
  - any lower bound for the sphere class near 1.862: the sphere-carried variant of Theorem C is numerical only (Appendix A.3);
  - (C_s) for s ≥ 1 and the converse (ML_1) ⟹ MP(3,1): both are stated as conditional, with the missing inputs named. Since
    revision 1 the converse is labelled a sketch. It assumes the compactness step in the stronger form of [EN18, proof of
    Theorem 2.3]: every weak limit of the rescalings at dense balls is 1-reflectionless. It also assumes the flatness of
    1-reflectionless measures with linear growth in ℝ³.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`, that is, the hostile audit together with the blind
reconstruction R1–R6. "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotes of [EN18] (Conjecture 1.1, constants, abstract), [Jay17], [JNV13], [NToV14], [Tol26] | from the sources (line numbers above) |
| §1.2, Problem 1 | 𝒜_d, C*(d,s), θ_μ; Problem 1 = [EN18, Conjecture 1.1] for d ≥ 3, 1 ≤ s < d−1 | as in `NOTE.md` §1. The remark that Jaye's smooth densities give the same C* is Remark 2.4 (BEYOND) |
| (K1)–(K7) | Known results: s = d−1; d−1 < s < d [ENV14]; 0 < s < 1 [EN18, Thm 2.3] via [PT15]; radial densities [EN18, Prop. 3.1]; componentwise failure [EN18, Prop. 2.1]; signed counterexample [EN18, §4] against [VE13, Conj. 7.3]; flux estimate [EN18, Lemma 2.2] | checked against `data/src/P118/main.tex` (lines 104–137, 143, 173, 230–300, 304, 340ff). The sentence "Proposition 3.7 with m = d gives the same conclusion for continuous densities of any sign" is from the blind (§2) |
| Lemma 2.1 | C_K = max(1,s)2^{s+1}; tail bound (s+1)θ/t; ∫_{B(w,t)}\|y−w\|^{1−s}dμ ≤ max(1,s)θt | from the blind (§7, R5); verified |
| Lemma 2.2 | Continuity and boundedness of R^sν under ν(B(x,r)) ≤ Λr^β, β > s | blind Lemma 0.1; verified |
| Lemma 2.3 | Thickening with continuous φ; ratio inequality | blind Lemma 0.2 with continuous φ (F3); verified. The last statement (φ > 0 near 0 ⟹ supp ν ⊂ supp ν_δ and the ratios converge) is BEYOND |
| Remark 2.4 | C* is unchanged under C^∞ densities; (K2) for continuous densities from [ENV14] | BEYOND |
| Cor. 2.5 | Heredity C*(m,s) ≤ C*(d,s) | verified (L5); folklore (hostile §4) |
| Lemma 2.6 | Monotonicity and asymptotics of ρ_m; special values | elementary; values recomputed by the script |
| Lemma 3.1, Prop. 3.2, Thm 3.4 | Moments of P_1; identities (I0)–(I2); representation formula | blind (0.1)–(0.2), Thm 1.1, Thm 1.2; verified (R1). P_t is the Caffarelli–Silvestre kernel for m−1 < s < m [CS07] |
| Cor. 3.6 | Duality bound; Θ_m(s) = ρ_m(s) for m ≥ 2, s ≥ 1 | statement verified (blind Cor. 1.3, Thm 1.4). The Cauchy–Schwarz proof is BEYOND |
| Prop. 3.7 | In-plane principle, m−1 ≤ s < m, signed f | blind Prop. 2.1; verified. For m−1 < s < m it is the componentwise principle of [ENV14], credited in the text |
| Thm 3.8 | Upper bound of Theorem A for signed f, with strict inequality | verified (blind §3; hostile F2). Revision 1 (audit 2 M2): the strictness step now justifies (a,b) ≠ 0 at points x ∉ L with R^sμ(x) ≠ 0 |
| Remark 3.9 | For m ≥ 2, 1 ≤ s < m, f ≥ 0: the best constant on m-planes lies in [C*(m,s), ρ_m(s)C*(m,s)] | BEYOND |
| Lemmas 4.1, 4.2, Prop. 4.3 | Homogeneous field H; log-scale truncation (Dini); c_F = N_0/ρ_m(s) and the sharpness ratio | blind Lemma 3.2, Lemma 3.3, Thm 3.4; verified (R1). c_F also checked by direct quadrature (Appendix A.1) |
| Remark 4.4 | Gauss's law at (m,s) = (2,1): c_F = 2π, N_0 = π² | elementary; BEYOND (minor) |
| Thm A | Sharp planar constant ρ_m(s), m−1 ≤ s < m, supremum not attained; π/2 in ℝ³ at s = 1 | NEW as far as we can tell; verified (L19 with F2; blind R1, also for signed f) |
| Thm B | C*(d,s) ≥ ρ_m(s) for all 0 < s < m ≤ d−1; blow-up as s ↑ m; (1) the [EN18] constant ≥ ρ_1(s) ~ 2/(π(1−s)); (2) blow-up as s ↑ d−1 | NEW as far as we can tell; verified (L14 with F1, L17; blind R2, which removes s ≥ 1) |
| Remark 4.5 | (a) any proof near s = d−1 loses a factor ≍ (d−1−s)^{−1}; (b) nothing at s = m; (c) no analogue of Thm A on lines for s ≥ 1 | (a), (b) direct consequences of Thm B; (c) BEYOND |
| Thm C, Table 1 | C*(d,s) ≥ (1+ρ_m(s)²)^{1/2}; C*(3,1) ≥ 1.8620; planar measures are not extremal for m−1 ≤ s < m | NEW as far as we can tell; verified (L20 with F1, F6; blind R3, whose tangent-plane proof is used). Table decimals rounded down (script) |
| Thm D | s = 1, continuous density on a round sphere in ℝ³: constant 19.2; normal component −M/(2a); sup over S = sup over supp μ; θ_μ ≤ 4A; thin shells with a fixed continuous angular profile, below 19.2 once the thickness is small enough depending on f (wording of audit 2 P1, revision 1) | PARTLY KNOWN / new as far as we can tell (hostile §4). Verified: L12 (constant 2121, with F3) and blind R4 (constant < 19.2). The 19.2 proof is the blind's and was not hostile-audited (BEYOND item 1; both paper audits found it correct) |
| Remark after Thm D | Nothing at fixed thickness; Steps 1 and 2 do not use the sign of f, Steps 3 and 4 use f ≥ 0 (revision 1, audit 1 M2 and audit 2 P2); Steps 1–3 with Thm E(a) give 1 + 4C_1(3,1) < 8300 | F5; the signed-f remark is from the blind (§10); the last sentence is BEYOND |
| Remark 6.2 | Uniform sphere: g(6/5) = 5/6 + (11/72) log 11 = 1.199678…; class constant in [1.19967, 19.2] | L16 with F1. The closed-form evaluation at R = 6/5 is BEYOND (checked by the script) |
| Thm E(a) | sup_{ℝ^d}\|R^sμ\| ≤ sup_{supp μ}\|R^sμ\| + C_1θ_μ, C_1 = (7/3)4^s + 8 max(1,s)4^{d+1} + (s+1) max(1,s)2^s, all 0 < s < d | KNOWN in essence ([EN18, proof of Thm 2.3], [NTV98, Thm 7.1]); verified (L1; blind R5, whose C_1 is used: C_1(3,1) = 2061.33, against 530 in the constructor's version) |
| Lemma 7.1, Thm E(b), (c) | Flux bound c_2 = d2^{s+1}/(d−s−1); MP ⟺ density form, with C′ ≤ c_2C* and C* ≤ 1 + C_1C′ | verified (L2, L3; R5). Easy half of [EN18, Lemma 2.2] |
| (7.2) | Counterexample sequences: θ = 1, A_n → 0, c_2^{−1} ≤ sup\|R^sμ_n\| ≤ C_1 + A_n | direct consequence of Thm E (as in the constructor §1) |
| Lemmas 7.3, 7.4, Prop. 7.5 | Two-point bound ν(ℝ^d)/(4D^s); far-field bound μ(ℝ^d)/(2D^s), s ≥ 1; isolated clusters with Λ_0 = 2^{s+3}C_K(s+1)/c (strict) | verified (L13, L4; F8) |
| §8.1, (C_s) | Compactness statement; the ingredients of [EN18]; the inference sentence | L9, conditional (F10) |
| Problem 2 (ML_s) | Non-existence of nonzero s-reflectionless measures with growth Cr^s, s ∈ (1, d−1) non-integer | open (constructor §5.3; AUDIT) |
| (8.1) | ∫\|R^1μ\|²dμ = c²(μ)/6 for μ ∈ 𝒜_d, and c²(μ_n) = o(μ_n(ℝ^d)) along counterexample sequences | KNOWN [Mel95, MV95, Far00] (F7); verified (L15; blind R6) |
| Problem 3 (ML_1), Prop. 8.2 | Stability of lines; MP(3,1) ⟹ (ML_1) with ε_0 ≤ 1/40, ε_0 < (120C*)^{−1} | open; the implication is verified (L11) |
| §8.2, converse | (ML_1) ⟹ MP(3,1), a sketch under two inputs: (i) the compactness step in the form of [EN18, proof of Thm 2.3], namely every weak limit of ν_n = r_n^{−1}μ_n(x_n + r_n·) at balls with μ_n(B(x_n,r_n)) ≥ r_n/2 is 1-reflectionless (stronger than (C_1) as stated); (ii) 1-reflectionless measures with linear growth in ℝ³ are multiples of H¹ on lines. Each limit is then λH¹\|_L with 1/4 ≤ λ ≤ 1/2 and L ∩ B̄(0,1) ≠ ∅ | conditional sketch; "we have verified neither input" ([Tol26, §4] covers the Cauchy transform in the plane). Revision 1 (audit 1 M1, audit 2 M1): the audited version assumed only (C_1), which does not suffice |
| Questions 4–6 | Rate (2−s)C*(3,s); C*(3,1) > (1+π²/4)^{1/2} and general surfaces; spheres for 1 < s < 2 | Question 5 is the former Remark (b) of Thm 4.7 (F6). The formulations of Questions 4 and 6 are BEYOND (questions only) |
| Appendix A | Numerical evidence A.1–A.6 | evidence only; sources below. Revision 1 (audit 1 P1): the 13 decimals of A.2 and A.4–A.6 that had been rounded up are now truncated; A.3 says "rounded to six decimals" |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Theorem D with the constant 19.2. The argument is `blind_reconstruction.md` §6, not the constructor's (2121 via (V3)). It was
   checked by the blind reconstruction itself, and again line by line while writing, but not by the hostile audit. Particular
   points:
   - the cap-flux identity on S² and the bound μ(B(x_0,r)) ≤ τr + Mr²/4 (6.1);
   - θ_μ ≤ 4A;
   - the near part ≤ 9A (via ⟨\|y−·\|^{−1}⟩ ≤ 2/δ, the cap maximizing ∫\|y−z\|^{−1});
   - the far part ≤ √2(5+4/e)A < 9.16A (via \|K(b)−K(c)\| = \|b−c\|/(\|b\|\|c\|) and the layer-cake bound);
   - the total 19.1521… < 19.2.
2. Corollary 3.6: the Cauchy–Schwarz proof of Θ_m(s) = ρ_m(s) (weight \|u\|; uses ∫P_1\|u\|^{−1} = ρ_m(s)(m−s)/(m−1) ≤ ρ_m(s)).
   The statement is verified; this proof is new.
3. Lemma 2.3, last statement (φ > 0 near 0 ⟹ supp ν ⊂ supp ν_δ and the ratio of ν_δ converges to that of ν), and Remark 2.4
   (C*(d,s) is unchanged if continuous densities are replaced by C^∞ ones; (K2) then holds for continuous densities).
4. Remark 3.9: for m ≥ 2, 1 ≤ s < m and f ≥ 0, the best constant over planar measures on m-planes lies between C*(m,s) and
   ρ_m(s)C*(m,s).
5. Remark 4.5(c): for s ≥ 1 the field of f dH¹ on a line is discontinuous (s = 1) or unbounded (s > 1) across the line, so
   Theorem A has no analogue for m = 1.
6. Remark 4.4: c_F = 2π and N_0 = π² at (m,s) = (2,1) by Gauss's law (a consistency check of Proposition 4.3(a)).
7. The sentence after the proof of Theorem D: Steps 1–3 with Theorem E(a), applied to thin shells, give the constant
   1 + 4C_1(3,1) < 8300.
8. Remark 6.2: g(6/5) = 5/6 + (11/72) log 11 = 1.1996784… (the hostile audit verified 1.19967 and the maximum 1.1996786).
9. Theorem C, last sentence: for m ≥ 2 and m−1 ≤ s < m, planar measures on m-planes have ratios below ρ_m(s) < (1+ρ_m(s)²)^{1/2},
   so they are not extremal. This is immediate from Theorems 3.8 and C.
10. The formulations of Questions 4 and 6, and the inequality liminf_{s↑2} (2−s)C*(3,s) ≥ 1 before Question 4 (from Theorem B
    and Lemma 2.6).
11. §8.2: the conditional converse of Proposition 8.2 and the statement that flatness of 1-reflectionless measures in ℝ³ is not
    known to us.
    - Both paper audits found that the audited description was insufficient: (C_1) as stated only gives some nonzero
      reflectionless measure.
    - Since revision 1 the converse is a sketch. It assumes that every weak limit of the rescalings ν_n at balls with
      μ_n(B(x_n,r_n)) ≥ r_n/2 is 1-reflectionless (the form in which [EN18, proof of Theorem 2.3] proves compactness for
      0 < s < 1), together with flatness in ℝ³. The limits are then λH¹|_L with 1/4 ≤ λ ≤ 1/2 and L ∩ B̄(0,1) ≠ ∅.
12. Appendix A.1: the direct quadrature of c_F (new in `code/check_constants.py`; relative agreement 4·10^{−10} or better).

## References
Sixteen items. Every DOI was resolved on Crossref while writing; authors, titles, journals, volumes, issues, pages and years match
the entries, except where noted.
- [EN18]: the content (Conjecture 1.1, Theorem 2.3, Lemma 2.2, Propositions 2.1 and 3.1, §4) was checked against
  `data/src/P118/main.tex`. Crossref: Oper. Theory Adv. Appl., pp. 257–266, 2018. The volume number 261 and the book title "50
  Years with Hardy Spaces" are as in `NOTE.md` (lines 10–11); Crossref gives the series but not the volume.
- [Jay17]: the title of Jaye's abstract is "Reflectionless measures for Calderón–Zygmund operators" (joint work with F. Nazarov),
  Oberwolfach Report 34/2017, pp. 2123–2124, checked against the report PDF (kept in /tmp). `NOTE.md` gives a different title,
  which is wrong. The quoted question is on p. 2124. Crossref gives the whole report (vol. 14, no. 3, pp. 2101–2164). The
  workshop title is "Real Analysis, Harmonic Analysis, and Applications", with the serial comma (revision 1, audit 1 C1).
- [Tol26]: Crossref gives "Proceedings of the International Congress of Mathematicians 2026 – Volume 2: Plenary Lectures",
  pp. 313–340, doi:10.1137/25M1804054. The DOI was first taken from the arXiv metadata of 2607.16457. The quoted sentences (§4)
  and the reflectionless passage were checked against the arXiv source.
- [JNV13], [NToV14]: the quoted sentences were checked against `data/src/P083/JNVJul2012.tex` (line 135) and
  `data/src/P082/main.tex` (line 196). Bibliographic data from Crossref.
- [PT15]: Crossref and the journal's volume index give vol. 40 (2015), pp. 957–968. No issue number is cited because neither
  source gives one.
- [MV95], [NTV98]: Crossref lists no title for these IMRN articles, only the first page (325 and 463). The titles and last pages
  are the standard ones and agree with `blind_reconstruction.md` §8 (MV95) and with the bibliography of [EN18],
  `data/src/P118/main.tex` line 392 (NTV98).
- [Mel95], [Far00], [CS07], [ENV14], [JN18], [NTV03], [VE13], [Vih96]: Crossref, all fields matching.
- Theorem and lemma numbers inside references:
  - [EN18, Thm 2.3, Lemma 2.2, Props 2.1, 3.1] and [VE13, Conj. 7.3] were checked against the [EN18] source.
  - [NTV98, Thm 7.1], [JN18, Lemma 8.4] and [Vih96, Lemma 2] are as cited in [EN18] (source lines 230–300). They were not
    checked against those papers.
  - [PT15, Thm 1.1] is as in `NOTE.md` and the hostile audit.

## Reproducibility (`code/`)
- `code/check_constants.py` (single-threaded; numpy, scipy, mpmath; about 6 s). Its output is `code/check_constants.txt`. It
  computes:
  - the closed forms ρ_m(s), (1+ρ_m(s)²)^{1/2}, N_0 and c_F = N_0/ρ_m(s), with every decimal of Table 1 and §1 rounded down from
    30-digit values;
  - c_F by direct quadrature of the in-plane field of \|w\|^{s−m} at e_1 for seven (m,s), agreeing with N_0/ρ_m(s) to a relative
    error of 4·10^{−10} or better;
  - the identities (I0)–(I2) at m = 2 by quadrature, to 10 digits;
  - the moments of P_1, to about 10^{−11};
  - the sharpness table Q(ε) of A.2, printed rounded down to 4 decimals (the values in the paper since revision 1), with 7
    decimals in brackets;
  - the sphere constant 1 + 9 + √2(5+4/e) = 19.1521…;
  - C_1 and c_2 (C_1(3,1) = 2061.33…, c_2(3,1) = 12);
  - g(6/5) and max g = 1.1996786 (Remark 6.2, A.6).
- Appendix A.3 (ratios 1.572471 … 1.862025) is the hostile auditor's computation, `targets/riesz-max-principle/code_audit/
  audit_curvature_s1.py` and `.txt`. A.4 is the constructor's LP search (`code_A/`, `constructor_A.md` §3). A.5 and A.6
  (except max g) are from `code_blind/` (`blind_reconstruction.md` §9). These are not copied into `code/`. All are evidence
  only and carry [numerical] tags in the paper.

## Paper audits
- `AUDIT_paper_1.md`: PASS WITH FIXES. Required fixes: M1 (converse of Prop. 8.2), M2 (remark after Thm D), S1 (abstract item
  (1), 2 ≤ m < d), S2 (abstract, last sentence), S3 (§1.4), C1 ([Jay17] title), P1 (13 appendix decimals).
- `AUDIT_paper_2.md`: PASS WITH FIXES. Required fixes: M1 (converse of Prop. 8.2), M2 ((a,b) ≠ 0 in the proof of Thm 3.8), S1
  (abstract item (1)), S2 (abstract, last sentence), C1 (EN18 tag "(1.1)"), C2 (label in the Tol26 quote), P1 (Thm D, thin
  shells), P2 (remark after Thm D).
- Revision 1 (2026-12-08) applies every required fix of both audits, merging the overlapping ones (audit 1 M1 with audit 2 M1;
  audit 1 S1, S2 with audit 2 S1, S2; audit 1 M2 with audit 2 P2). No optional suggestion that changes content was taken. The
  fix-by-fix table is `REVISIONS.md`, "Revision 1".
- Revision 1 checks: 16 pp.; three pdflatex passes; no warnings, no undefined references, no over- or underfull boxes; author
  line, metadata and acknowledgment unchanged; auxiliary files removed.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 807c0c30…, main.pdf md5 50c9254d…, 16 pp.).
Credit as recorded in `targets/riesz-max-principle/AUDIT.md`: Theorems A–C new as far as we can tell; the Menger identity at s = 1 known (Melnikov–Verdera);
the sphere result partly known; the maximum principle for 1 ≤ s < d − 1 remains open (N047 PARTIAL). Marked final 2026-12-07 18:35 PT.
