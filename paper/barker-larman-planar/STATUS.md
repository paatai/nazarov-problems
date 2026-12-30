## Version 1.5 (15:19 PT, 29 December 2026): dead links marked; the paper stays FINAL

The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The references to it now say so; commit and date are kept. Nothing else changed. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `4e10c532bf36f7256404b351786b3be9`, `main.pdf` md5 `16074034c713ebcb579c5d895119765d`, 15 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `8ad1e0d37737f441b01a6869fa586c8f`, `main.pdf` md5 `b6359ea2c85320c43063b4e8d565166b`; the md5 sums and page numbers further below belong to it or to older versions.

## Version 1.4 (19:35 PT, 22 December 2026): two open problems of Section 8 are answered; the paper stays FINAL

Items (1) and (6) of Section 8 now have answers that follow from `paper/barker-larman-counterexample`, Theorem 3: there are different bodies with real-analytic boundaries and equal tangent chords near every disc of radius ≥ 1, and there is no stability estimate in classes that contain these bodies near √2·B. Version line changed. No new reference.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `8ad1e0d37737f441b01a6869fa586c8f`, `main.pdf` md5 `b6359ea2c85320c43063b4e8d565166b`, 15 pages.
The text before (commit 807d3bcb): `main.tex` md5 `d1c136c4618aa0715fd1e4622f1a1cc9`, `main.pdf` md5 `80e194fc7f2c6fec6aa5e38faf708b61`. The record of that text follows.

## Version 1.3 (17:15 PT, 22 December 2026): credits added; the paper stays FINAL

Section 1.2 has a new item on inner bodies other than a disc (Conjecture 2 of Barker and Larman fails there, A. Vázquez Velasco), and Section 1.5 says that the equality of the rotation numbers and the parity of their denominator were proved by A. Kravatskiy 16 hours before our proof. Four references added. Sources: A. Vázquez Velasco (17 and 18 December 2026) and A. Kravatskiy (7 December 2026, 21:03 PT); all texts are public drafts, not refereed. Checked by us: only the planar example with two ellipses, by hand and numerically.
No theorem, proof or number changed. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.3".
15 pages. `main.tex` md5 `d1c136c4618aa0715fd1e4622f1a1cc9`, `main.pdf` md5 `80e194fc7f2c6fec6aa5e38faf708b61`. No warnings, no undefined references, no overfull or underfull boxes.
Version 1.2, the text before: `main.tex` md5 `bc20bfc69ac3612ada62d9b01348b3b8`, `main.pdf` md5 `3c45ddccb26b85d28b0509c8dda08d10`; its record follows.

## Version 1.2 (01:31 PT, 22 December 2026): the planar question is answered in a companion paper; the paper stays FINAL

The planar conjecture of Barker and Larman is disproved in `paper/barker-larman-counterexample` (sheet N116, `targets/barker-larman-planar-2/AUDIT.md`): two different bodies with equal tangent chords exist near every disc rB, r ≥ 1. The abstract, Section 1.1, the remark after Theorem B, the first paragraph of Section 7 and items (1), (3), (4), (5) of Section 8 say so now. One reference added ([Iv2]).
No theorem, proof or number changed. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
15 pages. `main.tex` md5 `bc20bfc69ac3612ada62d9b01348b3b8`, `main.pdf` md5 `3c45ddccb26b85d28b0509c8dda08d10`. Build as for version 1.1: no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.
Version 1.1, the text before: `main.tex` md5 `20c5612a575655a631b4902b1f6a4963`, `main.pdf` md5 `171196f54647aaf1c095bf7fba371f9c`; its record follows. The paper stays FINAL.

## Version 1.1 (01:03 PT, 22 December 2026): the exact counterexample in dimension 4 is cited; the paper stays FINAL

J. Haddad, *A convex counterexample to the Barker-Larman problem in dimension 4*, arXiv:2612.32525v1 (19 December 2026, unrefereed, computer-assisted), Theorem 1.1, gives an exact counterexample in R^4 in which one body is a ball. Section 1.1 and the last item of Section 1.2 say so; the sentence "The problem is open" in Section 1.1 now refers to the date of the first version. One reference added.
No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
14 pages. `main.tex` md5 `20c5612a575655a631b4902b1f6a4963`, `main.pdf` md5 `171196f54647aaf1c095bf7fba371f9c`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the text before: `main.tex` md5 `cdf6d9ce3069251b363ef6e4fdf99d07`, `main.pdf` md5 `805227a83ba791cc14f51b66c2f0260e`; its record follows. The paper stays FINAL.

# Status — paper/barker-larman-planar

**Status: FINAL** (2026-12-08 18:00 PT). Passed two independent paper audits (both PASS WITH FIXES on revision 0); both auditors confirmed revision 1 with PASS (`AUDIT_paper_1.md` and `AUDIT_paper_2.md`, sections "Confirmation round (revision 1)"): `main.tex` md5 cdf6d9ce3069251b363ef6e4fdf99d07, `main.pdf` md5 805227a83ba791cc14f51b66c2f0260e, 14 pp., commit de9887a4. (History: revision 1 was awaiting confirmation by both paper auditors.)

- Paper audits of revision 0: `AUDIT_paper_1.md` (md5 55e5b90d0737c389a370dbeed9cf5777) and `AUDIT_paper_2.md`
  (md5 50cd69a84c3721c98454598911d3e5ab), both PASS WITH FIXES. Revision 1 applies all six required fixes (audit 1:
  Fix 1 and Fix 2; audit 2: H1–H4) and the cheap optional corrections and clarifications of both audits.
  `REVISIONS.md` lists every change with its audit item, line and exact old and new text, the two deviations from the
  auditors' texts and the suggestions not adopted, each with a reason. No theorem statement changed, and `code/` is
  unchanged.

- Target: barker-larman-planar (P137-Q5; problem N116).
  - Source: M. A. Alfonseca, F. Nazarov, D. Ryabogin and V. Yaskin, *Analysis and geometry near the unit ball: proofs,
    counterexamples, and open questions*, in: Harmonic Analysis and Convexity, Adv. Anal. Geom. 9, De Gruyter, 2023,
    445–468 (DOI 10.1515/9783110775389-011), §7, Problem 5, p. 22 of the authors' preprint (PDF text `data/pdf/P137.txt`,
    md5 0efd9c163344140c9ad9479d14f9649b, l. 1153–1158; page found from the running head "22" at l. 1136).
  - §1.1 quotes Problem 5 and the sentence after it verbatim, from "Problem 5. ([BL])." to "… even in a small neighborhood
    of the unit ball." (checked against the PDF text). The problem's [BL] is [BL01] of the paper.
- Answer, with the scope of `targets/barker-larman-planar/AUDIT.md` (md5 166c607ff148934e2a93df4f4bd2186a; coordinator's
  verdicts of 2026-12-08 13:36 PT and 15:33 PT): **N116 PARTIAL (modest).**
  - Not answered: Problem 5 itself; no exact counterexample. The paper says so in the abstract ("We explain what is missing
    for an exact counterexample. The question itself remains open."), in §1.1, in §7 ("we do not know whether an exact
    solution exists near them") and in §8, item 1. L*₁ and L*₂ are stated as open problems (§7).

## Paper
- `main.tex` / `main.pdf`, **revision 1**, **14 pp.**, titled "The planar Barker–Larman problem: rigidity near odd discs
  and rigorous near-counterexamples" (short title "The planar Barker–Larman problem").
  - `main.tex` md5 **cdf6d9ce3069251b363ef6e4fdf99d07**, `main.pdf` md5 **805227a83ba791cc14f51b66c2f0260e** (481903 bytes).
  - Revision 0 (commit 85bca35a): `main.tex` md5 223c85047ad12b5d3bc52fdf6c812cda, `main.pdf` md5
    f9ac0ddbc2a026a9514dbe8662a3fda4 (480234 bytes, 14 pp.).
  - amsart; `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no affiliation, address or e-mail. Checked with
    pdfinfo: Author "Curated by Paata Ivanisvili", Title the paper title, Creator and Producer empty
    (`\hypersetup{…, pdfcreator={}, pdfproducer={}}` and `\pdfsuppressptexinfo=-1`). hyperref with `hidelinks` and
    `hypertexnames=false`.
  - Revision 1 was built in /tmp with four pdflatex passes (`timeout 900 nice -n 10`, each exit status 0; revision 0 was
    built the same way under `timeout 600`). The final log has no warnings, no undefined references or citations and no
    over- or underfull boxes. Only `main.pdf` was copied back; no auxiliary file is in the repository. A second four-pass
    build in another /tmp directory gives a PDF identical to `main.pdf` after masking /CreationDate, /ModDate and /ID.
  - The only mention of software agents is the required acknowledgment line, in the required wording, as an unnumbered
    "Acknowledgment" just before the bibliography. The open-source numerical software named is Arb/FLINT
    (python-flint), mpmath, NumPy and Python. A search of `main.tex`, the PDF text, `code/`, `REVISIONS.md` and this file
    for company, lab and product names and for e-mail addresses finds nothing else. The processor model is not recorded
    (it contains a company name); `code/README.md` says "x86-64".
  - Numbering: Theorems A–D and Corollary E are lettered (§1.4). Everything else is numbered by section with one shared
    counter; the two problems of §7 are labelled L*₁ and L*₂; the open problems of §8 are an enumerated list (1)–(6).
    Statements and remarks checked by the adversarial audit only carry the mark (†) (macro `\auditonly`). Since revision 1
    the paragraph after Proposition 7.1 carries it too; §1.5 says that this paragraph was checked only in the final
    audits of the paper.
  - Structure:
    - §1 (pp. 1–4): §1.1 the question (verbatim quotation; openness quoted from [FRSY26, §1] and [HR26, §1]); §1.2 previous
      results; §1.3 notation (tangent lines, r_K, r̃_K, ℓ_K, Poncelet map σ_K, rotation number normalization); §1.4 main
      results (Theorems A–D, Table 1, Corollary E); §1.5 credit, novelty and verification, with the (†) convention;
      §1.6 organization.
    - §2 (pp. 4–5): Lemma 2.1 (two tangent lines), facts (R1)–(R3) on circle homeomorphisms by content [KH95, Ch. 11],
      Lemma 2.2 (tangent-line chart (a)–(d); (e) Barker–Larman's chord map, area-preserving).
    - §3 (pp. 5–6): Lemma 3.1 (sign lemma), Lemma 3.2 (Z ≅ ∂K₁ ∩ ∂K₂), proof of Theorem A in four steps (alternation,
      equal rotation numbers, return of the lenses by area preservation, parity and component count).
    - §4 (p. 6): proof of Theorem B; Remark 4.1 (discs with even denominators nearby).
    - §5 (p. 7): proofs of Theorem C(i)–(iii).
    - §6 (pp. 8–11): §6.1 ansatz (Lemma 6.1; the numerical search is not part of the proof); §6.2 Lemmas 6.2 (convexity
      from ρ² + 2ρ'² − ρρ'' > 0), 6.3 (chord endpoints in polar coordinates), 6.4 (interval Newton), 6.5 (holomorphic
      continuation of ℓ_K on a strip), 6.6 (trigonometric interpolation, factor 2 + H_N plus aliasing tail); §6.3 the
      certificate, Steps 1–7, Tables 2–3 (error budgets), Remark 6.7; §6.4 the independent certificate for δ = 0.08;
      §6.5 reproduction (command line, versions, run times); §6.6 proof of Corollary E; Remark 6.8 (†, compactness).
    - §7 (pp. 12–14): F(K) = ℓ_K − ℓ_K(· + π/2); Proposition 7.1 (†) and the consequence for Newton–Kantorovich schemes
      (†); Remark 7.2 (†, fixed-space schemes); Remark 7.3 (†, desingularized form, formal solutions, (H_lin)); Problems
      L*₁ and L*₂ (open) with the discussion after each; Remark 7.4 (numerical evidence, not used).
    - §8 (p. 14): open problems (1)–(6); acknowledgment; references (15 items).
    - Page ranges are those of revision 1 (revision 0: §5 pp. 6–7, §6 pp. 7–11, §7 pp. 11–13, §8 pp. 13–14).
  - Bibliography: every DOI (9) was resolved through the doi.org handle API on 2026-12-09 (all found; a made-up DOI returns
    404 as a control). The three arXiv entries (2610.10229, 2609.10257, 2605.00299) were checked against their abstract
    pages (titles and authors). [FRSY26, Theorem 6.2] (a = min of the two radial functions; accumulation point in
    (−a, a)) and the abstract of [Had26] were re-read for the §1.2 bullets. Software entries: [Joh17] (Arb), [FLINT]
    (version 3.6.0, python-flint 0.9.0), [mpm23] (mpmath 1.3.0).
  - Revision 1: the statements attributed to [BL01] in §1.2 and §1.5 were checked against a full-text extraction of
    [BL01] (no page breaks; kept outside the repository). §1.2 now cites its Theorem 1 (disc case), Theorem 3 and
    Lemmas 1–2 (one touching point; N(K)) and Theorems 2, 4 and 5 (variants) by number, as audit 2 (S1) proposed; the
    zbMATH review, [HR26] and [FRSY26] are kept as "see also".

## Results and their verification
Constructor files: `constructor_A.md` (md5 36d60ad3911f1fd401ecaacb9572b392), `constructor_A_phase2.md` (md5
53b93d99176e955640b95812deec20ec). Audits: `audit_hostile.md` (md5 9962d4a7624430899b18c101200d1f77),
`audit_hostile_phase2.md` (md5 254afa89d7b9b6babd2e55637dc17869), `blind_reconstruction.md` (md5
27d3e335745237944d8463150da26227), `blind_reconstruction_phase2.md` (md5 0049f46fc6584008f57aeb69c0831fc6). All in
`targets/barker-larman-planar/`.

| paper | content | constructor | adversarial audit | second pass | novelty (as recorded) |
|---|---|---|---|---|---|
| Lemma 2.2 | chart, Poncelet map, BL chord map | A §2 Prop 1 | hostile §2.1 VALID (F1) | used in blind §0 | known in substance; (e) is BL's |
| Thm A(a)–(b) | equal rotation numbers p/N, N even ≥ 4, sign alternation | A §4 Prop 2 | hostile §2.3 VALID (F4) | blind §2 (H2), §3 (H3) VALID | rationality, equal denominators and parity = BL Lemma 2 (Rogers' area argument); reproves and slightly extends it |
| Thm A(c), last sentence | ≥ N components; ≤ 3 components ⇒ K₁ = K₂ | A §4 Thm C(d) | hostile §2.4 VALID | blind §3 Thm 3.3 VALID | known in substance |
| Thm B(a) | rot within η/π of β/π | A §4 Thm C(a) | hostile §2.4 VALID | blind §3 Thm 3.4 (in proof) | elementary |
| Thm B(b) | ≥ π/(qη) components near odd discs | A §4 Thm C(b) | hostile §2.4 VALID | blind §3 Thm 3.4 VALID | new as far as we can tell |
| Thm B(c) | uniqueness for differences of bounded degree | A §4 Thm C(c) | hostile §2.4 VALID | consequence of (b) (AUDIT 13:36) | new as far as we can tell |
| Thm C(i) | first variation L_σh | A §3 Thm A(i) | hostile §2.2 VALID (F2, F3) | blind §1 Prop 1.2 VALID | classical computation |
| Thm C(ii) | kernel: trivial for irrational / odd N; even N iff σ^N = id on an arc | A §3 Thm A(ii) | hostile §2.2 VALID | blind §1.3 VALID | new as far as we can tell |
| Thm C(iii) | disc case | A §3 Thm A(iii) | hostile §2.2 VALID | blind §1.4 VALID | classical |
| Thm D, M = 256 | six certified bodies, ε ≤ 2.44·10⁻⁹⁰ … 9.79·10⁻⁴⁸ | A2 §1b Thm 3, Lemmas 1–2 | hostile2 §1–§3.3 VALID (all six runs reproduced; T-a–T-c) | blind2 §4–§5 (δ = 0.08: ≤ 2.73·10⁻⁹¹, ≥ 2.717·10⁻⁹¹) | new as far as we can tell |
| Thm D, M = 128 | six certified bodies, ε ≤ 3.29·10⁻⁵⁷ … 1.11·10⁻²⁷ | A2 §1b Thm 2 | hostile2 §3.4 VALID (same code path; logs read) | blind2 §3 (δ = 0.08: ≤ 3.763·10⁻⁵⁸, ≥ 3.762·10⁻⁵⁸) | new as far as we can tell |
| Cor E | weak stability | A2 §1b Cor 2 | hostile2 §3.4 VALID (arithmetic checked) | immediate from Thm D | new as far as we can tell |
| Remark 6.8 (†) | compactness reformulation | A2 Prop 11; hostile §5.3 | hostile2 §4 VALID (scope fix) | — | routine |
| Prop 7.1 (†) | ∫ s·DF h = 0 at exact solutions | A2 §2 Prop 9(a) | hostile2 §5 VALID | — | new as far as we can tell |
| Remark 7.2 (†) | fixed-space Lipschitz-Z₂ schemes fail | A2 §3 | hostile2 §6 VALID WITH FIXES | — | classical facts on composition operators |
| Remark 7.3 (†) | Q, G-form, formal solutions, (H_lin) | A §5 Props 3–4, §6 Prop 5(c); A2 §2 Prop 10, §4 | hostile §2.5–2.7 (F5); hostile2 §5 (Prop 10 conditional) | — | new as far as we can tell (Had26 closest) |
| L*₁, L*₂ | open problems | A2 §5 | hostile2 §7 VALID WITH FIXES (L-a–L-d) | — | open |
| Remark 7.4 | numerical evidence | A2 §0, §4b, §5 | hostile2 §8 ("substantial") | — | numerical only |
| §8 item (5) | (K, −K) near (2/√3)B, defects ≤ 7·10⁻¹⁵ | — | hostile §3.4 (own candidates, 40 digits) | — | numerical only |

Not from the source files: the paragraph after Proposition 7.1 (no injective A with ‖I − A·DF(K)‖ < 1 at an exact
solution; elementary; found correct by both paper audits and marked (†) since revision 1), the least-squares
coefficient slopes in Remark 7.4 (−0.48 at δ = 0.2, −0.35 at δ = 0.35, fitted over 128 ≤ k ≤ 256 from `code/data/`),
and the written proofs of Lemmas 6.2–6.6 (new write-ups of the steps the phase-2 audit checked in §2–§3 of
`audit_hostile_phase2.md`).

## Fixes applied
- Phase 1 (`audit_hostile.md` §5.2): F1 "regular C^k curve" (Lemma 2.2(d)); F2 unique ergodicity and the structure of
  periodic points cited by content, with no theorem number ((R1)–(R3), [KH95, Ch. 11]); F3 joint C¹ regularity of r_{K_t}
  as the hypothesis of Theorem C(i), via the implicit function theorem; F4 "reproves and slightly extends their Lemma 2"
  (§1.5); F5 g is R-odd (Remark 7.3, "with g(θ + π/2) = −g(θ)"). F6 and F7 concern Prop 5(d) and Prop 6, which the paper
  does not use. F8 (reporting of the first-pass numerics): only the (K, −K) figures are used (§8, item 5, as recorded in
  `audit_hostile.md` §3.4); δ always means c₂ = fl(δ), the radial normalization.
- Phase 2 (`audit_hostile_phase2.md`): T-a explicit `raise` checks (`code/rigorous_defect.py`, `check()`); T-b Σ|c_k|
  computed exactly in rational arithmetic inside the script and logged as (v) (Step 3 of §6.3); T-c no "ε-counterexample"
  terminology: Theorem D states every quantity and the title says "near-counterexamples".
- Prop 11 scope (§4): Remark 6.8 says the equivalence concerns only pairs (K, R_{π/2}K) with K in the stated class, and
  "No finite list of bodies with ε > 0 can show that the minimum vanishes".
- Props 9–10 (§5): Proposition 7.1 is stated as "DF is not onto at an exact solution" (no "fold"); the cokernel element comes
  from the sign alternation (Theorem A(b)). The loss of two derivatives from the division by w² is stated in Remark 7.3 and
  after Problem L*₁. (H_lin) is reported as "consistent with … up to 1280 target modes", with the decreasing minima at
  δ = 0.2 and δ = 0.02.
- §3 (§6): Remark 7.2 is restricted to the fixed-space scheme with a Lipschitz bound on DF; it requires A injective with
  ‖I − A·DF(K̄)‖ < 1; analytic spaces are treated separately; the heuristic tail claim is omitted. Since revision 1
  (paper audit 1, Fix 1) its last sentence says that schemes for F that bound sup‖I − A·DF‖ directly, with A
  injective, on a ball containing the solution are excluded by the paragraph after Proposition 7.1, and that the G-form
  and a posteriori Nash–Moser arguments are excluded by neither argument.
- L-a "Alternatively" (after Problem L*₂); L-b Hamilton's theorem is qualitative and needs a smooth tame family of right
  inverses (after Problem L*₁); L-c the base point needs the O(ε) projection of v̄ and the passage to tangent-length
  coordinates (statement of L*₁); L-d the certified defects for M = 32, …, 256 at δ = 0.2 "fit Cq^M with q ≈ e^−0.6" and
  finitely many M prove nothing (after L*₂). The hostile auditor's observation (a route without explicit constants for
  small δ) is the last sentence after L*₁.
- Reporting: the evidence is called "substantial, but not conclusive"; the δ = 0.08 body is called the least informative
  (heuristic scale ≈ 10⁻¹⁶⁰); the abstract quotes the δ = 0.35 body (gap 0.688, ε ≤ 9.79·10⁻⁴⁸) and the stability
  consequence besides 2.44·10⁻⁹⁰.
- Attribution: the chord map and its area preservation are credited to Barker and Larman, who credit the area argument to
  C. A. Rogers (§1.5, Lemma 2.2(e)). Since revision 1 (paper audit 2, H1; paper audit 1, Fix 2) §1.5 also says that
  their Lemma 2 states N(K₁) = N(K₂) and that this number is even (rationality of the rotation numbers, equal
  denominators, parity of N), and that the statements attributed to [BL01] were checked against its full text. The
  Rogers credit appears only in §1.5, and the abstract credits Barker and Larman with "that the rotation numbers are
  rational with a common even denominator".
- Revision 1 (paper audits): see `REVISIONS.md`.

## Certification rerun (`code/`)
- `code/` (576 KB in total, every file < 1 MB) contains the twelve coefficient files (byte-identical to
  `targets/barker-larman-planar/code_A/hp_gn_coeffs_*.txt`), `rigorous_defect.py` (adapted from `code_A/rigorous_defect.py`,
  md5 a5a705eb8827cdcd548ef5d7d066f0c6: same computations; `raise` instead of `assert`; exact Σ|c_k|; version line; log path
  as argument; comments refer to the paper's numbering), `run_certificates.sh`, the logs, `independent/` (five scripts
  byte-identical to `code_blind_phase2/`; `blcert.py` differs only in its loader, which also reads the plain data files),
  `README.md` and `MD5SUMS` (49 entries; `md5sum -c MD5SUMS` passes, rechecked for revision 1, which did not touch
  `code/`).
- Versions: Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0), NumPy 2.5.5; mpmath 1.3.0 (gmpy backend) for the independent
  check. Linux, x86-64, two cores at `nice -n 10`, every run under `timeout 900`, single-threaded BLAS.
- Final rerun of the twelve certificates with the final script: 2026-12-09 00:40:18–00:43:18 UTC (3 min; per run 6.6 s
  for δ = 0.2, M = 128 up to 108.0 s for δ = 0.35, M = 256; `code/logs/run_times.txt`, md5
  1edaed7bfbc59f644abeceda1df1aa84). All twelve exit with status 0. Every logged line agrees with the constructor's original
  logs in `code_A/` except the file path in the header, the added version and (v) lines and the timing fields, and agrees
  with an earlier rerun of the same session (00:06:52–00:09:52 UTC) except the timing fields.
- Output md5s (`code/logs/`): d0.08 M128 e8312d8591b888d9fcbb86ac63184341, d0.08 M256 b2e60858d7d1f71e8d2a5a852b6ea957,
  d0.12 M128 a236740170d2f63b28da603706038e9d, d0.12 M256 b48eaa9a67650159d6bb758755f7041f, d0.2 M128
  30dd6fb612835553c6079540b9d4a766, d0.2 M256 57cf51e25e1f51a54a7eae11e5083f35, d0.25 M128 a8ce4a9ec0b159f1b6487b5595b57187,
  d0.25 M256 78dd132e1cd80c79344537b6610afb5a, d0.3 M128 cd0d9ec711bdc00e8d489d9fcf14b6fb, d0.3 M256
  4554ce92c2a7f48aeb427dda5a9ad5f7, d0.35 M128 dc995bf36df46b05a99c7cb3ce8165fb, d0.35 M256 6c9cd39a9b9b40c6d6ec036c3ae1d4a0
  (these contain timing fields, so a rerun changes the md5s but not the bounds).
- Independent certificate (`bash code/independent/run_independent.sh iv`): 2026-12-09 00:10:49–00:24:54 UTC (14 min). All ten
  logs agree with the reconstructor's stored logs in `code_blind_phase2/` except timing fields and the coefficient-file
  path, with matching body labels (M256 ↔ M256, M128 ↔ M128). Results as in §6.4: M = 256, sup|D| ≤ 2.7214517·10⁻⁹¹
  (Arb) and ≤ 2.721449962·10⁻⁹¹ (mpmath), |D| ≥ 2.717433·10⁻⁹¹ at θ = 0.770263671875; M = 128, ≤ 3.7629181·10⁻⁵⁸ and
  ≤ 3.762917996·10⁻⁵⁸, |D| ≥ 3.762075·10⁻⁵⁸ at θ = 0.776611328125.
- Tables 1–3 were generated from the logs with directed rounding (lower bounds rounded down, upper bounds up); in each row of
  Tables 2–3, (2 + H_N)·max_j|D(θ_j)| + tail recombines to at most the stated ε_{δ,M}.

## Items flagged for the paper auditors
1. Everything marked (†) (Remark 6.8, Proposition 7.1, Remarks 7.2 and 7.3) was checked by the adversarial audit only.
   The paragraph after Proposition 7.1 (no injective A with ‖I − A·DF(K)‖ < 1 at an exact solution) is a new, elementary
   deduction of this write-up and was not audited upstream. Both paper audits found it correct; since revision 1 it is
   marked (†), and §1.5 says that it was checked only in the final audits of the paper.
2. Lemma 6.2: the proof by support half-planes (w = 1/ρ, w + w'' = κ̃/ρ³ > 0, variation of constants) is a new write-up;
   the phase-2 audit accepted the conclusion by a turning-number argument (`audit_hostile_phase2.md` §3.3, item 3).
   Lemmas 6.3–6.6 are written out here for the first time in this form.
3. Corollary E's class (centrally symmetric, strictly convex, real-analytic boundary, 1.2B ⊂ K ⊂ 2B) replaces the
   constructor's condition "curvature numerator ≥ 0.5" in Corollary 2 by strict convexity, so the class is larger and the
   corollary formally weaker; K_{δ,256} and R_{π/2}K_{δ,256} lie in it for δ ≤ 0.25 by Table 1.
4. The independent re-certification covers only the two bodies with δ = 0.08. For the other ten bodies the second check is
   the adversarial audit (six M = 256 runs reproduced; six M = 128 logs read) plus the reruns for this paper.
5. The phase-2 reconstruction report records that its brief named the M = 128 file by mistake; it certified both bodies. The
   paper attributes each bound to its body (§6.4), and the log comparison above confirms the labels.
6. Revision 0 did not consult the full text of [BL01]; its statements followed the zbMATH review Zbl 0999.52002 and the
   summaries in [YZ17, §1], [HR26, §1] and [FRSY26, §§1, 6]. For revision 1 a full-text extraction of [BL01] was read
   (no page breaks; kept outside the repository). It confirms Lemma 2 ("N(K) and N(M) are equal and even"), the Rogers
   credit in its proof ("The method used was proposed by C.A. Rogers") and the theorem numbers now cited in §1.2. No
   page numbers are cited, which deviates from paper audit 1's alternative to Fix 2 (`REVISIONS.md`, deviation 1). The
   Santaló attribution still follows [HR26].
7. Remark 7.4 quotes a heuristic splitting scale e^{−3π/(4δ²)} and the 38–46 orders from `constructor_A_phase2.md` §4b
   (arithmetic checked in `audit_hostile_phase2.md` §3.4); the derivation itself is heuristic and is not reproduced.
   Since revision 1 the remark says that the 38–46 orders refer to M = 256 (paper audit 1, suggestion 10).
8. Remark 7.3 and Problem L*₂ quote results not in `code/`: the formal solution to all orders (`constructor_A.md` §6,
   Prop 5(c), with exact computer-algebra checks through δ¹¹ there), the singular values behind (H_lin), and the thirteen
   δ = 0.2 truncation levels. All are labelled as audit-only or numerical.

## Checksums
- Revision 1: `main.tex` md5 cdf6d9ce3069251b363ef6e4fdf99d07; `main.pdf` md5 805227a83ba791cc14f51b66c2f0260e (14 pp.);
  `REVISIONS.md` md5 ed29778819d720e5d1c264a19be5ceb0.
- Revision 0: `main.tex` md5 223c85047ad12b5d3bc52fdf6c812cda; `main.pdf` md5 f9ac0ddbc2a026a9514dbe8662a3fda4 (14 pp.).
- `code/`: see `code/MD5SUMS`. Data files: d0.08 M128 c8e21c6d802da23b07797189da19b3b9, d0.08 M256
  37924377e92cb668d7b0982f75c00ed5, d0.12 M128 169260587d18842ca857638fc195db81, d0.12 M256 54c579f93f86d78453cd28a47cead617,
  d0.2 M128 b18e7b079b6317375963feaeef9640cf, d0.2 M256 ae03be8320299a5bc59b401a41113d0c, d0.25 M128
  bc545364c8466581607dcca2a0a2d571, d0.25 M256 26f9445e1c70101b8c2c690b59c16978, d0.3 M128 b6df800684b29e00998c61ebe01ec6e4,
  d0.3 M256 553a812755f0c678e9e248ce1b0ccbc2, d0.35 M128 baff2ff85eb9fe62cfcc79e40eec0570, d0.35 M256
  6bdeb5a436345e0fc3c56f8bc19c1036. Scripts: `rigorous_defect.py` 4cbda85f7ae059acb936e629076840fb, `run_certificates.sh`
  33658f933f7221b692d4cf61880abbe7, `README.md` 68daa58d421c50db392ec8e16f34972b.
- Sources read: `AUDIT.md`, `NOTE.md` (4512649cd72614809276d7f79b95fb6e), the six reports above,
  `problems/N116-the-planar-barker-larman-problem/problem.tex` (96cc703204e490e726e65a52767034d1), `data/pdf/P137.txt`,
  `targets/ROLES.md` (29591905c29f7e8ce274ec770f358e29). For revision 1: `AUDIT_paper_1.md`
  (55e5b90d0737c389a370dbeed9cf5777), `AUDIT_paper_2.md` (50cd69a84c3721c98454598911d3e5ab) and the full text of [BL01]
  (outside the repository).
