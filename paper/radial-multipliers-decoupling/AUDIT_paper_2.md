Curated by Paata Ivanisvili

# Paper audit 2: `paper/radial-multipliers-decoupling`

"Radial Fourier multipliers, cone multipliers and endpoint local smoothing in dimensions three and higher", draft 1, 23 pages, `main.tex` md5 a697081fd1c329b58531625483691d0a.
22 December 2026, 03:38–04:10 PT (FIRST VERSION; the final version follows by 06:15 PT). `AUDIT_paper_1.md` and `blind_reconstruction_d3_*.md` were not opened.

## Verdict (first version): ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 7

All proofs, including the case d = 3, are complete and correct. The fixes concern one constant that does not follow from the formula it is deduced from, and the wording of some sentences on hypotheses, sources and history. They are in `code_audit2/fixes.diff` (`patch -p1` inside the paper folder), tested: three runs without warnings, undefined references or overfull lines.

## 1. What rests on what

| Statement | p < 2(d+1)/(d+3) (q > 2(d+1)/(d−1)) | 2(d+1)/(d+3) ≤ p < 2d/(d+1) (2d/(d−1) < q ≤ 2(d+1)/(d−1)) |
|---|---|---|
| Theorem 1.5 (discrete inequality), Theorem 1.1 (Sph), Theorem 1.4 (local smoothing), (1.5) in Theorem 1.2 | Bourgain–Demeter, Theorem 1.2 | in addition (LS)_d and (RS)_d |
| (1.1) in Theorem 1.2 | Bourgain–Demeter; Heo–Nazarov–Seeger 2011 (J. Geom. Anal.), Corollary 1.4 | the same |
| Theorem 1.3 | Bourgain–Demeter; the same paper, Corollary 1.3 | the same |
| failure for p ≥ 2d/(d+1) | nothing | — |

(LS)_d and (RS)_d come from two unrefereed preprints, and the second is a deduction from the first. The abstract, the convention in Section 1.2 and Section 1.3 say this. The theorems themselves say only "p < p_♯"; fix 1 makes this explicit in each of them.

## 2. Statements

| Statement | Proof read line by line | Result |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3 | yes | complete and correct |
| Proposition 3.1 (a), (b), both exponents | yes | complete and correct |
| Proposition 4.1 | yes | complete and correct |
| **Proposition 5.1, d ≥ 4** (new common formulation) | yes | complete and correct |
| Proposition 5.2, Theorem 1.5 | yes | complete and correct |
| **Remark 6.1** (the L² bound is false for d = 3) | yes | complete and correct |
| **Lemmas 6.2–6.7, Proposition 5.1 for d = 3** (Section 6) | yes, twice | complete and correct; fix 5 is a harmless constant |
| Proposition 7.1, Theorem 1.1 with the necessity | yes | complete and correct |
| Theorem 1.2 | yes | complete and correct |
| Theorem 1.3, first statement | — | Corollary 1.3 of the source, hypotheses fulfilled |
| **Theorem 1.3, second statement (Section 7.4, not in the reports of the target)** | yes | complete and correct |
| Lemma 7.3, Theorem 1.4 | yes | complete and correct |

The details, the citations and the novelty search follow in the final version.

## 3. Issues (all MINOR; exact texts in `code_audit2/fixes.diff`)

1. Theorems 1.1–1.5 do not say that the second value of p_♯ needs (LS)_d and (RS)_d; the reader has to know the convention. Add one sentence to the convention and "let p_♯ be as in the convention" to each theorem.
2. Abstract: "the local smoothing estimate without loss of derivatives". The estimate has the order α(q) > 0; what is absent is the additional ε.
3. Section 1.3: say that the estimate of Temur is deduced from results of the other preprint, so both inputs depend on it.
4. Section 1.1: "For d = 2 the answer is known" rests on an unrefereed preprint; say so.
5. (6.15): from (6.14) one gets Σ_{l≤j} log H_l ≤ (1+2/κ) log H_j, not 2/κ. Write 3/κ, and 6τJ/κ = 0.06, H_j^{0.01+0.06} in Step 6. Nothing else changes.
6. Section 1.4: for multipliers supported in an annulus the conjecture in the full range is Conjecture 1.1 of Cladek 2018, and Lee, Rogers and Seeger 2014 ask for a characterization for some p > 1 in dimensions two and three. Add both.
7. The quotation from Roos and Seeger drops a citation number without a mark.
