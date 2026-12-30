Curated by Paata Ivanisvili

# AUDIT: target `union-two-spectra-8` (problem N132; common sums of pairs of two B_2-sets; a set with only small Fourier coefficients in 𝔽_p³; 30 December 2026, PT)

**Subject.** Nazarov (1993, Section 3.4) asks whether the constant C(E,Λ) in Zygmund's inequality can be bounded in terms of μ(E) if Λ is a union of two spectra, each with a bounded number R of representations of every nonzero difference (class 𝒵_R). A bound for some measures below 1/2 exists for all pairs if and only if κ(R) = inf‖α²−β²‖ > 0 (sheet N132, item (xxiv)). This folder has two short texts of constructor A: A5 = `constructor_A5.md` (what can be said about κ(R) > 0) and A4 = `constructor_A4.md` (the part of a multiplier with small Fourier coefficients).

## Status: the corrected statements are VERIFIED as listed below. N132 stays PARTIAL, no label and no count changes
**κ(R) > 0 is not proved, also not for R = 1.** The texts show which methods cannot prove it, and they give two restrictions in ℤ. They are no evidence for a negative answer.

| Statement (corrected form, `_v2` files) | Hostile audit (12:46–13:25 PT) | Blind reconstruction (12:45–12:54 PT) | Sheet |
|---|---|---|---|
| A5, Theorem 1: in 𝔽_p-spaces two disjoint sets with R = (p−1)/2 have equally many representations of every sum of rank two; so κ = 0 for ⊕ℤ/p | VALID | PROVED, level 1, with the exact value ‖α²−β²‖² = 2/n (text: ≤ 2p²/n) | (xxiv) |
| A5, Proposition 2: infinite disjoint B_2-sets in ℤ with all sums of two different elements and all differences in common | VALID, two half-sentences added | PROVED, level 1 | (xxiv) |
| A5, Proposition 3: popular differences explain at most half of the common sums | **false as written (A = B)**; true for disjoint A, B, with 1/2+2η+o(1) | **REFUTED as written; PROVED for disjoint sets**, with 1/2+o(1); 1/2 is best possible | (xxiv), corrected form |
| A5, Proposition 4: Σr(d)(r(d)−1)d² ≤ C(ε+1/n)n²X² in ℤ | VALID, proof completed, C = 48 | PROVED, level 1, C = 40, another proof | (xxiv), with 12·diam² = 48X² |
| in ℤ: n → ∞ and common share → 1 only with max r(d) → ∞ | found and proved by the auditor | – | (xxiv); read by the integrator |
| A5, "What this means", conjecture "common share ≤ 1/2+o(1) in ℤ" | **false** (31/54, item (xxiv)) | – | removed |
| A4, Proposition 1 (one row, all signs) | VALID; one dimension only | – | not used |
| A4, Proposition 2: a set E ⊂ 𝔽_p³ with all Fourier coefficients ≤ 1/p and p−1 classes at the level sin(πm)/π | VALID WITH FIXES: **0 has to be removed from U_c**; sharper bound 1/p (text: C(log p)/p) | **none** | (xix) |
| A4, Proposition 3 (random signs) | the inequality is correct; **"up to a bounded number of dimensions" is not proved** | – | not used; corrected in version 2 |

**Fewer readers.** A4, Proposition 2 has the constructor's proof, the hostile audit and the integrator's reading, but no blind reconstruction. The statement on max r(d) → ∞ has the auditor's proof and the integrator's reading.
**Not on the sheet, one proof and no second reader:** the addition 6.3 of the audit report (in ℤ the level (1−ϑ)m is reached for small m, with all Fourier coefficients small).

## Corrections and where they are carried out
| Issue of the audit | Carried out |
|---|---|
| 1 (Proposition 3 needs disjoint sets) | `constructor_A5_v2.md`; the proof printed there is the one of the blind reader (shorter, better constant) |
| 2 (0 lies in both spectra) | `constructor_A4_v2.md`, Proposition 2; sheet (xix) |
| 3 (case s = 2a'', why the sets are infinite) | `constructor_A5_v2.md`, Proposition 2 |
| 4 (complete proof of Proposition 4) | `constructor_A5_v2.md`: proof of the auditor |
| 5 (bound 1/p) | `constructor_A4_v2.md`; sheet (xix) |
| 6 (the conjecture on the share 1/2 is false in ℤ) | `constructor_A5_v2.md`; not on the sheet |
| 7, 8 (wording) | `constructor_A5_v2.md`; sheet (xxiv) |
| 9, 10 (what is known in ℤ; "bounded number of dimensions") | `constructor_A4_v2.md` |

## A correction of the sheet
The sheet said since 09:37 PT in item (xxiv): "In the group 𝔽_2^n the answer is yes, by the sets A and A+v." This was wrong. The question there is about B_2-sets, and in 𝔽_2^n a set with two elements has R ≥ 2, because a−a' = a'−a. The sentence came from `../union-two-spectra-6/constructor_B4.md`, Section 5 (it is also in `constructor_B4_v2.md`); nothing else depends on it. The correct examples are ℤ×ℤ/2 (A×{0}, A×{1}) and, without elements of order 2, the sets of Theorem 1 for p = 3. The share 3/4 for groups without elements of order 2 in `../union-two-spectra-6/audit_hostile_B4.md`, 4.1, is superseded by the share 1 of Theorem 1. The share 31/54 in ℤ is not affected.

## Third reading
The integrator read both texts, both reports and the corrected versions line by line, and found no further error. The program `code_integrator/check_statements.py` checks in exact arithmetic Theorem 1 for (p,D) = (3,2), (3,3), (5,2), (7,2) (with ‖α²−β²‖² = 2/n), A4, Proposition 2 for p ≤ 31 (max|Ê| ≤ 1/p; equal values for all classes), the extremal example for Proposition 3, Proposition 4 on small sets, and 24 steps of the greedy construction. It is evidence only. (For p = 7, D = 2 the readers count 252 of 276 common sums, because they exclude b = b'; with b = b' allowed it is 276 of 276.)

## Novelty and credit
The equivalence of the binary forms ⟨1,1⟩ and ⟨ν,ν⟩ over 𝔽_p, which is the mechanism of Theorem 1, is classical. Proposition 2 uses the greedy method of M. B. Nathanson (Acta Arith. 108 (2003), no. 1, 1–8; data checked). For equality of all sums in torsion-free groups see Selfridge and Straus (1958). The auditor found no earlier source for the statements on sums of pairs (short search on 30 December 2026).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A5.md` | d067f6d807cabe5c9a5da37faa02e81d | text A5, audited version, unchanged |
| `constructor_A5_v2.md` | a5b255c69b2992bc1ba19a5da3fd7267 | text A5 with all corrections; to be cited |
| `constructor_A4.md` | d6fc858e894c5d2a274bd1eb1da7d2aa | text A4, audited version, unchanged |
| `constructor_A4_v2.md` | 21c3e82526a89015deddc27bab4c099e | text A4 with all corrections; to be cited |
| `blind_statements_A5.md` | f9053d87ee3c25582fc283b4f74d9c99 | statements for the blind reader (A5 only) |
| `audit_hostile_A5_A4.md` | 3b635759ee74386f2f1f28163c21ab56 | hostile audit of both texts, with own additions |
| `blind_reconstruction_A5.md` | 138b2641fc43dc629f6de5de1c0a61ae | blind reconstruction of the four statements of A5 |
| `apply_fixes.py`, `fixes_A5.py`, `fixes_A4.py` | – | make the corrected texts from the audited ones (old and new texts of every correction) |
| `code_integrator/check_statements.py`, `.txt` | – | program of the integrator and its output (evidence only) |
| `INTEGRATION.md` | – | texts for `problems.yaml` and the records |

In the reports the texts are called `n132_A5_audit_version/constructor_A5.md` and `constructor_A4.md`. The programs of the two readers were not saved; they are described in the reports. Not in a paper.

## Recorded

30 December 2026, 14:47 PT. This folder was published in commit a27e3d3c8 (14:37 PT). Entered: `problems.yaml` (N132, one sentence), `catalog/openness/E1_uncertainty.md` (P005-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, a correction in `../union-two-spectra-6/AUDIT.md`. N132 stays **partial**; no count changed.
