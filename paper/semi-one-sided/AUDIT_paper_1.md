# Paper audit 1 — paper/semi-one-sided (N134)

**Status: IN PROGRESS** (audit started 2026-12-08 07:35 UTC; partial save).

Audited: `paper/semi-one-sided/main.tex` (md5 284332af827ab2a2163b243e764045f0) and `main.pdf`
(md5 35274c98e2709d6482f6c3ecb97c709f), against `STATUS.md`, `targets/semi-one-sided/AUDIT.md` (coordinator's verdict) and the
underlying files. Source of [Na]: `data/pdf/arch_paper.tex` (5506 lines, dated 28/DEC/1992 at line 330).

## Findings so far (partial)

### Mathematical (proof-by-proof, first pass complete for §§1–8)
- Lemma 2.1–2.6, Prop 4.1, Thm A, Cor A.1–A.2, Lemma 4.2, Prop 4.3, Lemma 5.1, Lemma 5.2, Prop 5.3, Thm B, Cor B.1, Prop 5.4,
  Lemma 6.1, Prop 6.3, Thm C, Lemma 7.1, Prop 7.2, Thm D, Cor D.1, Cor D.2, Prop 8.1, Remarks 3.1, 8.2, 8.3, 8.4, the §1.2
  example: rechecked line by line; no mathematical error found.
- Wording problem: the paragraph after Lemma 2.6 says the bounds of Props 4.1, 5.3, 6.3 and Thm D "increase with δ". The bound
  of Prop 5.3 is not monotone in δ (the factor (2 + ½ log(1/δ))^{16a|Σ_far|/3} decreases), and at δ = 0 it is undefined.

### Citations
- §1.5: "Nazarov uses ∏_j(· − λ_j) in [Na, §2.5, l. 2934–2945]". Lines 2934–2945 are in the introduction to Chapter 3
  (Chapter 3 starts at line 2904–2908; §2.5 runs from line 2673 to 2903). Wrong section.
- Prop 8.1(b): "[Na, l. 2513–2545]" — the bound |c_n| ≤ (4en)^n e ρ^{1/4} is on line 2546.

### Hygiene
- md5 values match STATUS.md. Clean build in /tmp (3 passes): no warnings, no undefined references, no over/underfull boxes,
  16 pages. PDF Author = "Curated by Paata Ivanisvili"; no affiliation/e-mail; acknowledgment exact; no other company names.
