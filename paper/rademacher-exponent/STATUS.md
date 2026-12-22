## Version 4.1 (2026-12-21 23:12 PT; the exponent 2 is attained)

**Version 4.1 (status sentences, one note, one reference).** κ* = 2, and the exponent 2 is admissible for all measurable sets and random constants (sheet N080; `targets/rademacher-exponent-2/AUDIT.md`). The abstract, the introduction, Sections 7–9, 11 and 12 and the open problems of Section 13 now say so. The proof is on sheet N080. No theorem, proof or number changed. Exact old and new text: `REVISIONS.md`, section "Version 4.1".
`main.tex` md5 `f0961995e78a35b92d36b70a62dbb3d4`, `main.pdf` md5 `29ef5a16ddaa0b3a640b2e3647864aeb`, 48 pages; clean log. The paper stays FINAL.

# Version 4

- **Status: Version 4: FINAL (2026-12-09 13:34 PT). Both version-4 paper audits passed with fixes and both confirmed version 4, revision 1 with PASS (`AUDIT_paper_1_v4.md`, `AUDIT_paper_2_v4.md`, sections "Confirmation round (version 4, revision 1)"); `main.tex` md5 `232e604bf36fbb851bd2d00c960f456e`, `main.pdf` md5 `9017d0848424b0975f32a36f3c125efb`, 48 pp.**
- Earlier status: Version 4, revision 1, awaiting confirmation by both paper auditors. (History: the version 4 draft was audited by
  `AUDIT_paper_1_v4.md` (md5 45f28c7d07a7daf30c3c9fa33e824c15) and `AUDIT_paper_2_v4.md` (md5 e476df56f79472dcea1c2d1655aca4f4),
  both PASS WITH FIXES, committed in 1ffaba61; revision 1, 2026-12-09, applies every required fix of both, merged where they
  overlap, and the optional suggestions listed below.) Version 4 replaces version 3, which is FINAL (33 pp., `main.tex` md5
  eb4fa1eba1f073af2aa15141cd09a808, `main.pdf` md5 ac73095a4777d71090450d6a1f3481b6); its record is below, unchanged.
- **Files.**
  - Version 4, revision 1 (current): `main.tex` md5 232e604bf36fbb851bd2d00c960f456e; `main.pdf` md5
    9017d0848424b0975f32a36f3c125efb, **48 pp.**
  - Version 4 as audited (source commit f5a82066): `main.tex` md5 476d5ab6102ef45c30eaa61ea6ff078d; `main.pdf` md5
    207eeea86794658c910d9226ebb2711d, 47 pp.
  - `code/check_v4.py` md5 e698baeb1699e63c2ea3fd77148892b5 and `code/check_v4.txt` md5 bc62ef49c1e73f3f356df0197466ba3b, unchanged
    in revision 1.
- **Build (revision 1).** Four pdflatex passes in `/tmp/v4r1build`; only `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references, no overfull boxes, no "??" in the text; one underfull hbox (badness 5231) in the
    [Hae] bibliography entry, as before.
  - PDF metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
  - The build of the audited draft was the same, in `/tmp/v4build`, with 47 pp.
- **Formalities.**
  - The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, pdfauthor and the acknowledgment
    the prescribed acknowledgment sentence are unchanged.
  - No company names, e-mails or affiliations other than that line. Publisher and thesis-institution names in the bibliography are as in v3.
  - No git writes. The audit files and the auditors' `code_audit*_v4/` directories were not touched.

## Version 4, revision 1: fixes from the two paper audits
All required fixes are applied. The old texts were checked to be unique before replacement; the diff against f5a82066 touches 18
source lines and nothing else.

| Audit | Item | Location in revision 1 | Done |
|---|---|---|---|
| 1 | R1: hypothesis of Prop 11.20 (absolutely continuous twist, closed G, positive measure) | §1.3, paragraph after Thm 1.7 | yes, as written |
| 1 | R2: same | Remark 11.17, last sentence | yes, as written |
| 1 | R3: same, plus "when b = 0" and the pointer to Prop 11.19 | §13, paragraph after Problem 13.8, last sentence | yes, as written |
| 1 | R4: spectrum "together with 0" | §1.4, sentence on Cor 11.22 | yes, as written |
| 1 | R5: same | Problem 13.2 | yes, as written |
| 1 | R6: "the smallest value ... found was about (π²/6)g³" | §11.6, paragraph after Prop 11.19 | yes, as written |
| 1 | R7(a): provenance (made while §11 was developed, not by the verification passes) and the 50-digit recomputation | §12, first paragraph | yes, as written |
| 1 | R7(b): "the adversarial audit of the fourth pass" | §12, first paragraph | yes, as written |
| 1 | R7(c): "During the same work" | §12, "Checks of proved statements" | yes, as written |
| 1 + 2 | R8 / F3: 44 runs covering 32 distinct triples (s, N, g) | §12, "Twisted products over atoms" | yes, F3's text (same content as R8) |
| 1 | R9: 14 to 26 starts per measure, including four basin hops | §12, "Arbitrary sets" | yes, as written; I recounted from `general_search2.py`: 10, 13, 15, 17, 19, 20, 21, 22, 21 starts plus 4 hops |
| 1 + 2 | R10 / F2: description of the sets found | §12, "Arbitrary sets" | yes, merged text (see below) |
| 1 + 2 | R11(a) / F1 (and audit 2's O1): [FPS] only for its random construction | §1.5, sentence on Prop 11.21 | yes, R11(a) as written |
| 1 + 2 | R11(b) / F1: same | §11.7, last sentence after Prop 11.21 | yes, R11(b) as written (see below) |
| 1 | O1: an arc of length 1 in the proof of Lemma 11.7 | proof of Lemma 11.7 | yes, as written |
| 1 + 2 | O2 / O4: "spectral spread" defined | §1.3, paragraph after Thm 1.7 | yes, audit 1's text |
| 1 + 2 | O3 / O2: lacunary spectra {0} ∪ {4^j : 1 ≤ j ≤ d}, d ∈ {3, 5} | §12, "Lacunary spectrum" | yes, as written (checked in `twist_search.py`, experiment (C)) |
| 1 | O4: the sets at 2⁻² and 2⁻³ are rotated 1- and 2-fold zero sets | §12, "Arbitrary sets" | yes, inside the merged R10 / F2 text |
| 1 | O5: the constant needed for the restriction by Thm 1.7(b) | §13, paragraph after Prop 13.7 | yes: "with C₆′ ≥ 3C₁₁(a + log₂(8A)/log 2) in the proof" |
| 2 | O3: "for N ≥ 1" | Remark 11.12(i) | yes, as written |
| 2 | O8: the 9 runs at 2⁻¹⁰ are not a threshold set; the ratio is the 50-digit value for the set found | §12, "Arbitrary sets" | yes, inside the merged R10 / F2 text |
| 1 + 2 | bookkeeping (audit 1 §6, audit 2 O7): "48 checks" | this file, "Version 4: reproducibility" | yes: 47 checks plus one informational line |
| 2 | O5: cite Haemers' 1995 LAA paper | — | not applied: both audits find the present attribution accurate |
| 2 | O6: Thm 1.7(b) for arithmetic progressions | — | not applied: a new claim, not needed for any result |

**Where the two audits' texts differ.** I checked against `code_audit1_v4/gs2_structure.txt` and `code_audit2_v4/winner_structure.txt`,
`winner_structure2.txt` and `winner_extent.txt`, which replay `code_D/general_search2.py` with the same seed and reproduce
its table, and against the scripts in `code_D/`.
- **Coefficients.** The text says the relative error is at most 11% at μ = 2⁻⁴, 7% at 2⁻³ and 4% otherwise. These are audit 2's
  full-precision values: 0, 6.6, 10.6, 2.7, 3.8, 0.9, 1.2, 0.3 and 0.9% for μ = 2⁻², …, 2⁻¹⁰. Audit 1's 4.2% at 2⁻⁶, which gave
  its "5%", comes from parsing the printed three-decimal complex coefficients. The coefficients with j > k vanish exactly (audit 2),
  as the block structure of the form forces when E depends only on ξ₀, …, ξ_k.
- **Rotation.** The common arc is offset by 4 cells at 2⁻⁶ and 2⁻⁸, and by −140 and −128 cells at 2⁻² and 2⁻³. So the text says
  "up to a rotation of θ" (audit 2) and "after this rotation". Audit 1's "centred arcs" without the rotation would be inaccurate.
- **2⁻⁹ and 2⁻¹⁰.** At 2⁻⁹ the section over X₊ is one arc of 17 cells, and the one over X₋ has 15 cells in 3 runs; at 2⁻¹⁰ they
  have 5 and 9 runs. Audit 2's "the sections over X± are not arcs" is inaccurate for X₊ at 2⁻⁹, so the text gives the run
  counts. The bound "within 12 cells of ½ and of 0" is audit 2's and matches `winner_extent.txt` (9, 9, 10, 12).
- **Extra pieces.** The two audits agree: 5 cells at 2⁻⁴ and 1 cell at 2⁻⁵, where the θ-section becomes an event of probability ¼.
- **Count of section values.** "At most 3 values", because at 2⁻² the ω-sections take only 2.
- **Why 9 runs is anomalous.** This follows audit 2's O8. The cell energy is a trigonometric polynomial of degree ≤ k = 6 in the
  cell position, so by Lemma 11.10 a threshold set has at most 6 runs. The text concludes that rounding affected the selection,
  and that the reported 44.67 is the 50-digit value for the set found. `alt()` returns the best iterate, whose set was selected
  with the previous iterate's f, which also has frequencies 0, …, 6.
- **[FPS] after Prop 11.21.** I used R11(b), not F1. F1 keeps the uncited claim that incidence graphs are "a standard example" of
  bounded VC dimension without large bicliques. Read literally, that claim is about complete bipartite subgraphs of the incidence
  graph, which are trivially small; the relevant pairs are the incidence-free ones. The Haemers sentence before it ("a result of
  Haemers ... (see [DSV], and [Hae] for eigenvalue bounds for bicliques)") is unchanged, since both audits find it accurate.
- **O2 / O4.** Audit 2's inline † after the reference to Cor 11.22 is not adopted. The paper marks † only on statements, and §1.6
  lists Cor 11.22.
- **O5.** Audit 1 derived the constant for L = log(2/ν); the paper's L is log(12/ν). It remains valid: log(8/ν) ≤ L, and
  log(8AN/ν) ≤ log₂(8A)L + aL² for L ≥ log 12. A grid check over A ∈ [2, 10⁴], a ∈ [1, 20] and ν ∈ [e⁻¹⁰⁰, 1] gives a largest
  ratio of 0.26 (not saved as a script).

**Flagged for the confirmation round.**
- The merged R10 / F2 text is new wording, and so is the sentence on the 9 runs.
- O5 uses audit 1's constant.
- REVISIONS.md was not updated (not requested); this table is the record of revision 1.

## Version 4: sources (md5)
| File (in `targets/rademacher-exponent/`) | md5 | Used for |
|---|---|---|
| `AUDIT.md` ("Fourth pass", "Coordinator's verdict, fourth pass") | 7673f359cc3c64ced5fa6acefb7ccbe3 | scope, verdict, novelty tags |
| `constructor_D.md` | 9ec9fd734de7474a6678fc4e4ebf5fc9 | items D1–D13, D2′, Lemma W, §6 numerics |
| `audit_hostile_D.md` | 655c23f0d6d29d3f257eaee2bcf03010 | S1, M1–M10, N1, N2, novelty §5 |
| `blind_reconstruction_D.md` | 12471967a3254f67676fbce753077866 | R1–R8 proofs and constants, definition of piecewise threshold sets |
| `blind_statements_D.md` | 98702c432738b1de5ac3ccb1d4dc2a33 | statements given to the blind pass |
| `code_D/twist_search.py` / `_out.txt` | 823d335b3cd2a4822890fc01255f487e / 12967ef0e51dfe823a557cb225a0db0c | §12 twisted products, random starts (B) |
| `code_D/twist_search2.py` / `_out.txt` | 5e1f0a8096c1cb0a311aaa21475a86a2 / e4cfbc02bacab175a56518124bb35735 | §12 seeded runs (D), atoms (D′), lacunary (C), digit alignment (A) |
| `code_D/twist_dim.py` / `_out.txt` | 331e35d8471e3a53cba70a5c0cdccd8e / 2ade71fddcbc0df3bff140b95b4b7c19 | §12 twisted bad dimension (E) |
| `code_D/general_search.py` / `_out.txt` | 9afdd8bdf9a104098a473999d73cc2c1 / 928cf27901cab07bdc0bc5da50ee764a | §12 arbitrary sets (F) |
| `code_D/general_search2.py` / `_out.txt` | eb9c5ca5d6286c1d284073046aca6ee7 / 8923f1d05e59cd9a932d064c10633f3f | §12 arbitrary sets (F), winners' section counts (N2) |
| `code_D/general_search3.py` / `_out.txt` | e13bfec2e45f4ebdeebad4f99e2b3766 / a79ca9700f2b95a31e7079990f7e2f90 | §12 fixed μ, growing N (F″) |
| `code_D/check_D12.py` / `_out.txt` | 84007703046d3004421d948acbbf520d / 78d53b5bd34ba6e81f8b9750e55b16de | §12 checks (G) |
| v3 `main.tex` (this directory, before editing) | eb4fa1eba1f073af2aa15141cd09a808 | base text |

## Version 4: what changed
- **New §11 "Beyond product sets"** (11.1–11.22), with complete proofs.
- **New §12 "Numerical experiments"**, labelled as evidence.
- **Open problems** move from §11 to §13 (13.1–13.9). The new Proposition 13.7 (D9) is placed after Proposition 13.6, the
  proposition whose proof it modifies.
- **Front matter and §1.**
  - The abstract and keywords mention the new results.
  - §1.2 has a new paragraph "Beyond product sets", with **Theorem 1.7** (D13) and a summary of §11.
  - §1.4 has sentences on Corollary 11.22, Proposition 13.7 and §12.
  - §1.5 has credit sentences: bathtub principle [LL]; Steinhaus [St]; Haemers, De Winter–Schillewaert–Verstraëte and Fox–Pach–Suk
    [Hae, DSV, FPS] (revision 1: [Hae, DSV] for the incidence-free pairs, [FPS] only for its random construction); "not found in
    the literature" for the new statements.
  - §1.6 now describes four passes and lists the new † items; §1.7 is updated.
- **Other edits.**
  - Remark 9.3(d) is new: Proposition 11.8(b) recovers Corollary 9.2 elementarily. The original proof of Corollary 9.2 is kept.
  - Remark 6.x(iv) now points to Lemma 11.1(a).
  - Problem 13.2, the text after Proposition 13.3, Problem 13.4 and the text after Problem 13.8 are updated.
- **Bibliography:** five entries added (DSV, FPS, Hae, LL, St), 17 in total. DOIs for DSV, FPS, Hae and St were checked on Crossref;
  LL is a book without a DOI.

## Version 4: numbering map
Items that moved (v3 → v4): §11 → §13; Problem 11.1 → 13.1, 11.2 → 13.2, Proposition 11.3 → 13.3, Problem 11.4 → 13.4,
Lemma 11.5 → 13.5, Proposition 11.6 → 13.6, Problem 11.7 → 13.8, Problem 11.8 → 13.9; equation (11.1) → (13.1),
(11.2) → (13.2). Everything up to §10 keeps its number. Equation (11.1) of v4 is the form (2.1) of Theorem 1.6 used by the
constructor; (11.2) is the worst-rotation inequality.

| Paper v4 | Constructor D | Blind D | Both passes or † |
|---|---|---|---|
| Thm 1.7(a) (proof in §11.4) | D13(a) (20AN) | R4 (8AN, ≤ N−1 arcs) | both; constants and proof of R4 |
| Thm 1.7(b) | D13(b), M6 form | — | † (hostile); 8AN by the R4 argument (see flags) |
| Lemma 11.1(a), (b) | D1 | — | † (hostile); KNOWN (bathtub, [LL] Thm 1.14) |
| Lemma 11.2 (selection), Def. 11.3, Lemma 11.4 (threshold) | parts of D2's proof | Lemmas S, T and the definition in R1 | both, for the statements they serve |
| Thm 11.5(a)–(d) | D2(a)–(d) | R1(a)–(d) ((c) 4A, (d) 8AK) | both |
| Remark 11.6 | D2 remarks | — | — |
| Lemma 11.7 (rotation averaging) | — (D12(b) used a counting step) | Lemma P in R3 | blind's proof; statement of D12(b) checked by both |
| Prop 11.8(a) | D12(a) | — | † (hostile) |
| Prop 11.8(b) | D12(b) | R3 (ν/(4s), 8As) | both |
| Remark 11.9(ii) | D12 "recovers Cor 9.2" | — | constant 3C₁₁log₂(8A) is mine |
| Lemmas 11.10, 11.11 | arc count in D13 | R4 (degree ≤ N−1, set E* with Z) | both |
| Remark 11.12 | D13 remarks, §6 (F′) | R4 | — |
| Thm 11.13 | D11 | R2 (1/10) | both; R2's proof |
| Lemma 11.14 | D3 | R5(a) (3.21) | both |
| Thm 11.15 | D4 | R5(b) (C₁₄ = 8c₀⁻¹+3) | both |
| Prop 11.16(a) | D5(a) | R6 | both |
| Prop 11.16(b)–(d) | D5(b)–(d) | — | † (hostile) |
| Remark 11.17 | D10 | — | † (hostile) |
| Problem 11.18, (11.2) | worst-rotation Turán lemma | — | open problem |
| Prop 11.19 | Lemma W ⇔ Problem 11.4 (b = 0) | — | † (hostile) |
| Prop 11.20 | D6 | R7 (proof used) | both; KNOWN IN SUBSTANCE (Steinhaus) |
| Prop 11.21 | D8 with S1 | R8 (discrepancy for μ₀ < 1) | both; KNOWN IN SUBSTANCE (Haemers; DSV; corrected in revision 1, was "Haemers; FPS") |
| Cor 11.22(a)–(d) | D2′ and robust forms (M2–M4, M6) | — | † (hostile); constants mine |
| Prop 13.7 | D9 (M10: A″) | — | † (hostile), and conditional on Prop 13.6 (†) |
| §12 | §6 (A)–(G), (F′) | — | numerical |

## Version 4: hostile-audit fixes (`audit_hostile_D.md`) and where they are
| Fix | Content | Where in v4 |
|---|---|---|
| S1 | D8: the ω-section family has VC dimension 3 when μ₀ < 1 (empty sections) | Prop 11.21(a): θ-sections VC 2; ω-sections ≤ 3, exactly 2 if μ₀ = 1 (Z = Ω), exactly 3 if μ₀ < 1, with proofs of both values |
| M1 | D1: the equivalence (DI_κ) ⇔ small-ball bound needs κ ≥ 1, and both fail for κ < 2 | Lemma 11.1(b) for κ ≥ 1; the paragraph after its proof |
| M2 | robust D11 with b_j = 0 | Cor 11.22(d) assumes b_j = 0 |
| M3 | measurable Θ₀ in robust D11 | Cor 11.22(d) |
| M4 | robust D12 phrased with events, plus measurability | Cor 11.22(b) uses an event Ω′; the remark after it proves measurability of the set of ω with ≤ K_j arcs |
| M5 | D2: the strict case c* = +∞ cannot occur, and the threshold sets need an explicit definition | Def. 11.3 and Lemma 11.4 (blind's definition and proof; c* = +∞ is handled by the computation) |
| M6 | D13(b): random constants need spec(f) ∪ {0} in N consecutive integers | Thm 1.7(b); Remark 11.12(i) for [−N, N] |
| M7 | D4 for b = 0 follows from D13 at the power level | sentence after the proof of Thm 11.15; Remark 11.12(ii) |
| M8 | D5 remark (i) only for f supported on {k_j} | paragraph after the proof of Prop 11.16 |
| M9 | D6 "what it shows": only results based on product subsets fail; whether Cor 10.6 applies is not settled | paragraph after the proof of Prop 11.20 |
| M10 | D9: the parameter is A″, not A′ | Prop 13.7 |
| N1 | §6 (B)/(D): 7.82 for every N comes from seeded runs; random starts gave 6.08 (N = 8) and 7.05 (N = 10) | §12, "Twisted products with p = 1" |
| N2 | §6 (F): winners have 5 section values at μ = 2⁻⁴ and 2⁻⁵ | §12, "Arbitrary sets" |

Blind constants adopted, as instructed: R1(c) 4A; R1(d) 8AK; R3 m(I) = ν/(4s) and 8As; R4 8AN with at most max(N−1, 1) arcs;
R5(a) 3.21; the blind's explicit definition of piecewise threshold sets (Def. 11.3).

## Version 4: flagged for the paper audits
1. **The constant 3ν/4.** Lemma 11.7 (the blind's Lemma P in R3) gives P(X) ≥ 3ν/4, and I use it. So Thm 1.7, Prop 11.8(b) and
   Remark 11.9(ii) have log(8/ν) where the statements given to the passes had log(12/ν).
2. **Theorem 1.7(b).** It combines the hostile-checked statement (M6) with R4's argument, giving 8AN. For spec(f) ⊂ [−N, N],
   Remark 11.12(i) gives 16AN (the constructor had 40AN). The proof is mine; only (a) was checked by both passes.
3. **Write-ups or constants that are mine.**
   - Remark 11.9(ii), constant 3C₁₁log₂(8A).
   - Cor 11.22: c = (10C₁₁log₂(16A))⁻¹ and the case-by-case constants, which `check_v4` verifies.
   - Prop 11.8(a): the constants 18/(qh) and 6A/h.
   - Prop 11.16(a): the asymptotic paragraph.
   - Prop 11.21(a): the proof that the value is exactly 3 for μ₀ < 1.
   - Prop 11.19: the truncation step.
   - The measurability remark after Cor 11.22.
   - The last two sentences after Prop 13.7: the list of excluded sets with "A″ large in terms of A and a", and the further
     restriction to f that are not band-limited.
4. **Proposition 13.7.** It is placed in §13 next to Prop 13.6 rather than in §11, and it is labelled conditional both in the text
   and in §1.6. The doubling inequality is not claimed.
5. **Where the written proof differs from the audited one.** For Thm 1.7(a), Thm 11.5, Prop 11.8(b), Thm 11.13 and Prop 11.20 the
   written proofs are the blind's. The hostile audit checked the constructor's proofs of the same statements, with weaker constants;
   §1.6 says so.
6. **Credits.**
   - Haemers' bound |X||Y| ≤ q(q−√q+1)² is cited through [DSV], whose abstract attributes it to Haemers; [Hae] (JCTB 82, 2001;
     DOI checked) is cited for eigenvalue bounds for bicliques.
   - The claim that incidence graphs are "the standard example" of bounded VC dimension without large bicliques cited [FPS]
     following the hostile audit's §5. Both paper audits found that [FPS] contains no projective-plane example; revision 1
     cites [FPS] only for its random construction (audit 1 R11, audit 2 F1).
   - [LL] Theorem 1.14: the theorem number is from memory and not checked.
7. **† items from the fourth pass** (hostile audit only): Lemma 11.1, Thm 1.7(b), Props 11.8(a), 11.16(b)–(d) and 11.19,
   Remark 11.17, Cor 11.22, Prop 13.7. They are listed in §1.6; no main result depends on them.
8. **Novelty tags**, as in `audit_hostile_D.md` §5 and `AUDIT.md`.
   - KNOWN: Lemma 11.1.
   - KNOWN IN SUBSTANCE: Thm 11.5(c) (quantile combinatorics; the application is new), Prop 11.20 (Steinhaus), Prop 11.21 (Haemers; DSV; [FPS] is cited only for its random construction, revision 1).
   - NEW AS FAR AS WE CAN TELL: Thm 1.7, Thm 11.5(a), (b), (d), Thm 11.13, Thm 11.15, Prop 11.16, Cor 11.22, and the formulation
     in Problem 11.18 / Prop 11.19.
   - Elementary or routine: Prop 11.8, Remark 11.17, Prop 13.7.
9. **§12.**
   - The (G) counting check refers to the constructor's earlier proof of Prop 11.8(b), with ν/2.
   - The constructor's "all 60 cases" for atoms is not reproduced. The output files contain 44 such rows (20 with s ∈ {2, 4} in
     `twist_search_out.txt`, 24 with s ∈ {2, 3, 4} in `twist_search2_out.txt`), all with twisted = untwisted, and the paper says 44.
   - The M = 8 lacunary values are omitted.

## Version 4: reproducibility
- `code/check_v4.py` (output `code/check_v4.txt`): 47 checks, all pass, plus one informational line (the Prop 11.16(a) ratio; "48 checks" corrected in revision 1), about 18 s single-threaded
  (`OMP_NUM_THREADS=1 nice -n 10 python3 check_v4.py > check_v4.txt`).
  - Part 1: constants of Lemmas 11.1(b), 11.14, Thm 11.13, Thm 11.15 (including a grid check of the final inequality),
    Props 11.8(a), 11.16, Remark 11.9(ii), Cor 11.22.
  - Part 2: exact r_j identity of Prop 11.16 (2560 + 3586 cases) and the eigenvalue counts for (M, d) = (8, 2), (16, 4), (32, 6).
  - Part 3: Prop 11.21 for q = 2, 3. NNᵀ = qI + J; VC dimensions 2, 2, 3; max |X′||Y″| is 4 and 12 against the bounds 10.9 and 31.7.
  - Part 4: random tests of Lemmas 11.2, 11.4, 11.7 (min ratio 1.47 to 3ν/4) and 11.10 (#arcs ≤ max(N−1, 1)).
- Earlier scripts are unchanged (`check_v3.py` md5 743df9d632e056e2ff8562e846ec227a, `check_v3.txt` md5 856fd32f821012f7fc40452394151eeb).
- The §12 numerics come from `code_D/` (md5s above) and were not rerun for this version.

(Earlier records, unchanged, follow.)

# Status — paper/rademacher-exponent

- Target: rademacher-exponent (P090-Q2; problem N080). The question is the optimal exponent κ* in the distributional inequality
  ∫_Q|f|² dμ ≤ exp(C log^κ(2/μ(E))) ∫_E|f|² dμ for Rademacher Fourier series, from Nazarov, Nishry and Sodin, *Log-integrability of
  Rademacher Fourier series, with applications to random analytic functions* (arXiv:1301.0529; St. Petersburg Math. J. 25 (2014)
  467–494). NNS prove κ = 6 and state that 6 is not the best possible and that no number below 2 works, so 2 ≤ κ* ≤ 6.
  - Their Theorem 1.1 and the remark after it are quoted verbatim in §1.1 from `data/src/P090/Rademacher_v2b.tex`, lines 315–327
    (§1.2, p. 3 of the arXiv v1 PDF; the page was checked on the PDF, kept in /tmp).
  - The random-constant version (NNS Theorem 2.1, lines 536–545, §2.2) is restated in §1.1.
- Answer, with the scope of `targets/rademacher-exponent/AUDIT.md` ("Coordinator's conclusion", 15:09 PT): **PARTIAL, 2 ≤ κ* ≤ 4.**
  - Theorem 1.1 (= Theorem A): ∫_Q|f|² ≤ exp(C log⁴(2/μ(E))) ∫_E|f − b|² for random constants b with ‖b‖_∞ < ‖f‖/20.
  - Corollary 1.2 (exponent 4): (DI₄); μ{|f − b| < e^{−λ}‖f‖} ≤ 2e^{−cλ^{1/4}}; ∫|log|f − b||^p ≤ (C′p)^{4p}. New as far as we can tell.
  - The dimension lemma (Theorem 1.3), sharp up to the constant.
  - Functions with few frequencies obey exponent 2 (Proposition 6.1).
  - **Open:** the value of κ*. A doubling lemma (Problem 7.4) would give κ* ≤ 3 (Proposition 7.5(a)). The lower bound stays 2.
  - The abstract, §1.2, §1.4 and §8 all say this.
- Paper: `main.tex` / `main.pdf`, **16 pp.**, titled "An improved exponent in the distributional inequality for Rademacher Fourier
  series" (revision 1: `main.tex` md5 c574e09b60128e598950c026fe1cf650; `main.pdf` md5 79d41c836bcb14544c94456786dc4ac1;
  the first draft had `main.tex` md5 75375672d5fe631c98704b7c693df767, `main.pdf` md5 cd1cfc0d919a9a687c49dddf1a798265).
  - Structure: §1 Introduction (question and verbatim quote, results, where the exponents come from, further results, known results,
    organization); §2 Preliminaries; §3 The dimension lemma; §4 The class Exp_loc and the spreading lemma (NNS results used verbatim);
    §5 Proof of Theorem 1.1 (parameters, small shifts, spreading step, long sections, recursion, corollaries, Table 1 comparing with
    NNS step by step); §6 Few frequencies; §7 Towards κ* ≤ 3; §8 Open problems; Acknowledgments; 11 references.
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator
    and Producer empty; hyperref with `hypertexnames=false`.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/rademacher-exponent/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
  `AUDIT.md`) and the NNS source `data/src/P090/` (`Rademacher_v2b.tex`, `appendices_inp_file_v1_3.tex`,
  `section_Two-examples_v1_1.tex`, `section_Kahane_v1_2.tex`).
  - The sharpness example (Proposition 3.3) is the blind reconstruction's R2: E = {ξ_{2j} = ξ_{2j+1}, j < d} × [−¼, ¼] with the
    span of φ_{2j} − φ_{2j+1} and the exact factor 1 − 2/π. It is not constructor Lemma 2.5's example.
  - Hostile-audit fixes are built in:
    - Constructor Lemma 4.1's constant holds only for n ≤ 2AC₂ log(12/μ). Lemma 7.1 therefore uses exactly n = n_σ(μ) =
      ⌈σB log(12/μ)⌉, with σ in place of A and B in place of C₂.
    - "§5's c must be small": Proposition 7.5(b) reduces to c ≤ ¼.
    - The constructor's §1 table and §3.2 typo are not reproduced.
  - Constructor Corollary 2.3 is labelled "replaces NNS §2.10". In the arXiv numbering, NNS §2.10 is the improved Hilbert–Schmidt
    bound, which is not needed, and §2.11 (the subspace V_{E,b}) is the step replaced (Table 1), as the hostile audit says.
  - Literature tags as in `AUDIT.md`:
    - Theorem 1.1 and Corollary 1.2 are new as far as we can tell (§1.5: about thirty citing works, per the hostile audit's search).
    - Lemma 3.1 is known in substance (Tao–Vu projection lemma, Hanson–Wright, Talagrand; credited in §1.5 and Remark 3.6).
    - Nishry's "(probably) not the best" is quoted.
- Not claimed:
  - the numerics of `audit_hostile.md` (eigenvalue counts; the constant in Lemma 2.2 is ≳ 7.6). The paper only states
    c₀⁻¹ ≥ 1/log 2, which follows from Proposition 3.3;
  - how the final statements of [NNS16] and [LWYY] change with Corollary 1.2 (§1.5 says "we have not checked");
  - Problem 8.3 (discarding a small event): "nothing to add";
  - the bottom eigenvectors for Cantor-type sets: "we have not computed them".

## Contents and status of the results
Numbering is as in the compiled paper; constructor numbering is from `constructor_A.md`. "Verified" refers to `AUDIT.md`. "BEYOND"
means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote (NNS Thm 1.1 and remark); NNS Thm 2.1 restated; (DI_κ), monotonicity in κ, definition of κ* | from the source |
| Thm 1.1 | ‖f‖² ≤ exp(C log⁴(2/μ(E))) ∫_E\|f − b\|², ‖b‖_∞ < ‖f‖/20 | Theorem A; verified (hostile; blind R3); NEW as far as we can tell |
| Cor 1.2, §5.6 | (a) (DI₄), 2 ≤ κ* ≤ 4; (b) μ{\|f − b\| < e^{−λ}‖f‖} ≤ 2exp(−cλ^{1/4}); (c) ∫\|log\|f − b\|\|^p ≤ (C′p)^{4p} | verified (constructor §3.8); written proof with c = (2/C)^{1/4}, C′ = 16/c + 1 BEYOND |
| §1.3 | Heuristic exponent budget ∫ n² log(n/x) dx/x | informal ("up to constants"); made precise in Prop 5.5 |
| §1.5 | NNS §4 lower-bound example, with the misprint [−e^{CN}, e^{CN}] noted; tools; applications (NNS Thm 1.3, Kahane's question) | from the sources (lines given under References) |
| Lemmas 2.1, 2.2, Def 2.3, (2.2), (2.3) | ∫_𝕋\|f(ω,·)\|² = ‖f‖² a.s.; f_t ∈ L²_RF and b_t = b; sections in θ; Δ_t continuous, even, Δ_t(E) = μ(E ∖ (E − t)); admissible triples and D(ν); ‖A_E‖²_HS ≤ μ − μ²; the identity for ∫_E\|f − b\|² | standard (NNS §2.8 and notation) |
| Lemma 2.4 | D(ν) ≤ 2 for ν ≥ 9/10 | NNS §2.9 verbatim, with proof |
| Thms 2.5, 2.6 | Nazarov's Turán lemma and its L² form | cited; statements checked against `data/pdf/arch_paper.tex` |
| Thm 2.7, (2.4) | Hanson–Wright (form of RV Thm 1.1); Hoeffding | cited; RV checked against its TeX |
| Lemma 2.8 | Sub-Gaussian bounds for f ∈ L²_RF: μ{\|f\| > λ‖f‖} ≤ 4e^{−λ²/4}; ∫_F\|f\|² ≤ 4η(1 + log(4/η))‖f‖² for μ(F) ≤ η ≤ 4 | BEYOND (replaces constructor Lemma 3.3; Hoeffding extended to infinite sums) |
| Lemma 3.1 | Lower tail: μ{K_W < ¾d} ≤ 2e^{−c₀d} for every d-dimensional W ⊂ L²_RF, c₀ = min{1, c_HW/(16K₁)} (via HW on ξᵀ(Re M)ξ) | verified (constructor Lemma 2.1; blind R1); KNOWN in substance |
| Thm 1.3 (§3.2) | dim W_E < c₀⁻¹ log(6/ν); ∫_E\|g\|² ≥ (ν/2)‖g‖² for g ⊥ W_E | verified (constructor Lemma 2.2; blind R1) |
| Cor 3.2 | Bad subspace V_{E,b} = W_E + span P_RF(1_E b), dim ≤ d(ν), lower bound for ∫_E\|g − cb\|² off V_{E,b} | verified (constructor Cor 2.3; hostile: exactly what NNS §2.11 uses) |
| Prop 3.3, Thm 1.3 converse | E = A_d × [−¼, ¼]: ∫_E\|g\|² = (1 − 2/π)ν‖g‖² on H, so dim W_E ≥ d = log₂(1/ν) − 1; c₀⁻¹ ≥ 1/log 2 | verified (blind R2) |
| Remark 3.4 | Every ν ∈ (0, ¼]: dim W_E ≥ log₂(1/ν) − 2 (factor 1 − sin(2πε)/(2πε)) | BEYOND |
| Remark 3.5 | K_H = d − cos(2πθ)Σ ξ_{2j}ξ_{2j+1}; μ{K_H < ¾d} ≥ ⅓·2^{−d} (rate of Lemma 3.1 has the right order) | BEYOND |
| Remark 3.6 | Credit: K_W is a squared projection norm; Tao–Vu, RV Cor 3.1; Re M is not a projection | literature (see References) |
| Def 4.1, Lemmas 4.2–4.4 | Exp_loc; approximate spectrum; local approximation; spreading lemma (C_S n³/Δ²)^{2n+1} with τ < 1, Δ > 0 | NNS §§2.4–2.7 and App. A–C verbatim; n-independence verified (hostile) |
| Remark 4.5 | (a) the constants are absolute, every n; (b) hypotheses τ < 1, Δ > 0 are needed; (c) NNS slips: M^{2n+1} vs M^{2n} in Lemma C.1, "≤ ϰ" vs strict | BEYOND (reading of NNS) |
| Lemma 5.1 | n(x) = ⌈B log(12/x)⌉, B = max{2000, c₀⁻¹ + 1}: (N1) n ≥ d(x/2), (N2) n ≥ 5, (N3) n ≥ 160(1 + log(2n/x)), (N4) BL ≤ n ≤ 2BL | BEYOND (explicit constants) |
| Lemma 5.2 | Small shifts: μ(⋂(E − kt)) ≥ ϱ, n ≥ d(ϱ) ⟹ f ∈ Exp_loc(n, τ, ε) for ε² > (2(n+1)/ϱ)∫_E\|f − b\|² | verified (constructor Lemma 3.1); general ϱ used in §7 |
| Lemma 5.3 | Spreading step under (C_E): ‖f‖² ≤ L₁(x) D(min{ψ(x), 9/10}) ∫_E\|f − b\|², ψ(x) = x(1 + 1/(4n(x))); log L₁ ≤ C_L L², C_L = 6Bβ | verified in substance (constructor Lemma 3.2); ε-limit device, L₁, β, C_L BEYOND |
| Lemma 5.4 | No (C_E) ⟹ ‖f‖² ≤ (3/x)∫_E\|f − b\|² | verified in substance (constructor Lemma 3.4); the hybrid proof (NNS §2.14 + Lemma 2.8 + (N3)) BEYOND |
| Prop 5.5 | (a) one-step inequality for D, including sets of measure y ≥ x; (b) log D(ν) ≤ log 2 + 20BC_L log⁴(12/ν) | verified in substance (constructor §3.7); explicit constants and the y ≥ x handling BEYOND |
| Table 1 (§5.7) | NNS §2.3 (Turán used, Khinchin not used), §§2.4–2.9 and App. A–C verbatim, §2.10 not used, §2.11 replaced, §§2.12, 2.13, 2.15 re-proved, §2.14 verbatim, §2.16 re-done | hostile ("never tie n to μ"); Khinchin use checked in the source (only §§2.10, 2.15) |
| Prop 6.1 | N frequencies: ∫_E\|f − b\|² ≥ (19/20)²(ν/A)^{2N+1}‖f‖² (factor omitted if b = 0) | verified (constructor Lemma 2.4; blind R4); explicit factor (19/20)² BEYOND |
| Remark 6.2, §1.4, Problem 8.2 | b = 0 is spectral; near-extremals lie within (2δ/ν)^{1/2}‖f‖ of W_E and have ≥ ½(log(1/δ)/log(A/ν) − 1) coefficients, i.e. ≳ log^{κ−1}(2/ν) for κ > 2 | BEYOND |
| Lemma 7.1 | Relaxed progression condition at level μ^σ (σ ≥ 1): (i) Exp_loc with n = n_σ(μ); (ii) one step with gain ½μ^σ and cost exp(C₉σ² log²(12/μ)), C₉ = 5Bβ′ + β′ | verified with the hostile fix (constructor Lemma 4.1); C₉, β′ and the D-form BEYOND |
| Example 7.2 | G = {{qθ} ≥ η/2}: Δ_s(E) ≤ ημ(E) for all s, yet ⋂(E − kt) = ∅ for {qt} ∈ [2/n, η/2), so τ < 2/(nq); the n ≥ 10, η = 5/n consequence | hostile audit only (constructor Example 4.2); BEYOND |
| Lemma 7.3 | Single-scale sets (arcs of length in [ℓ, 2ℓ], gaps ≥ ℓ): one step with μ(Ẽ) ≥ 9μ/8 at cost exp(O(log²)); D-form with C₁₀ | verified (constructor Lemma 4.3); D-form BEYOND |
| Problem 7.4, Prop 7.5(a) | Doubling lemma (7.1) (open) ⟹ log D(ν) ≤ C log³(2/ν), κ* ≤ 3; spreading form of (7.1) | verified (constructor §4.4); DL open |
| Prop 7.5(b), (c) | Gain ν(1 + c log^{−α}(12/ν)) ⟹ κ* ≤ 3 + α; polynomial-cost doubling ⟹ κ* = 2 | BEYOND |
| Remark 7.6 | Evidence: (i) few frequencies; (ii) Lemma 7.3; (iii) the NNS extremal example doubles at cost ≤ μ(E)^{−2}; (iv) Gaussian coefficients: ‖f‖² ≤ 2μ(E)^{−2}∫_E\|f\|² (bathtub, ν²/2) | (i), (ii) from Prop 6.1, Lemma 7.3; (iii), (iv) BEYOND |
| Heuristic 7.7 | Cantor-type sets: single-scale spreading costs about exp(c log⁴(1/μ)/log log(1/μ)) | heuristic (constructor §4.3), labelled "not a proof"; no claim |
| §8 | Problems 8.1 (κ* ≤ 3), 8.2 (κ* = 2), 8.3 (discarding an event) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Lemma 5.4 and Lemma 5.1: the hybrid long-sections argument. It combines NNS §2.14 (P(Ω₁) > x/2 for every n ≥ 2), Lemma 2.8
   and (N3), with the ratio 3/x and B = max{2000, c₀⁻¹ + 1}. This includes the numerical step (N3) at B = 2000
   (160(1 + log 8000)/2.59 + 240 < 857) and the bookkeeping 0.45 − 0.002 − 0.1 ≥ 1/3.
2. Lemma 5.3 and Prop 5.5(a): the ε-limit device (Ẽ may depend on ε; letting ε² decrease to (4(n+1)/x)∫_E|f − b|²), and the
   explicit treatment of sets of measure y ≥ x through the monotonicity of 3/y, L(y) and ψ.
3. Remark 6.2 and its uses in §1.4 and Problem 8.2: the distance (2δ/ν)^{1/2}‖f‖ to W_E and the coefficient count
   ½(log(1/δ)/log(A/ν) − 1).
4. Example 7.2 (audited by the hostile audit only) and the paragraph after it (n ≥ 10, η = 5/n: sections not long, gain
   ≤ (5/(2n))μ(E)).
5. Remark 7.6(iv): the Gaussian analogue ‖f‖² ≤ 2μ(E)^{−2}∫_E|f|² (each |f(·,θ)|² is exponential with mean ‖f‖², then the bathtub
   principle and log(1/(1 − u)) ≥ u).
6. Remark 7.6(iii): the NNS extremal example satisfies a doubling at cost 2^{4N+1} ≤ μ(E)^{−2}.
7. Prop 7.5(b) (κ* ≤ 3 + α, with the sum 5·2^α/(c(3 + α)) log^{3+α}(12/ν)) and (c) (polynomial doubling ⟹ κ* = 2).
8. Remark 3.5: the formula for K_H and μ{K_H < ¾d} ≥ ⅓·2^{−d}.
9. Remark 3.4: sharpness for every ν ∈ (0, ¼], and the consequence c₀⁻¹ ≥ 1/log 2 stated after Prop 3.3.
10. Corollary 1.2 and §5.6: c = (2/C)^{1/4}, C′ = 16/c + 1, Γ(y) ≤ 2(2y)^{y−1} for y ≥ 1, and (log u)^p ≤ (p/(2e))^p u².
11. Lemma 7.1: the explicit constant C₉ = 5Bβ′ + β′ with β′ = log C_S + 3 log(2B) + 6.5 in the σ form, and the D-form conclusions of
    Lemmas 7.1 and 7.3 (C₁₀).
12. Lemma 2.8, including Hoeffding's inequality for infinite sums Σ v_kξ_k with Σ v_k² < ∞ (limit of partial sums).
13. Remark 4.5: the hypotheses τ < 1 and Δ > 0 added to the spreading lemma; the slips in NNS (M^{2n+1} in Lemma C.1, "≤ ϰ" in §2.12);
    and, in §1.5, the misprint e^{CN} for e^{−CN} in NNS §4.
14. Explicit constants: C_L = 6Bβ with β = log(4C_S) + 5 log(2B) + 4.5 (Lemma 5.3); 20BC_L in Prop 5.5(b); the passage from 12/ν to
    2/ν in the proof of Theorem 1.1 (3.6 and (log 2)^{−3} ≤ 4); the factor (19/20)² in Prop 6.1.

## References
Eleven items.
- Checked against sources (TeX in the repository under `data/`, or arXiv files kept in /tmp, not in the repository):
  - [NNS] `data/src/P090/Rademacher_v2b.tex` (arXiv v1):
    - the quote (lines 315–327; p. 3 of the arXiv v1 PDF);
    - Thm 2.1 (536–545), Cor 1.2 (340–346), Cor 2.2 (547ff.) and Thm 1.3 (367–384); theorem numbering is per section, corollaries
      share the counter;
    - Kahane's question with "[p. xii]" (351–352), and the chapters of [Na] used (Ch. 1 and 3, lines 330–334);
    - §§2.1–2.16 (headings at lines 458–1159), and that Khinchin's inequalities are used only in §2.10 and §2.15 (lines 820, 842,
      1137);
    - Appendices A–C in `appendices_inp_file_v1_3.tex` (no Khinchin), and Lemma C.1;
    - §4 in `section_Two-examples_v1_1.tex`: |θ| ≤ e^{−CN} (line 16) against T_N = [−e^{CN}, e^{CN}] (line 26).
  - [Na] `data/pdf/arch_paper.tex` (the English text): Theorem 1.5 (Turán lemma, §1.4, line 1237) and Lemma 3.3 of Ch. III
    (L² form, line 3491).
  - [NNS16] arXiv:1507.02340 TeX: §2.3, Lemma 1 (log-integrability): (Cp)^{6p}, and C exp(−cλ^{1/6}) for λ ≥ 1, "follows from the
    first one" (lines 566–583).
  - [LWYY] arXiv:2012.07453 TeX: terms with log⁶ (lines 289, 339, 505).
  - [Ni] arXiv:1310.7542 TeX: "the power 6 on the RHS is (probably) not the best" (`thesis_log_int_background_v1_1.tex`, line 63);
    the arXiv comment gives "Ph.D. Thesis - Tel Aviv University, September 2013".
  - [RV] arXiv:1306.2872v3 TeX: Theorem 1.1 (Hanson–Wright, hypotheses E X_i = 0, ‖X_i‖_ψ₂ ≤ K, matches Theorem 2.7) and
    Corollary 3.1 (distance to a subspace, deduced from Theorem 2.1).
- Bibliographic data checked on Crossref (all eight DOIs resolve to the stated title, authors, journal, volume, issue, pages and year):
  [HW] Ann. Math. Statist. 42 (1971), no. 3, 1079–1083; [Ho] JASA 58 (1963), no. 301, 13–30; [LWYY] Proc. Edinb. Math. Soc. (2) 67
  (2024), no. 1, 57–78; [NNS] St. Petersburg Math. J. 25 (2014), no. 3, 467–494; [NNS16] Ann. Fac. Sci. Toulouse Math. (6) 25 (2016),
  no. 4, 759–784; [RV] Electron. Commun. Probab. 18 (2013), 1–9; [Ta] Publ. Math. IHÉS 81 (1995), 73–205; [TV] Random Structures
  Algorithms 28 (2006), no. 1, 1–23.
- Checked on zbMATH: [RV] "Paper No. 82"; [Na] Algebra i Analiz 5 (1993), no. 4, 3–66; [Ka] 2nd ed., Cambridge Studies in Advanced
  Mathematics 5, CUP 1985. The translation of [Na] (St. Petersburg Math. J. 5 (1994), 663–717) and the 1985 edition of [Ka] are as in
  the NNS bibliography; the arXiv journal-ref of [NNS] is "Algebra i Analiz 25 (2013), no. 3, 147–184".
- Not inspected:
  - (checked by paper audit 2) [TV, Lemma 2.2] is the cited statement (real subspaces; proved with Talagrand's convex-distance
    inequality, from Talagrand, Ann. Probab. 24 (1996)); the wording was corrected in revision 1 (`REVISIONS.md`);
  - the texts of [Ho] (Theorem 2), [Ta] and [Ka] (p. xii is cited as in NNS);
  - the published version of [NNS]. Section, theorem and page numbers refer to the arXiv version, as the bibliography entry says.

## Reproducibility (`code/`)
`code/check_constants.py` runs single-threaded in under 1 s (standard library and numpy). Its output is `code/check_constants.txt`:
30 checks, all pass. It checks:
- the elementary numerical inequalities of §§2–7: 857, log(40/3) > 2.59, (19/20)² ≥ 9/10, 0.45 − 0.002 − 0.1 ≥ 1/3, 3.6,
  (log 2)^{−3} ≤ 4, (21/20)²/(2e) < 1, 1 − 2/π < ½, and the factor of Remark 3.4 on (1/8, 1/4];
- Γ(y) ≤ 2(2y)^{y−1}, (log u)^p ≤ (p/(2e))^p u², and the integral in Lemma 2.8(b);
- (N3)–(N4) on a fine grid of L = log(12/x) up to 10⁵, for B = 2000, 5000 and 10⁵;
- log L₁(x) ≤ C_L L² for C_S = 1 and 10⁶;
- the recursion of Prop 5.5(b) run step by step for ν = 10⁻², 10⁻⁴, 10⁻⁶ (about 10⁶ steps; sum/bound ≈ 0.05);
- Prop 3.3 exactly, averaging over all 2^{2d} sign patterns for d ≤ 4 (ratio 0.36338 = 1 − 2/π);
- the K_H formula of Remark 3.5, and the doubling inequality of Remark 7.6(iii).

## Status
- Paper audit 1 (`AUDIT_paper_1.md`): PASS WITH FIXES (S1 scope in the abstract and §1.2; P1 §1.3 sentence). Paper audit 2
  (`AUDIT_paper_2.md`): PASS WITH FIXES (M1 the example f_N uses ξ_{2n}; S1 §1.3 sentence; C1 [TV, Lemma 2.2], real subspaces, Talagrand;
  P1 "need not be preserved").
- Revision 1 applies every required fix (`REVISIONS.md`); 16 pp., clean build (three pdflatex passes; no warnings, no undefined
  references, no over- or underfull boxes).
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 c574e09b…, main.pdf md5 79d41c83…,
  16 pp.). Credit as recorded: Theorem 1.1 and Corollary 1.2 (exponent 4) and the dimension lemma new as far as we can tell; the lower-tail
  estimate known in substance (Tao–Vu, Rudelson–Vershynin); κ* remains open (2 ≤ κ* ≤ 4). Marked final 2026-12-07 16:30 PT.

# Version 2

- Answer, with the scope of `targets/rademacher-exponent/AUDIT.md` ("Coordinator's verdict, second pass", 15:58 PT):
  **PARTIAL (stronger), 2 ≤ κ* ≤ 3.**
  - Theorem 1.4: ∫_Q|f|² ≤ exp(C log³(2/μ(E)) max{1, log log(2/μ(E))}) ∫_E|f − b|² for random constants b with ‖b‖_∞ < ‖f‖/20.
  - Corollary 1.5: (DI_κ) for every κ > 3, so κ* ≤ 3 (κ* is an infimum); this answers Problem 8.1 of version 1 ("Is κ* ≤ 3?").
  - Lemma 8.1 (sharp gain count) and Theorem 9.1 (exponent 2 when the progression scale is polynomial in μ(E)).
  - **Open:** the sharp value of κ*; (DI₃) exactly; the doubling lemma (Problem 7.4) without the factor max{1, log log}. The lower bound
    stays 2. The abstract, §1.2, §1.4, §7 and §10 all say this.
- Paper: `main.tex` / `main.pdf`, **25 pp.**, title unchanged: "An improved exponent in the distributional inequality for Rademacher
  Fourier series".
  - Version 2, revision 1 (current): `main.tex` md5 c2fb6b8d4793636ee68cb312408c185e; `main.pdf` md5
    a88c8d663f00a04fd5f0dcfdc85d7c0d; 25 pp. The changes are listed in `REVISIONS.md`, "Version 2, revision 1".
  - Version 2 as audited: `main.tex` md5 2fa9321438611ef2c8d406a0de8077cb; `main.pdf` md5 8262ebf09d4d20726eaa3783f892bed7; 25 pp.
  - Version 1, final: `main.tex` md5 c574e09b…, `main.pdf` md5 79d41c83…, 16 pp. The version-1 record above is unchanged.
  - Structure: §1 Introduction (Theorem 1.4 and Corollary 1.5 added to §1.2; §§1.3–1.6 updated); §§2–6 as in version 1, except that §4
    gains white and black intervals and Lemma 4.6; §7 Larger gains and a doubling problem (retitled; was "Towards κ* ≤ 3"); §8 The
    exponent 3: proof of Theorem 1.4 (new); §9 Sets with a polynomial progression scale (new); §10 Open problems (was §8);
    Acknowledgments; 12 references (new: [Na00]).
  - Author line "Curated by Paata Ivanisvili" and the PDF metadata as in version 1 (Author "Curated by Paata Ivanisvili", Creator and
    Producer empty). The only mention of companies or software agents is the required last line before the bibliography, unchanged.
    Since revision 1 the PDF Info dictionary also has no `PTEX.Fullbanner` entry (`\pdfsuppressptexinfo=-1`; audit 2, O1).
  - Built with four pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
- Written from `targets/rademacher-exponent/`: `AUDIT.md` (second pass), `constructor_B.md` (md5 2ae3b126…), `audit_hostile_B.md`
  (md5 f9e43a3d…) and `blind_reconstruction_B.md` (md5 9be558c0…). Other sources:
  - the NNS appendix `data/src/P090/appendices_inp_file_v1_3.tex` (Lemmas C.1 and C.2, white and black intervals; line 694 calls
    Lemma C.2 "very similar to Lemma 3.4" of [Na]);
  - Nazarov 1993, `data/pdf/arch_paper.tex` (white and black intervals, lines 3520–3548; Lemma 3.4, lines 3611–3636);
  - `catalog/papers/P017.md` for [Na00].
- Paper audits of version 2:
  - `AUDIT_paper_1_v2.md`: PASS WITH FIXES. One required fix: scope the third sentence after Problem 10.1. Optional (a)–(f).
  - `AUDIT_paper_2_v2.md`: PASS WITH FIXES. R1: the odd-N case of Remark 8.2(a). R2: the same sentence after Problem 10.1. Optional
    O1–O5.
  - Revision 1 applies all required fixes and adopts all optional suggestions; the two fixes to the same sentence are merged into one.
    No theorem statement changes, and the page count stays 25. Details are in `REVISIONS.md`, "Version 2, revision 1".
- **Status: Version 2: FINAL** (2026-12-08 17:33 PT; both version-2 paper audits passed with fixes and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 c2fb6b8d4793636ee68cb312408c185e, `main.pdf` md5 a88c8d663f00a04fd5f0dcfdc85d7c0d, 25 pp., commit dfc458fd). (History:) Version 2, revision 1 was awaiting confirmation by both paper auditors.

## Version 2: contents and status of the new results
Numbering is as in the compiled paper; constructor numbering is from `constructor_B.md`. In this table, "hostile" means
`audit_hostile_B.md`: overall VALID WITH FIXES, no mathematical gap; its code is `code_hostile_B/` (an exhaustive check of Lemma B1,
the dichotomy of Lemma B2, the recursion, an arXiv search). "Blind" means `blind_reconstruction_B.md`: H1 (κ* ≤ 3) VALID and H2
(exponent 2 for coarse sets) VALID; its code is `code_blind_B/`. The constructor's code is `code_B/`. Both verdicts are recorded in
`AUDIT.md`. "BEYOND" marks items beyond the verified list; they are listed under "flagged" below.

| Item | Statement | Status |
|---|---|---|
| Thm 1.4 | ‖f‖² ≤ exp(C log³(2/μ) max{1, log log(2/μ)}) ∫_E\|f − b\|², μ = μ(E), ‖b‖_∞ < ‖f‖/20; C = Λ_*(log 2)^{−3} + 94C₆ | Theorem B; verified (hostile; blind H1, whose two normalisations are built in); NEW as far as we can tell; constant BEYOND |
| Cor 1.5 | (a) (DI_κ) for every κ > 3, 2 ≤ κ* ≤ 3; (b) μ{\|f − b\| < e^{−λ}‖f‖} ≤ 2exp(−c(λ/log(e + λ))^{1/3}); (c) ∫\|log\|f − b\|\|^p ≤ (C′p)^{3p} log^p(e + p), ‖f‖ = 1, p ≥ 1 | Corollary B5; verified (hostile); c = min{log 2, C^{−1/3}}, C′ = 2A₂ BEYOND |
| §1.2 | the exponent-3 paragraph; credit: the machinery is that of [NNS], Lemma 8.1 is the dual of [Na, Lemma 3.4] | from the sources (`AUDIT.md` novelty tags) |
| §1.3 | budget: cost e^{O(n log n)} per step with gain μ/(4n) gives ∫ n² log n dx/x ≍ L³ log L | informal; made precise in Prop 8.5 |
| Lemma 4.6 | [NNS, Lemma C.1] (white part) with constant C_W ≥ 1; white and black intervals of the partition 𝒥_N | NNS App. C; hostile (re-checked in the source; the constructor's restatement, in the printed form with M^{2n+1}, is faithful); this restatement BEYOND |
| Lemma 8.1 | Δ_s(E) ≤ μ(W_γ∖E) + μ(E∩B_γ) + μ(E∩B_β) + (sN/β)μ(E) for 0 ≤ s ≤ 1/N, γ, β ∈ (0, 1]; for N = 1, Δ_s(E) ≤ μ(W_γ∖E) + μ(E∩B_γ) | Lemma B1; verified (hostile: sharp, no violation in 329 million exhaustive small cases; blind: counting lemma, 2686 random sets; `code_B/`: 1600 sets); NEW as far as we can tell |
| Remark 8.2 | (a) equality cases (N = 1; even N; since revision 1, E = Ω × J₀ for every N ≥ 2); (b) comparison with [NNS, Lemma C.2]; (c) Lemma 8.1 as the dual of [Na, Lemma 3.4] | (c) hostile (novelty); (a) BEYOND in part; the example added in revision 1 comes from both version-2 paper audits, which checked it exactly |
| Lemma 8.3, (8.1), (8.2) | Below x_*, each step is cheap (γ = n⁻³, cost K_C(x) = e^{O(n log n)}, gain x/(4n)) or sparse (γ = x², cost K_S(x) = e^{O(L²)}, gain ≥ x); log K_C ≤ C₅ L log L, log K_S ≤ C₅ L² | Lemma B2; verified (hostile); x_*, K_C, K_S, C₅ BEYOND |
| Prop 8.4 | D(x) ≤ max{e^{Λ_*}, 3/x, K_C(x)D(ψ(x)), K_S(x)D(2x)} for x ≤ x_*, with Λ_* = log D(x_*) | Proposition B3; verified (hostile) |
| Prop 8.5 | log D(ν) ≤ Λ_* + C₆ L(ν)³ log L(ν), C₆ = max{1, BC₅/0.29} | proof of Theorem B; verified (hostile; blind H1); C₆ BEYOND |
| Cor 8.6 | D(ν) ≤ exp(A₁ log²(2/ν) max{1, log log(2/ν)}) D(min{2ν, 9/10}): Problem 7.4 up to log log | Corollary B3′; verified (hostile); A₁ and the written induction BEYOND |
| §8.4 | proofs of Thm 1.4 and Cor 1.5 (L ≤ 3.6 log(2/ν), log L ≤ 2 max{1, log log(2/ν)}) | verified in substance (hostile); written proof BEYOND |
| Remark 8.7 | where the log log comes from; [Na00] (small exceptional sets, integer frequencies only) | constructor §7.1 and §7.4(d); hostile (the accounting is correct; fix F5) |
| Heuristic 8.8 | Cantor-type sets revisited: the scheme costs exp(Θ(log³(1/μ))) on them | heuristic (constructor §7.2, fix F4), labelled "not a proof"; no claim |
| Remark 8.9 | b = 0, E = X × G with X an atom fixing s signs: ‖f‖² ≤ 2^s(A/m(G))^{2s+1} ∫_E\|f\|² ≤ exp(C log²(2/μ)) ∫_E\|f\|² | Remark B6; **hostile only** (VALID WITH FIXES: b = 0 only); kept as a labelled remark, not used elsewhere |
| Thm 9.1 | μ(⋂_{k≤n}(E − kt)) ≥ ½μ^σ for t ∈ (0, τ] ⟹ ‖f‖² ≤ exp(C₇σL(L + log σ + log(1/τ))) ∫_E\|f − b\|²; exp(39A²C₇ log²(2/μ)) if τ ≥ μ^A, σ ≤ A | Theorem B4; verified (hostile; blind H2); NEW as far as we can tell; C₇ and 39A²C₇ BEYOND |
| Cor 9.2 | sections unions of closed arcs of length ≥ ℓ: exp(C₈ log(2/μ) log(2/(μℓ))), C₈ = 3.6C₇(8.2 + log₂(4B)); exp(2AC₈ log²(2/μ)) if ℓ ≥ μ^A | Corollary B4′; verified (hostile, fix F2; blind H2); C₈ BEYOND |
| Remark 9.3 | (a) complements Lemma 7.3, does not generalise it; (b) in the NNS example ℓ ≥ μ(E), so the power 2 cannot be lowered in this class; (c) the ℓ-dependence cannot be removed without proving (DI₂) | (a), (b) hostile (fix F2); **(c) blind only** (its §6) |
| Remark 9.4 | reduction: s₀ ≥ exp(−L²) gives exp(O(log³)), s₀ ≥ μ^A gives exp(O_A(log²)); a counterexample to (DI_κ), κ > 2, needs s₀ below every power of μ | reduction remark; verified (hostile) |
| §7 | title and introduction; paragraph after Problem 7.4 (DL holds up to log log); Prop 7.5(a) no longer claims "κ* ≤ 3"; Remark 7.6(ii) adds the case ℓ ≥ μ^A; paragraph after Heuristic 7.7 (Theorem 1.4 sidesteps the heuristic) | updated text; fix F4 |
| §10 | Problems 10.1 (determine κ*; (DI₃)? κ* < 3?), 10.2 (κ* = 2?), 10.3 (discarding an event) | open; the discussion after 10.1 is heuristic; revision 1 limits its third sentence to spreading schemes of the kind used in this paper |

## Version 2: fixes required by `AUDIT.md` and the hostile audit, and where they are
- F1: C₂ ≥ 1 is assumed (start of §8; enlarging C₂ weakens Lemma 4.3). "For almost every ω" in the proof of Theorem 9.1. The ℓ/N clash:
  the number of intervals of the partition is N (the number ℓ of Lemma 4.3), interval lengths are written 1/N, and ℓ is kept for arc
  lengths (Lemma 7.3, Corollary 9.2); noted after Lemma 4.6 and at the start of §8.
- F2: Corollary 9.2 complements Lemma 7.3 rather than generalising it (Remark 9.3(a)); in the NNS example ℓ ≥ μ (Remark 9.3(b)).
- F3: Remark B6 holds for b = 0 only: Remark 8.9 (title, hypotheses, and the sentence on why b ≠ 0 fails), §1.4, the paragraph after
  Heuristic 7.7, and the discussion after Problem 10.1.
- F4: "superseded" → "sidesteps the heuristic rather than refuting it" (§7, after Heuristic 7.7).
- F5: the small-exceptional-set Turán lemma is known for integer frequencies only (Remark 8.7, with [Na00]).
- F6: the final sum in Corollary 1.5(c) is written out (∫h^p ≤ 3(A₂p)^{3p} log^p(e + p) and the term p^p; total ≤ (2A₂p)^{3p} log^p(e + p)).
- Blind normalisations: in Theorem 1.4, b is a small random constant (‖b‖_∞ < ‖f‖/20), and the factor is max{1, log log(2/μ)}.

## Version 2: numbering map
| Version 1 | Version 2 |
|---|---|
| §§1–6, all numbered items and equations | unchanged (Theorems 1.1, 1.3, Corollary 1.2, Lemmas 2.1–2.8, Definition 4.1, Lemmas 4.2–4.4, Remark 4.5, Lemmas 5.1–5.4, Proposition 5.5, Proposition 6.1, Remark 6.2, …) |
| — | new: Theorem 1.4, Corollary 1.5 (§1.2); Lemma 4.6 (§4, after Remark 4.5) |
| §7 "Towards κ* ≤ 3": Lemma 7.1, Example 7.2, Lemma 7.3, Problem 7.4, (7.1), Proposition 7.5, Remark 7.6, Heuristic 7.7 | same numbers; §7 retitled "Larger gains and a doubling problem" |
| — | new §8 "The exponent 3: proof of Theorem 1.4": Lemma 8.1, Remark 8.2, Lemma 8.3, (8.1), (8.2), Propositions 8.4, 8.5, Corollary 8.6, Remark 8.7, Heuristic 8.8, Remark 8.9 |
| — | new §9 "Sets with a polynomial progression scale": Theorem 9.1, Corollary 9.2, Remarks 9.3, 9.4 |
| §8 Open problems: Problems 8.1, 8.2, 8.3 | §10: Problems 10.1 (reformulated), 10.2, 10.3 |

Constructor B to paper: Lemma B1 → Lemma 8.1; Lemma B2 → Lemma 8.3; Proposition B3 → Proposition 8.4; Theorem B → Proposition 8.5
and Theorem 1.4; Corollary B3′ → Corollary 8.6; Corollary B5 → Corollary 1.5; §7.1 → Remark 8.7; §7.2 → Heuristic 8.8; Remark B6 →
Remark 8.9; Theorem B4 → Theorem 9.1; Corollary B4′ → Corollary 9.2; the reduction remark → Remark 9.4; §7.3 (Conjecture B7) → the
discussion after Problem 10.1, as a heuristic and not as a conjecture. [NNS, Lemma C.1] → Lemma 4.6.

## Version 2: statements beyond the verified list (flagged for the paper audits)
1. Remark 8.9 is checked by the hostile audit only. It is kept as a remark labelled for b = 0 and is not used elsewhere. The write-up
   uses the exponent 2s + 1 (so that s = 0 is covered) and Theorem 2.6 on [0, 1) with e = G.
2. Remark 9.3(c) comes from the blind reconstruction only. The argument: finite unions of rectangles Ω_i × I_i are dense in the
   measure algebra, and E ↦ ∫_E|f − b|² is absolutely continuous.
3. The discussion after Problem 10.1 is a sketch. It argues that steps of cost exp(C L log L) with gain factor 1 + L^{−1+δ} would give
   κ* ≤ 3 − δ "by the argument of Proposition 7.5(b)", and that the steps of these schemes cost at least e^{cn}. Both are heuristic.
   Revision 1 limits its third sentence to "spreading schemes of the kind used in this paper" and puts it in the conditional ("would
   require"), as both version-2 paper audits require.
4. The explicit constants are my bookkeeping. `code/check_v2.py` checks them, or the elementary inequalities behind them:
   - x_* (64BxL(x) ≤ 1, L(x) ≥ 2e; x_* = 4.5·10⁻⁷ is admissible for B = 2000), K_C, K_S and C₅ = B(5 log C_W + 8 log C₂ + 48 log(2B) + 62)
     + log(48B) + 2;
   - C₆, A₁, the C of Theorem 1.4, c and C′ = 2A₂;
   - C₇ and C₈.
   The "in particular" constants 39A²C₇ (from 3·3.6² < 39) and 2AC₈ (from log(2/(μℓ)) ≤ 2A log(2/μ)) are checked by hand only.
5. Lemma 4.6 restates [NNS, Lemma C.1]: C_W ≥ 1, the printed factor M^{2n+1} (see Remark 4.5(c)), the last term M^{2n+1}(C₂n)^{4n}ε²
   obtained from ‖Φ‖ ≤ (C₂n)^{2n}ε, μ(E) > 0, and the trivial partition N = 1 allowed.
6. Lemma 8.1 is verified, but the written proof is mine: the case analysis over white and black intervals and the sharper form for
   N = 1. So is the measurability of W_γ and B_γ, noted in §4.
7. Remark 8.2(a): the equality example for even N (alternating intervals, γ = β = 1) is mine and is checked exactly by
   `code/check_v2.py`; the example for N = 1 (E = Ω × [0, ½), s = ½) is the hostile audit's. In Remark 8.2(c), the reading of
   [Na, Lemma 3.4] is from `data/pdf/arch_paper.tex`. Revision 1 adds the example E = Ω × J₀ with γ = β = 1 for every N ≥ 2, from the
   version-2 paper audits (audit 2, R1; audit 1, (c)). `code/check_v2.py` checks it exactly for every 2 ≤ N ≤ 200.
8. The written proof of Corollary 8.6 is mine: induction on j with q = 1 + 1/(4n(ν)), J ≤ 4n, and at most one sparse step per doubling.
   So is the first sentence of Remark 8.7.
9. Remark 8.7 also claims that the log n has three sources and that thresholds of order 1 would not remove it. This is an accounting
   for this recursion, not a lower bound. Its last sentence says "suggests". The statement of [Na00] is taken from
   `catalog/papers/P017.md` (the publisher's preview, pp. 239–240); its bibliographic data and DOI were checked on Crossref.
10. Heuristic 8.8 and Heuristic 7.7 are heuristic only.
11. Remark 9.4 is verified by the hostile audit; the phrasing of its last sentence is mine. Remark 7.6(ii) uses Corollary 9.2 for the
    sets of Lemma 7.3 with ℓ ≥ μ^A.
12. §1.3 (the budget with cost e^{O(n log n)} per step) is informal. The statement in §1.2 that Theorem 1.4 and Corollary 1.5 imply
    Theorem 1.1 and Corollary 1.2, with other constants, is given without proof; it is elementary.

## Version 2: references
- [Na00] F. L. Nazarov, *Complete version of Turán's lemma for trigonometric polynomials on the unit circumference*, in: Complex
  Analysis, Operators, and Related Topics (V. P. Havin and N. K. Nikolski, eds.), Oper. Theory Adv. Appl. 113, Birkhäuser, Basel,
  2000, 239–246, doi:10.1007/978-3-0348-8378-8_20. Crossref confirms the title, author, book, pages, year and publisher; the
  statement is from `catalog/papers/P017.md`.
- The other 11 references are unchanged. [NNS, Lemmas C.1, C.2] were checked against `data/src/P090/appendices_inp_file_v1_3.tex`,
  and [Na, Lemma 3.4] and the white and black intervals against `data/pdf/arch_paper.tex`.

## Version 2: reproducibility
`code/check_v2.py` (output `code/check_v2.txt`) contains 25 checks and reports ALL PASS. Version 2 had 24; revision 1 adds the check of
the new example in Remark 8.2(a). It is single-threaded, uses the standard library, numpy and mpmath, and takes about 5 s. Run it with
`OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 check_v2.py > check_v2.txt` (from `code/`). It checks:
- x_* for B ∈ {2000, 5000, 10⁵}, and that 4.5·10⁻⁷ is admissible for B = 2000;
- in the proof of Lemma 8.3: the grid choice (N, M and the leak coefficient; exact arithmetic), n³ − 1 ≥ 32n for n ≥ 6, and the
  count in case (S);
- log K_C ≤ C₅ L log L and log K_S ≤ C₅ L², for several values of C_W and C₂;
- the two recursion inequalities behind C₆ (Proposition 8.5) and the elementary constants of its proof;
- J ≤ 4n and 2·3.6² ≤ 26 (Corollary 8.6); L ≤ 3.6 log(2/ν), log L ≤ 2 max{1, log log(2/ν)} and 2·3.6³ ≤ 94 (Theorem 1.4); the
  elementary bounds in the proof of Corollary 1.5(c);
- Lemma 8.1 exactly on 4000 random configurations, and its form for N = 1 on 4000 more. The sections are unions of cells of ℤ/512,
  the shifts are multiples of 1/512, and N divides 512. The version-2 paper audits tested odd N and non-aligned endpoints with their
  own scripts;
- the equality cases of Remark 8.2(a):
  - N = 1 and even N, on cells of ℤ/1024;
  - since revision 1, E = Ω × J₀ for every 2 ≤ N ≤ 200, with exact interval arithmetic and shifts s ∈ [0, 1/N] that include
    non-grid rationals;
- the identity of Remark 8.9 on one example (exact enumeration of the signs; b = 0);
- C₇ (Theorem 9.1) and C₈ (Corollary 9.2) against the logarithm of the constant, and the progression bound for unions of arcs
  (exact).

md5 (revision 1): `code/check_v2.py` 63e4a77d5fe4141b8e1cff67e19a8ef9; `code/check_v2.txt` edb75a4f0b490d3ab1cf643141b21028. In
version 2 they were b873a946… and 7f961327…. `code/check_constants.py` is unchanged, and its rerun reproduces `code/check_constants.txt`
byte for byte.

# Version 3

- **Status: Version 3: FINAL** (2026-12-08 20:43 PT; both version-3 paper audits passed with the same two fixes and both confirmed version 3, revision 1 with PASS: `AUDIT_paper_1_v3.md` and `AUDIT_paper_2_v3.md`, sections "Confirmation round (version 3, revision 1)"; `main.tex` md5 eb4fa1eba1f073af2aa15141cd09a808, `main.pdf` md5 ac73095a4777d71090450d6a1f3481b6, 33 pp., source commit e3d120b6). (History: version 3, revision 1 was awaiting confirmation by both paper auditors.) Both version-3 paper audits (`AUDIT_paper_1_v3.md`, `AUDIT_paper_2_v3.md`) passed with the same two required fixes (R1: the sentence after Problem 11.7 restricted to hole density of order 1/n, auditor 2's exact text; R2: "heuristically" in the abstract); revision 1 (2026-12-08 20:40 PT, by the coordinator) applies both, plus five optional suggestions of auditor 1 with its exact texts (d = d_{Ω₁} pointer; "heuristically" in the introduction; "up to the constant factor"; the constant A of Theorem thm:turanL2; the roadmap sentence); see `REVISIONS.md`, section "Version 3, revision 1". `main.tex` md5 eb4fa1eba1f073af2aa15141cd09a808, `main.pdf` md5 ac73095a4777d71090450d6a1f3481b6, 33 pp., four pdflatex passes, no warnings. (History: version 3 draft, awaiting two paper audits.) Written 2026-12-09 (UTC) in place of version 2. Version 2 (FINAL, 25 pp.;
  `main.tex` md5 c2fb6b8d…, `main.pdf` md5 a88c8d66…, commit dfc458fd) and its record above are unchanged. `REVISIONS.md` is unchanged.
- Answer, with the scope of `targets/rademacher-exponent/AUDIT.md` ("Coordinator's verdict, third pass", 19:28 PT): **N080 stays
  PARTIAL (stronger), 2 ≤ κ* ≤ 3.**
  - New: Theorem 1.6 (= Theorem C). Let E = Ω₁ × G with any event Ω₁ (p = P(Ω₁) > 0), any measurable G ⊂ 𝕋 (g = m(G) > 0), and any
    random constant b with ‖b‖_∞ ≤ ‖f‖/20. Then ∫_E|f − b|² ≥ (p²/10)(g/A)^{2d+3}‖f‖² with an integer 0 ≤ d < c₀⁻¹ log(6/p) that depends
    only on Ω₁. Hence ‖f‖² ≤ exp(C₁₁ log(6/p) log(2A/g)) ∫_E|f − b|² ≤ exp(C₁₂ log²(2/μ(E))) ∫_E|f − b|². The power 2 is sharp within
    product sets.
  - Consequence: the Cantor-type sets of Heuristics 7.7 and 8.8, and the candidates proposed in Problem 10.2 of version 2 (now Problem
    11.2), are product sets and satisfy the inequality with the power 2. They are obstructions to the method, not to the inequality.
  - **Open:**
    - the sharp value of κ* ∈ [2, 3], and (DI₃) exactly;
    - Problem 7.4 (DL) without the factor max{1, log log};
    - the missing step DL′ (Problem 11.7), for case-(C) sets without product subsets of polynomial measure;
    - twisted product sets (Problem 11.4).

    The abstract, §1.2, §1.4, §1.6, §10 and §11 all say this.
- Paper: `main.tex` / `main.pdf`, **33 pp.**, title unchanged.
  - Version 3 (current): `main.tex` md5 53fa36d780e87262eaf966dde60a8e6c; `main.pdf` md5 0f67ab9a47aa10008ec36f00aa40da0c; 33 pp.
  - Structure:
    - §1:
      - the abstract and the keywords are extended;
      - §1.2 gains the paragraph "Product sets" and Theorem 1.6;
      - §1.4 says that the Cantor-type sets are product sets and previews Propositions 11.3 and 11.6;
      - §1.5 gains the credit sentences for Theorem 1.6 and Lemma 10.1, and the sentence that product sets have not been treated
        separately;
      - §1.6 Verification is new, and §1.7 Organization was §1.6.
    - §§2–9 as in version 2, except:
      - daggers (†) on Example 7.2, Remark 8.9 and Remark 9.3(c);
      - one sentence pointing to Proposition 11.6 in the paragraph after Problem 7.4 that quotes Corollary 8.6;
      - the last sentence of the paragraph after Heuristic 7.7, which now cites Theorem 1.6 instead of Remark 8.9;
      - "by spreading alone" in the last sentence of Heuristic 8.8;
      - a last sentence in Remark 8.9: Theorem 1.6 removes both of its restrictions (b = 0, atoms).
    - §10 Product sets (new): Lemma 10.1 with (10.1), Lemmas 10.2 and 10.3, the proof of Theorem 1.6 with (10.2) and (10.3), Corollaries
      10.4–10.6, Remarks 10.7 and 10.8.
    - §11 Open problems (was §10): Problems 11.1 and 11.2, Proposition 11.3, Problem 11.4, Lemma 11.5 with (11.1), Proposition 11.6 with
      (11.2), Problems 11.7 and 11.8.
    - The acknowledgments and the 12 references are unchanged.
  - New macros: `\dist` and `\auditonly`. The latter prints "(†)", which marks items checked by one verification pass only.
  - The author line "Curated by Paata Ivanisvili" and the PDF metadata are as in version 2: Author "Curated by Paata Ivanisvili",
    Creator and Producer empty, `\pdfsuppressptexinfo=-1`. The only mention of companies or software agents is the required last line
    before the bibliography, unchanged. A grep of `main.tex` finds no e-mail addresses, affiliations or other company names. The PDF
    output was not text-processed.
  - Built in a scratch directory with three pdflatex passes: no warnings, no undefined references, no overfull or underfull boxes, so
    none above 5pt. Only `main.pdf` was copied back, so the paper directory has no auxiliary files.
- Written from `targets/rademacher-exponent/`:
  - `AUDIT.md` (md5 1b5f820dc75a7f3b0ee8100279811676), sections "Third pass" and "Coordinator's verdict, third pass";
  - `constructor_C.md` (md5 b0c49ac4…);
  - `audit_hostile_C.md` (md5 4d0fd9aa…): no fatal or serious error; minor findings M1–M8;
  - `blind_reconstruction_C.md` (md5 292200b4…): R1–R5 proved, from `blind_statements_C.md` only;
  - `code_C/` (`check_curve_turan.py` and `check_scale_growth.py`, with their outputs).

  The paper cites no numerics from these scripts, so none were copied to `code/`.

## Version 3: contents and verification sources
Numbering is as in the compiled paper. The sources are defined as follows:
- "Both" means VERIFIED by the hostile audit C and the blind reconstruction C, as recorded in the coordinator's verdict.
- "Hostile only" means `audit_hostile_C.md` only (VALID WITH FIXES; the fixes are applied).
- "Blind only" means `blind_reconstruction_C.md` only.
- "New in the paper" means worked out for the paper and covered by neither pass. I checked these items, and `code/check_v3.py` checks
  the numerical ones.

The paper marks the one-pass items with † and lists them in §1.6.

| Item | Statement | Source |
|---|---|---|
| Thm 1.6 | E = Ω₁ × G, any event, any measurable G, ‖b‖_∞ ≤ ‖f‖/20: ∫_E\|f − b\|² ≥ (p²/10)(g/A)^{2d+3}‖f‖² with 0 ≤ d < c₀⁻¹ log(6/p); C₁₁ = 2c₀⁻¹ + 4, C₁₂ = C₁₁ log₂6 log₂(2A) | Theorem C; **both** (blind R3, with exactly these constants and the extra coordinate for b; hostile re-derived every step, and its finite model with random constants found no violation in 25 235 cases); NEW as far as we can tell |
| §1.2, §1.5 | the power 2 cannot be lowered within product sets: the sets E_N of NNS §4 are product sets | **both** (blind R5; hostile §2.7) |
| Lemma 10.1 | ∫_G dist(x, V)² ≥ (m(G)/A)^{2d+1} ∫_0^1 dist(x, V)² for any countable I, real frequencies and dim V = d; (10.1) via the Schur complement, Cauchy–Binet and truncation | Lemma C1; **both** (blind R1; hostile VALID). Credit "may well be known" is my hedge; the §1.5 sentence on Banach-valued Turán lemmas is **new in the paper** |
| Lemma 10.1, sharpness | 2d + 1 cannot be lowered; example F = \|e(θ) − 1\|^{2d} | **both** (the example is blind R1, Remark 1(b); hostile M4 proves sharpness by Taylor's formula) |
| Lemma 10.2 | (a) fixed-θ lower tail P{K_u < ¾d} ≤ 2e^{−c₀d}; (b) d_{Ω₁} < c₀⁻¹ log(6/p) | Lemma C2; **both** (blind R2; hostile VALID); the written truncation argument in (a) is mine |
| Lemma 10.3 | atoms: S_X = 2^{−s}(εε^T ⊕ I), d_X = s − 1, d_Ω = 0 | **both** (blind Lemma 4.1; hostile §2.3) |
| proof of Thm 1.6 | H = ℓ²(ℤ) ⊕ ℂ, dim Ṽ ≤ d + 1, (10.2), (10.3), ∫F ≥ p/5 | the route of blind R3 (Steps 1–3), re-derived by the hostile audit; the write-up is mine |
| Cor 10.4 | unions of K product sets: exp(C₁₂ log²(2K/μ(E))) | Corollary C′; **both** (blind R4(a); hostile §2.4) |
| Cor 10.5(a) | sections depending on s signs: (4^{−s}/10)(μ/A)^{2s+3}; exp(C₁₃(s + 1) log(2/μ)), C₁₃ = log₂10 + 3 log₂A | Corollary C3; **both** (blind R4(b), with this C₁₃; hostile §2.4) |
| Cor 10.5(b) † | twisted products whose twist depends on s signs | twisted remark of Corollary C3; **hostile only** (§2.4) |
| Cor 10.6 | stability: (a) an explicit condition on δ; (b) δ ≤ exp(−(2C₁₂A′² + 20)Λ²) and μ(R) ≥ μ(E)^{A′} give ‖f‖² ≤ 2exp(C₁₂A′²Λ²) ∫_E\|f − b\|² | Corollary C4; **both** (blind R4(c), with these constants; hostile §2.4, via Lemma 2.8(b)); the monotonicity argument written for (b) is mine |
| Remark 10.7 | (a) comparison with Remark 8.9 (2d + 3 = 2s + 1); (b) the Cantor-type sets, their unions and perturbations are not obstructions to the inequality; the same holds for few-sign twists | (a) blind (§4, after R4(b)); (b) **both** (verdict; hostile §2.8); the twists part is hostile only (Corollary 10.5(b)) |
| Remark 10.8 † | (a) the bilinear form is sharp up to C₁₁; (b) b = 0: (p²/4)(g/A)^{2d+1}, attained as g → 0; (c) Lemma 10.2(b) sharp (A_d); (d) the extra coordinate is needed | **blind only** (§5 (i) and (ii); R3 for b = 0; §2(b); Remark 3.3). The hostile audit (§2.7) agrees with (a) in one sentence; the remark is marked † as a whole |
| Problems 11.1, 11.2 | κ* ∈ [2, 3]; (DI₃)?; κ* = 2? The discussion now uses Theorem 1.6 and Proposition 11.6 | open problems; the discussion after 11.1 is heuristic |
| Prop 11.3 † | shape of a counterexample. (a) No product subset of measure ≥ exp(−L^{κ/2}), and not a union of ≤ exp(L^{κ/2}) product sets. (b) Sections not determined by ≤ L^{κ−1} signs. (c) For every A and j ≥ j₀(A): (C_E) holds, s₀ < μ^A, and the sections are not unions of arcs of length ≥ μ^A. (d) At least L^{κ−1} coefficients; closeness to W_E only if b = 0 | Corollary C5; **hostile only**, fixes M1 and M2 |
| Problem 11.4 | twisted products with an arbitrary φ; why the proof does not extend | constructor §6.3 (a question; the two obstacles are as stated there) |
| Lemma 11.5 † | scale growth: N = 1 iff τ > 1/(16n⁵); (11.1); τ′ ≥ 3n³τ in case (C) and τ′ ≥ 2n³τ in case (S) | Lemma C6; **hostile only**, fix M3; the accounting after the lemma is labelled heuristic (M7) |
| Prop 11.6 † | reduction of DL. Suppose every case-(C) set without product subsets of measure ≥ x^{A′} has a step with gain (c log n/n)x at cost e^{Cn log n}, or with gain (c/n)x at cost e^{Cn}. Then (DI₃) holds, and so does D(ν) ≤ exp(A₀ log²(2/ν)) D(2ν) | Proposition C7; **hostile only**, fixes M5 and M6. The constants C″, C₆′ and K_ν = (4BC″/c)L_ν² are **new in the paper** |
| Problem 11.7 | the missing step DL′ | constructor §5.5; the discussion after it is heuristic |
| Problem 11.8 | discarding an event | unchanged (was Problem 10.3) |
| §1.6 | the verification paragraph | compiled from `AUDIT.md` (all three passes) |

## Version 3: fixes from `audit_hostile_C.md`, and where they are
- M1: Proposition 11.3(c) reads "for every A ≥ 1 there is j₀(A)" and includes (C_{E_j}). The sentence after the proof says that a single
  j₀ is not claimed.
- M2: Proposition 11.3(d) claims closeness to W_{E_j} only for b_j = 0 (the audit's option 1). The coefficient count holds for every b_j.
- M3: Lemma 11.5 says N = 1 iff τ > 1/(16n⁵), and 8n⁵ ≤ M < 16n⁵ when N ≥ 2. The paragraph after the lemma uses 16n⁵.
- M4: the sharpness of 2d + 1 is proved in Lemma 10.1, with the blind reconstruction's example; M4 gives another proof.
- M5: in the proof of Proposition 11.6, the term K_C(x)D(ψ(x)) "is replaced by the three terms …; it does not remain".
- M6: Proposition 11.6 says that the alternative may depend on the triple. Its doubling inequality is proved with the potential
  Φ(x) = T + a′ + a_max + log D(2ν) + K_ν log⁺(2ν/x), whose K_ν is twice the audit's K. A paragraph after the proof explains why the
  potential is needed.
- M7: the paragraph after Lemma 11.5 says that the scale growth guarantees a saving of only about exp(6n log n), and labels this
  accounting heuristic.
- M8: not applicable. The paper cites no numerics, in particular not the Cantor-set rows of `code_C/`.

## Version 3: numbering map
| Version 2 | Version 3 |
|---|---|
| §§1.1–1.5; §1.6 Organization | §§1.1–1.5 (same numbers); new §1.6 Verification; §1.7 Organization |
| Theorems 1.1, 1.3, 1.4, Corollaries 1.2, 1.5 | unchanged; new Theorem 1.6 (§1.2) |
| §§2–9, all numbered items and equations | unchanged |
| — | new §10 "Product sets": Lemmas 10.1–10.3, (10.1)–(10.3), Corollaries 10.4–10.6, Remarks 10.7 and 10.8 |
| §10 Open problems: Problems 10.1, 10.2, 10.3 | §11: Problems 11.1, 11.2, 11.8; new Proposition 11.3, Problem 11.4, Lemma 11.5, (11.1), Proposition 11.6, (11.2), Problem 11.7 |

Constructor C to paper:
- Lemma C1 → Lemma 10.1; Lemma C2 → Lemma 10.2(b), with (a) the fixed-θ lower tail;
- Theorem C → Theorem 1.6, proved in §10;
- Corollary C′ → Corollary 10.4; Corollary C3 → Corollary 10.5, whose (b) is the twisted remark; Corollary C4 → Corollary 10.6;
- Corollary C5 → Proposition 11.3; Lemma C6 → Lemma 11.5; Proposition C7 → Proposition 11.6;
- §5.5 (the missing lemma) → Problem 11.7; §6.3 → Problem 11.4.

Blind C to paper:
- R1 → Lemma 10.1; R2 → Lemma 10.2; Lemma 4.1 → Lemma 10.3;
- R3 → Theorem 1.6 and Remark 10.8(b); R4(a)–(c) → Corollaries 10.4, 10.5(a) and 10.6;
- R5 → §1.2 and Remark 10.8(a), (b); §2(b) → Remark 10.8(c); Remark 3.3 → Remark 10.8(d).

## Version 3: flagged for the paper audits (what I was unsure about)
1. One-pass items. All are marked † and none is used by the main results:
   - hostile only: Corollary 10.5(b), Proposition 11.3, Lemma 11.5 and Proposition 11.6;
   - blind only: Remark 10.8. The hostile audit agrees with part (a) in one sentence, but the remark is marked † as a whole;
   - from earlier versions: Example 7.2 and Remark 8.9 (hostile only) and Remark 9.3(c) (blind only).

   The introduction cites Remark 10.8 for the sharpness of the bilinear form (§1.2) and previews Propositions 11.3 and 11.6 (§1.4),
   saying there that they were checked by one pass.
2. The write-ups are mine, though the statements are verified:
   - the proofs in §10, including the truncation in Lemma 10.2(a), which reruns the proof of Lemma 3.1 at θ = 0 with the same c₀, and
     the continuity of F in Lemma 10.1;
   - the constants in the proofs of Corollary 10.6(b) (2.39, 9.6, 19.2), Proposition 11.3 (4C₁₂, 2C₁₃, 0.11), Lemma 11.5, case (S), and
     Proposition 11.6 (C″, C₆′, K_ν, 0.016L, 2.9, 0.87, 1.3).

   `code/check_v3.py` checks all of these constants.
3. Credit (§1.5):
   - "Theorem 1.6 is new as far as we can tell" follows the verdict and the hostile audit's literature search;
   - "Lemma 10.1 … may well be known" is my hedge;
   - the sentence that Banach-valued Turán lemmas follow from the scalar case, with an exponent growing with the number of terms, is
     my own remark;
   - "product sets have not been treated separately" follows the hostile audit's search.
4. Theorem 1.6 and §10 allow ‖b‖_∞ ≤ ‖f‖/20, as verified, while the paper's admissible triples use the strict inequality. Propositions
   11.3 and 11.6 use admissible triples, so the two conventions do not clash.
5. Problem 11.4 and the paragraph after it come from the constructor's §6.3 and were not checked by either pass. The sentence there
   that μ(E), Δ_s(E) and μ(⋂_k(E − kt)) are invariant under rotations of the sections is elementary. The constructor's stronger claim,
   that the method "cannot tell twisted Cantor sets from product ones", was labelled heuristic by the hostile audit and is not made.
6. The paper grew from 25 to 33 pages.

## Version 3: reproducibility
`code/check_v3.py` (output `code/check_v3.txt`, 2.4 kB) contains 20 checks and reports ALL PASS. It uses the standard library and
numpy (seed 20261209) and takes about 7 s. Run it with
`OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 check_v3.py > check_v3.txt` (from `code/`); a rerun reproduces the output byte for
byte. It checks:
- Theorem 1.6: 0.40125 exactly, log 10 < 2 log 6, 3 < 1.68 log 6, and the chain behind C₁₁ and C₁₂ on 200 000 random (p, g, c₀, A, d);
- Lemma 10.1: identity (10.1) on 400 random complex cases (|I| ≤ 8, d ≤ 4), and the sharpness example for d ≤ 8;
- Lemma 10.3 and Remark 10.8(c), by exact enumeration of the signs (n ≤ 7, d ≤ 3);
- the proof of Theorem 1.6 in a finite model: n ≤ 6 signs; 3000 cases of random events, functions and random constants, a third of
  them with b close to a sign that f contains. It checks dim Ṽ ≤ d + 1, (10.2), (10.3), ∫⟨S̃x, x⟩ ≥ p(1 − κ)² and ∫F ≥ p/5, using
  exact grid means;
- Corollary 10.5(a) (C₁₃) and Corollary 10.6 (9.6, 2.39, 19.2, and the chain of (b) on 200 000 samples);
- Remark 10.8(a), (b): the elementary inequalities for N ≤ 400, the chain on 100 000 random (A, ε, N), and the integral bound for N ≤ 6;
- Proposition 11.3(d): 2 log(20/19) ≤ 0.11;
- Lemma 11.5:
  - the threshold for N = 1 and 8n⁵ ≤ M < 16n⁵, in exact rationals;
  - inequality (11.1) section by section, exactly on ℤ/480: no violation in 240 150 (configuration, shift) pairs;
  - the identities of the case analysis;
- Proposition 11.6: the elementary inequalities of the proof and the choice of C″.

md5: `code/check_v3.py` 743df9d632e056e2ff8562e846ec227a; `code/check_v3.txt` 856fd32f821012f7fc40452394151eeb. `code/check_v2.py`,
`code/check_constants.py` and their outputs are unchanged.
