Curated by Paata Ivanisvili

# REVISIONS: "Radial Fourier multipliers, cone multipliers and endpoint local smoothing in dimensions three and higher"

| Version | `main.tex` | Pages | Remark |
|---|---|---|---|
| draft 1 | a697081fd1c329b58531625483691d0a | 23 | read completely by both paper auditors; all proofs complete and correct, also for d = 3 |
| **final** | 94e6e5681304d82ee65661bd63ee0ffc | 24 | this version, 22 December 2026 |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (fixes F1–F9), A2 = `AUDIT_paper_2.md` (fixes 1–9). All 18 points are applied. The merged diff of auditor 2 (`code_audit2/merged_audits_1_2.diff`) was compared with both single diffs, word by word, and used as the basis. These are all changes.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract | the local smoothing estimate has the critical number of derivatives; only the additional ε is absent | – | 2 | A2 |
| Section 1.1, quotation from Roos and Seeger | the omission is marked "[…]" | F7 | 7 | the same in both |
| Section 1.1, last paragraph | for d = 2 the answer is yes, but except for the first statement on ρ_λ this rests on an unrefereed preprint | F2 | 4 | A1 |
| Section 1.2, Theorems 1.1–1.5 | each theorem states its hypotheses: p < p_* without condition, p < p_c if (LS)_d and (RS)_d hold | F1 | 1 | A1 (A2 prefers it, too); the convention on p_♯ is now one sentence |
| Theorem 1.2 and the end of its proof | (1.5) fails for p_c ≤ p < ∞; draft 1 said p ≤ 2 | F5 | – | A1 |
| Section 1.3 | (RS)_d is deduced from the text that gives (LS)_d, so both inputs depend on it | – | 3 | A2 |
| Section 1.4 | the conjecture in Cladek's paper, the question of Lee, Rogers and Seeger | – | 6 | A2; "in an equivalent form" added, because Cladek's conjecture is qualitative; both statements compared with the arXiv versions |
| Section 1.4, new reference [5] | the range of Gan, He, Li and Wu for the inequality with a loss | F6 | – | A1; compared with Theorem 1.3 of arXiv:2502.05973v2 |
| Section 1.4, "New, as far as we know" | exact ranges, the hypotheses, "for general m" | F8 | 1 | merged |
| **Section 1.5; heading of Proposition 4.1** | **credit to X. Lai** (the one MAJOR point; not mathematics): Sections 3 and 4 and Section 5 except for Proposition 5.1 are due to him, with the numbers of his statements | F9 | joined in Section 9 | A1 with the second reference of A2; "except for Proposition 5.1" is added, because this step follows the idea of Heo, Nazarov and Seeger for d ≥ 4 and is Section 6 for d = 3 |
| Lemma 2.2, proof of (a) | bounded Λ is treated separately | F3 | – | A1 |
| Proposition 3.1, proof of (b) | the Fourier support of the cutoff is small, so τ stays positive | F4 | – | A1 |
| (6.15) and the proof of (6.17) | 3/κ in place of 2/κ, so 6τJ/κ = 0.06 | – | 5 | A2 (remark below) |
| Section 7.5 | (7.6) is the analogue of Theorem 10.1 of the Acta paper | – | 9 | A2 |
| References [4], [18] | "without named human authors" | – | 8 | A2 |

*Remark on (6.15).* The constant 2/κ of draft 1 is also right: (6.14) gives log H_{l−1} ≤ (1−κ/2) log H_l, and the geometric series with this ratio has the sum 2/κ. The lower bound for log H_j in the sentence before (6.15) gives only 1+2/κ. With 3/κ both ways work, and nothing else depends on the constant.

## The case d = 3

Draft 1 was complete, but the release of Section 6 waited for one more reconstruction. It is finished (`targets/radial-multipliers-decoupling/blind_reconstruction_d3_C.md`: VALID, own proof with another incidence lemma and another rule for the deletion). No change of the text was needed.

## Not used

The remark of auditor 2 on the bound H¹ → L^{1,∞} for the global cone multiplier of order (d−1)/2. It is stated, without details, after Corollary 1.3 of Heo, Nazarov and Seeger (J. Geom. Anal.), as a consequence of Sph(p₁,d) for some p₁ > 1. The proof is not written out there, so it could not be checked completely.

No theorem, proof or constant changed, except as listed.

## 29 December 2026, 15:19 PT: note on a later independent proof, one reference

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 18 (N219).

1. Section 1, what is new (line 176 of the text before)
   Inserted after
```tex
and the fact that for $p<\pst$ decoupling suffices.
```
   the text
```tex
 (Note added on 29~December 2026: a later preprint of Goel \cite{Go2}, first version of 26~December 2026, 01:15~UTC, not refereed and not checked by us, proves $\mathrm{Sph}(p,d)$, \eqref{eq:char} and \eqref{eq:ls} for every $d\ge3$ in the whole ranges of the exponents, under $(\mathrm{LS})_d$ and $(\mathrm{RS})_d$. The results of this paper were recorded on 22~December 2026.)
```

2. new reference (line 1067 of the text before)
   Inserted before
```tex
\bibitem{GOPSS}
```
   the text
```tex
\bibitem{Go2} D.~Goel, \emph{Sogge's local smoothing conjecture for waves proven with zero loss above the critical exponent in 3D and higher}, unrefereed preprint, version~1, 26~December 2026, DOI 10.5281/zenodo.25643897; version~3 with a new title: Hexagon 2612.09746v1, 28~December 2026.
```

md5 before: `main.tex` 94e6e5681304d82ee65661bd63ee0ffc; after: `main.tex` 23ac71ed984d6b4bc9c7e37b424e9173, `main.pdf` 38ca13969704c3b63fc707e284092b6f, 24 pages. Every old string occurred exactly once.
