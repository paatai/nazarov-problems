# Status — paper/turan-small-sets

- Target: turan-small-sets (W001-Q6; problem N234). F. Nazarov, "Unsolved problems", web page, University of Wisconsin–Madison
  (undated), problem 6 "Variant of Turan's lemma", anchor `unsolvedbody.html#pr6`. Quoted verbatim in §1.1 from the Internet
  Archive capture of 28 August 2008 (the captures of 2 September 2006, 28 August 2008 and 16 June 2010 are byte-identical,
  `targets/turan-small-sets/NOTE.md` §1). **Q6 remains open**; the paper says so in the abstract, in §1.5 and in §11.
- Paper: `main.tex` / `main.pdf`, **22 pp.**, "Turán's lemma with small exceptional sets: partial results on a question of
  Nazarov", author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`, no affiliation, address or e-mail); PDF Author
  "Curated by Paata Ivanisvili", Creator and Producer empty. Three pdflatex passes, with no warnings, no undefined references and
  no over- or underfull boxes; auxiliary files removed. `main.tex` 1027 lines (md5 da9fe8b1…), `main.pdf` md5 08100088…
  (audited version: 1028 lines, md5 1ca155a0…, PDF 82d1ed24…; the changes are listed in `REVISIONS.md`).
  The only mention of companies or software agents is the required closing line just before the bibliography.
- Written from `targets/turan-small-sets/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_A.md`,
  `blind_B1.md`, `blind_B2.md`). Fixes F1–F9 and F11 of `audit_hostile.md` are applied (the audit defines no F10): F1 in Cor. 3.2(c)
  and Remark 3.3; F2 in Lemma 6.2; F3 through the cluster formulation of Theorem C (groups are clusters with lowest active frequency
  as base point, and are never empty); F4(a) superseded by the constant c₄ = 2C₂M₀ of blind B2 (Lemma 8.5; the hostile value
  5C₂max{M₀, M₀²} is no longer mentioned, since Remark 8.6(b) was deleted in the revision, audit 2 O5), F4(b) in Lemma 8.4 (M₀ = K₀ + Λ₀ + 2N₀²e^{K₀}); F5 in Theorem D and Remark 8.6
  (fixed s₀, Λ₀, κ; constants e^{O(s₀+Λ₀)}); F6 in Prop. 8.7 (T = 15π/γ, γ₀ > Λ₀, x₁₀, B₁₀ defined) and in §11 (the discrete
  example is the indicator of nℤ_N, with frequencies Mℤ_N); F7 in Cor. 8.2 (σ ≤ 16πL₀, L₀ = 2.1 in Example 8.3); F8 in Prop. E(b);
  F9 (Nikolskii inequality cited as Erdélyi 2017, Thm. 2.1.3 = arXiv:1602.02315v1, Thm. 2.3, constant from Denisov 2016; Remez in
  the form of Borwein–Erdélyi 2000, §1; "modulo a standard multiplier bound" dropped, Example 8.3(b) proved by Poisson summation;
  the preprint arXiv:2607.10501v2 cited neutrally as unrefereed); F11 (C_W for Lemma 7.1, C_Z only for the constant of [Zh]).
- Constants: the verified ones are used throughout. Where a reconstruction gives better ones, the paper says so: 5.94 in place of
  7.2 (blind A; Prop. 3.4, proved in full) and c₄ = 2C₂M₀ (blind B2; Lemma 8.5).

## Contents and status of the results
Numbering as in the compiled paper. VERIFIED = verified for the target (hostile audit + blind reconstruction, `AUDIT.md`).
Every item marked **beyond the verified list** is *beyond the verified list, needs a blind check by the paper audits*.

| Item | Statement | Status |
|---|---|---|
| §1.1, Problem Q, Lemma 1.1 | Q6 quoted verbatim; precise form (complex coefficients, B(0+) = 0, ε_n = o(n)); Q ⇔ β(x) → 0 | quotation checked against the archived page; Lemma 1.1 is the equivalence stated in `NOTE.md` §2, with an elementary proof written for the paper (§5): **beyond the verified list** |
| Lemmas 2.1–2.4, 2.7–2.11 | Remez; Turán–Nazarov (A_N = 316, [Na93, Thm 1.5]); polynomial limits ([Iv, Lemma 2.2]); Langer; Ingham; Kolmogorov weak (1,1); Hilbert / Montgomery–Vaughan (bilinear form 3π/(2γ)); Markov; Erdélyi–Denisov Nikolskii | known, cited; short proofs or reductions given where the stated form differs from the source |
| Lemma 2.5, Cor. 2.6 | factorization P = Ce^{βz}QR around a point; bounds (i)–(v), (v) a bound for Im β; K₀ = 13.6(n−1) + 3.81σ | (i)–(iv) as in [Iv, §4], [Na93]; (v) and Cor. 2.6 from blind B1 (part of the verified Lemma RF); constants interval-checked (`code/constants.txt`) |
| Thm. 3.1 (T1), Thm. A, Cor. 3.2 (C1) | local window bound; Q on {Λ ≤ K(n−1)} with B_K(x) = 7.2max{√x, (Kx)^{1/3}}, ε_n = 0; counterexamples need Λ(P)\|E\| ≥ min{1/8, (c/7.2)³}(n−1) | VERIFIED (hostile + blind A), F1 applied |
| Remark 3.3 | local form: density ≥ min{1/8, (c/7.2)³} of E in every window around a maximum point | **beyond the verified list** (written for the paper from C1 consequence (iii)) |
| Prop. 3.4 | constant 5.94 in Theorem A (σ = 1.1, ω = 2; 2Ψ(½) ∈ [5.93701, 5.93702], interval arithmetic); about 5.35 as u → 0 (floating point) | **beyond the verified list** (blind A's reconstruction, proof written out for the paper) |
| Thm. B (T2), Remark 4.1 | lim_{κ→0} lim sup (1/n) log M_n(x; κ) = L(x); every admissible B has B ≥ L; comparison with [Iv, Thm A′] | VERIFIED (hostile + blind A) |
| Prop. E, Remark 5.1 | sup form of Q ⇔ L² concentration form (Erdélyi 2017 + Denisov 2016); F8 applied | VERIFIED (hostile + blind A) |
| Remark 5.2 (L0) | geometric-mean form, a = 1 + log A_N < 6.76; does not give Q directly | **beyond the verified list** (hostile VALID) |
| Lemma 6.1 (PV) | positive variation of the argument of an n-term sum | **beyond the verified list** (hostile VALID) |
| Lemma 6.2 (CC) | no near-cancellation between separated clusters | **beyond the verified list** (hostile VALID with F2; components counted by right endpoints, which are zeros of g₊g₋) |
| Prop. 6.3 (P6) | one polynomial-like cluster and one outlier at any distance | **beyond the verified list** (hostile VALID) |
| Lemma 6.4 (S) | splitting lemma across a gap Ω > (16.3n + 4.4σ_A + 4.6σ_B)/√x | **beyond the verified list** (hostile VALID; stated in a slightly stronger form, the proof gives 14.75, 3.96, 3.98) |
| Prop. 6.5 (P7), Remark 6.6 | at most two polynomial-like clusters at any distance, B = O(x^{1/6}); explicit B = 7.2v(x) and a monotone ε_n | **beyond the verified list** (hostile VALID; near case uses the spread max{σ_A, Ω + σ_B}; the remark is rewritten); in the revision the rate 14.4v became 7.2v (audit 2 O1) and the single-cluster case was added (audit 1 O4), both to be re-checked |
| Lemma 7.1 (W) | \|{\|Q′/Q\| > K} ∩ union of ≤ N intervals\| ≤ C_W N/K, C_W = 2π(1 + C_H) | VERIFIED (hostile + blind B1); at most N intervals proved |
| Lemma 7.2 (RF) | relative freezing: off 2x + O_k((n + Σσ_g)/γ), every group ≤ Γ_k sup_{I∖E}\|P\| | VERIFIED (hostile + blind B1); proof rewritten: deterministic counting with at most N_g intervals, factor 4C_WΓ_k + 1, S_t ≤ ¾Γ_k m_S |
| Thm. C (M), Remark 7.3 | Q for every fixed number m of polynomial-like clusters at arbitrary positions; B_m(0+) = 0, ε_n = O_m(1), C_m = e^{O(m²)} | VERIFIED (hostile with F3 + blind B1); written in a cluster formulation with scales s_i = x^{−i/(2m)}, x̃(x), u_a(x) |
| Prop. 8.1 (P8), Cor. 8.2 (P8′), Example 8.3 | envelope argument for lattice-centred clusters with bounded slow Lipschitz ratio; σ ≤ 16πL₀ (F7); L ≤ 1/sin ½ < 2.09; Poisson summation | **beyond the verified list** (hostile VALID with F7, F9) |
| Lemmas 8.4, 8.5 | one-cluster Nikolskii (C₂) and Markov (M₀, with +Λ₀) inequalities; period Parseval with c₄ = 2C₂M₀ | VERIFIED as part of P9 (hostile + blind B2) |
| Thm. D (P9), Remark 8.6 | any number of clusters of bounded size on a lattice, every D: ratio ≤ √(2mC) e^{B₉(x)(n−1)}, B₉(x) = cx^{1/6}; fixed s₀, Λ₀, κ (F5) | VERIFIED (hostile with F4, F5 + blind B2) |
| Prop. 8.7 (P10) | the same for clusters at arbitrary real positions with comparable gaps (Montgomery–Vaughan) | **beyond the verified list** (hostile VALID with F6, reconstructed in the hostile audit §2.16; constants γ₀, x₁₀, B₁₀, √(2.5nC₂) chosen for the paper) |
| Prop. 9.1 (P3) | frequencies in ωℤ, ω ≥ 2π: B(x) = 2Ax, ε_n = ½ log n | CONDITIONAL on Nazarov's theorem on the circle [Na00] (constant A unspecified there) |
| Props. 9.2, 9.3 (P4, P5), Remark 9.4 | E an interval: B = 8√(2x/(1−x)) (4L(x) at an end); E a union of ≤ m intervals: B_m = 8√3(4x)^{1/(2m)} | CONDITIONAL on the unrefereed preprint arXiv:2607.10501v2, Thm. 1.1, whose proof we did not check |
| §10 | numerical search, n ≤ 8, x ∈ {0.01, 0.04} | evidence only (`code/worst_case.py`, `code/worst_case.txt`) |
| §11 | remaining gap; missing L² concentration lemma (11.1) for the slow vector, uniform in the cluster size; complete Turán lemma at the Ingham scale; approaches that fail | — ; in the revision, a sentence was added saying that the open instance with D ≥ e^{Cs} is covered by Lemma 7.2 and Lemma 2.2 (audit 2 O6), to be re-checked |

## Statements beyond the verified list
Each of the following is *beyond the verified list, needs a blind check by the paper audits*:
Lemma 1.1 (β-form of Q), Remark 3.3 (local form), Prop. 3.4 (5.94), Remark 5.2 (L0), Lemma 6.1 (PV), Lemma 6.2 (CC),
Prop. 6.3 (P6), Lemma 6.4 (S), Prop. 6.5 (P7) with Remark 6.6, Prop. 8.1 (P8), Cor. 8.2 (P8′), Example 8.3, Prop. 8.7 (P10).

Changes made for the paper inside verified results (also to be checked): the proof of Lemma 7.2 (deterministic counting,
factor 4C_WΓ_k + 1); the cluster formulation and the new scales of Theorem C; Lemma 2.5(v) and Cor. 2.6 (from blind B1);
c₄ = 2C₂M₀ in Lemma 8.5 (blind B2); M₀ with the term Λ₀ in Lemma 8.4.

## Conditional results
Prop. 9.1 (on [Na00]); Props. 9.2, 9.3 and Remark 9.4 (on the unrefereed preprint arXiv:2607.10501v2, Thm. 1.1, constant
C_Z = 2√2 from its §3.3). They are labelled as conditional in their statements, in the abstract and in §1.

## References
Twenty-one items. Journal data checked on Crossref: [BE00] Math. Ann. 316 (2000) 39–60; [dB] Acta Math. Acad. Sci. Hungar. 11
(1960) 213–216; [De] Proc. AMS 144 (2016) 1029–1039; [Er] Sb. Math. 208 (2017), no. 3, 433–464 (arXiv:1602.02315); [In] Math. Z.
41 (1936) 367–379; [Ko] Fund. Math. 7 (1925) 24–29; [La] Bull. AMS 37 (1931), no. 4, 213–239; [Lo] Bull. AMS 52 (1946)
1082–1086; [Ma] Acta Math. Acad. Sci. Hungar. 10 (1959) 405–411; [MV] J. London Math. Soc. (2) 8 (1974) 73–82; [Na00] Operator
Theory: Advances and Applications 113 (2000) 239–246. [Na93]: data as in the audited sibling papers; Theorem 1.5 (constant 316),
Lemma 1.3 and Cases 1 and 2 of the proof checked in the archived TeX file `data/pdf/arch_paper.tex`. [NP]: the archived page of
28 August 2008. [Na95]: the archived `turan2.tex` of 22 March 2023 (the main aim, and the opening paragraph of its §3 "Concluding remarks",
quoted verbatim in §1.2). [Iv]: the project paper `paper/turan-constant/` (Theorem A′, Lemmas 2.2, 2.3, equation (2.3), §4 and
Proposition 6.1 checked against its compiled numbering).
[Zh] arXiv:2607.10501v2 and [Fr] arXiv:2606.24823: unrefereed preprints, titles and authors as on arXiv, cited neutrally.
Books [BE95], [Le], [Tu] and Remez's note [Re]: standard data, not re-checked.

## Code
| File | Content |
|---|---|
| `code/constants.py` → `code/constants.txt` | interval-arithmetic checks (mpmath, 120 bits) of the numerical constants: 33/33 PASS; plus the floating-point limit ≈ 5.35 of Prop. 3.4 |
| `code/worst_case.py` → `code/worst_case.txt` | the search of §10 (second-order cone programs, at most two threads); evidence only |

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 da9fe8b1…, main.pdf md5 08100088…, including
the four flagged strengthenings, each re-derived by both auditors). Both paper audits returned PASS WITH MINOR REVISIONS. The
required changes R1 (proof of Theorem C, one merged text for both audits) and R2 (Remark 7.3(a)) are applied. Of the optional
suggestions, audit 1 O1–O4 and O6 and audit 2 O1–O8 are applied, and audit 1 O5 is declined. Four changes strengthen a
statement and are flagged in `REVISIONS.md` for re-check:
- audit 2 O1: rate 7.2v instead of 14.4v in Prop. 6.5 / Remark 6.6;
- audit 1 O4: Remark 6.6 also covers a single cluster;
- audit 2 O6: §11, the progression of large clusters with D ≥ e^{Cs} is covered;
- audit 1 O6: §11, strict inequality for a family of counterexamples.

## Audits
- 2026-12-06 22:45 PT: paper audit 1 (bc-1120e03a…) and paper audit 2 (bc-d62651f3…) launched (time box ~3 h). Audit 1: hostile check of Prop. 3.4 (5.94); blind
  checks of Lemmas 6.1, 6.2, Prop. 6.3, Lemma 1.1, Remarks 3.3, 5.2; the rewritten Lemma 7.2 and Theorem C formulation. Audit 2: blind checks of Lemma 6.4,
  Prop. 6.5 / Remark 6.6, Prop. 8.1, Cor. 8.2, Example 8.3, Prop. 8.7; Lemma 2.5(v), Cor. 2.6, Lemmas 8.4, 8.5 and Theorem D.
- 2026-12-06 23:18 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS** — Theorems A, B, C, Prop. E and Lemma 7.2 VALID; hostile check of
  Prop. 3.4 VALID (2Ψ(½) = 5.93701 < 5.94; `constants.py` 33/33 PASS); blind derivations of Lemmas 6.1, 6.2 (6.2 by a different route), Prop. 6.3, Lemma 1.1,
  Remarks 3.3, 5.2 all VALID; sources, conditional labels, novelty wording, Q6 stated as open; build clean, PDF bit-identical to a date-pinned rebuild.
  Required: R1 (l. 641) a sentence in the proof of Theorem C is false in general (counterexample in the report) — restrict it to d_c > 0 and to cluster runs
  starting after a positive gap (results unaffected); R2 (l. 673) ∏_{j≤m} → ∏_{2≤j≤m}. Paper audit 2 pending.
- 2026-12-06 23:46 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS** — all six beyond-the-list items, derived before reading the
  proofs, VALID (Lemma 6.4, Prop. 6.5 / Remark 6.6, Prop. 8.1, Cor. 8.2, Example 8.3, Prop. 8.7); Lemma 2.5(v), Cor. 2.6, Lemmas 8.4, 8.5, Theorem D and the
  Theorem C induction/freezing check out; `constants.py` reproduces byte for byte (33/33), `worst_case.py` identical through 36/53 rows (rest spot-checked,
  T values and Table 1 verified); PDF rebuilds bit-identically; metadata and closing line fine. Required (both coincide with audit 1's): R1 (ll. 640–641)
  two sentences of the proof of Theorem C false as worded (counterexamples given; true for the groups the proof uses; fix specified); R2 (l. 673) Remark
  7.3(a): C_m = ∏_{2≤j≤m} jΓ_j. Optional O1–O8. Reviser launched.
- 2026-12-07 00:12 PT: revisions applied (`REVISIONS.md`).
  - Required: R1 (both audits, one merged text: ll. 641, 643, 655) and R2 (l. 673).
  - Optional: audit 1 O1–O4 and O6 applied, O5 declined; audit 2 O1–O8 applied.
  - Strengthenings flagged for re-check: audit 2 O1 (rate 14.4v → 7.2v in Prop. 6.5 / Remark 6.6); audit 1 O4 (single cluster
    in Remark 6.6); audit 2 O6 (§11: D ≥ e^{Cs} covered, using Lemma 2.2 instead of Theorem A in the last step); audit 1 O6
    (strict > in §11).
  - Build clean: 3 passes, no warnings, boxes or undefined references; `constants.py` rerun gives identical output (33/33).
  - main.tex md5 da9fe8b1f101e442f827d5d53daa4550, main.pdf md5 08100088535a4db93e23919f0761a4ad (22 pp.). Awaiting
    confirmation by both auditors.
- 2026-12-07 00:27 PT: re-reviews (round 1, main.tex md5 da9fe8b1…): paper audit 1 **PASS** and paper audit 2 **PASS**. Both re-derived the four strengthenings
  independently, all VALID: (1) rate 7.2v in Prop. 6.5 / Remark 6.6 (Lemma 6.4's factor ≤ 4c_x r_A r_B; Theorem A applies to both parts since v ≤ ½);
  (2) Remark 6.6 for a single κ-cluster (Cor. 3.2(a) with K = κ, x₀ < ⅛); (3) §11, x ≤ ⅛ and D ≥ e^{Cs} (Lemma 7.2's gap condition and |I∖G| ≤ ½ need
  only D ≥ e^{O(s)}; Lemma 2.2 on G gives mΓ_m(2A_N)^{s−1}); (4) the strict inequality. Required changes of both audits applied correctly; the proof
  of Theorem C reads correctly; optional edits add no other claim; declining audit 1 O5 sound; clean build, PDF bit-identical to a date-pinned rebuild,
  metadata and writing rule fine; `constants.py` 33/33 PASS. Status: **FINAL** (passed two independent paper audits).

