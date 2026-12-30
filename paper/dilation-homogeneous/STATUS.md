Curated by Paata Ivanisvili

# STATUS: "The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse", version 1.0

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.0, 30 December 2026, 12:42 PT. Problem N104 (Bobkov and Nazarov 2007, Section 1, p. 55): solved, the answer is yes. Every text on this result has to repeat the limits: (1.1) is used for half-space cuts of convex bodies in all higher dimensions and not for the set A; for the volume alone the Brunn–Minkowski inequality can take the place of (1.1); the reduction to segments is the known proof (Nazarov, Sodin, Volberg; Bobkov, Nazarov; Fradelizi); "necessary" and "needed in unboundedly many dimensions" are proved for the class of homogeneous measures only.

| | |
|---|---|
| Pages | 15, `amsart`, 19 references |
| md5 | `main.tex` dfb881f9e180a8160bf0319216203324 (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Audits | `AUDIT_paper_1.md` (d90a78771f17c2717921b513017e146b), `AUDIT_paper_2.md` (08b55d81bb5102ea72ec0d52c14e2559) |
| Target | `targets/dilation-self-improvement-3/` (AUDIT.md there) |
| Sources | `constructor_v1_audited.md` (819f63e610b14709c93263ee77160b27), `constructor.md` (version 2, ce9dae84768f5ee277deea57ae40d74f), `audit_hostile.md` (8ef6847ea368e2ca9f573cad8105b694), `blind_reconstruction.md` (e94126d8b08e271837d18913fa224b51) |

A new folder was chosen, because `paper/dilation-from-dimension-free/` holds a final paper with other theorems, which other texts quote by number.

## The two paper audits (30 December 2026)

Both auditors read version 0.9 (md5 2c83b779692312d7c8f127e3a461ef99) completely and derived every proof again. No fatal and no major issue; all theorems, propositions and lemmas VALID. The places that only the integrator had read (Lemma 3.3, Lemma 4.1, Step 2 of Proposition 5.1, the last remark of Section 10) were derived by both. The statements of the theorems and all numbers are unchanged. Merger: paper auditor 1. Exact old and new texts: `REVISIONS.md`.

| No. | Place | What | From |
|---|---|---|---|
| 1 | Date line | version 1.0 | version |
| 2 | Abstract | For n = 1 the measure is log-concave. | Audit 1, issue 9 |
| 3 | Section 1.1, last sentence | Unboundedly many dimensions are used, not one more. | Audit 1, issue 7; Audit 2, issue 4 |
| 4 | Section 1.3 | "For caps" is used for (1.8), too. | Audit 2, issue 7 |
| 5 | Section 1.4, after Theorem 1.3 | "Cannot be replaced by a weaker one" was too wide: infinitely many m are enough. Proved are the four listed cases. | Audit 1, issue 1; Audit 2, issue 2 and optional 1 |
| 6 | Section 1.6 | Only a sequence of dimensions is used. | Audit 2, issue 5 |
| 7 | Section 1.7, [Seg] | The theorem of [Seg] has conditions (finite families that are fixed before A, or one copy of A). | Audit 2, optional 3 |
| 8 | Section 1.7, "The first two parts" | Credit: the device with balls of a growing dimension is known. | Audit 1, issue 2 |
| 9 | Section 1.7, "The third part" | Extension by Bobkov and Melbourne. | Audit 1, issue 4 |
| 10 | Section 1.8 | The proof of (v) => (vii) quotes nothing either (checked by the merger: Fubini, Lebesgue points, continuity of concave functions). | Audit 2, optional 2 |
| 11 | Proposition 5.1, first line of the proof | The function M needs alpha >= 1. | Audit 1, issue 6 |
| 12 | Lemma 6.1 | For mu(L) = 0 the number s_0 is infinite. | Audit 2, issue 6 |
| 13 | Proposition 6.2, Step 3 | Step 1 is stated for v != 0. | Audit 1, issue 8 |
| 14 | Proof of Theorem 1.3 (d) | Condition of (c). | Audit 1, issue 10 |
| 15 | Section 10, last sentence | False as printed: it spoke of all small sets. For mu^eps and exponentially small sets of much smaller measure Theorem 1.3 (a) gives more than the trivial inequality. | Audit 2, issue 1 |
| 16 | References | New entry [BM]. | Audit 1, issue 5 |
| 17 | References | New entry [Kla]. | Audit 1, issue 3 |

*Where the reports differ.* Change 15: only audit 2 saw that the last sentence of Section 10 was false as printed; audit 1 had passed it. The merger checked the objection (it is right) and the new text. Changes 3 and 5: the texts were joined. In change 10 the merger checked the added claim.

*Not applied* (optional): the factor δ in the last term of Theorem 1.3 (c) (audit 1); a sentence on the work of Tsuji and on needle decompositions, which are named on the sheet (audit 1).

## Numbers here, in the target and on the sheet

| Paper | Target | Sheet |
|---|---|---|
| Theorem 1.1 (volume, weak hypothesis) | Theorem 1, Corollary 1 | Theorem 1 (with (1.1) as hypothesis; the weak form in a remark) |
| Theorem 1.2 (homogeneous measures, equivalence) | Theorems 1, 2, 2', Corollary 2 | Theorem 2 |
| Theorem 1.3 (weaker hypotheses) | Theorem 3 | Theorem 3 |
| Proposition 1.4 (number of dimensions) | Proposition 3 | text after Theorem 3 |
| Theorem 1.5 (log-concave measures) | Theorem 4 (i) to (iv) | Theorem 4 |
| Remark 7.1 | Theorem 4 (v), (vi) | not on the sheet |

## Which proof is taken from where, and who had read it before the paper audits

"Both checks" means: hostile audit of the constructor's proof and independent proof by the blind reader. All proofs were also derived again by the integrator.

| Place | Proof | Read by |
|---|---|---|
| Proposition 2.3, first case | constructor, with the single limit c = m^(1/4) of the blind reader | both checks |
| Proposition 2.3, second case | blind reader (Section 2 there), shorter than the constructor's | blind reader, integrator |
| Lemma 3.3 (densities on thin slabs) | constructor's Lemma B, moved from the limit measure to each body | the computation: hostile audit; **the arrangement: integrator only** |
| Lemma 4.1 (inequality on a segment) | shorter version of Lemma 3 of the blind reader, with one point y in place of the levels | the statement: both checks; **this proof: integrator, and the reader of `check_sheet_proof.md` (for α = n)** |
| Proposition 5.1, Step 1 | constructor's Lemma A | hostile audit; the blind reader has a variant |
| Proposition 5.1, Step 2 (limit) | concave densities converge, no discussion of atoms | **integrator; for the volume also the reader of `check_sheet_proof.md`** |
| Proposition 6.2 (smooth densities) | constructor | hostile audit; the blind reader has other tubes |
| Lemma 6.3, Proposition 6.4 (general densities) | constructor's Appendix, with C2 | hostile audit; the blind reader has another proof |
| Theorem 1.3 (a), (d), (e) | constructor | both checks |
| Theorem 1.3 (b), (c), Lemmas 8.1, 8.2 | constructor | hostile audit; the blind reader has other lemmas |
| Proposition 1.4, second part | blind reader (Section 11 there) | blind reader, integrator; the constructor's variant: hostile audit |
| Theorem 1.5 | constructor, with C1 | both checks |
| **Section 10, last remark** (exponentially small sets) | constructor's remark after Proposition 1*, with a written proof by the integrator | **integrator only** |
| Remark 7.1 | constructor's Theorem 4 (v), (vi) | hostile audit |
| Remark 9.1 | heuristic argument of the hostile auditor | marked as heuristic |

## Programs

`code_audit1/` and `code_audit2/`: tests of the two auditors. No proof uses them.
